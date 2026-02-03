import pandas as pd
import requests
import time
import os
import concurrent.futures
import logging
from tqdm import tqdm

# ================= ⚙️ 配置区域 =================
# 输入文件路径
INPUT_FILE = "results_library_cleaning/extracted_filtered_data.tsv"

# 输出文件路径
OUTPUT_SUCCESS_FILE = "results_library_cleaning/filtered_data_pubchem_complete.tsv"  # 成功的最终文件
OUTPUT_FAILED_FILE = "results_library_cleaning/failed_smiles_report.tsv"  # 失败的记录文件
LOG_FILE = "results_library_cleaning/process_log.txt"  # 运行日志

# 阶段一配置：多线程
MAX_WORKERS = 5  # 建议 4-6，防止被封
BATCH_TIMEOUT = 20  # 快速模式下的超时时间

# 阶段二配置：慢速补救
RETRY_ATTEMPTS = 5  # 补救重试次数
RETRY_DELAY = 2  # 每次重试的基础延迟(秒)
# ===============================================

#  配置日志系统
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filemode='w'
)
console = logging.StreamHandler()
console.setLevel(logging.INFO)
logging.getLogger('').addHandler(console)


class PubChemStandardizer:
    def __init__(self):
        self.url = "https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/smiles/property/CanonicalSMILES/JSON"
        self.session = requests.Session()
        # 设置重试策略，防止瞬间断网
        adapter = requests.adapters.HTTPAdapter(max_retries=3)
        self.session.mount('https://', adapter)

    def _request_pubchem(self, smiles, timeout):
        """核心请求函数"""
        try:
            data = {"smiles": smiles}
            response = self.session.post(self.url, data=data, timeout=timeout)

            # 成功
            if response.status_code == 200:
                json_res = response.json()
                props = json_res.get('PropertyTable', {}).get('Properties', [])
                if props:
                    return "SUCCESS", props[0].get('ConnectivitySMILES')
                else:
                    return "INVALID", "No Content (200)"

            # 明确的错误 (Bad Request / Not Found)
            elif response.status_code in [400, 404]:
                return "INVALID", f"Status {response.status_code}"

            # 服务器繁忙 (Service Unavailable) -> 需要重试
            elif response.status_code in [503, 504]:
                return "RETRY", f"Server Busy {response.status_code}"

            else:
                return "RETRY", f"Unknown Error {response.status_code}"

        except Exception as e:
            return "RETRY", str(e)

    def process_single_fast(self, smiles):
        """阶段一：快速处理（带少量重试）"""
        for _ in range(3):  # 快速模式下内部小重试
            status, result = self._request_pubchem(smiles, timeout=BATCH_TIMEOUT)
            if status == "SUCCESS":
                return status, result
            if status == "INVALID":
                return status, result
            # 如果是 RETRY，稍微睡一下再试
            time.sleep(1)

        # 3次都 RETRY，则抛出给阶段二处理
        return "TIMEOUT", None

    def process_single_slow(self, smiles):
        """阶段二：慢速补救（耐心模式）"""
        logging.info(f"正在补救困难分子: {smiles}")
        for attempt in range(RETRY_ATTEMPTS):
            # 延迟随重试次数增加：2s, 4s, 6s...
            sleep_time = RETRY_DELAY * (attempt + 1)
            time.sleep(sleep_time)

            status, result = self._request_pubchem(smiles, timeout=60)  # 超时时间拉长

            if status == "SUCCESS":
                return status, result
            if status == "INVALID":
                return status, result

            # 假如还是 503，继续循环重试

        return "FAILED_FINAL", "Max Retries Exceeded"


def main():
    start_time = time.time()
    logging.info(" 启动 PubChem 标准化综合处理脚本")

    if not os.path.exists(INPUT_FILE):
        logging.error(f" 输入文件不存在: {INPUT_FILE}")
        return

    # 1. 读取与去重
    logging.info("Step 1: 读取并去重数据...")
    df = pd.read_csv(INPUT_FILE, sep='\t')
    if 'smiles' not in df.columns:
        logging.error(" 缺少 'smiles' 列")
        return

    raw_smiles = df['smiles'].fillna('').astype(str).tolist()
    # 过滤掉空字符串和纯空格
    unique_smiles = sorted(list(set([s for s in raw_smiles if s.strip()])))
    logging.info(f" 原始行数: {len(df)} | 唯一分子数: {len(unique_smiles)}")

    standardizer = PubChemStandardizer()
    results_map = {}  # {original: standardized}
    failed_map = {}  # {original: reason}
    retry_list = []  # 需要进入阶段二的分子

    # 2. 阶段一：多线程并发处理
    logging.info(f"Step 2: 启动快速多线程处理 (Workers={MAX_WORKERS})...")

    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        future_to_smiles = {executor.submit(standardizer.process_single_fast, s): s for s in unique_smiles}

        for future in tqdm(concurrent.futures.as_completed(future_to_smiles), total=len(unique_smiles),
                           desc=" Fast Phase"):
            smiles = future_to_smiles[future]
            try:
                status, res = future.result()

                if status == "SUCCESS":
                    results_map[smiles] = res
                elif status == "INVALID":
                    failed_map[smiles] = f"Invalid format: {res}"
                else:
                    # TIMEOUT 或其他网络问题，加入补救列表
                    retry_list.append(smiles)

                # 限流保护
                time.sleep(0.05)
            except Exception as e:
                retry_list.append(smiles)

    logging.info(f"⚡ 阶段一完成. 成功: {len(results_map)} | 无效: {len(failed_map)} | 需重试: {len(retry_list)}")

    # 3. 阶段二：针对超时/网络错误数据的慢速补救
    if retry_list:
        logging.info(f"Step 3: 开始补救 {len(retry_list)} 个网络超时分子 (慢速模式)...")
        for smiles in tqdm(retry_list, desc=" Retry Phase"):
            status, res = standardizer.process_single_slow(smiles)

            if status == "SUCCESS":
                results_map[smiles] = res
                logging.info(f" 成功救回: {smiles}")
            elif status == "INVALID":
                failed_map[smiles] = f"Invalid after retry: {res}"
            else:
                failed_map[smiles] = "Network/Server Timeout (Final)"
                logging.warning(f" 彻底放弃: {smiles}")
    else:
        logging.info(" 没有需要补救的分子，跳过阶段二。")

    # 4. 结果映射与保存
    logging.info("Step 4: 结果映射回原表并保存...")

    # 映射回原 DataFrame
    df['pubchem_smiles'] = df['smiles'].map(results_map)

    # 统计
    success_count = df['pubchem_smiles'].notna().sum()
    total_count = len(df)

    # 保存成功文件 (保留原始所有列，只添加 pubchem_smiles)
    # 策略：即使 pubchem 失败，原始行也保留吗？
    # 你的需求是“标准化”，通常只保留成功的。这里我依照你之前的逻辑：
    # 创建一个只包含成功的 DataFrame 用于后续分析
    df_clean = df.dropna(subset=['pubchem_smiles'])
    df_clean.to_csv(OUTPUT_SUCCESS_FILE, sep='\t', index=False)



    """ 激进策略 
    # 4. 结果映射与保存
    logging.info("Step 4: 结果映射回原表并过滤...")

    # 将标准化后的结果映射到新列
    df['pubchem_smiles'] = df['smiles'].map(results_map)

    # --- 关键修改处 ---
    # 1. 只保留 pubchem_smiles 有值的行
    df_clean = df.dropna(subset=['pubchem_smiles']).copy()

    # 2. 删除原始的 smiles 列
    if 'smiles' in df_clean.columns:
        df_clean.drop(columns=['smiles'], inplace=True)
    # ------------------

    # 保存成功文件
    df_clean.to_csv(OUTPUT_SUCCESS_FILE, sep='\t', index=False)

    # 保存失败记录（保持不变，方便排查）
    if failed_map:
        df_failed = pd.DataFrame(list(failed_map.items()), columns=['original_smiles', 'failure_reason'])
        df_failed.to_csv(OUTPUT_FAILED_FILE, sep='\t', index=False) 
    """




    # 保存失败记录
    if failed_map:
        df_failed = pd.DataFrame(list(failed_map.items()), columns=['original_smiles', 'failure_reason'])
        df_failed.to_csv(OUTPUT_FAILED_FILE, sep='\t', index=False)

    end_time = time.time()
    duration = end_time - start_time

    final_msg = (
        f"\n🎉 处理完成！耗时: {duration:.2f}秒\n"
        f"-----------------------------------------\n"
        f" 总数据行: {total_count}\n"
        f" 标准化成功: {success_count} (已保存至 {OUTPUT_SUCCESS_FILE})\n"
        f" 失败/无效: {len(failed_map)} (已保存至 {OUTPUT_FAILED_FILE})\n"
        f"-----------------------------------------"
    )
    print(final_msg)
    logging.info(final_msg)


if __name__ == "__main__":
    main()
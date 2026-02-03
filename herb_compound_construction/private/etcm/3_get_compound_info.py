import re
import requests
import pandas as pd
import random
import time
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor, as_completed
from tqdm import tqdm

# --- 配置区 ---
INPUT_CSV = "TCM_Herb_Components_Final.csv"
OUTPUT_CSV = "TCM_Compounds_Details_SlowStable.csv"

# 重试配置
MAX_RETRIES = 5  # 最多重试 5 次
BASE_WAIT_TIME = 1  # 基础等待时间（秒），每次重试会增加这个时间
# 超时时间：设置为 120 秒 (2分钟)，满足"尽量不限制时间"的需求，防止因为网速慢被断开
# 只有当服务器 2 分钟都没吐出一个字节时才会超时
REQUEST_TIMEOUT = 32

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Connection": "close"  # 告诉服务器每次请求完关闭连接，有时能减少僵死连接
}


def get_compound_details_with_retry(url):
    """
    请求详情页，带有 递增休眠 的重试机制。
    """
    result = {
        "CAS_No": "N/A",
        "PubChem_Link": "N/A",
        "ChEMBL_Link": "N/A"
    }

    if not isinstance(url, str) or not url.startswith("http"):
        return result

    # --- 重试循环 ---
    for attempt in range(MAX_RETRIES + 1):
        try:
            # 发起请求
            # timeout=120: 给予极大的宽容度
            response = requests.get(url, headers=headers, timeout=REQUEST_TIMEOUT)

            # 如果状态码不是200，主动抛出异常进入 except
            response.raise_for_status()

            response.encoding = 'utf-8'
            html = response.text

            # --- 解析数据 (与之前逻辑一致) ---
            block_match = re.search(r"data\s*:\s*\[([\s\S]*?)\]\s*,", html)
            if block_match:
                block_content = block_match.group(1)
                pattern = re.compile(r'"ID":\s*"(.*?)",\s*"Item Name":\s*"(.*?)"', re.S)
                matches = pattern.findall(block_content)

                for id_val, name_val in matches:
                    key_text = BeautifulSoup(id_val, "lxml").get_text(strip=True)
                    val_soup = BeautifulSoup(name_val, "lxml")

                    if "CAS No." in key_text:
                        result["CAS_No"] = val_soup.get_text(strip=True)
                    elif "External Link to PubChem" in key_text:
                        a_tag = val_soup.find("a")
                        if a_tag and a_tag.get("href"):
                            result["PubChem_Link"] = a_tag.get("href")
                    elif "External Link to ChEMBL" in key_text:
                        a_tag = val_soup.find("a")
                        if a_tag and a_tag.get("href"):
                            result["ChEMBL_Link"] = a_tag.get("href")

            # 如果成功解析完，直接跳出循环，返回结果
            return result

        except Exception as e:
            # 如果这是最后一次尝试，打印失败并放弃
            if attempt == MAX_RETRIES:
                print(f"❌ [最终失败] {url} | 错误: {e}")
                return result  # 返回默认空值

            # 计算递增休眠时间： (尝试次数+1) * 基础时间
            # 例如：第1次重试等5s，第2次等10s，第3次等15s...
            sleep_time = (attempt + 1) * BASE_WAIT_TIME

            # 打印提示（可选，方便观察进度）
            # print(f"⚠️ [重试 {attempt+1}/{MAX_RETRIES}] {url} | 等待 {sleep_time}s | 原因: {e}")

            time.sleep(sleep_time)

    return result


def crawl_worker(url):
    """线程工作函数"""
    # 哪怕没有错误，每次请求前也随机小睡一下，模拟人类行为
    time.sleep(random.uniform(1.0, 2.0))

    details = get_compound_details_with_retry(url)

    row_data = {"Component_URL": url}
    row_data.update(details)
    return row_data


def run_crawler_slow_stable():
    # 1. 读取数据
    try:
        df = pd.read_csv(INPUT_CSV)
    except FileNotFoundError:
        print(f"找不到文件 {INPUT_CSV}")
        return

    if "Component_URL" not in df.columns:
        print("CSV中没有 Component_URL 列")
        return

    unique_urls = df["Component_URL"].dropna().unique().tolist()
    unique_urls = [u for u in unique_urls if str(u).startswith("http")]

    print(f"总记录数: {len(df)}，需请求: {len(unique_urls)}")
    print(f"策略: 超时{REQUEST_TIMEOUT}s | 最大重试{MAX_RETRIES}次 | 失败休眠递增")

    results = []

    # 2. 多线程爬取
    # 【重要】针对低吞吐量网站，max_workers 建议设小（4~8），
    # 太多并发会导致服务器直接拒绝连接，反而更慢。
    with ThreadPoolExecutor(max_workers=10) as executor:
        tasks = {executor.submit(crawl_worker, url): url for url in unique_urls}

        # 使用 tqdm 显示进度
        for future in tqdm(as_completed(tasks), total=len(tasks), desc="稳定抓取中"):
            res = future.result()
            results.append(res)

            # 每抓取 50 条保存一次，避免前功尽弃
            if len(results) % 50 == 0:
                pd.DataFrame(results).to_csv(OUTPUT_CSV, index=False, encoding="utf-8-sig")

    # 3. 最终保存
    details_df = pd.DataFrame(results)
    details_df.to_csv(OUTPUT_CSV, index=False, encoding="utf-8-sig")
    print(f"✅ 抓取完毕，中间结果已保存至 {OUTPUT_CSV}")

    # 4. 合并数据
    print("正在合并数据...")
    final_df = pd.merge(df, details_df, on="Component_URL", how="left")
    final_output_name = "TCM_ETCM_Final_Complete.csv"
    final_df.to_csv(final_output_name, index=False, encoding="utf-8-sig")
    print(f"🎉 全部完成！最终数据: {final_output_name}")


if __name__ == "__main__":
    run_crawler_slow_stable()
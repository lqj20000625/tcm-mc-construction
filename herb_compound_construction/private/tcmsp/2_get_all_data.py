import random
import time
import pandas as pd
import requests
import re
import json
import os
from tqdm import tqdm
from concurrent.futures import ThreadPoolExecutor, as_completed
import threading
import urllib3

# --- 忽略 SSL 警告 ---
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# --- 配置 ---
CACHE_FILE = 'mol_cache_checkpoint.json'  # 分子详情缓存
INPUT_EXCEL = 'herb_data.xlsx'
RESULT_FILE = 'final_herb_optimized_data.xlsx'
SUMMARY_FILE = 'herb_ingredient_summary.xlsx'
#Token会变 要替换
TOKEN = "2128abddf7756f8efddb5f4f625de72a"

# 重试与保存配置（参考分子详情脚本的稳健机制）
MAX_RETRIES = 5
RETRY_DELAY = 2
SAVE_INTERVAL = 2000  # 每爬取多少个分子详情保存一次缓存
save_counter = 0
cache_lock = threading.Lock()

# --- 全局变量 ---
all_results = []
summary_results = []
data_lock = threading.Lock()
mol_cache = {}


# ---------- 1. 加载缓存 ----------
def load_cache():
    global mol_cache
    if os.path.exists(CACHE_FILE):
        try:
            with open(CACHE_FILE, 'r', encoding='utf-8') as f:
                mol_cache = json.load(f)
            print(f"✅ 已加载分子详情缓存，共 {len(mol_cache)} 条数据")
        except Exception as e:
            print(f"⚠️ 加载缓存失败: {e}")
            mol_cache = {}


# ---------- 2. 保存缓存（防损坏机制） ----------
def save_cache():
    with cache_lock:
        try:
            temp_file = CACHE_FILE + '.tmp'
            with open(temp_file, 'w', encoding='utf-8') as f:
                json.dump(mol_cache, f, ensure_ascii=False, indent=2)
            if os.path.exists(CACHE_FILE):
                os.remove(CACHE_FILE)
            os.rename(temp_file, CACHE_FILE)
            print("💾 缓存已保存")
        except Exception as e:
            print(f"⚠️ 保存缓存失败: {e}")


# ---------- 3. 爬取单个分子详情（核心稳健逻辑，直接复用并优化） ----------
def fetch_mol_detail_task(mol_id):
    global save_counter
    mol_id = str(mol_id)

    # 检查缓存是否已有有效数据（有 inchi_key 或 inchikey 才算有效）
    if mol_id in mol_cache:
        data = mol_cache[mol_id]
        if data and (data.get('inchi_key') or data.get('inchikey')):
            return  # 已存在有效数据，直接跳过

    url = f"https://www.tcmsp-e.com/molecule.php?qn={mol_id}"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    for attempt in range(MAX_RETRIES):
        try:
            time.sleep(random.uniform(1.0, 2.5))  # 随机延迟防封
            res = requests.get(url, headers=headers, timeout=60, verify=False)

            if res.status_code == 200:
                m = re.search(r'var mol\s*=\s*(\[.*?\]);', res.text, re.DOTALL)
                if m:
                    try:
                        info_list = json.loads(m.group(1))
                        if info_list and len(info_list) > 0:
                            info = info_list[0]

                            # 更新缓存
                            with cache_lock:
                                mol_cache[mol_id] = info
                                save_counter += 1
                                if save_counter % SAVE_INTERVAL == 0:
                                    save_cache()

                            return  # 成功
                    except:
                        pass
        except Exception:
            pass

        time.sleep(RETRY_DELAY)

    print(f"⚠️ 分子 {mol_id} 重试 {MAX_RETRIES} 次后仍失败")


# ---------- 4. 处理单个药材（增强重试机制） ----------
def process_herb(row):
    herb_en = str(row['herb_en_name']).strip()
    herb_cn = str(row['herb_cn_name']).strip()

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Referer": "https://www.tcmsp-e.com/tcmsp.php"
    }

    url = f"https://www.tcmsp-e.com/tcmspsearch.php?qr={herb_en}&qsr=herb_en_name&token={TOKEN}"
    local_ingredients = []

    # 增强重试（与分子详情一致的稳健性）
    for attempt in range(MAX_RETRIES):
        try:
            time.sleep(random.uniform(2.0, 5.0))
            resp = requests.get(url, headers=headers, timeout=60, verify=False)

            if resp.status_code == 200:
                match = re.search(r'data\s*:\s*(\[.*?\])\s*,\s*pageSize', resp.text, re.DOTALL)
                if match:
                    ingredients_list = json.loads(match.group(1))
                    for item in ingredients_list:
                        item['herb_en_name'] = herb_en
                        item['herb_cn_name'] = herb_cn
                        # 先不立即合并详情，统一在后面补全（避免重复请求）
                        local_ingredients.append(item)
                    print(f"✅ {herb_cn} 抓取成功，共 {len(local_ingredients)} 条成分")
                    return herb_cn, local_ingredients
                else:
                    print(f"⚠️ {herb_cn} 未匹配到成分数据")
            else:
                print(f"⚠️ {herb_cn} HTTP {resp.status_code}")
        except Exception as e:
            print(f"❌ {herb_cn} 请求异常 (尝试 {attempt + 1}/{MAX_RETRIES}): {e}")

        time.sleep(RETRY_DELAY)

    print(f"❌ {herb_cn} 重试 {MAX_RETRIES} 次后仍失败，成分数记为 0")
    return herb_cn, []


# ============== 主程序 ==============
if __name__ == "__main__":
    load_cache()

    if not os.path.exists(INPUT_EXCEL):
        print(f"找不到输入文件: {INPUT_EXCEL}")
        exit()

    df_herbs = pd.read_excel(INPUT_EXCEL)

    df_herbs = df_herbs[:10]

    print(f"🚀 开始爬取 {len(df_herbs)} 味药材的成分（线程数: 5，稳健模式）...")

    # --- 第一阶段：爬取所有药材的成分列表 ---
    with ThreadPoolExecutor(max_workers=5) as executor:
        futures = [executor.submit(process_herb, row) for _, row in df_herbs.iterrows()]

        for future in tqdm(as_completed(futures), total=len(futures), desc="药材成分爬取进度"):
            h_cn, h_data = future.result()
            with data_lock:
                all_results.extend(h_data)
                summary_results.append({"药材名称": h_cn, "成分数量": len(h_data)})

    # --- 第二阶段：补全缺失的分子详情（核心稳健逻辑） ---
    print(f"\n🔍 第一阶段完成，共获取 {len(all_results)} 条成分记录，正在检查缺失的分子详情...")
    needed_mols = set()
    for item in all_results:
        if 'molecule_ID' in item:
            mid = str(item['molecule_ID'])
            cached = mol_cache.get(mid, {})
            if not (cached.get('inchi_key') or cached.get('inchikey')):
                needed_mols.add(mid)

    print(f"🚀 需要补全的分子详情数量: {len(needed_mols)}（已扣除有效缓存）")

    if needed_mols:
        with ThreadPoolExecutor(max_workers=10) as executor:
            list(tqdm(executor.map(fetch_mol_detail_task, needed_mols),
                      total=len(needed_mols), desc="分子详情补全进度"))
        save_cache()  # 最终强制保存
    else:
        print("✅ 所有分子详情均已有有效缓存，无需补全")

    # --- 第三阶段：回填分子详情到结果 ---
    print("🔄 正在回填分子详情到成分数据...")
    for item in all_results:
        mid = str(item.get('molecule_ID'))
        if mid and mid in mol_cache:
            detail = mol_cache[mid]
            item.update(detail)  # 合并所有详情字段（包括 inchikey 等）

    # --- 写入结果 ---
    print(f"\n💾 正在保存文件...")
    df_output = pd.DataFrame(all_results)
    df_output.to_excel(RESULT_FILE, index=False)

    df_summary = pd.DataFrame(summary_results).sort_values(by="成分数量", ascending=False)
    df_summary.to_excel(SUMMARY_FILE, index=False)

    print("✨ 任务全部完成！")
    print(f"1. 详细结果表（已补全分子详情）：{RESULT_FILE}")
    print(f"2. 成分数量统计表：{SUMMARY_FILE}")
    print(f"   总成分记录数：{len(df_output)}")
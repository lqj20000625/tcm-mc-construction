import pandas as pd
import requests
import time
import random
import threading
import os
from concurrent.futures import ThreadPoolExecutor, as_completed
from tqdm import tqdm

# --- 配置参数 ---
INPUT_FILE = 'herbs_data.csv'
SAVE_BATCH_SIZE = 100
MAX_THREADS = 7
MAX_RETRIES = 7
BASE_SLEEP = 3

# 输出文件名
OUT_FILES = {
    'ing': 'all_ingredients.csv',
    'for': 'all_formulas.csv',
    'dis': 'all_diseases.csv',
    'log': 'processed_herbs.txt'
}

data_lock = threading.Lock()
buffer = {'ing': [], 'for': [], 'dis': []}
processed_count = 0


def save_buffer_to_csv():
    """将内存中的数据追加到 CSV，并清空内存"""
    global buffer
    with data_lock:
        for key, filename in OUT_FILES.items():
            if key == 'log' or not buffer[key]:
                continue

            file_exists = os.path.isfile(filename)
            df = pd.DataFrame(buffer[key])
            df.to_csv(filename, mode='a', index=False,
                      header=not file_exists, encoding='utf-8-sig')

            buffer[key] = []  # 清空


def record_processed(herb_id):
    with open(OUT_FILES['log'], 'a', encoding='utf-8') as f:
        f.write(f"{herb_id}\n")


def get_processed_list():
    if not os.path.exists(OUT_FILES['log']):
        return set()
    with open(OUT_FILES['log'], 'r', encoding='utf-8') as f:
        return set(line.strip() for line in f)


def fetch_herb_detail(herb_id, herb_cn_name):
    global processed_count
    url = "http://47.92.70.12/chedi/api/?"

    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }

    payload = {"v": herb_id, "label": "Herb", "key_id": herb_id, "func_name": "detail_api"}

    retries = 0
    while retries <= MAX_RETRIES:
        try:
            time.sleep(random.uniform(1.5, 3))

            resp = requests.post(url, json=payload, headers=headers, timeout=20)

            if resp.status_code == 200:
                data = resp.json()

                def parse_table(table_key):
                    if table_key in data and len(data[table_key]) > 1:
                        raw = data[table_key]
                        header = ["Herb_id", "Herb_cn_name"] + raw[0]
                        rows = []
                        for item in raw[1:]:
                            processed_row = [herb_id, herb_cn_name]
                            for cell in item:
                                processed_row.append(cell.get('title', '') if isinstance(cell, dict) else cell)
                            rows.append(dict(zip(header, processed_row)))
                        return rows
                    return []

                ing_r = parse_table("herb_ingredient")
                for_r = parse_table("formula_herb")
                dis_r = parse_table("herb_disease")

                # ---- 关键修改：只在这里持锁 ----
                with data_lock:
                    buffer['ing'].extend(ing_r)
                    buffer['for'].extend(for_r)
                    buffer['dis'].extend(dis_r)

                    processed_count += 1
                    need_save = (processed_count % SAVE_BATCH_SIZE == 0)

                # ---- 锁外保存，避免死锁 ----
                if need_save:
                    save_buffer_to_csv()

                record_processed(herb_id)
                return True

        except Exception as e:
            print(f"[{herb_id}] 请求或处理出错：", e)

        retries += 1
        time.sleep(BASE_SLEEP * retries + random.uniform(1, 3))

    return False


def main():
    df_herbs = pd.read_csv(INPUT_FILE, encoding='utf-8-sig')
    processed_ids = get_processed_list()

    to_do_herbs = df_herbs[~df_herbs['Herb_id'].isin(processed_ids)]
    total = len(to_do_herbs)

    if total == 0:
        print("所有药材已爬取完成。")
        return

    print(f"开始全量采集 | 总记录: {len(df_herbs)} | 待采集: {total} | 线程: {MAX_THREADS}")

    with ThreadPoolExecutor(max_workers=MAX_THREADS) as executor:
        futures = {
            executor.submit(fetch_herb_detail, r['Herb_id'], r['Herb_cn_name']): r['Herb_id']
            for _, r in to_do_herbs.iterrows()
        }

        with tqdm(total=total, desc="总采集进度") as pbar:
            for future in as_completed(futures):
                pbar.update(1)

    save_buffer_to_csv()
    print("✅ 全量采集任务结束！")


if __name__ == "__main__":
    main()

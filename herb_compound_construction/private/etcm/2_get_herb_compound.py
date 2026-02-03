import re
import requests
import pandas as pd
import random
import time
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor, as_completed
from tqdm import tqdm

PREFIX = "http://www.tcmip.cn"

KEEP_KEYS = {
    "Herb Name in Chinese": "Herb_CN",
    "Herb Name in Pinyin": "Herb_Pinyin",
    "Herb Name in Ladin": "Latin_Name",
    "Type": "Type",
    "Description in Chinese": "Description_CN",
    "Description in English": "Description_EN",
    "Habitat in English": "Habitat_EN",
    "Habitat in Chinese": "Habitat_CN",
    "Collection Time": "Collection_Time",
    "Appearance": "Appearance",
    "Specifications": "Specifications",
    "Property": "Property",
    "Flavor": "Flavor",
    "Meridian Tropism": "Meridian_Tropism",
    "Indications": "Indications"
}

headers = {
    "User-Agent": "Mozilla/5.0"
}


def parse_herb(url):
    """解析单个 herb 页面"""
    try:
        response = requests.get(url, headers=headers, timeout=10)
        # 强制设置编码，防止中文乱码干扰匹配
        response.encoding = 'utf-8'
        html = response.text

        # 1. 提取 data : [ ... ] 这一大段内容
        block_match = re.search(r"data\s*:\s*\[([\s\S]*?)\]\s*,", html)
        if not block_match:
            print(f"⚠️ {url} 未找到数据块")
            return []

        block_content = block_match.group(1)

        # 2. 【核心修正】不要用 split/findall("{}") 切分！
        # 直接匹配 "ID": "内容", "Item Name": "内容" 这种结构
        # re.S 确保能匹配包含换行符的长 HTML
        # 使用 (?:...)? 是为了兼容可能的格式差异，但主要是下面这个正则：
        # 它寻找成对出现的 ID 和 Item Name，无视中间混杂的括号
        pattern = re.compile(r'"ID":\s*"(.*?)",\s*"Item Name":\s*"(.*?)"', re.S)

        matches = pattern.findall(block_content)

        herb = {}
        components = []

        for id_val, name_val in matches:
            # id_val 对应 ID 里的 HTML，name_val 对应 Item Name 里的 HTML
            # 用 BeautifulSoup 提取纯文本
            key = BeautifulSoup(id_val, "lxml").get_text(strip=True)
            value_soup = BeautifulSoup(name_val, "lxml")
            value_text = value_soup.get_text(strip=True)

            if key in KEEP_KEYS:
                herb[KEEP_KEYS[key]] = value_text

            elif key == "Components":
                # 单独处理成分
                for a in value_soup.find_all("a"):
                    components.append({
                        "Component_Name": a.get_text(strip=True),
                        "Component_URL": PREFIX + a.get("href", "")
                    })

        # 3. 数据组装
        result = []
        if not components:
            result.append({**herb, "Component_Name": "", "Component_URL": ""})
        else:
            for c in components:
                item = herb.copy()
                item.update(c)
                result.append(item)

        return result

    except Exception as e:
        # 这里捕获错误，保证单独一个页面解析失败不会让整个程序崩溃（这是你看到报错退出的原因）
        print(f"❌ 解析严重错误 {url}: {e}")
        return []


# ===================== 多线程爬取 =====================
def crawl_with_retry(url, retries=3):
    """重试机制 + 随机休眠"""
    for i in range(retries):
        try:
            time.sleep(random.uniform(0.5, 2.5))  # 随机休眠防封
            return parse_herb(url)
        except Exception as e:
            if i == retries - 1:
                print(f"❌ 最终失败: {url}  错误: {e}")
            time.sleep(1)
    return []


def run(csv_path):
    df = pd.read_csv(csv_path)

    # 你的 URL 列名，如果不同改这里
    urls = df["Herb_Link"].dropna().unique().tolist()
    # urls = ["http://www.tcmip.cn/ETCM/index.php/Home/Index/yc_details.html?id=143","http://www.tcmip.cn/ETCM/index.php/Home/Index/yc_details.html?id=163","http://www.tcmip.cn/ETCM/index.php/Home/Index/yc_details.html?id=236","http://www.tcmip.cn/ETCM/index.php/Home/Index/yc_details.html?id=238","http://www.tcmip.cn/ETCM/index.php/Home/Index/yc_details.html?id=235"]
    results = []

    with ThreadPoolExecutor(max_workers=8) as executor:
        tasks = {executor.submit(crawl_with_retry, url): url for url in urls}

        for future in tqdm(as_completed(tasks), total=len(tasks), desc="正在爬取中药…"):
            data = future.result()
            if data:
                results.extend(data)

    out = pd.DataFrame(results)
    out.to_csv("TCM_Herb_Components_Final.csv", index=False, encoding="utf-8-sig")
    print("🎉 完成！已保存：TCM_Herb_Components_Final.csv")


if __name__ == "__main__":
    run("etcm_herb.csv")  # 替换成你的CSV文件名

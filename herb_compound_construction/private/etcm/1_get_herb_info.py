import re
import requests
import pandas as pd

URL = "http://www.tcmip.cn/ETCM/index.php/Home/Index/Prescriptions_All.html?getType=yc"
PREFIX = "http://www.tcmip.cn"

headers = {
    "User-Agent": "Mozilla/5.0"
}

res = requests.get(URL, headers=headers)
res.encoding = "utf-8"
html = res.text

# 1️⃣ 提取 data : [....]
pattern = re.compile(r"data\s*:\s*\[(.*?)\]\s*,", re.S)
match = pattern.search(html)
if not match:
    raise ValueError("未找到 data 数组")

data_block = match.group(1)

# 2️⃣ 按每个 {} 分割成单条记录
items = re.findall(r"\{(.*?)\}", data_block, re.S)

records = []

for block in items:
    # Herb 中文 + 链接
    cn_html = re.search(r'"yc_TCM_Herb_Name_Chinese":\s*\'(.*?)\'', block)
    cn_html = cn_html.group(1) if cn_html else ""

    link_match = re.search(r'href="(.*?)"', cn_html)
    name_match = re.search(r'>(.*?)<', cn_html)

    herb_link = PREFIX + link_match.group(1) if link_match else ""
    herb_name_cn = name_match.group(1) if name_match else ""

    # Herb Pinyin  —— 取 <a> 中间文本
    py_html = re.search(r'"yc_TCM_Herb_Name_Pinyin":\s*\'(.*?)\'', block)
    py_html = py_html.group(1) if py_html else ""
    py_text = re.search(r'>(.*?)<', py_html)
    herb_pinyin = py_text.group(1) if py_text else ""

    # 其他普通字段（英文属性、经络、味）
    def get_plain(field):
        m = re.search(rf'"{field}"\s*:\s*"(.*?)"', block)
        return m.group(1).strip() if m else ""

    herb_type = get_plain("yc_TCM_Herb_Type")
    herb_property = get_plain("yc_herb_property_en")
    herb_meridian = get_plain("yc_herb_meridian_en")
    herb_flavor = get_plain("yc_herb_flavor_en")     # <-- 这里就能拿到 Bitter,Pungent

    records.append({
        "Herb_Chinese": herb_name_cn,
        "Herb_Pinyin": herb_pinyin,
        "Herb_Type": herb_type,
        "Herb_Property": herb_property,
        "Herb_Meridian": herb_meridian,
        "Herb_Flavor": herb_flavor,
        "Herb_Link": herb_link
    })


df = pd.DataFrame(records)
df.to_csv("etcm_herb.csv", index=False, encoding="utf-8-sig")

print("完成，已保存 etcm_herb.csv")
print(df.head())

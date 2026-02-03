import time
import requests
import pandas as pd
from tqdm import tqdm
import concurrent.futures
from threading import Lock
import random
import os

BASE = "https://pubchem.ncbi.nlm.nih.gov/rest/pug"
HEADERS = {"User-Agent": "SMILES-to-PubChem-Full/2.0"}

FAILED_SMILES_FILE = "failed_smiles_direct.txt"
CACHE_FILE = "pubChem_cache.parquet"  # 本地缓存文件
file_lock = Lock()

# 筛选规则
prefix_patterns = {
    'EC': ['EC ', 'EC:', 'EC-', 'EC#', 'EC No.', 'EC-Number', 'EINECS '],
    'UNII': ['UNII-', 'UNII:', 'UNII ', 'UNII Code', 'UNII_ID'],
    'UN': ['UN ', 'UN:', 'UN-', 'UN No.', 'UN Number', 'UN_'],
    'CHEBI': ['CHEBI:', 'CHEBI ', 'ChEBI:', 'CHEBI ID', 'CHEBI_ID'],
    'CHEMBL': ['CHEMBL', 'ChEMBL', 'CHEMBL#', 'CHEMBL ID'],
    'DTXSID': ['DTXSID', 'DTXSID ', 'DTXSID:', 'DSSTox Substance ID'],
    'DTXCID': ['DTXCID', 'DTXCID ', 'DTXCID:', 'DSSTox Compound ID'],
    'NSC': ['NSC ', 'NSC:', 'NSC-', 'NSC Number', 'NSC_ID']
}

# ------------------- HTTP 请求封装 -------------------
def get_json_with_retry(url, params=None, max_retries=5):
    retries = 0
    base_delay = 1
    while retries <= max_retries:
        try:
            time.sleep(0.3 + random.uniform(0, 0.2))
            r = requests.get(url, headers=HEADERS, params=params, timeout=30)
            if r.status_code == 200:
                if 'json' in r.headers.get('Content-Type', ''):
                    return r.json()
                else:
                    return r.text
            elif r.status_code >= 500:
                retries += 1
                time.sleep(base_delay * (2 ** retries) + random.uniform(0, 1))
            else:
                return None
        except requests.exceptions.RequestException:
            retries += 1
            time.sleep(base_delay * (2 ** retries) + random.uniform(0, 1))
    return None

# ------------------- 解析标识 -------------------
def extract_identifiers_from_synonyms(synonyms: list) -> dict:
    identifiers = {}
    for syn in synonyms or []:
        s_up = syn.upper()
        for key, patterns in prefix_patterns.items():
            for p in patterns:
                if s_up.startswith(p.upper()):
                    identifiers.setdefault(key, []).append(syn)
    return identifiers

# ------------------- 爬取单个 SMILES -------------------
def process_single_smiles(smiles: str, fixed_date: str):
    try:
        cid_url = f"{BASE}/compound/smiles/{smiles}/cids/JSON"
        cid_data = get_json_with_retry(cid_url)
        if not cid_data or "IdentifierList" not in cid_data:
            with file_lock:
                with open(FAILED_SMILES_FILE, "a", encoding="utf-8") as f:
                    f.write(f"{smiles}（未找到 CID）\n")
            return None
        cids = cid_data.get("IdentifierList", {}).get("CID", [])
        if not cids:
            with file_lock:
                with open(FAILED_SMILES_FILE, "a", encoding="utf-8") as f:
                    f.write(f"{smiles}（CID 列表为空）\n")
            return None

        cid = cids[0]

        record_url   = f"{BASE}/compound/cid/{cid}/record/JSON"
        synonyms_url = f"{BASE}/compound/cid/{cid}/synonyms/JSON"
        desc_url     = f"{BASE}/compound/cid/{cid}/description/JSON"

        record = get_json_with_retry(record_url)
        synonyms_data = get_json_with_retry(synonyms_url)
        desc_data = get_json_with_retry(desc_url)

        if not record:
            with file_lock:
                with open(FAILED_SMILES_FILE, "a", encoding="utf-8") as f:
                    f.write(f"{smiles}（未找到 record）\n")
            return None

        compound = record.get("PC_Compounds", [{}])[0]
        props = compound.get("props", [])

        def get_prop(label, name=None):
            for p in props:
                urn = p.get("urn", {})
                if urn.get("label") == label and (name is None or name in urn.get("name", "")):
                    value = p.get("value", {})
                    return value.get("sval") or value.get("fval") or value.get("ival") or value.get("bval")
            return None

        iupac = get_prop("IUPAC Name")

        english_name, english_synonyms = None, []
        synonyms = []
        if synonyms_data:
            info_list = synonyms_data.get("InformationList", {}).get("Information", [])
            if info_list and "Synonym" in info_list[0]:
                synonyms = info_list[0]["Synonym"]
                if synonyms:
                    english_name = synonyms[0]
                    english_synonyms = synonyms[1:10]

        external_ids = extract_identifiers_from_synonyms(synonyms)

        description_list = []
        if desc_data:
            infos = desc_data.get("InformationList", {}).get("Information", [])
            for d in infos:
                desc = d.get("Description")
                if desc:
                    src = d.get("DescriptionSourceName")
                    description_list.append(f"{desc}（{src}）" if src else desc)

        formula = get_prop("Molecular Formula")
        weight = get_prop("Molecular Weight")
        exact_mass = get_prop("Mass", "Exact")
        inchi = get_prop("InChI", "Standard")
        inchikey_std = get_prop("InChIKey", "Standard")
        smiles_prop = get_prop("SMILES", "Absolute")

        computed_props = {
            "XLogP3": get_prop("Log P", "XLogP3"),
            "氢键供体计数": get_prop("Count", "Hydrogen Bond Donor"),
            "氢键受体计数": get_prop("Count", "Hydrogen Bond Acceptor"),
            "可旋转键计数": get_prop("Count", "Rotatable Bond"),
            "拓扑极化表面积": get_prop("Topological", "Polar Surface Area"),
            "复杂性": get_prop("Compound Complexity"),
        }

        create_date = fixed_date
        modify_date = {"第1次修改": fixed_date}

        png_url = f"{BASE}/compound/cid/{cid}/PNG"

        return {
            "Canonical smiles": smiles,
            "IUPAC Name": iupac,
            "create date": create_date,
            "modify date": modify_date,
            "英文名称": english_name,
            "英文同义词（别名）": english_synonyms,
            "描述": description_list,
            "分子式": formula,
            "分子量": f"{weight} g/mol" if weight else None,
            "精确质量数": f"{exact_mass} Da" if exact_mass else None,
            "其他标识": external_ids,
            "InChI": inchi,
            "InChIKey": inchikey_std,
            "类别": None,
            "SMILES": smiles_prop or smiles,
            "分子结构图": png_url,
            "计算属性": computed_props,
        }

    except Exception as e:
        with file_lock:
            with open(FAILED_SMILES_FILE, "a", encoding="utf-8") as f:
                f.write(f"{smiles}（错误: {e}）\n")
        return None

# ------------------- 主程序 -------------------
if __name__ == "__main__":
    open(FAILED_SMILES_FILE, "w", encoding="utf-8").close()

    # 读取本地缓存
    if os.path.exists(CACHE_FILE):
        df_cache = pd.read_parquet(CACHE_FILE)
        cached_smiles = set(df_cache["Canonical smiles"].tolist())
        print(f"已缓存 SMILES 数量: {len(cached_smiles)}")
    else:
        df_cache = pd.DataFrame()
        cached_smiles = set()
        print("未找到缓存文件，将全量爬取。")

    # 读取 CSV 文件，按 Canonical smiles 去重
    df = pd.read_csv("all_ingredients.csv")
    df_unique = df.drop_duplicates(subset=["Canonical smiles"])
    all_smiles = df_unique["Canonical smiles"].dropna().astype(str).tolist()

    # 差集，只爬取未缓存的
    smiles_to_crawl = [s for s in all_smiles if s not in cached_smiles]
    print(f"需要爬取的 SMILES 数量: {len(smiles_to_crawl)}")

    if smiles_to_crawl:
        results = []
        fixed_date = "2025-12-25"
        max_workers = 20

        with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
            future_to_smiles = {executor.submit(process_single_smiles, smi, fixed_date): smi for smi in smiles_to_crawl}
            for future in tqdm(concurrent.futures.as_completed(future_to_smiles), total=len(smiles_to_crawl), desc="爬取进度"):
                result = future.result()
                if result:
                    results.append(result)

        df_new = pd.DataFrame(results)
        # 更新缓存
        df_cache = pd.concat([df_cache, df_new], ignore_index=True)
        df_cache.to_parquet(CACHE_FILE, index=False)
        print(f"缓存更新完成，共 {len(df_cache)} 条数据。")

    # 最终合并 CSV 原始列
    df_final = pd.merge(df_unique, df_cache, on="Canonical smiles", how="left")
    df_final.to_excel("pubChem_smiles_full.xlsx", index=False)
    print("爬取完成，结果已保存为 pubChem_smiles_full.xlsx")

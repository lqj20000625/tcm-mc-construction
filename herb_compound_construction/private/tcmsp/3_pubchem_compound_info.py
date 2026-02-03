import time
import requests
import pandas as pd
from datetime import datetime
import json
from tqdm import tqdm
import concurrent.futures
from threading import Lock
import random

BASE = "https://pubchem.ncbi.nlm.nih.gov/rest/pug"
HEADERS = {"User-Agent": "InChIKey-to-PubChem-Full/2.0"}
FAILED_INCHIKEY_FILE = "failed_inchikey_direct.txt"
file_lock = Lock()

# 筛选规则（保持不变）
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

def get_json_with_retry(url, params=None, max_retries=5):
    retries = 0
    base_delay = 1
    while retries <= max_retries:
        try:
            time.sleep(0.3 + random.uniform(0, 0.2))
            r = requests.get(url, headers=HEADERS, params=params, timeout=30)
            if r.status_code == 200:
                return r.json()
            elif r.status_code >= 500:
                retries += 1
                time.sleep(base_delay * (2 ** retries) + random.uniform(0, 1))
            else:
                return None
        except requests.exceptions.RequestException:
            retries += 1
            time.sleep(base_delay * (2 ** retries) + random.uniform(0, 1))
    return None

def extract_identifiers_from_synonyms(synonyms: list) -> dict:
    """从 synonyms 中筛选 EC / UNII / CHEBI 等其他标识"""
    identifiers = {}
    for syn in synonyms or []:
        s_up = syn.upper()
        for key, patterns in prefix_patterns.items():
            for p in patterns:
                if s_up.startswith(p.upper()):
                    identifiers.setdefault(key, []).append(syn)
    return identifiers

def process_single_inchikey(inchikey: str, fixed_date: str):
    try:
        # 用 InChIKey 直接获取三类数据
        record_url   = f"{BASE}/compound/inchikey/{inchikey}/record/JSON"
        synonyms_url = f"{BASE}/compound/inchikey/{inchikey}/synonyms/JSON"
        desc_url     = f"{BASE}/compound/inchikey/{inchikey}/description/JSON"

        record = get_json_with_retry(record_url)
        synonyms_data = get_json_with_retry(synonyms_url)
        desc_data = get_json_with_retry(desc_url)

        if not record:
            with file_lock:
                with open(FAILED_INCHIKEY_FILE, "a", encoding="utf-8") as f:
                    f.write(f"{inchikey}（未找到 record）\n")
            return None

        compound = record.get("PC_Compounds", [{}])[0]
        props = compound.get("props", [])

        # 尝试解析 CID（用于更稳的结构图 URL）
        cid = None
        try:
            cid = compound.get("id", {}).get("id", {}).get("cid")
        except Exception:
            cid = None

        def get_prop(label, name=None):
            for p in props:
                urn = p.get("urn", {})
                if urn.get("label") == label and (name is None or name in urn.get("name", "")):
                    value = p.get("value", {})
                    return value.get("sval") or value.get("fval") or value.get("ival") or value.get("bval")
            return None

        # IUPAC
        iupac = get_prop("IUPAC Name")

        # 英文名称和同义词
        english_name, english_synonyms = None, []
        synonyms = []
        if synonyms_data:
            info_list = synonyms_data.get("InformationList", {}).get("Information", [])
            if info_list and "Synonym" in info_list[0]:
                synonyms = info_list[0]["Synonym"]
                if synonyms:
                    english_name = synonyms[0]
                    english_synonyms = synonyms[1:10]

        # 其他标识（通过 prefix_patterns 筛选）
        external_ids = extract_identifiers_from_synonyms(synonyms)

        # 描述
        description_list = []
        if desc_data:
            infos = desc_data.get("InformationList", {}).get("Information", [])
            for d in infos:
                desc = d.get("Description")
                if desc:
                    src = d.get("DescriptionSourceName")
                    description_list.append(f"{desc}（{src}）" if src else desc)

        # 分子式、分子量、精确质量
        formula = get_prop("Molecular Formula")
        weight = get_prop("Molecular Weight")
        exact_mass = get_prop("Mass", "Exact")

        # InChI / InChIKey / SMILES
        inchi = get_prop("InChI", "Standard")
        inchikey_std = get_prop("InChIKey", "Standard")  # 通常与输入一致
        smiles = get_prop("SMILES", "Absolute")

        # 计算属性
        computed_props = {
            "XLogP3": get_prop("Log P", "XLogP3"),
            "氢键供体计数": get_prop("Count", "Hydrogen Bond Donor"),
            "氢键受体计数": get_prop("Count", "Hydrogen Bond Acceptor"),
            "可旋转键计数": get_prop("Count", "Rotatable Bond"),
            "拓扑极化表面积": get_prop("Topological", "Polar Surface Area"),
            "复杂性": get_prop("Compound Complexity"),
        }

        # 时间
        create_date = fixed_date
        modify_date = {"第1次修改": fixed_date}

        # 结构图：优先 CID，其次 InChIKey 路径
        if cid:
            png_url = f"{BASE}/compound/cid/{cid}/PNG"
        else:
            png_url = f"{BASE}/compound/inchikey/{inchikey}/PNG"

        return {
            "IUPAC Name": iupac,
            "create date": create_date,
            "modify date": modify_date,
            "英文名称": english_name,
            "英文同义词（别名）": english_synonyms,
            "描述": description_list,
            "分子式": formula,
            "分子量": f"{weight} g/mol" if weight else None,
            "精确质量数": f"{exact_mass} Da" if exact_mass else None,
            "原InChIKey": inchikey,
            "其他标识": external_ids,
            "InChI": inchi,
            "InChIKey": inchikey_std or inchikey,
            "类别": None,
            "SMILES": smiles,
            "分子结构图": png_url,
            "计算属性": computed_props,
        }

    except Exception as e:
        with file_lock:
            with open(FAILED_INCHIKEY_FILE, "a", encoding="utf-8") as f:
                f.write(f"{inchikey}（错误: {e}）\n")
        return None

if __name__ == "__main__":
    # 清空失败日志
    open(FAILED_INCHIKEY_FILE, "w", encoding="utf-8").close()

    # 读取包含 InChIKey 列的 Excel（与原脚本一致的路径与 Sheet 名）
    df = pd.read_excel("final_herb_optimized_data.xlsx")

    inchikey_list = (
        df["inchikey"]
        .dropna()
        .astype(str)
        .drop_duplicates()
        .tolist()
    )

    results = []
    fixed_date = "2025-12-23"

    max_workers = 15
    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_to_key = {executor.submit(process_single_inchikey, ik, fixed_date): ik for ik in inchikey_list}
        for future in tqdm(concurrent.futures.as_completed(future_to_key), total=len(inchikey_list), desc="爬取进度"):
            result = future.result()
            if result:
                results.append(result)

    df_out = pd.DataFrame(results)
    df_out.to_excel("pubChem_inchikey.xlsx", index=False)
    print("全部处理完成，结果已保存为 pubChem_inchikey.xlsx")

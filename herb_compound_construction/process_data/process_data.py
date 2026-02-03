import pandas as pd
from rdkit import Chem
import numpy as np

# ==========================================
# 1. 配置部分 (请修改此处的文件名/路径)
# ==========================================
file_path_herb = '../private/herb/final_merged_data.xlsx'   # 要求列：中药名, smiles
file_path_etcm = '../private/etcm/ETCM_final_merged_data.xlsx'   # 要求列：中药名, smiles, inchikey
file_path_tcmsp = '../private/tcmsp/TCMSP_final_merged_data.xlsx' # 要求列：中药名, inchikey

# 定义Excel中实际的列名映射 (如果你的Excel列名不同，请在这里修改)
# 格式：'代码统一用的列名': 'Excel里的实际表头'
col_map_herb = {'name': 'Herb', 'smiles': 'Canonical smiles'}
col_map_etcm = {'name': 'Herb', 'smiles': 'SMILES', 'inchikey': 'InChIKey'}
col_map_tcmsp = {'name': 'herb_cn_name', 'inchikey': 'inchikey'}


# ==========================================
# 2. 核心工具函数
# ==========================================
def smilesto_inchikey(smiles):
    """SMILES 转 InChIKey，用于对齐不同数据库"""
    if not smiles or pd.isna(smiles):
        return None
    try:
        mol = Chem.MolFromSmiles(str(smiles))
        if mol:
            return Chem.MolToInchiKey(mol)
        return None
    except:
        return None


def normalize_name(name):
    """统一中药名格式"""
    return str(name).strip() if not pd.isna(name) else ""


def get_source_label(row):
    """生成来源字符串，例如 'HERB + TCMSP'"""
    sources = []
    if row['source_herb'] == 1:
        sources.append('HERB')
    if row['source_etcm'] == 1:
        sources.append('ETCM')
    if row['source_tcmsp'] == 1:
        sources.append('TCMSP')
    return " + ".join(sources)


# ==========================================
# 3. 数据处理主逻辑
# ==========================================
def process_data():
    print(">>> 正在读取 Excel 文件...")
    # 读取数据
    try:
        df_herb = pd.read_excel(file_path_herb)
        df_etcm = pd.read_excel(file_path_etcm)
        df_tcmsp = pd.read_excel(file_path_tcmsp)
    except FileNotFoundError as e:
        print(f"错误：找不到文件。请检查文件名是否正确。\n详细信息: {e}")
        return

    # --- 1. 处理 HERB (Name + SMILES) ---
    print(">>> 正在处理 HERB 数据 (计算 InChIKey)...")
    # 重命名列以便统一处理
    df_herb = df_herb.rename(columns={col_map_herb['name']: 'herb_name', col_map_herb['smiles']: 'smiles'})
    df_herb['herb_name'] = df_herb['herb_name'].apply(normalize_name)
    # 核心：计算 InChIKey
    df_herb['inchikey'] = df_herb['smiles'].apply(smilesto_inchikey)
    df_herb = df_herb.dropna(subset=['inchikey'])  # 没算出来的去掉
    df_herb['source_herb'] = 1  # 标记
    # 只保留需要的列
    df_herb = df_herb[['herb_name', 'inchikey', 'smiles', 'source_herb']]

    # --- 2. 处理 ETCM (Name + SMILES + InChIKey) ---
    print(">>> 正在处理 ETCM 数据...")
    df_etcm = df_etcm.rename(columns={col_map_etcm['name']: 'herb_name', col_map_etcm['smiles']: 'smiles',
                                      col_map_etcm['inchikey']: 'inchikey'})
    df_etcm['herb_name'] = df_etcm['herb_name'].apply(normalize_name)
    # 如果ETCM的InChIKey有缺失，尝试用SMILES补全(可选优化)
    mask_missing_key = df_etcm['inchikey'].isna() & df_etcm['smiles'].notna()
    if mask_missing_key.any():
        print(f"    注意：ETCM中有 {mask_missing_key.sum()} 条数据缺失InChIKey，正在尝试通过SMILES补全...")
        df_etcm.loc[mask_missing_key, 'inchikey'] = df_etcm.loc[mask_missing_key, 'smiles'].apply(smilesto_inchikey)

    df_etcm = df_etcm.dropna(subset=['inchikey'])
    df_etcm['source_etcm'] = 1
    df_etcm = df_etcm[['herb_name', 'inchikey', 'smiles', 'source_etcm']]

    # --- 3. 处理 TCMSP (Name + InChIKey) ---
    print(">>> 正在处理 TCMSP 数据...")
    df_tcmsp = df_tcmsp.rename(columns={col_map_tcmsp['name']: 'herb_name', col_map_tcmsp['inchikey']: 'inchikey'})
    df_tcmsp['herb_name'] = df_tcmsp['herb_name'].apply(normalize_name)
    df_tcmsp['source_tcmsp'] = 1
    # TCMSP通常没有SMILES列，我们填补为NaN，方便后面合并
    df_tcmsp['smiles'] = np.nan
    df_tcmsp = df_tcmsp[['herb_name', 'inchikey', 'smiles', 'source_tcmsp']]

    # ==========================================
    # 4. 合并与打分
    # ==========================================
    print(">>> 正在合并三个数据库...")

    # 纵向拼接
    all_data = pd.concat([df_herb, df_etcm, df_tcmsp], ignore_index=True)

    # 聚合：按 (中药名, InChIKey) 分组
    grouped = all_data.groupby(['herb_name', 'inchikey']).agg({
        'source_herb': 'max',  # 出现过就是1
        'source_etcm': 'max',
        'source_tcmsp': 'max',
        'smiles': 'first'  # 保留一个SMILES作为代表
    }).reset_index()

    # 填充缺失值为0
    grouped[['source_herb', 'source_etcm', 'source_tcmsp']] = grouped[
        ['source_herb', 'source_etcm', 'source_tcmsp']].fillna(0).astype(int)

    # 计算置信度分值 (1-3分)
    grouped['confidence_score'] = grouped['source_herb'] + grouped['source_etcm'] + grouped['source_tcmsp']

    # 生成来源字符串 (核心新功能)
    print(">>> 正在生成来源标签...")
    grouped['source_provenance'] = grouped.apply(get_source_label, axis=1)

    # ==========================================
    # 5. 输出结果
    # ==========================================
    # 排序：优先看分值高的
    final_df = grouped.sort_values(by=['confidence_score', 'herb_name'], ascending=[False, True])

    # 调整列顺序，好看一点
    cols_order = ['herb_name', 'inchikey', 'smiles', 'confidence_score', 'source_provenance', 'source_herb',
                  'source_etcm', 'source_tcmsp']
    final_df = final_df[cols_order]

    output_file = 'Merged_TCM_Data_With_Source.xlsx'
    final_df.to_excel(output_file, index=False)

    print(f"\n>>> 处理完成！")
    print(f"    共合并得到 {len(final_df)} 个唯一的 (中药-化合物) 组合。")
    print(f"    结果已保存至: {output_file}")
    print("\n结果示例前5行：")
    print(final_df[['herb_name', 'confidence_score', 'source_provenance']].head())


if __name__ == '__main__':
    process_data()
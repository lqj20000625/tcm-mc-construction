import pandas as pd

# ===============================
# Step 1 读取原始 CSV
# ===============================
file_path = 'TCM_Final_Complete.csv'
df = pd.read_csv(file_path)

# ===============================
# Step 2 合并 source 字段
# ===============================
source_cols = ['Component_URL', 'PubChem_Link', 'ChEMBL_Link']
df['source'] = df.apply(
    lambda row: {col: row[col] for col in source_cols},
    axis=1
)

# ===============================
# Step 3 合并 describe 字段
# ===============================
describe_cols = [
    'Herb_Pinyin','Latin_Name','Type','Description_CN','Description_EN',
    'Habitat_CN','Habitat_EN','Collection_Time','Appearance','Specifications',
    'Property','Flavor','Meridian_Tropism','Indications','Component_Name','CAS_No'
]
df['describe'] = df.apply(
    lambda row: {col: row[col] for col in describe_cols},
    axis=1
)


# ===============================
# Step 4 读取 PubChem Excel
# ===============================
file_b_path = 'pubChem_cid_full.xlsx'
df_b = pd.read_excel(file_b_path)

# ===============================
# Step 5 关键字段清洗（防止空格导致匹配失败）
# ⚠️ 注意：这里统一用 PubChem_Link 作为 key
# ===============================
df['PubChem_Link'] = df['PubChem_Link'].astype(str).str.strip()
df_b['PubChem_Link'] = df_b['PubChem_Link'].astype(str).str.strip()

# ===============================
# Step 6 B 表去重（防止合并行数爆炸）
# ===============================
df_b_unique = df_b.drop_duplicates(
    subset=['PubChem_Link'],
    keep='first'
)

# ===============================
# Step 7 合并 A + B
# ===============================
merged_df = pd.merge(
    df,
    df_b_unique,
    on='PubChem_Link',
    how='left',
    suffixes=('', '_detail')
)

# ===============================
# Step 8 删除已合并的原始列
# ===============================
df = df.drop(columns=source_cols + describe_cols)


# ===============================
# Step 9 结果检查
# ===============================
print(f"合并前行数: {len(df)}")
print(f"合并后行数: {len(merged_df)}")
print("合并结果预览：")
print(merged_df.head())

# ===============================
# Step 10 保存最终结果
# ===============================
output_file = 'ETCM_final_merged_data.xlsx'
merged_df.to_excel(output_file, index=False)

print(f"\n✅ 全流程完成，文件已保存至: {output_file}")

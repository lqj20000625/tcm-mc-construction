import pandas as pd

# ===============================
# Step 1 读取原始 Excel
# ===============================
df = pd.read_excel("final_herb_optimized_data.xlsx")

# ===============================
# Step 2 合并 source 字段
# ===============================
source_cols = ["MOL_ID", "file_ID"]

df["source"] = df.apply(
    lambda row: {col: row[col] for col in source_cols},
    axis=1
)

# ===============================
# Step 3 删除已合并的原始列
# ===============================
df = df.drop(columns=source_cols)

# ===============================
# Step 4 读取 PubChem InChIKey 表
# ===============================
df_pubchem = pd.read_excel("pubChem_inchikey.xlsx")

# ===============================
# Step 5 关键字段清洗（防止隐藏空格）
# ===============================
df["inchikey"] = df["inchikey"].astype(str).str.strip()
df_pubchem["inchikey"] = df_pubchem["inchikey"].astype(str).str.strip()

# ===============================
# Step 6 去重（防止合并行数爆炸）
# ===============================
df_pubchem_unique = df_pubchem.drop_duplicates(
    subset=["inchikey"],
    keep="first"
)

# ===============================
# Step 7 左连接合并
# ===============================
df_merged = pd.merge(
    df,
    df_pubchem_unique,
    on="inchikey",
    how="left"
)

# ===============================
# Step 8 保存最终结果
# ===============================
output_file = "TCMSP_final_merged_data.xlsx"
df_merged.to_excel(output_file, index=False)

print("✅ 合并完成")
print(f"最终行数: {len(df_merged)}")
print(df_merged.head())

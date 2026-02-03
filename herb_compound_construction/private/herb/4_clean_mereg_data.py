import pandas as pd

# ===============================
# Step 1 读取原始成分 CSV
# ===============================
df = pd.read_csv("all_ingredients.csv")

# ===============================
# Step 2 合并 source 字段
# ===============================
source_cols = ["Herb_id", "Ingredient id"]

df["source"] = df.apply(
    lambda row: {
        "Herb_id": row["Herb_id"],
        "Ingredient_id": row["Ingredient id"]
    },
    axis=1
)

# ===============================
# Step 3 删除已合并的原始列
# ===============================
df = df.drop(columns=source_cols)

# ===============================
# Step 4 读取 PubChem SMILES Excel
# ===============================
df_pubchem = pd.read_excel("pubChem_smiles_full.xlsx")

# ===============================
# Step 5 关键字段清洗（Canonical smiles）
# ===============================
df["Canonical smiles"] = df["Canonical smiles"].astype(str).str.strip()
df_pubchem["Canonical smiles"] = df_pubchem["Canonical smiles"].astype(str).str.strip()

# ===============================
# Step 6 B 表去重（防止合并行数爆炸）
# ===============================
df_pubchem_unique = df_pubchem.drop_duplicates(
    subset=["Canonical smiles"],
    keep="first"
)

# ===============================
# Step 7 左连接合并
# ===============================
merged_df = pd.merge(
    df,
    df_pubchem_unique,
    on="Canonical smiles",
    how="left",
    suffixes=("", "_detail")
)

# ===============================
# Step 8 结果检查
# ===============================
print(f"合并前行数: {len(df)}")
print(f"合并后行数: {len(merged_df)}")
print("合并结果预览：")
print(merged_df.head())

# ===============================
# Step 9 保存最终结果
# ===============================
output_file = "final_merged_data.xlsx"
merged_df.to_excel(output_file, index=False)

print(f"\n✅ 合并完成，文件已保存至: {output_file}")

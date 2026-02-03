# -*- coding: utf-8 -*-
import pandas as pd
import numpy as np
import os
import matplotlib
matplotlib.use('TkAgg')  # Or 'Qt5Agg' if you have PyQt installed
import matplotlib.pyplot as plt

# ==========================================
# Cell 1: Imports
# ==========================================
# (Imports are handled at the top, but keeping structure logical)

# ==========================================
# Cell 2: 读取数据与初步检查
# ==========================================
# 文件路径配置
input_tsv_path = "results_library_cleaning/extracted_filtered_pubChem_data.tsv"
# 读取数据
if os.path.exists(input_tsv_path):
    df = pd.read_csv(input_tsv_path, sep='\t')
    print(f" 成功读取数据，共 {len(df)} 行")

    # 简单的列检查
    if 'smiles' in df.columns:
        print(" 找到 'smiles' 列，准备处理...")
    else:
        print(" 错误：未找到 'smiles' 列，请检查文件内容。")
else:
    print(f" 找不到文件: {input_tsv_path}")
    # 为了防止后续代码报错，如果文件不存在，建议在此处停止或处理异常
    # 这里的逻辑保留原Notebook流程

# ==========================================
# Cell 3: 数据预处理 (重新读取与删除列)
# ==========================================
# 注意：Notebook中此处重新读取了文件并删除了 'fold' 和 'smiles' 列
try:
    df = pd.read_csv(input_tsv_path, sep='\t')
    # 使用 errors='ignore' 防止列不存在时报错
    # df = df.drop(columns=['fold', 'smiles'], errors='ignore')
    print("--- DataFrame Preview (Cell 4) ---")
    print(df)
except FileNotFoundError:
    print("文件未找到，无法继续处理。")



def max_intensity_above_prec_mz(row):
    try:
        # 将字符串格式的 mzs 和 intensities 转换为 numpy 数组
        mzs = np.array(list(map(float, row['mzs'].split(','))))
        intensities = np.array(list(map(float, row['intensities'].split(','))))

        # 筛选 precursor_mz + 3 以上的强度
        mask = mzs > row['precursor_mz'] + 3
        intensities_above = intensities[mask]

        if len(intensities_above) == 0:
            return -1
        return max(intensities_above)
    except Exception as e:
        # 处理可能的数据格式错误
        return -1


# 在脚本环境中，绘图需要显式调用显示
# 注意：这步计算量可能较大
print("--- Calculating intensities histogram... ---")
intensities_series = df.apply(max_intensity_above_prec_mz, axis=1)
ax = intensities_series.hist()
# 如果您在非交互式环境中运行（如服务器终端），可能需要保存图片而不是显示
plt.savefig('histogram.png')
plt.show()


print("--- Filtering Data ---")

# 打印过滤前的统计信息
# nunique() 统计唯一的 inchikey 前缀
initial_count = len(df)
initial_unique = df['inchikey'].apply(lambda x: x.split('-')[0]).nunique()
print(f"Before filtering: Rows={initial_count}, Unique Inchikeys={initial_unique}")

# 应用过滤条件：保留 max_intensity <= 0.2 的行
df = df[df.apply(max_intensity_above_prec_mz, axis=1) <= 0.2]

# 打印过滤后的统计信息
final_count = len(df)
final_unique = df['inchikey'].apply(lambda x: x.split('-')[0]).nunique()
print(f"After filtering:  Rows={final_count}, Unique Inchikeys={final_unique}")




# 保存清洗后的数据
output_path = "results_library_cleaning/filtered_data_cleaned.tsv" # 或者覆盖原文件名
df.to_csv(output_path, sep='\t', index=False)

print(f"✅ 数据已保存至: {output_path}")




print("--- Further Filtering: Keeping only [M+H]+ adducts ---")
adduct_counts = df['adduct'].value_counts()
print("--- Adduct Distribution ---")
print(adduct_counts)


# 1. 执行加合物过滤
df = df[df['adduct'] == '[M+H]+']

# 2. 打印过滤后的统计信息
final_count_adduct = len(df)
final_unique_adduct = df['inchikey'].apply(lambda x: x.split('-')[0]).nunique()

print(f"Final Count ([M+H]+ only): Rows={final_count_adduct}, Unique Inchikeys={final_unique_adduct}")

# 3. 保存数据
output_path = "results_library_cleaning/filtered_data_mh_only.tsv"
df.to_csv(output_path, sep='\t', index=False)
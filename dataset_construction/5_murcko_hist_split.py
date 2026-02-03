import matplotlib.pyplot as plt
import seaborn as sns
from tqdm import tqdm
from rdkit import Chem
from dreams.algorithms.murcko_hist import murcko_hist, are_sub_hists
from dreams.utils.data import evaluate_split
from dreams.utils.plots import init_plotting
import pandas as pd
import numpy as np
from dreams.definitions import *

# ================= 配置路径 =================
INPUT_FILE = 'TCMNP.tsv'
INPUT_FILE = 'results_library_cleaning/filtered_data_mh_only.tsv'
OUTPUT_FILE = 'filtered_data_mh_only_complete_with_split_tri.tsv'
PLOT_FILE = 'murcko_split_evaluation.png'  # 修改了文件名

# ================= 关键配置 =================
SMILES_COL = 'smiles'
VAL_RATIO = 0.10
TEST_RATIO = 0.10
RANDOM_SEED = 42


def main():
    np.random.seed(RANDOM_SEED)
    tqdm.pandas()

    print(f"--- 1. 读取数据: {INPUT_FILE} ---")
    df = pd.read_csv(INPUT_FILE, sep='\t')
    target_smiles_col = SMILES
    if SMILES_COL != target_smiles_col:
        df[target_smiles_col] = df[SMILES_COL]

    # --- 2. 执行 Hybrid (Murcko) 划分 ---
    print("\n--- 2. 执行 Murcko 骨架划分 ---")
    df_us = df.drop_duplicates(subset=[target_smiles_col]).copy()
    df_us['MurckoHist'] = df_us[target_smiles_col].progress_apply(
        lambda x: murcko_hist(Chem.MolFromSmiles(x))
    )
    df_us['MurckoHistStr'] = df_us['MurckoHist'].astype(str)

    df_gb = df_us.groupby('MurckoHistStr').agg(
        count=(target_smiles_col, 'count'),
        smiles_list=(target_smiles_col, list)
    ).reset_index()
    df_gb['MurckoHist'] = df_gb['MurckoHistStr'].apply(eval)
    df_gb = df_gb.sort_values('count', ascending=False).reset_index(drop=True)

    median_i = len(df_gb) // 2
    val_idx, test_idx, train_idx = [], [], []
    cum_val_mols, cum_test_mols = 0, 0
    total_mols = len(df_us)

    for i in tqdm(range(median_i, -1, -1), desc="Hybrid Splitting"):
        current_hist = df_gb.iloc[i]['MurckoHist']
        is_leakage_risk = any(
            are_sub_hists(current_hist, df_gb.iloc[j]['MurckoHist'], k=3, d=4)
            for j in (val_idx + test_idx)
        )

        if is_leakage_risk:
            train_idx.append(i)
        else:
            if cum_test_mols / total_mols < TEST_RATIO:
                cum_test_mols += df_gb.iloc[i]['count']
                test_idx.append(i)
            elif cum_val_mols / total_mols < VAL_RATIO:
                cum_val_mols += df_gb.iloc[i]['count']
                val_idx.append(i)
            else:
                train_idx.append(i)
    train_idx.extend(range(median_i + 1, len(df_gb)))

    smiles_to_fold_hybrid = {}
    for i in val_idx:
        for s in df_gb.iloc[i]['smiles_list']: smiles_to_fold_hybrid[s] = 'val'
    for i in test_idx:
        for s in df_gb.iloc[i]['smiles_list']: smiles_to_fold_hybrid[s] = 'test'
    for i in train_idx:
        for s in df_gb.iloc[i]['smiles_list']: smiles_to_fold_hybrid[s] = 'train'

    df_hybrid = df.copy()
    df_hybrid[FOLD] = df_hybrid[target_smiles_col].map(smiles_to_fold_hybrid)

    # --- 3. 评估与可视化 ---
    print("\n--- 3. 计算 Murcko 划分评估指标 ---")
    eval_res_hybrid = evaluate_split(df_hybrid, n_workers=4)

    init_plotting(figsize=(15, 6))
    fig, axes = plt.subplots(1, 2, figsize=(15, 6), sharey=True)

    # 颜色配置 (保持原有的蓝/绿风格)
    colors = {'val': '#6666FF', 'test': '#66B266'}

    for i, fold in enumerate(['val', 'test']):
        ax = axes[i]
        # 只绘制 Murcko 算法结果
        sns.histplot(eval_res_hybrid[fold], bins=80, ax=ax, color=colors[fold],
                     label=f'Murcko {fold} (mean: {eval_res_hybrid[fold].mean():.3f})', alpha=0.8)

        # 临界线（通常用于检测数据泄露的阈值）
        ax.axvline(0.85, color='black', linestyle='--', alpha=0.5, label='Threshold (0.85)')

        ax.set_title(f'Murcko Split: {fold.capitalize()} Set')
        ax.set_xlabel('Max Tanimoto to Training Set')
        ax.set_ylabel('Number of Molecules')
        ax.legend()

    plt.tight_layout()
    plt.savefig(PLOT_FILE, dpi=300)
    print(f"评估图已保存至: {PLOT_FILE}")

    # 保存划分后的数据
    df_hybrid.to_csv(OUTPUT_FILE, sep='\t', index=False)
    print(f"数据结果已保存至: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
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
INPUT_FILE = '../TCMNP.tsv'
INPUT_FILE = '../results_library_cleaning/filtered_data_mh_only.tsv'
OUTPUT_FILE = '../filtered_data_mh_only_complete_with_split_tri.tsv'
PLOT_FILE = 'murcko_vs_random_comparison.png'

# ================= 关键配置 =================
SMILES_COL = 'smiles'
VAL_RATIO = 0.10
TEST_RATIO = 0.10
RANDOM_SEED = 42  # 统一随机种子


def main():
    # 设置随机种子以保证结果可复现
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

    # --- 3. 执行随机划分 (Random Comparison) ---
    print("\n--- 3. 执行 Random 随机划分对比 ---")
    unique_smiles = df[target_smiles_col].unique()
    # 使用 RANDOM_SEED 进行打乱
    np.random.shuffle(unique_smiles)

    n_total = len(unique_smiles)
    n_test = int(n_total * TEST_RATIO)
    n_val = int(n_total * VAL_RATIO)

    random_map = {}
    for s in unique_smiles[:n_test]: random_map[s] = 'test'
    for s in unique_smiles[n_test: n_test + n_val]: random_map[s] = 'val'
    for s in unique_smiles[n_test + n_val:]: random_map[s] = 'train'

    df_random = df.copy()
    df_random[FOLD] = df_random[target_smiles_col].map(random_map)

    # --- 4. 评估与可视化 ---
    print("\n--- 4. 计算泄露评估指标 ---")
    eval_res_hybrid = evaluate_split(df_hybrid, n_workers=4)
    eval_res_random = evaluate_split(df_random, n_workers=4)

    init_plotting(figsize=(15, 6))
    fig, axes = plt.subplots(1, 2, figsize=(15, 6), sharey=True)

    # 颜色配置
    colors_hybrid = {'val': '#4C72B0', 'test': '#55A868'}  # 蓝/绿
    colors_random = {'val': '#DD8452', 'test': '#C44E52'}  # 橙/红

    for i, fold in enumerate(['val', 'test']):
        ax = axes[i]
        # 绘制 Hybrid 算法结果
        sns.histplot(eval_res_hybrid[fold], bins=80, ax=ax, color=colors_hybrid[fold],
                     label=f'Murcko (mean: {eval_res_hybrid[fold].mean():.3f})', alpha=0.7)
        # 绘制 Random 算法结果
        sns.histplot(eval_res_random[fold], bins=80, ax=ax, color=colors_random[fold],
                     label=f'Random (mean: {eval_res_random[fold].mean():.3f})', alpha=0.4)

        ax.axvline(0.85, color='black', linestyle='--', alpha=0.5, label='Threshold (0.85)')
        ax.set_title(f'{fold.capitalize()} Leakage Comparison (Seed: {RANDOM_SEED})')
        ax.set_xlabel('Max Tanimoto to Training Set')
        ax.set_ylabel('Number of Molecules')
        ax.legend()

    plt.tight_layout()
    plt.savefig(PLOT_FILE, dpi=300)
    print(f"对比评估图已保存至: {PLOT_FILE}")

    # 保存最终划分结果（通常以 Hybrid 为准）
    # df_hybrid.to_csv(OUTPUT_FILE, sep='\t', index=False)
    # print(f"数据结果已保存至: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
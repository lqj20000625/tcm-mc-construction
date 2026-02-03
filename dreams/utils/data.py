
import pandas as pd

from pandarallel import pandarallel

from rdkit import Chem
from rdkit.Chem import DataStructs

import dreams.utils.mols as mu

from dreams.definitions import *

def evaluate_split(df_split, n_workers=5, smiles_col=SMILES, fold_col='fold'):
    """
    Evaluates data split based on the Morgan Tanimoto similarity between validation and train folds.

    Args:
        df_split (pd.DataFrame): DataFrame containing the data split.
        n_workers (int): Number of workers for parallel processing. Default is 5.
        smiles_col (str): Column name for SMILES strings. Default is the SMILES constant.
        fold_col (str): Column name for fold information. Default is 'fold'.

    Returns:
        dict: A dictionary containing maximum Tanimoto similarities for each fold.

    Raises:
        ValueError: If the fold column is not found or contains invalid values.
    """

    # Validate input data
    if fold_col not in df_split.columns:
        raise ValueError(f'Fold column "{fold_col}" not found in DataFrame columns: {df_split.columns}.')
    if not set(df_split[fold_col]) <= set(['train', 'val', 'test']):
        raise ValueError(f'Invalid fold values: {set(df_split[fold_col])}.')

    # Generate Morgan fingerprints for each fold
    fps = {}
    for fold in df_split[fold_col].unique():
        df_fold = df_split[df_split[fold_col] == fold]
        df_fold = df_fold.drop_duplicates(subset=smiles_col)
        fps[fold] = df_fold[smiles_col].progress_apply(lambda s: mu.morgan_fp(Chem.MolFromSmiles(s), as_numpy=False))

    # Function to compute maximum Tanimoto similarity
    def max_train_tanimoto(test_fp, train_fps=fps['train']):
        return max([DataStructs.FingerprintSimilarity(test_fp, train_fp) for train_fp in train_fps])

    # 初始化并行
    pandarallel.initialize(nb_workers=n_workers, progress_bar=True, use_memory_fs=False)

    max_train_tanimotos = {}

    # 1. 找出所有非训练集的 fold (通常是 ['val', 'test'])
    eval_folds = [f for f in df_split[fold_col].unique() if f != 'train']

    # 2. 用循环确保每个 fold 都能被计算并存入字典
    for f in eval_folds:
        print(f"正在评估 {f} 集合相对于 train 的相似度...")

        # 统一对比基准：只与训练集指纹对比
        max_train_tanimotos[f] = fps[f].parallel_apply(
            lambda query_fp: max([DataStructs.FingerprintSimilarity(query_fp, tr_fp) for tr_fp in fps['train']])
        )

    # 这样返回的字典就会包含 {'val': Series, 'test': Series}
    return max_train_tanimotos

    # Initialize parallel processing
    # pandarallel.initialize(nb_workers=n_workers, progress_bar=True, use_memory_fs=False)
    #
    # # Compute maximum Tanimoto similarities
    # max_train_tanimotos = {}
    # if len(df_split[fold_col].unique()) == 2:
    #     # For binary split (e.g., train/val)
    #     max_train_tanimotos[fold] = fps[fold].parallel_apply(lambda f: max_train_tanimoto(f, fps['train']))
    # else:
    #     # For ternary split (e.g., train/val/test)
    #     max_train_tanimotos[fold] = fps[fold].parallel_apply(lambda f: max_train_tanimoto(f, pd.concat([fps['train'], fps['val']])))
    #
    # return max_train_tanimotos




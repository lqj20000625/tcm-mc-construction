from matchms.exporting import save_as_mgf
from matchms.importing import load_from_mgf
from matchms.similarity.CosineGreedy import CosineGreedy
from matchms import calculate_scores
from tqdm import tqdm
import logging
import numpy as np
from matchms.Spectrum import Spectrum


def remove_profiled_spectra(spectrum: Spectrum, mz_window=0.5):
    """Remove profiled spectra

    Spectra are removed if within the mz_window of 0.5 of the highest peak at least 2 peaks next to the main peak are of
    intensity > max_intensity/2.

    Reproduced from MZmine.
    https://github.com/mzmine/mzmine3/blob/master/src/main/java/io/github/mzmine/util/scans/ScanUtils.java#L609
    """
    peaks_n = spectrum.mz.shape[0]
    if peaks_n < 3:
        return spectrum

    # mz_window = spectrum.mz[-1] - spectrum.mz[0] / 1000
    number_of_high_intensity_surounding_peaks = _get_number_of_high_intensity_surounding_peaks(spectrum.intensities,
                                                                                               spectrum.mz, mz_window)
    if number_of_high_intensity_surounding_peaks < 3:
        return spectrum
    logger.info(
        "Spectrum removed because likely profile data."
        "Number of high intensity fragments next to the highest peak = %s.",
        number_of_high_intensity_surounding_peaks)
    return None


def _get_number_of_high_intensity_surounding_peaks(intensities, mz, mz_window):
    base_peak_i = intensities.argmax()

    intensities_within_mz_window = _select_intensities_within_mz_window(intensities, mz, mz_window)
    nr_of_peaks_above_threshold_before_base_peak, nr_of_peaks_above_threshold_after_base_peak = _get_peak_intens_neighbourhood(intensities_within_mz_window)
    base_peak_min_i = base_peak_i - nr_of_peaks_above_threshold_before_base_peak
    base_peak_max_i = base_peak_i + nr_of_peaks_above_threshold_after_base_peak

    number_of_high_intensity_surounding_peaks = base_peak_max_i - base_peak_min_i + 1
    return number_of_high_intensity_surounding_peaks


def _select_intensities_within_mz_window(intensities, mz, mz_span):
    base_peak_i = intensities.argmax()
    within_mz_window = (mz > mz[base_peak_i] - mz_span) & (mz < mz[base_peak_i] + mz_span)
    intensities_within_mz_window = intensities[within_mz_window]
    return intensities_within_mz_window


def _get_peak_intens_neighbourhood(intensities):
    """
    Returns the range of indices around the highest peak that are more than half the intensity of the highest peak.
    """

    base_peak_i = intensities.argmax()
    intensity_threshold = intensities[base_peak_i] / 2

    # Select true for each peak above threshold. Adding False on both ends, to always get a result from np.argmin.
    threshold_mask = np.concatenate([[False], intensities > intensity_threshold, [False]])

    nr_of_peaks_above_threshold_before_base_peak = np.argmin(np.flip(threshold_mask[:base_peak_i + 1]))
    nr_of_peaks_above_threshold_after_base_peak = np.argmin(threshold_mask[base_peak_i + 2:])
    return nr_of_peaks_above_threshold_before_base_peak, nr_of_peaks_above_threshold_after_base_peak




# -------------------------------------------------------------------------
# 主程序：后处理清洗后的谱库
# 步骤：
# 1. 加载已清洗谱库
# 2. 基于InChIKey去重（保留完全不相同的谱图，CosineGreedy分数<1.0）
# 3. 去除Profile模式谱图
# 4. 去除峰数≥300的谱图（天然产物谱通常峰数不多，过多可能质量差）
# 5. 添加唯一标识符（TCMNPID格式）
# 6. 分阶段保存中间/最终文件
# -------------------------------------------------------------------------
if __name__ == "__main__":

    logger = logging.getLogger("matchms") #日志

    # 文件路径定义
    input_file = "results_library_cleaning/cleaned_libraries.mgf"
    dedup_file = "results_library_cleaning/cleaned_libraries_2.mgf"  # 去重后
    noprofile_file = "results_library_cleaning/cleaned_libraries_3.m will_be_replaced .mgf"  # 去Profile + 峰数限制后（代码中原为cleaned_libraries_3.mgf）
    final_file = "results_library_cleaning/cleaned_libraries_4.mgf"  # 添加ID后

    # 1. 加载清洗后的谱库
    print("正在加载清洗后的谱库...")
    cleaned_spectra = list(tqdm(load_from_mgf(input_file), desc="加载谱图"))
    print(f"加载完成，总谱图数: {len(cleaned_spectra)}")



    # 2. 基于InChIKey分组并去重（去除完全相同的谱图）
    print("正在按InChIKey分组并去重...")
    unique_inchikeys = {}  # inchikey -> [谱图索引列表]
    for i, spectrum in enumerate(cleaned_spectra):
        inchikey = spectrum.get("inchikey")
        if inchikey is None:
            logger.warning(f"Spectrum {i} has no InChIKey, will be treated as unique")
        unique_inchikeys.setdefault(inchikey, []).append(i)

    print(f"唯一InChIKey数量: {len(unique_inchikeys)}")

    non_duplicate_spectra = []  # 去重后保留的谱图
    removed_duplicate_count = 0

    for inchikey, indices in tqdm(unique_inchikeys.items(), desc="处理每个InChIKey组"):
        if inchikey is None:
            # 无InChIKey的谱图全部保留（或可单独处理）
            for idx in indices:
                non_duplicate_spectra.append(cleaned_spectra[idx])
            continue

        matching_spectra = [cleaned_spectra[idx] for idx in indices]

        # 计算组内所有对所有的CosineGreedy相似度
        scores = calculate_scores(
            references=matching_spectra,
            queries=matching_spectra,
            similarity_function=CosineGreedy()
        )
        scores_array = scores.to_array("CosineGreedy_score")

        # 找出分数为1.0的配对（包括对角线）
        perfect_match_indices = np.argwhere(scores_array == 1.0)
        # 排除对角线（自身比较）
        non_diagonal = [tuple(idx) for idx in perfect_match_indices if idx[0] != idx[1]]

        # 简单去重策略：对于每个完全相同的配对，移除索引较小的那个（保留较大的）
        to_remove_local = set()
        for idx1, idx2 in non_diagonal:
            if idx1 not in to_remove_local and idx2 not in to_remove_local:
                to_remove_local.add(idx1)  # 优先移除较小索引

        # 保留未被移除的谱图
        for local_i, spectrum in enumerate(matching_spectra):
            if local_i not in to_remove_local:
                non_duplicate_spectra.append(spectrum)
            else:
                removed_duplicate_count += 1

    print(f"去重完成，保留谱图数: {len(non_duplicate_spectra)}，移除重复谱图数: {removed_duplicate_count}")
    save_as_mgf(non_duplicate_spectra, dedup_file)
    print(f"去重后谱库已保存: {dedup_file}")

    # 3. 去除Profile模式谱图
    print("正在去除Profile模式谱图...")
    non_profile_spectra = [
        spec for spec in tqdm(non_duplicate_spectra, desc="过滤Profile谱图")
        if remove_profiled_spectra(spec) is not None
    ]
    print(f"去除Profile后剩余谱图数: {len(non_profile_spectra)}")

    # 4. 去除峰数≥300的谱图（天然产物高分辨谱通常峰数较少）
    print("正在去除峰数≥300的谱图...")
    kept_spectra = [
        spec for spec in tqdm(non_profile_spectra, desc="过滤峰数")
        if len(spec.mz) < 300
    ]
    print(f"峰数过滤后剩余谱图数: {len(kept_spectra)}")
    save_as_mgf(kept_spectra, noprofile_file.replace("_3.m will_be_replaced .mgf", "_3.mgf"))  # 修正原代码中的文件名 typo
    print(f"峰数过滤后谱库已保存: {noprofile_file}")

    # 5. 添加唯一标识符（MassSpecGym风格：TCMNPID0000001 等）
    print("正在添加唯一标识符...")
    spectra_with_id = []
    for i, spectrum_in in enumerate(tqdm(kept_spectra, desc="添加ID")):
        spectrum = spectrum_in.clone()
        spectrum.set("identifier", f"TCMNPID{i + 1:07d}")  # 7位补零
        spectra_with_id.append(spectrum)

    save_as_mgf(spectra_with_id, final_file)
    print(f"最终谱库（含ID）已保存: {final_file}")
    print("所有处理完成！")
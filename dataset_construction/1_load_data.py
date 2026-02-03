import requests
from matchms.importing.load_from_mgf import load_from_mgf
import os
from matchms.importing.load_spectra import load_spectra
from matchms.exporting.save_as_mgf import save_as_mgf
from tqdm import tqdm



# 数据保存路径：所有下载和生成的MGF文件都保存在这个文件夹
save_folder = './tcm_libraries'
if not os.path.exists(save_folder):
    os.makedirs(save_folder)  # 如果文件夹不存在，则自动创建


# 目标数据库  精选的“正离子模式 + 中药”数据库列表 (共 21 个)
target_files = (
    "MSNLIB-POSITIVE.mgf",
    "GNPS-NIH-NATURALPRODUCTSLIBRARY.mgf",
    "GNPS-NIH-NATURALPRODUCTSLIBRARY_ROUND2_POSITIVE.mgf",
    "LEAFBOT.mgf",
    "PHENOLICSDB.mgf",
    "RESPECT.mgf",
    "SUMNER.mgf",
    "MIADB.mgf",
    "IQAMDB.mgf",
    "GNPS-SAM-SIK-KANG-LEGACY-LIBRARY.mgf",
    "GNPS-PRESTWICKPHYTOCHEM.mgf",
    "BILELIB19.mgf",
    "LDB_POSITIVE.mgf",
    "ELIXDB-LICHEN-DATABASE.mgf",
    "GNPS-FAULKNERLEGACY.mgf",
    "BMDMS-NP.mgf",#BMDMS-NP 是一个专门针对天然产物（Natural Products），特别是植物次生代谢物的高质量质谱数据库
   #"PYRROLIZIDINE-ALKALOID-SPECTRAL-LIBRARY.mgf", #吡咯里西啶生物碱光谱库（PASL）
    "UM-NPDC.mgf",#密歇根大学天然产物
    "XANTHONES-DB.mgf",#它是专门针对 氧杂蒽酮（Xanthones） 这一特定化学骨架及其衍生物的质谱库
    "TUEBINGEN-NATURAL-PRODUCT-COLLECTION.mgf",#来自德国图宾根大学 (University of Tübingen) 的天然产物保藏中心。他们以收集**放线菌（Streptomyces）**次级代谢物和植物提取物闻名
    #"BIRMINGHAM-UHPLC-MS-POS.mgf",#伯明翰大学 (University of Birmingham) 是全球代谢组学的重镇，其构建的库通常标准很高，涵盖大量通用代谢物。
    "GNPS-NUTRI-METAB-FEM-POS.mgf",#库全称是 "Nutri-Metabolomics"（营养代谢组学库），由意大利 Fondazione Edmund Mach (FEM) 构建
    "WINE-DB-QTOF.mgf",#波尔多大学构建的葡萄酒相关化合物库，包含 215 种化合物,是一个植物多酚的专项库
)




# 下载源地址：GNPS2外部公开库的根路径
base_url = "https://external.gnps2.org/gnpslibrary/"



def download_dataset():
    """
    下载目标列表中的所有MGF文件。
    逐个请求文件，如果HTTP状态码为200则保存到本地，否则打印错误信息。
    """
    for file_name in target_files:
        gnps_url = base_url + file_name
        save_path = os.path.join(save_folder, file_name)


        response = requests.get(gnps_url)

        # Check if the request was successful (status code 200)
        if response.status_code == 200:
            # Open the local file in write-binary mode and write the contents of the response
            with open(save_path, 'wb') as f:
                f.write(response.content)
            print(f' File downloaded successfully and saved as {file_name}')
        else:
            print(f' Failed to download file. HTTP Status Code: {response.status_code}')

def dataset_save_as_mgf():
    """
    处理Corinna Bruns等特定库（正负离子混合），过滤掉已有spectype的谱图，
    只保留spectype为空的谱图，最后合并保存为一个新的MGF文件。
    注意：这些文件需提前手动下载或通过其他方式放置在save_folder中。
    """
    corinna_bruns_library = []
    for file_name in ("20231031_nihnp_library_neg_all_lib_MSn.mgf", "20231130_mcescaf_library_neg_all_lib_MSn.mgf",
                      "20231130_otavapep_library_neg_all_lib_MSn.mgf", "20240411_mcebio_library_neg_all_lib_MSn.mgf",
                      "20231031_nihnp_library_pos_all_lib_MSn.mgf", "20231130_mcescaf_library_pos_all_lib_MSn.mgf",
                      "20231130_otavapep_library_pos_all_lib_MSn.mgf", "20240411_mcebio_library_pos_all_lib_MSn.mgf"):
        spectra = list(load_from_mgf(os.path.join(save_folder, file_name)))
        for spectrum in tqdm(spectra):
            if spectrum.get("spectype") is None:
                corinna_bruns_library.append(spectrum)

    save_as_mgf(corinna_bruns_library, os.path.join(save_folder, "ms2_spectra_corinna.mgf"))



def dataset_merge_spectra():
    """
    合并多个谱库（包括MSP格式和M、今后会用到的所有MGF文件）成一个大的MGF文件。
    包含：
    - MassBank和MoNA的MSP文件（需提前放置在save_folder）
    - 上一步生成的ms2_spectra_corinna.mgf
    - target_files中下载的所有正离子库
    """
    spectra = []
    for file_name in (("MassBank_NISTformat.msp", # MassBank数据库（MSP格式）
                      "MoNA-export-LC-MS_Spectra.msp", # MoNA数据库（MSP格式）
                      "ms2_spectra_corinna.mgf",) # 上一步生成的过滤后谱图
                      + target_files):
        spectrum_generator = load_spectra(os.path.join(save_folder, file_name), metadata_harmonization=False)
        for spectrum in tqdm(spectrum_generator):
            spectra.append(spectrum)

    save_as_mgf(spectra, os.path.join(save_folder, "merged_libraries.mgf"))


if __name__ == '__main__':
    # 主程序入口，按顺序执行
    download_dataset()  # 1. 下载目标正离子库
    dataset_save_as_mgf()  # 2. 处理并生成Corinna过滤库（需提前准备对应文件）
    dataset_merge_spectra()  # 3. 最终合并所有库




































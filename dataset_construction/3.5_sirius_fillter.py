import numpy as np
import os
import subprocess
import time
import pandas as pd
import csv
import re


def format_dataset(source_file,processed_file):

    with open(source_file, 'r') as f_in, open(processed_file, 'w') as f_out:
        for line in f_in:

            line = line.strip()
            if not line: continue  # 跳过空行

            # 1. 如果是峰数据 (数字开头)，做开方处理
            if line[0].isdigit():
                parts = line.split()
                if len(parts) >= 2:
                    mz = parts[0]
                    intensity = float(parts[1])
                    # 论文要求的开方，不做这一步SIRIUS算不准
                    new_intensity = np.sqrt(intensity)
                    f_out.write(f"{mz} {new_intensity:.4f}\n")

            # 2. 如果是元数据 (BEGIN/END/PEPMASS等)，直接照抄
            else:
                f_out.write(line + "\n")
                if line == "END IONS":
                    f_out.write("\n")  # 两个谱图间加个空行

    print(f"对强度开方处理。文件已生成: {processed_file}")


def write_ms_file(metadata, peaks, current_output_folder):
    """
    将单个谱图的元数据和峰列表写入 .ms 文件
    """
    # 提取 ID 作为文件名
    identifier = metadata.get('IDENTIFIER', 'Unknown')
    if identifier == 'Unknown':
        identifier = metadata.get('TITLE', 'Unknown')

    # 清理文件名中的非法字符
    safe_id = re.sub(r'[\\/*?:"<>|]', "_", identifier)
    filename = os.path.join(current_output_folder, f"{safe_id}.ms")

    with open(filename, 'w', encoding='utf-8') as f:
        # 1. 写入 Header 信息 (>key value)
        f.write(f">compound {identifier}\n")

        # 映射 MGF 字段到 SIRIUS .ms 字段
        if 'PARENT_MASS' in metadata:
            f.write(f">parentmass {metadata['PARENT_MASS']}\n")

        if 'ADDUCT' in metadata:
            f.write(f">ionization {metadata['ADDUCT']}\n")

        if 'INSTRUMENT_TYPE' in metadata:
            f.write(f">instrument {metadata['INSTRUMENT_TYPE']}\n")

            # 其他关键字段
        if 'FORMULA' in metadata:
            f.write(f">formula {metadata['FORMULA']}\n")
        if 'INCHIKEY' in metadata:
            f.write(f">InChIKey {metadata['INCHIKEY'][:14]}\n")
        if 'SMILES' in metadata:
            f.write(f">smiles {metadata['SMILES']}\n")

        # 2. 写入峰列表
        f.write("\n>ms2peaks\n")
        for mz, intensity in peaks:
            f.write(f"{mz} {intensity}\n")


def split_ms(processed_file,base_ms_dir,base_sirius_out_dir):
    # 确保基础目录存在
    if not os.path.exists(base_ms_dir):
        os.makedirs(base_ms_dir)
    if not os.path.exists(base_sirius_out_dir):
        os.makedirs(base_sirius_out_dir)

    # --- 主循环读取 MGF ---
    count = 0
    # 批次大小
    BATCH_SIZE = 5000
    current_sub_folder = ""  # 当前正在写入的子文件夹路径

    with open(processed_file, 'r') as f:
        in_spectrum = False
        metadata = {}
        peaks = []

        for line in f:
            line = line.strip()
            if not line: continue

            if line == "BEGIN IONS":
                in_spectrum = True
                metadata = {}
                peaks = []
            elif line == "END IONS":
                if in_spectrum:
                    # --- 动态文件夹管理逻辑 ---
                    if count % BATCH_SIZE == 0:
                        batch_index = count // BATCH_SIZE
                        sub_folder_name = f"sub_split_{batch_index}"

                        # 1. 创建 .ms 文件的存放目录 (Source)
                        current_sub_folder = os.path.join(base_ms_dir, sub_folder_name)
                        if not os.path.exists(current_sub_folder):
                            os.makedirs(current_sub_folder)

                        # 2. 创建 Sirius 计算结果的存放目录 (Output destination)
                        # 虽然不往里写东西，但预先建好方便后续跑命令
                        output_sub_path = os.path.join(base_sirius_out_dir, sub_folder_name)
                        if not os.path.exists(output_sub_path):
                            os.makedirs(output_sub_path)

                        print(f"--> 切换到新目录: {sub_folder_name}")

                    # 写入文件
                    write_ms_file(metadata, peaks, current_sub_folder)

                    count += 1
                    if count % 10000 == 0:
                        print(f"已处理 {count} 条数据...")

                in_spectrum = False
            elif in_spectrum:
                if "=" in line:
                    key, value = line.split("=", 1)
                    metadata[key.strip().upper()] = value.strip()
                elif line[0].isdigit():
                    parts = line.split()
                    if len(parts) >= 2:
                        peaks.append((parts[0], parts[1]))



def siriue_process():
    #SIRIUS 的工作根目录 (所有相对路径都基于此)
    SIRIUS_WORK_DIR = r"C:\sirius"

    REL_INPUT_BASE = r"reasult_cleaning"
    REL_OUTPUT_BASE = r"reasult_cleaning_output"
    #CPU 控制
    MAX_CORES = "6"  # 限制最大核心数 (根据你的电脑配置调整，留2个核给系统)
    COOLDOWN_SECONDS = 30  # 每跑完一个包休息 30 秒

    # 获取 C:\sirius\reasult_cleaning\split1 下所有的子文件夹
    # 拼接绝对路径来查找文件夹
    abs_input_dir = os.path.join(SIRIUS_WORK_DIR, REL_INPUT_BASE)

    # 扫描并排序文件夹 (sub_split_0, sub_split_1 ...)
    if not os.path.exists(abs_input_dir):
        print(f"❌ 错误：找不到输入目录 {abs_input_dir}")
        return

    sub_folders = sorted(
        [f for f in os.listdir(abs_input_dir) if os.path.isdir(os.path.join(abs_input_dir, f))],
        key=lambda x: int(x.split('_')[-1]) if '_' in x else 0
    )

    print(f"📂 扫描到 {len(sub_folders)} 个分包任务，准备在 {SIRIUS_WORK_DIR} 下执行...\n")

    for i, folder_name in enumerate(sub_folders):
        print(f"============== 正在处理第 {i + 1}/{len(sub_folders)} 包: {folder_name} ==============")

        # --- 1. 动态构建相对路径 ---
        # 对应: reasult_cleaning\split1\sub_split_0
        current_input = os.path.join(REL_INPUT_BASE, folder_name)

        # 对应: reasult_cleaning_output\split1\sub_split_0
        current_output_dir = os.path.join(REL_OUTPUT_BASE, folder_name)

        # 对应: reasult_cleaning_output\split1\sub_split_0\sub_split_0.sirius
        # 注意：这里根据你的指令模板，project 文件名也动态加上了
        current_project = os.path.join(current_output_dir, f"{folder_name}.sirius")

        # --- 2. 构造命令列表 ---
        # 你的指令: sirius --input ... --project ... formulas write-summaries --output ...
        cmd = [
            "sirius",
            "--cores", MAX_CORES,  # 加上核心数限制，防止死机
            "--input", current_input,
            "--project", current_project,
            "formulas",  # 子命令：算分子式
            "write-summaries",  # 子命令：写摘要
            "--output", current_output_dir
        ]

        # 打印出来给你检查
        print(f"执行命令: {' '.join(cmd)}")

        try:
            start_time = time.time()

            # --- 3. 执行命令 ---
            # cwd=SIRIUS_WORK_DIR 保证了命令是在 C:\sirius 下运行的
            # 这样你的相对路径才会生效
            subprocess.run(cmd, cwd=SIRIUS_WORK_DIR, check=True, shell=True,stderr=subprocess.DEVNULL)

            elapsed = time.time() - start_time
            print(f"✅ {folder_name} 完成！耗时: {elapsed / 60:.2f} 分钟")

        except subprocess.CalledProcessError as e:
            print(f"❌ {folder_name} 运行失败，错误代码: {e.returncode}")

        # --- 4. 休息散热 ---
        if i < len(sub_folders) - 1:
            print(f"☕ 休息 {COOLDOWN_SECONDS} 秒，等待设备降温...")
            time.sleep(COOLDOWN_SECONDS)

    print("\n🎉 所有任务全部执行完毕！")


def process_data(input_file,output_file):
    if not os.path.exists(input_file):
        print(f"❌ 找不到文件: {input_file}")
        return

    print("🚀 正在读取数据...")
    df = pd.read_csv(input_file, sep='\t')

    print(f"   原始数据行数: {len(df)}")

    # --- 1. 筛选 explainedIntensity > 0.5 ---
    # 注意：确保这一列是数字类型，如果报错可能包含非数字字符，需要转换
    filtered_df = df[df['explainedIntensity'] > 0.5].copy()

    print(f"   筛选后行数 (Intensity > 0.5): {len(filtered_df)}")

    # --- 2. 提取 TCM ID ---
    # 目标格式: 798..._TCMNPID0005000_TCMNPID... -> 提取 TCMNPID0005000
    # 方法：使用正则匹配 "TCMNPID" 加上后面的数字

    # 正则解释: (TCMNPID\d+)
    # TCMNPID: 匹配这几个固定字母
    # \d+: 匹配后面跟着的一个或多个数字
    filtered_df['Extracted_ID'] = filtered_df['mappingFeatureId'].astype(str).str.extract(r'(TCMNPID\d+)')

    # --- 3. (可选) 去除提取失败的行 ---
    # 如果有些行不包含 TCMNPID，这里会变成 NaN，我们可以去掉它
    clean_df = filtered_df.dropna(subset=['Extracted_ID'])

    # --- 4. 导出结果 ---
    # 我们只保留你关心的几列，或者保存所有列
    cols_to_save = ['Extracted_ID', 'explainedIntensity', 'mappingFeatureId'] + [c for c in df.columns if
                                                                                 c not in ['Extracted_ID',
                                                                                           'explainedIntensity',
                                                                                           'mappingFeatureId']]

    # 保存为 Excel (需要安装 openpyxl: pip install openpyxl)
    # 如果不想用 excel，可以改成 to_csv(..., sep='\t')
    print(f"💾 正在保存结果到: {output_file}")
    clean_df[cols_to_save].to_excel(output_file, index=False)

    # 打印前几个结果看看
    print("\n✅ 处理完成！结果预览：")
    print(clean_df[['mappingFeatureId', 'explainedIntensity', 'Extracted_ID']].head())


def merge_sirius_results():
    # 输出的总目录 (你的 REL_OUTPUT_BASE 的绝对路径)
    base_output_dir = r"C:\sirius\reasult_cleaning_output"

    # 最终合并文件的保存路径
    final_merged_file = os.path.join(base_output_dir, "merged_formula_identifications.tsv")

    output_file = r"C:\sirius\reasult_cleaning_output\filtered_tcm_ids.xlsx"  # 输出为Excel方便查看，也可以是.tsv


    all_dataframes = []

    # 1. 找到所有的子文件夹
    # 过滤出以 sub_split_ 开头的文件夹
    sub_folders = [f for f in os.listdir(base_output_dir) if f.startswith("sub_split_")]

    # 按数字顺序排序 (0, 1, ... 82)，这样合并后的数据也是有序的
    sub_folders.sort(key=lambda x: int(x.split('_')[-1]) if '_' in x else 0)

    print(f"📂 扫描到 {len(sub_folders)} 个文件夹，开始合并...")

    count_files = 0

    for folder in sub_folders:
        file_path = os.path.join(base_output_dir, folder, "formula_identifications.tsv")

        # 检查文件是否存在 (有的批次可能因为没算出来结果而没有这个文件)
        if os.path.exists(file_path):
            try:
                # 读取 TSV (sep='\t' 指定分隔符为制表符)
                df = pd.read_csv(file_path, sep='\t')

                # 可选：如果你想知道这行数据来自哪个分包，可以加一列
                # df['Source_Batch'] = folder

                all_dataframes.append(df)
                count_files += 1

                # 每处理 10 个打印一下进度
                if count_files % 10 == 0:
                    print(f"   -> 已读取 {count_files} 个文件...")

            except Exception as e:
                print(f"⚠️ 读取文件出错: {file_path} \n原因: {e}")
        else:
            print(f"⚠️ 跳过 (文件不存在): {folder}")

    # 2. 合并所有数据
    if all_dataframes:
        print("🔄 正在合并数据...")
        merged_df = pd.concat(all_dataframes, ignore_index=True)

        # 3. 保存结果
        merged_df.to_csv(final_merged_file, sep='\t', index=False)

        print(f"\n 合并成功！")
        print(f"   总行数: {len(merged_df)}")
        print(f"   文件已保存至: {final_merged_file}")
    else:
        print(" 没有找到任何数据文件，无法合并。")


    process_data(final_merged_file,output_file)


def calculate_collision_energy(raw_ce, parent_mz):
    """
    智能解析并计算碰撞能量 (eV)，自动去除 V, eV 等单位
    """
    try:
        raw_ce_str = str(raw_ce).strip()

        # 排除空值或 'nan' 字符串
        if not raw_ce_str or raw_ce_str.lower() == 'nan':
            return ""

        # --- 情况 1: Ramp 范围能量 (e.g., "Ramp 20-30", "20-40 eV") ---
        ramp_match = re.search(r'(\d+(?:\.\d+)?)\s*[-]\s*(\d+(?:\.\d+)?)', raw_ce_str)
        if ramp_match:
            start = float(ramp_match.group(1))
            end = float(ramp_match.group(2))
            return f"{(start + end) / 2:.1f}"

        # --- 提取单个主要数值 ---
        # 这个正则很强大，它会提取字符串中出现的第一个数字
        # "30V" -> 30, "20 eV" -> 20, "35HCD" -> 35
        num_match = re.search(r'(\d+(?:\.\d+)?)', raw_ce_str)
        if not num_match:
            return ""  # 没数字直接返回空

        value = float(num_match.group(1))

        # --- 情况 2: NCE (Normalized Collision Energy) ---
        # 只有明确包含 % 或 nominal 时才进行换算
        is_nce = "%" in raw_ce_str or "nominal" in raw_ce_str.lower()

        if is_nce and parent_mz:
            try:
                # 尝试解析母离子质量
                mz_val = float(parent_mz)
                # NCE 换算
                return f"{value * (mz_val / 500.0):.1f}"
            except ValueError:
                # 母离子不是数字，放弃换算，保留提取出的数字
                return f"{value}"

        # --- 情况 3: 普通数值 (V, eV, HCD 等) ---
        # 比如 "30V" 已经在上面提取为 30 了，直接返回
        return f"{value}"

    except Exception as e:
        # print(f"解析能量出错: {raw_ce} -> {e}") # 调试时可用
        return ""



if __name__ == "__main__":
    source_file = "results_library_cleaning/cleaned_libraries_4.mgf"
    processed_file = "results_library_cleaning/cleaned_libraries_5.mgf"
    base_ms_dir = r"C:\sirius\reasult_cleaning"  # 存放拆解出的 .ms 文件
    base_sirius_out_dir = r"C:\sirius\reasult_cleaning_output"  # 存放后续计算结果的空目录

    print("开始执行格式转换")
    format_dataset(source_file, processed_file)
    split_ms(processed_file, base_ms_dir, base_sirius_out_dir)
    siriue_process()

    merge_sirius_results()

    # 过滤用的 Excel 文件 (上一轮生成的)
    filter_excel_path = r"C:\sirius\reasult_cleaning_output\filtered_tcm_ids.xlsx"

    # 输出的 TSV 文件路径
    output_tsv = "results_library_cleaning/extracted_filtered_data.tsv"

    # 1. 加载过滤名单 (白名单)
    # 读取 Excel 中 Extracted_ID 这一列 (假设列名是 Extracted_ID，如果不是请修改)
    if os.path.exists(filter_excel_path):
        print(f" 读取过滤列表: {filter_excel_path}")
        filter_df = pd.read_excel(filter_excel_path)
        # 将 ID 转换为字符串并存入集合，实现 O(1) 快速查找
        # 假设 Excel 里 ID 列名是 'Extracted_ID'，如果是 'identifier' 请自行替换
        valid_ids = set(filter_df['Extracted_ID'].astype(str))
        print(f" 白名单加载完成，共 {len(valid_ids)} 个有效 ID")
    else:
        print(f" 错误：找不到过滤文件 {filter_excel_path}")
        exit()

    # 定义 TSV 表头 (对应你图片中的列)
    headers = [
        "identifier", "mzs", "intensities", "smiles", "inchikey",
        "formula", "parent_mass", "precursor_mz", "adduct",
        "instrument", "collision_energy", "fold"
    ]

    count_processed = 0
    count_saved = 0

    # 使用 csv 模块写文件，处理大文件更稳
    with open(output_tsv, 'w', newline='', encoding='utf-8') as tsvfile, \
            open(source_file, 'r', encoding='utf-8') as f_mgf:

        writer = csv.writer(tsvfile, delimiter='\t')
        writer.writerow(headers)  # 写入表头

        in_spectrum = False
        metadata = {}
        peaks = []

        print(f"🔄 开始扫描 MGF 并提取数据...")

        for line in f_mgf:
            line = line.strip()
            if not line: continue

            if line == "BEGIN IONS":
                in_spectrum = True
                metadata = {}
                peaks = []

            elif line == "END IONS":

                if in_spectrum:
                    count_processed += 1

                    # --- 提取 ID 并过滤 ---
                    curr_id = metadata.get('IDENTIFIER', metadata.get('TITLE', 'Unknown'))

                    if curr_id in valid_ids:
                        # --- 数据组装 ---

                        # 1. 处理峰列表 (你改成了逗号分隔，保持一致)
                        mzs_str = ",".join([p[0] for p in peaks])
                        ints_str = ",".join([p[1] for p in peaks])

                        # 2. 处理能量 (修正后的逻辑)
                        ce_val = ""  # 默认为空，应对 COLLISION_ENERGY 不存在的情况

                        if 'COLLISION_ENERGY' in metadata:
                            raw_ce = metadata['COLLISION_ENERGY']

                            # 获取 Precursor m/z 用于 NCE 计算 (如果 raw_ce 里包含 %)
                            # 优先用 PARENT_MASS，没有则用 PEPMASS
                            parent_mz = metadata.get('PARENT_MASS', metadata.get('PEPMASS', '0').split()[0])

                            # 调用函数进行计算或清洗 (去除 V, eV)
                            calculated_val = calculate_collision_energy(raw_ce, parent_mz)

                            # 如果计算成功（不是 None 或 ""），则使用新值
                            if calculated_val:
                                ce_val = calculated_val
                            # 如果计算结果为空（比如全是乱码），这里 ce_val 依然保持 ""，或者你可以选择保留原始值：
                            # else: ce_val = raw_ce

                        # 3. 组装一行数据
                        row = [
                            curr_id,  # identifier
                            mzs_str,  # mzs
                            ints_str,  # intensities
                            metadata.get('SMILES', ''),  # smiles
                            metadata.get('INCHIKEY', '')[:14],  # inchikey
                            metadata.get('FORMULA', ''),  # formula
                            metadata.get('PARENT_MASS', ''),  # parent_mass
                            metadata.get('PRECURSOR_MZ', '').split()[0],  # precursor_mz
                            metadata.get('ADDUCT', ''),  # adduct
                            metadata.get('INSTRUMENT_TYPE', ''),  # instrument
                            ce_val,  # collision_energy (现在是纯数字或空)
                            metadata.get('FOLD', ''),  # fold
                        ]

                        writer.writerow(row)
                        count_saved += 1

                    if count_processed % 10000 == 0:
                        print(f"   已扫描 {count_processed} 条，已提取 {count_saved} 条...")

                in_spectrum = False

            elif in_spectrum:
                if "=" in line:
                    key, value = line.split("=", 1)
                    metadata[key.strip().upper()] = value.strip()
                elif line[0].isdigit():
                    parts = line.split()
                    if len(parts) >= 2:
                        peaks.append((parts[0], parts[1]))

    print(f"\n 处理完成！")
    print(f" 总扫描谱图: {count_processed}")
    print(f" 成功提取并保存: {count_saved} (符合过滤条件)")
    print(f" 结果文件: {output_tsv}")




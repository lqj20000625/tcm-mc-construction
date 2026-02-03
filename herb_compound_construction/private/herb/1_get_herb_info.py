import pandas as pd

def convert_txt_to_csv(input_file, output_file):
    """
    将药材 TXT 格式数据转换为 CSV 格式
    """
    try:
        # 1. 读取 TXT 文件
        # 这里的 sep='\t' 表示数据是以制表符分隔的。
        # 如果你的文件是用多个空格分隔的，可以使用 sep=r'\s{2,}'
        df = pd.read_csv(input_file, sep='\t', encoding='utf-8')

        # 2. 清洗数据（可选）
        # 去除字段前后的空格
        df = df.applymap(lambda x: x.strip() if isinstance(x, str) else x)

        # 3. 保存为 CSV
        # 使用 utf-8-sig 编码以确保 Excel 打开时中文不乱码
        df.to_csv(output_file, index=False, encoding='utf-8-sig')

        print(f"转换成功！CSV 文件已保存至: {output_file}")
        print(f"共处理记录: {len(df)} 条")

    except Exception as e:
        print(f"转换失败: {e}")

#
# --- 执行示例 ---
# 假设你的原始数据保存在 'herbs_data.txt'
convert_txt_to_csv('HERB_herb_info_v2.txt', 'herbs_data.csv')



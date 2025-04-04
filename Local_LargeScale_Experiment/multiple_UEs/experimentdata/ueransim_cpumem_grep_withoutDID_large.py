# # This .py is for aggregate the cost of corenetwork function

# import os
# import pandas as pd
# import csv

# # Define the path to the directory containing the subdirectories
# base_path = os.path.expanduser('~/multiple_UEs/experimentdata/withDID/large_experiment')

# # Automatically detect subdirectories that match the pattern '*ue_withDID'
# subdirectories = [d for d in os.listdir(base_path) if os.path.isdir(os.path.join(base_path, d)) and d.endswith('ue_withDID')]

# # List of core network components
# core_network_components = ['oai-amf', 'oai-ausf', 'oai-ext-dn', 'oai-nrf', 'oai-smf', 'oai-udm', 'oai-udr', 'oai-upf', 'mysql','p3Chain']



# # Iterate through each subdirectory
# for subdir in subdirectories:
#     subdir_path = os.path.join(base_path, subdir)
    
#     # Initialize variables to store aggregated CPU and memory usage
#     total_cpu = 0
#     total_mem = 0
#     count = 0
    
#     # Iterate through each core network component's CSV file
#     for component in core_network_components:
#         file_path = os.path.join(subdir_path, f'{component}_usage_log.csv')
        
#         # Check if the file exists
#         if os.path.exists(file_path):
#             # Read the CSV file
#             df = pd.read_csv(file_path)
#             if (component == 'p3Chain'):
#                     if len(df) > 2:
#                         # Extract the third row's CPU and memory usage
#                         total_cpu += df.iloc[5]['Average CPU%']
#                         total_mem += df.iloc[5]['Average MEM(MB)']
#                         count += 1
#                     else:
#                         print(f'File {file_path} does not have enough rows. Skipping this file.')
#             else:

                
#                 # Aggregate the CPU and memory usage
#                 total_cpu += df['Average CPU%'].mean()
#                 total_mem += df['Average MEM(MB)'].mean()
#                 count += 1
    
#     # Calculate the average CPU and memory usage across all core network components
#     if count > 0:
#         avg_cpu = total_cpu
#         avg_mem = total_mem
#     else:
#         avg_cpu = 0
#         avg_mem = 0
    
#     # Create a DataFrame to store the results
#     result_df = pd.DataFrame({'Overall CPU%': [avg_cpu], 'Overall MEM(MB)': [avg_mem]})
    
#     # Save the results to a new CSV file
#     output_file_path = os.path.join(subdir_path, 'core-network_usage_log.csv')
#     result_df.to_csv(output_file_path, index=False)

  
#     print(f'Aggregated usage log saved to {output_file_path}')


#     # aggregate the core-network cost by count of ue

# base_path_2 = os.path.expanduser('~/multiple_UEs/experimentdata/withDID')

# # Automatically detect subdirectories that match the pattern '*ue_withDID'
# subdirectories = [d for d in os.listdir(base_path_2) if os.path.isdir(os.path.join(base_path_2, d)) and d.endswith('ue_withDID')]
# count = 0 #the count of UE


# aggregated_data = []


# # with open(output_file, mode = 'w', newline = '') as file:
# #     writer = csv.writer(file)ddd
# #     writer.writerow(['UE count', 'Overall CPU%', 'Overall MEM(MB)'])

# # Iterate through each subdirectory
# for subdir in subdirectories:
#     subdir_path = os.path.join(base_path_2, subdir)
#     # total_mem = 0
#     # total_cpu = 0
    
#     # abstract the core-network_usage_log.csv
#     file_path = os.path.join(subdir_path, f'core-network_usage_log.csv')
#     df = pd.read_csv(file_path)
        
#         # Check if the file exists
#     if os.path.exists(file_path):
#             # Read the CSV file
#             total_cpu = df['Overall CPU%'].mean()
#             total_mem = df['Overall MEM(MB)'].mean()

#             count = int(subdir.split('ue_withDID')[0])

#             aggregated_data.append((count, total_cpu, total_mem))

#             print(f"{subdir_path}")
    
#     # with open(output_file, mode = 'a', newline = '') as file:
#     #     writer = csv.writer(file)
#     #     writer.writerow([count, total_cpu, total_mem])

# #  sort the data by count
# aggregated_data.sort()

# output_file = "core-network_cpu_mem_withDID.csv"

# with open(output_file, mode = 'w', newline = '') as file:
#         writer = csv.writer(file)
#         writer.writerow(['UE count', 'Overall CPU%', 'Overall MEM(MB)'])
#         for data in aggregated_data:
#             writer.writerow(data)

 
# print(f'Aggregated usage log saved to {output_file}')


import os
import pandas as pd
import re
from collections import defaultdict

# ====================== 配置部分 ======================
BASE_DIR = os.path.expanduser('~/multiple_UEs/experimentdata/withoutDID/large_experiment')
OUTPUT_FILE = "ueransim_cpu_mem_withoutDID_large.csv"
COMPONENTS = ['ueransim']
DIR_PATTERN = re.compile(r'^(\d+)ue_withoutDID_(\d+)$')  # 匹配形如 10ue_withoutDID_1
# ======================================================

def process_single_experiment(exp_dir):
    """处理单个实验目录（如 10ue_withDID_1）"""
    total_cpu, total_mem, valid_components = 0.0, 0.0, 0
    
    for comp in COMPONENTS:
        csv_path = os.path.join(exp_dir, f"{comp}_usage_log.csv")
        if not os.path.exists(csv_path):
            continue
            
        try:
            df = pd.read_csv(csv_path)
            if df.empty:
                continue

            # 特殊处理 p3Chain
            if comp == 'p3Chain':
                if len(df) >= 6:
                    cpu = df.iloc[5]['Average CPU%']
                    mem = df.iloc[5]['Average MEM(MB)']
                else:
                    print(f"[WARN] {csv_path} 行数不足 ({len(df)} < 6)")
                    continue
            else:
                cpu = df['Average CPU%'].mean()
                mem = df['Average MEM(MB)'].mean()

            total_cpu += cpu
            total_mem += mem
            valid_components += 1
            
        except Exception as e:
            print(f"[ERROR] 处理文件 {csv_path} 失败: {str(e)}")
    
    # base_port = 8081
    # for port_offset in range(ue_count):
    #     port = base_port + port_offset
    #     csv_path = os.path.join(exp_dir, f"{port}_usage_log.csv")
    #     if not os.path.exists(csv_path):
    #         print(f"[WARN] UE端口文件{csv_path} 不存在")

        
        
    #     try: 
    #         df = pd.read_csv(csv_path)
    #         if df.empty:
    #             continue
    #         cpu = df['Average CPU%'].mean()
    #         mem = df['Average MEM(MB)'].mean()            
    #         total_cpu += cpu
    #         total_mem += mem
            
    #     except Exception as e:
    #         print(f"[ERROR] 处理文件 {csv_path} 失败: {str(e)}")
    
    return total_cpu, total_mem

def main():
    # 数据结构: {ue_count: {'cpu': [values], 'mem': [values]}}
    aggregated_data = defaultdict(lambda: {'cpu': [], 'mem': []})
    
    # 遍历所有实验目录
    for dir_name in os.listdir(BASE_DIR):
        dir_path = os.path.join(BASE_DIR, dir_name)
        if not os.path.isdir(dir_path):
            continue
        
        # 匹配目录名
        match = DIR_PATTERN.match(dir_name)
        if not match:
            print(f"[SKIP] 忽略无效目录: {dir_name}")
            continue
        
        ue_count = int(match.group(1))
        exp_id = int(match.group(2))
        
        # 处理单个实验
        cpu, mem = process_single_experiment(dir_path)
        aggregated_data[ue_count]['cpu'].append(cpu)
        aggregated_data[ue_count]['mem'].append(mem)
        print(f"[OK] 已处理 {dir_name}: CPU={cpu:.2f}%, MEM={mem:.2f}MB")

    # 生成最终结果
    results = []
    for ue in sorted(aggregated_data.keys()):
        cpu_list = aggregated_data[ue]['cpu']
        mem_list = aggregated_data[ue]['mem']
        
        avg_cpu = sum(cpu_list) / len(cpu_list)
        avg_mem = sum(mem_list) / len(mem_list)
        
        results.append({
            'UE count': ue,
            'Overall CPU%': round(avg_cpu, 2),
            'Overall MEM(MB)': round(avg_mem, 2)
        })
    
    # 保存结果
    pd.DataFrame(results).to_csv(OUTPUT_FILE, index=False)
    print(f"\n[SUCCESS] 结果已保存到 {os.path.abspath(OUTPUT_FILE)}")

if __name__ == "__main__":
    main()

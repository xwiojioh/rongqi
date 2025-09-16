import os
import re
from datetime import datetime
import csv
import subprocess

# 基本路径设置
base_path_ue = '/home/dmt/multiple_UEs/'
base_path_p3Chain = '/home/dmt/Unique-Decentralized-Identifiers-Experiments/Local_LargeScale_Experiment/Lee-P3chainforOai-main/dper/client/auto/dper_dper4'

#当前ue的数量
count = 5

# 正则表达式用于匹配时间
time_pattern_ue = r'UE启动的时间: (\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\.\d{6})'
time_pattern_p3Chain = r'(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\.\d{6,9})'


# 存储时间的列表
times = []

# 创建timelogsaggregate.csv的文件
output_file_1 = "timelogsaggreaget_oai.csv"

with open(output_file_1, mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['activat time','oai success time'])

output_file_2 = "timelogsaggreaget_blockchain.csv"

with open(output_file_2, mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['blockchain success time'])



# # 遍历所有相关的目录
# for i in range(1, count + 1):
#     dir_path = os.path.join(base_path_ue, f'openairinterface5g_copy_{i}','cmake_targets','ran_build','build')
#     print(dir_path)
#     log_file_path = os.path.join(dir_path, 'timelogs.txt')
    
#     # 检查文件是否存在
#     if os.path.exists(log_file_path):
#         with open(log_file_path, 'r') as file:
#             # for line in file:
#                 first_line = file.readline()
#                 # match = re.search(time_pattern, line)
#                 match = re.search(time_pattern_ue, first_line)
#                 if match:
#                     # 提取时间并转换为 datetime 对象
#                     time = datetime.strptime(match.group(1), '%Y-%m-%d %H:%M:%S.%f')
#                     print(time)
#                     times.append(time)

# # 改成单个执行文件后，用这个方法

# dir_path = os.path.join(base_path_ue, 'compiled_binaries_withDID')
# print(dir_path)
# log_file_path = os.path.join(dir_path, 'timelogs.txt')

# # 检查文件是否存在
# if os.path.exists(log_file_path):
#     with open(log_file_path, 'r') as file:
#         # for line in file:
#             first_line = file.readline()
#             # match = re.search(time_pattern, line)
#             match = re.search(time_pattern_ue, first_line)
#             if match:
#                 # 提取时间并转换为 datetime 对象
#                 time = datetime.strptime(match.group(1), '%Y-%m-%d %H:%M:%S.%f')
#                 print(time)
#                 times.append(time)

# 提取UE的时间
try:
    docker_command = 'docker exec -it ueransim cat timelogs.txt'
    result = subprocess.run(docker_command, shell = True, check = True, stdout = subprocess.PIPE, text=True)
    match = re.search(time_pattern_ue, result.stdout)
    if match: 
        # 提取时间并转换为 datetime 对象
        time = datetime.strptime(match.group(1), '%Y-%m-%d %H:%M:%S.%f')
        print(time)
        times.append(time)
    else: 
        oai_time = None
except subprocess.CalledProcessError as e:
    print("failed to get time from docker:", e)
    oai_time = None


# 提取p3-chain的时间
time_pattern = r'pdu会话完成时间: (\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\.\d{6})'

try:
    docker_command = 'docker exec -it oai-smf cat timelogs.txt'
    result = subprocess.run(docker_command, shell = True, check = True, stdout = subprocess.PIPE, text=True)
    match = re.search(time_pattern, result.stdout)
    if match: 
        oai_time = datetime.strptime(match.group(1), '%Y-%m-%d %H:%M:%S.%f')
        print("OAI Time:", oai_time)
    else: 
        oai_time = None
except subprocess.CalledProcessError as e:
    print("failed to get time from docker:", e)
    oai_time = None


dir_path = os.path.join(base_path_p3Chain)
print(dir_path)
log_file_path = os.path.join(dir_path, 'timelogs.txt')
    
# # 检查文件是否存在
# if os.path.exists(log_file_path):
#     with open(log_file_path, 'r') as file:
#         # for line in file:
#         first_line = file.readline()
#         # match = re.search(time_pattern, line)
#         match = re.search(time_pattern_p3Chain, first_line)
#         if match:
#                 # 提取时间并转换为 datetime 对象
#                 # print("p3Chain matching string:", match.group(1))
#                 blockchain_time = datetime.strptime(match.group(1), '%Y-%m-%d %H:%M:%S.%f')
#                 print("blockchain success time:", blockchain_time)

blockchain_times = []
if os.path.exists(log_file_path):
    with open(log_file_path, 'r') as file:
        for line in file:
            match = re.search(time_pattern_p3Chain, line)
            if match:
                dt_str = match.group(1)
                # 只保留小数点后6位
                if len(dt_str.split('.')[-1]) > 6:
                    dt_str = dt_str[:-3]
                blockchain_time = datetime.strptime(dt_str, '%Y-%m-%d %H:%M:%S.%f')
                blockchain_times.append(blockchain_time)
                print("blockchain success time:", blockchain_time)



# 找出最早的时间
if times:
    earliest_time = min(times)
    print(f"The earliest time is: {earliest_time}")
    with open(output_file_1, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([earliest_time, oai_time])
else:
    print("No valid times found in the files.")

# if times:
#     earliest_time = min(times)
#     print(f"The earliest time is: {earliest_time}")
#     # 格式化所有区块链时间为字符串，用分号连接
#     blockchain_times_str = ';'.join([dt.strftime('%Y-%m-%d %H:%M:%S.%f') for dt in blockchain_times])
#     with open(output_file, mode='a', newline='') as file:
#         writer = csv.writer(file)
#         writer.writerow([earliest_time, oai_time, blockchain_times_str])
# else:
#     print("No valid times found in the files.")


with open(output_file_2, mode='w', newline='') as file:
    writer = csv.writer(file)
    # writer.writerow(['activat time', 'oai success time', 'blockchain success time'])
    for b_time in blockchain_times:
        writer.writerow([b_time.strftime('%Y-%m-%d %H:%M:%S.%f')])
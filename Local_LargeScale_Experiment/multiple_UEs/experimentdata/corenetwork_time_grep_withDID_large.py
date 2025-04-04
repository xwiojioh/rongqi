# corenetwork_time_grep_withDID.py
# 修复版：合并同数量 UE 的所有数据后计算平均值

import os
import pandas as pd
import csv

# DIR_PATTERN = re.compile(r'^(\d+)ue_withDID_(\d+)$')  # 匹配形如 10ue_withDID_1

def aggregate_time_data():
    """聚合逻辑：按 UE 数量合并所有数据后计算平均"""
    base_path = os.path.expanduser('~/multiple_UEs/experimentdata/withDID/large_experiment')
    # subdirs = [d for d in os.listdir(base_path) 
    #            if os.path.isdir(os.path.join(base_path, d)) and d.endswith('ue_withDID')]
    subdirs = os.listdir(base_path) 
    
    # 按 UE 数量分组存储原始时间差数据
    data_groups = {}  # 结构: { count: { 'pdu': [时间列表], 'blockchain': [时间列表] } }

    for subdir in subdirs:
        subdir_path = os.path.join(base_path, subdir)
        file_path = os.path.join(subdir_path, 'timelogsaggreaget.csv')
        
        if not os.path.exists(file_path):
            print(f"跳过缺失文件: {file_path}")
            continue
        
        try:
            df = pd.read_csv(file_path)
            count = int(subdir.split('ue_withDID')[0])  # 提取 UE 数量
            
            # 转换时间列为 datetime 并计算所有行的时间差
            ue_activate = pd.to_datetime(df['activat time'])
            pdu_diff = (pd.to_datetime(df['oai success time']) - ue_activate).dt.total_seconds()
            blockchain_diff = (pd.to_datetime(df['blockchain success time']) - ue_activate).dt.total_seconds()
            
            # 将数据存入对应分组
            if count not in data_groups:
                data_groups[count] = {
                    'pdu': [],
                    'blockchain': []
                }
            data_groups[count]['pdu'].extend(pdu_diff.tolist())
            data_groups[count]['blockchain'].extend(blockchain_diff.tolist())
            
        except Exception as e:
            print(f"处理 {file_path} 出错: {str(e)}")
            continue
    
    # 计算每个 UE 数量的全局平均值
    aggregated_data = []
    for count in sorted(data_groups.keys()):
        pdu_avg = round(
            sum(data_groups[count]['pdu']) / len(data_groups[count]['pdu']), 
            2
        )
        blockchain_avg = round(
            sum(data_groups[count]['blockchain']) / len(data_groups[count]['blockchain']), 
            2
        )
        pdu_avg_perUE = pdu_avg / count

        aggregated_data.append((count, pdu_avg, pdu_avg_perUE, blockchain_avg))
    
    # 保存结果
    output_file = "scenario1_timecost_time_withDID_large.csv"
    with open(output_file, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['UE count', 'Avg PDU Time (s)','Avg PDU Time per UE (s)', 'Avg Blockchain Time (s)'])
        writer.writerows(aggregated_data)
    
    print(f"聚合数据已保存至 {output_file}")
    return output_file

if __name__ == "__main__":
    aggregate_time_data()

# This .py is for aggregate the cost of corenetwork function

import os
import pandas as pd
import csv

# aggregate the core-network cost by count of ue

base_path = os.path.expanduser('~/multiple_UEs/experimentdata/withDID')

# Automatically detect subdirectories that match the pattern '*ue_withDID'
subdirectories = [d for d in os.listdir(base_path) if os.path.isdir(os.path.join(base_path, d)) and d.endswith('ue_withDID')]
count = 0 #the count of UE


aggregated_data = []


# with open(output_file, mode = 'w', newline = '') as file:
#     writer = csv.writer(file)ddd
#     writer.writerow(['UE count', 'Overall CPU%', 'Overall MEM(MB)'])

# Iterate through each subdirectory
for subdir in subdirectories:
    subdir_path = os.path.join(base_path, subdir)
    # total_mem = 0
    # total_cpu = 0
    
    # abstract the core-network_usage_log.csv
    file_path = os.path.join(subdir_path, f'timelogsaggreaget.csv')
    df = pd.read_csv(file_path)
        
        # Check if the file exists
    if os.path.exists(file_path):
            # Read the CSV file
            ue_activate_time = pd.to_datetime(df['activat time'][0])
            pdu_success_time = pd.to_datetime(df['oai success time'][0])
            blockchain_success_time = pd.to_datetime(df['blockchain success time'][0])

            pdu_success_time_cost = (pdu_success_time - ue_activate_time).total_seconds() 
            blockchain_success_time_cost = (blockchain_success_time - ue_activate_time).total_seconds()

            count = int(subdir.split('ue_withDID')[0])

            aggregated_data.append((count, ue_activate_time, pdu_success_time, blockchain_success_time, pdu_success_time_cost, blockchain_success_time_cost))

            print(f"{subdir_path}")
    
    # with open(output_file, mode = 'a', newline = '') as file:
    #     writer = csv.writer(file)
    #     writer.writerow([count, total_cpu, total_mem])

#  sort the data by count
aggregated_data.sort()

output_file = "scenario1_timecost_time_withDID.csv"

with open(output_file, mode = 'w', newline = '') as file:
        writer = csv.writer(file)
        writer.writerow(['UE count', 'ue_activate_time', 'pdu_success_time','blockchain_success_time','pdu_success_time_cost', 'blockchain_success_time_cost'])
        for data in aggregated_data:
            writer.writerow(data)

 
print(f'Aggregated usage log saved to {output_file}')

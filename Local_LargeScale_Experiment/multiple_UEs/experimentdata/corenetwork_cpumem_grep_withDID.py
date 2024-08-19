# This .py is for aggregate the cost of corenetwork function

import os
import pandas as pd
import csv

# Define the path to the directory containing the subdirectories
base_path = os.path.expanduser('~/multiple_UEs/experimentdata/withDID')

# Automatically detect subdirectories that match the pattern '*ue_withDID'
subdirectories = [d for d in os.listdir(base_path) if os.path.isdir(os.path.join(base_path, d)) and d.endswith('ue_withDID')]

# List of core network components
core_network_components = ['oai-amf', 'oai-ausf', 'oai-ext-dn', 'oai-nrf', 'oai-smf', 'oai-udm', 'oai-udr', 'oai-upf', 'mysql','p3Chain']



# Iterate through each subdirectory
for subdir in subdirectories:
    subdir_path = os.path.join(base_path, subdir)
    
    # Initialize variables to store aggregated CPU and memory usage
    total_cpu = 0
    total_mem = 0
    count = 0
    
    # Iterate through each core network component's CSV file
    for component in core_network_components:
        file_path = os.path.join(subdir_path, f'{component}_usage_log.csv')
        
        # Check if the file exists
        if os.path.exists(file_path):
            # Read the CSV file
            df = pd.read_csv(file_path)
            if (component == 'p3Chain'):
                    if len(df) > 2:
                        # Extract the third row's CPU and memory usage
                        total_cpu += df.iloc[2]['Average CPU%']
                        total_mem += df.iloc[2]['Average MEM(MB)']
                        count += 1
                    else:
                        print(f'File {file_path} does not have enough rows. Skipping this file.')
            else:

                
                # Aggregate the CPU and memory usage
                total_cpu += df['Average CPU%'].mean()
                total_mem += df['Average MEM(MB)'].mean()
                count += 1
    
    # Calculate the average CPU and memory usage across all core network components
    if count > 0:
        avg_cpu = total_cpu
        avg_mem = total_mem
    else:
        avg_cpu = 0
        avg_mem = 0
    
    # Create a DataFrame to store the results
    result_df = pd.DataFrame({'Overall CPU%': [avg_cpu], 'Overall MEM(MB)': [avg_mem]})
    
    # Save the results to a new CSV file
    output_file_path = os.path.join(subdir_path, 'core-network_usage_log.csv')
    result_df.to_csv(output_file_path, index=False)

  
    print(f'Aggregated usage log saved to {output_file_path}')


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
    file_path = os.path.join(subdir_path, f'core-network_usage_log.csv')
    df = pd.read_csv(file_path)
        
        # Check if the file exists
    if os.path.exists(file_path):
            # Read the CSV file
            total_cpu = df['Overall CPU%'].mean()
            total_mem = df['Overall MEM(MB)'].mean()

            count = int(subdir.split('ue_withDID')[0])

            aggregated_data.append((count, total_cpu, total_mem))

            print(f"{subdir_path}")
    
    # with open(output_file, mode = 'a', newline = '') as file:
    #     writer = csv.writer(file)
    #     writer.writerow([count, total_cpu, total_mem])

#  sort the data by count
aggregated_data.sort()

output_file = "core-network_cpu_mem_withDID.csv"

with open(output_file, mode = 'w', newline = '') as file:
        writer = csv.writer(file)
        writer.writerow(['UE count', 'Overall CPU%', 'Overall MEM(MB)'])
        for data in aggregated_data:
            writer.writerow(data)

 
print(f'Aggregated usage log saved to {output_file_path}')

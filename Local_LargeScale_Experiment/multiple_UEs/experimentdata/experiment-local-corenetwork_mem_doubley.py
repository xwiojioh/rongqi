import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.pyplot import MultipleLocator
import psutil




####
#Double Y 
####

# Get the system total memory in MB
system_total_memory = psutil.virtual_memory().total / (1024 * 1024)  # Convert from bytes to MB

# Define the file paths
file_with_did = '~/multiple_UEs/experimentdata/core-network_cpu_mem_withDID.csv'
file_without_did = '~/multiple_UEs/experimentdata/core-network_cpu_mem_withoutDID.csv'

# Read the CSV files
df_with_did = pd.read_csv(file_with_did)
df_without_did = pd.read_csv(file_without_did)

# Extract the relevant data
x_with_did = df_with_did['UE count']
y_with_did_mem = df_with_did['Overall MEM(MB)']
x_without_did = df_without_did['UE count']
y_without_did_mem = df_without_did['Overall MEM(MB)']

# Set font to avoid Chinese characters display issue
plt.rcParams['font.sans-serif'] = ['WenQuanYi Zen Hei']
plt.rcParams['axes.unicode_minus'] = False

## 绘制内存比例曲线
fig, ax1 = plt.subplots(figsize=(10, 6))

color = 'tab:blue'
ax1.set_xlabel('UE Count')
ax1.set_ylabel('MEM(MB) with U-DID', color=color)
ax1.plot(x_with_did, y_with_did_mem, '*--', color=color, label='MEM(MB) cost of core-network with U-DID')
ax1.tick_params(axis='y', labelcolor=color)

# 创建第二个y轴，共享x轴
ax2 = ax1.twinx()  
color = 'tab:orange'
ax2.set_ylabel('MEM(MB) without U-DID', color=color)  
ax2.plot(x_without_did, y_without_did_mem, '*-', color=color, label='MEM(MB) cost of core-network without U-DID')
ax2.tick_params(axis='y', labelcolor=color)

# 添加图例
fig.tight_layout()  
ax1.legend(loc='upper left')
ax2.legend(loc='upper right')




plt.show()
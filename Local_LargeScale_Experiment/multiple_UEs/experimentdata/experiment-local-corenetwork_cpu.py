import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.pyplot import MultipleLocator
import psutil


#######
#core network cpu cost
#######

# Define the file paths
file_with_did = '~/multiple_UEs/experimentdata/core-network_cpu_mem_withDID.csv'
file_without_did = '~/multiple_UEs/experimentdata/core-network_cpu_mem_withoutDID.csv'

# Read the CSV files
df_with_did = pd.read_csv(file_with_did)
df_without_did = pd.read_csv(file_without_did)

# Extract the relevant data
x = df_with_did['UE count']
y_with_did_cpu = df_with_did['Overall CPU%']
y_without_did_cpu = df_without_did['Overall CPU%']

plt.rcParams['font.sans-serif'] = ['SimHei']  # 设置中文字体
plt.rcParams['axes.unicode_minus'] = False    # 解决坐标轴负号问题

## 绘制 PDU 成功时间曲线
plt.figure(figsize=(10, 6))
# 绘制折线图
plt.plot(x, y_with_did_cpu, 'b*', color='cornflowerblue', linewidth=1, linestyle='--', label='CPU% cost of core-network with U-DID')
plt.plot(x, y_without_did_cpu, 'b*', color='orange', linewidth=1, linestyle='-', label='CPU% cost of core-network without U-DID')
plt.legend(loc='best')

# 设置坐标轴刻度
y_major_locator = MultipleLocator(5)
x_major_locator = MultipleLocator(1)

ax = plt.gca()
ax.xaxis.set_major_locator(x_major_locator)
ax.yaxis.set_major_locator(y_major_locator)

plt.ylabel('CPU%')
plt.xlabel('UE Count')

ax.set_xlim(min(x.min(), x.min()), max(x.max(), x.max()))
ax.set_ylim(min(y_with_did_cpu.min(), y_without_did_cpu.min()) -10, max(y_with_did_cpu.max(), y_without_did_cpu.max()) +10)

plt.show()
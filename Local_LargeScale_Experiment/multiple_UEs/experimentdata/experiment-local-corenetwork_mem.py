import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.pyplot import MultipleLocator
import psutil


# #######
# #core network mem cost
# #######


# # Define the file paths
# file_with_did = '~/multiple_UEs/experimentdata/core-network_cpu_mem_withDID.csv'
# file_without_did = '~/multiple_UEs/experimentdata/core-network_cpu_mem_withoutDID.csv'

# # Read the CSV files
# df_with_did = pd.read_csv(file_with_did)
# df_without_did = pd.read_csv(file_without_did)

# # system_total_memory = psutil.virtual_memory().total / (1024 * 1024)  # Convert from bytes to MB

# # Extract the relevant data
# x = df_with_did['UE count']
# y_with_did_mem = df_with_did['Overall MEM(MB)'] 
# y_without_did_mem = df_without_did['Overall MEM(MB)'] 

# plt.rcParams['font.sans-serif'] = ['SimHei']  # 设置中文字体
# plt.rcParams['axes.unicode_minus'] = False    # 解决坐标轴负号问题

# ## 绘制 PDU 成功时间曲线
# plt.figure(figsize=(10, 6))
# # 绘制折线图
# plt.plot(x, y_with_did_mem, 'b*', color='cornflowerblue', linewidth=1, linestyle='--', label='MEM(MB) cost of core-network with U-DID')
# plt.plot(x, y_without_did_mem, 'b*', color='orange', linewidth=1, linestyle='-', label='MEM(MB) cost of core-network without U-DID')
# # plt.legend(loc='best')

# # 设置坐标轴刻度
# y_major_locator = MultipleLocator(10)
# x_major_locator = MultipleLocator(1)

# ax = plt.gca()
# ax.xaxis.set_major_locator(x_major_locator)
# ax.yaxis.set_major_locator(y_major_locator)

# ax.set_xlim(min(x.min(), x.min()) - 1, max(x.max(), x.max()) + 1)
# ax.set_ylim(min(y_with_did_mem.min(), y_without_did_mem.min()) - 50, max(y_with_did_mem.max(), y_without_did_mem.max()) + 50)

# plt.ylabel('MEM(MB)')
# plt.xlabel('UE Count')




# Define the file paths
file_with_did = '~/multiple_UEs/experimentdata/core-network_cpu_mem_withDID.csv'
file_without_did = '~/multiple_UEs/experimentdata/core-network_cpu_mem_withoutDID.csv'

# Read the CSV files
df_with_did = pd.read_csv(file_with_did)
df_without_did = pd.read_csv(file_without_did)

system_total_memory = psutil.virtual_memory().total / (1024 * 1024)  # Convert from bytes to MB

# Extract the relevant data
x = df_with_did['UE count']
y_with_did_mem_per = 100 * df_with_did['Overall MEM(MB)'] /system_total_memory
y_without_did_mem_per =100 * df_without_did['Overall MEM(MB)'] /system_total_memory

plt.rcParams['font.sans-serif'] = ['SimHei']  # 设置中文字体
plt.rcParams['axes.unicode_minus'] = False    # 解决坐标轴负号问题

## 绘制 PDU 成功时间曲线
plt.figure(figsize=(10, 6))
# 绘制折线图
plt.plot(x, y_with_did_mem_per, 'b*', color='cornflowerblue', linewidth=1, linestyle='--', label='MEM(%) cost of core-network with U-DID')
plt.plot(x, y_without_did_mem_per, 'b*', color='orange', linewidth=1, linestyle='-', label='MEM(%) cost of core-network without U-DID')
plt.legend(loc='best')

# 设置坐标轴刻度
y_major_locator = MultipleLocator(1)
x_major_locator = MultipleLocator(1)


ax = plt.gca()
ax.xaxis.set_major_locator(x_major_locator)
ax.yaxis.set_major_locator(y_major_locator)



ax.set_xlim(min(x.min(), x.min()), max(x.max(), x.max()))
ax.set_ylim(min(0, y_without_did_mem_per.min()) , max(y_with_did_mem_per.max(), y_without_did_mem_per.max()) +10)

plt.ylabel('MEM%')
plt.xlabel('UE Count')





plt.show()
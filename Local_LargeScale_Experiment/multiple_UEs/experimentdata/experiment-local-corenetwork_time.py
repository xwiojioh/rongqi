import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.pyplot import MultipleLocator
import psutil

# Define the file paths
file_with_did = '~/multiple_UEs/experimentdata/scenario1_timecost_time_withDID.csv'
file_without_did = '~/multiple_UEs/experimentdata/scenario1_timecost_time_withoutDID.csv'

# Read the CSV files
df_with_did = pd.read_csv(file_with_did)
df_without_did = pd.read_csv(file_without_did)

# Extract the relevant data
x = df_with_did['UE count']
y_with_did_pdu = df_with_did['pdu_success_time_cost']
y_without_did_pdu = df_without_did['pdu_success_time_cost']

plt.rcParams['font.sans-serif'] = ['SimHei']  # 设置中文字体
plt.rcParams['axes.unicode_minus'] = False    # 解决坐标轴负号问题

## 绘制 PDU 成功时间曲线
plt.figure(figsize=(10, 6))
# 绘制折线图
plt.plot(x, y_with_did_pdu, 'b*', color='cornflowerblue', linewidth=1, linestyle='--', label='PDU Success Time with U-DID')
plt.plot(x, y_without_did_pdu, 'b*', color='orange', linewidth=1, linestyle='-', label='PDU Success Time without U-DID')
plt.legend(loc='best')

# 设置坐标轴刻度
y_major_locator = MultipleLocator(50)
x_major_locator = MultipleLocator(1)

ax = plt.gca()
ax.xaxis.set_major_locator(x_major_locator)
ax.yaxis.set_major_locator(y_major_locator)

ax.set_xlim(min(x.min(), x.min()), max(x.max(), x.max()))
ax.set_ylim(min(0, y_without_did_pdu.min()), max(y_with_did_pdu.max(), y_without_did_pdu.max())+100)

plt.ylabel('PDU Success Time Cost (seconds)')
plt.xlabel('UE Count')

plt.show()
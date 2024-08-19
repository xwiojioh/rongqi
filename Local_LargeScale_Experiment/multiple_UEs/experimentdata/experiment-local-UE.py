import sys
sys.path.append('D:\python\Lib\site-packages')
import pandas as pd                           # 导入pandas模块
import matplotlib.pyplot as plt               # 导入matplotlib模块
from matplotlib.pyplot import MultipleLocator


df_sheet1 = pd.read_excel('E:\\需更新221129\\DID\\大规模测试\\本地测试\\UE with DID vs without DID.xlsx',sheet_name='vscpu')         # 从指定工作簿中获取数据
df_sheet2 = pd.read_excel('E:\\需更新221129\\DID\\大规模测试\\本地测试\\UE with DID vs without DID.xlsx',sheet_name='vsmem')         # 从指定工作簿中获取数据
df_sheet3 = pd.read_excel('E:\\需更新221129\\DID\\大规模测试\\本地测试\\UE with DID vs without DID.xlsx',sheet_name='uecpu')         # 从指定工作簿中获取数据

plt.rcParams['font.sans-serif'] = ['SimHei']  # 为图表的中文文本设置默认字体，以避免中文显示乱码问题
plt.rcParams['axes.unicode_minus'] = False    # 解决坐标值为复数时无法显示负号的问题

x = df_sheet1['account']

y_cpu = df_sheet1['ue']
y_cpu_did=df_sheet1['ue with didserver']
# y_did_mem = df_sheet1['MEM%']



# df_sheet4 = pd.read_excel('E:\\需更新221129\\DID\\大规模测试\\本地测试\\without_DID_5ue_core_network_sum.xlsx',sheet_name='smf')         # 从指定工作簿中获取数据
# df_sheet5 = pd.read_excel('E:\\需更新221129\\DID\\大规模测试\\本地测试\\without_DID_5ue_core_network_sum.xlsx',sheet_name='amf')         # 从指定工作簿中获取数据





## 绘制cpu曲线
plt.figure(figsize=(10, 6))
# 绘制折线图
plt.plot(x, y_cpu_did, 'b*', color = 'cornflowerblue', linewidth = 1, linestyle = '--', label='UE with U-DID')
plt.plot(x, y_cpu, 'b*', color = 'orange', linewidth = 1, linestyle = '--', label='UE')
# plt.plot(x, y_did_amf_cpu, 'b*', color = 'blue', linewidth = 1, linestyle = '--', label='oai-amf with U-DID')
# plt.plot(x, y_p3Chain_cpu, 'b*', color = 'navy', linewidth = 1, linestyle = '--', label='p3Chain-bcf')
# plt.plot(x, y_smf_cpu, 'b*', color = 'orange', linewidth = 1, linestyle = '-', label='oai-smf')
# plt.plot(x, y_amf_cpu, 'b*', color = 'gold', linewidth = 1, linestyle = '-', label='oai-amf')
plt.legend(loc='best')

y_major_locator = MultipleLocator(10)
x_major_locator = MultipleLocator(1)

ax = plt.gca()
ax.xaxis.set_major_locator(x_major_locator)
ax.yaxis.set_major_locator(y_major_locator)

plt.ylabel('CPU%')
plt.xlabel('UE')

# plt.show()

y_mem = df_sheet2['ue']
y_mem_did = df_sheet2['ue with didserver']
## 绘制cpu曲线
plt.figure(figsize=(10, 6))
# 绘制折线图
plt.plot(x, y_mem_did, 'b*', color = 'cornflowerblue', linewidth = 1, linestyle = '--', label='UE with U-DID')
plt.plot(x, y_mem, 'b*', color = 'orange', linewidth = 1, linestyle = '--', label='UE')
# plt.plot(x, y_did_amf_mem, 'b*', color = 'blue', linewidth = 1, linestyle = '--', label='oai-amf with U-DID')
# plt.plot(x, y_p3Chain_mem, 'b*', color = 'navy', linewidth = 1, linestyle = '--', label='p3Chain-bcf')
# plt.plot(x, y_smf_mem, 'b*', color = 'orange', linewidth = 1, linestyle = '-', label='oai-smf')
# plt.plot(x, y_amf_mem, 'b*', color = 'gold', linewidth = 1, linestyle = '-', label='oai-amf')
plt.legend(loc='best')

y_major_locator = MultipleLocator(1)
x_major_locator = MultipleLocator(1)

ax = plt.gca()
ax.xaxis.set_major_locator(x_major_locator)
ax.yaxis.set_major_locator(y_major_locator)

plt.ylabel('MEM%')
plt.xlabel('UE')

plt.show()







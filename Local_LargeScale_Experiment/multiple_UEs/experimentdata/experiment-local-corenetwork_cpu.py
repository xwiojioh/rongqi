# import pandas as pd
# import matplotlib.pyplot as plt
# from matplotlib.pyplot import MultipleLocator
# import psutil


# #######
# #core network cpu cost
# #######

# # Define the file paths
# file_with_did = '~/multiple_UEs/experimentdata/core-network_cpu_mem_withDID.csv'
# file_without_did = '~/multiple_UEs/experimentdata/core-network_cpu_mem_withoutDID.csv'

# # Read the CSV files
# df_with_did = pd.read_csv(file_with_did)
# df_without_did = pd.read_csv(file_without_did)

# # Extract the relevant data
# x = df_with_did['UE count']
# y_with_did_cpu = df_with_did['Overall CPU%']
# y_without_did_cpu = df_without_did['Overall CPU%']

# plt.rcParams['font.sans-serif'] = ['SimHei']  # 设置中文字体
# plt.rcParams['axes.unicode_minus'] = False    # 解决坐标轴负号问题

# ## 绘制 PDU 成功时间曲线
# plt.figure(figsize=(10, 6))
# # 绘制折线图
# plt.plot(x, y_with_did_cpu, 'b*', color='cornflowerblue', linewidth=1, linestyle='--', label='CPU% cost of core-network with U-DID')
# plt.plot(x, y_without_did_cpu, 'b*', color='orange', linewidth=1, linestyle='-', label='CPU% cost of core-network without U-DID')
# plt.legend(loc='best')

# # 设置坐标轴刻度
# y_major_locator = MultipleLocator(5)
# x_major_locator = MultipleLocator(1)

# ax = plt.gca()
# ax.xaxis.set_major_locator(x_major_locator)
# ax.yaxis.set_major_locator(y_major_locator)

# plt.ylabel('CPU%')
# plt.xlabel('UE Count')

# ax.set_xlim(min(x.min(), x.min()), max(x.max(), x.max()))
# ax.set_ylim(min(y_with_did_cpu.min(), y_without_did_cpu.min()) -10, max(y_with_did_cpu.max(), y_without_did_cpu.max()) +10)

# plt.show()


# import pandas as pd
# import matplotlib.pyplot as plt
# from matplotlib.pyplot import MultipleLocator

# # 设置全局黑白风格
# plt.style.use('grayscale')
# plt.rcParams.update({
#     'font.size': 20,          # 全局基础字体
#     'axes.titlesize': 20,     # 标题字体
#     'axes.labelweight': 'bold',  # 坐标轴标签加粗
#     'axes.linewidth': 1.5,    # 坐标轴线宽
#     'lines.linewidth': 2,     # 曲线线宽
#     'lines.markersize': 10,   # 标记尺寸
#     'xtick.labelsize': 12,    # X轴刻度
#     'ytick.labelsize': 12,    # Y轴刻度
#     'legend.fontsize': 18,    # 图例字体
#     'figure.figsize': [10, 6] # 画布尺寸
# })

# # 定义文件路径（保持不变）
# file_with_did = '~/multiple_UEs/experimentdata/core-network_cpu_mem_withDID.csv'
# file_without_did = '~/multiple_UEs/experimentdata/core-network_cpu_mem_withoutDID.csv'

# # 读取数据（保持不变）
# df_with_did = pd.read_csv(file_with_did)
# df_without_did = pd.read_csv(file_without_did)

# # 提取数据（保持不变）
# x = df_with_did['UE count']
# y_with_did_cpu = df_with_did['Overall CPU%']
# y_without_did_cpu = df_without_did['Overall CPU%']

# # 创建图形对象
# fig, ax = plt.subplots()

# # 绘制曲线（修改样式部分）
# line_with_did = ax.plot(
#     x, 
#     y_with_did_cpu,
#     marker='s',       # 方块标记
#     linestyle='--',   # 虚线样式
#     fillstyle='none', # 空心标记
#     label='PDU Success Time With U-SSI'
# )

# line_without_did = ax.plot(
#     x,
#     y_without_did_cpu,
#     marker='o',       # 圆圈标记
#     linestyle='-',    # 实线样式
#     fillstyle='none', # 空心标记
#     label='PDU Success Time Without U-SSI'
# )

# # 坐标轴设置强化
# ax.set_xlabel('UE Count', labelpad=10)  # 增加标签间距
# ax.set_ylabel('CPU Utilization (%)', labelpad=10)
# ax.xaxis.set_major_locator(MultipleLocator(1))  # 保持原有刻度密度
# ax.yaxis.set_major_locator(MultipleLocator(5))

# # 添加辅助网格
# ax.grid(
#     True, 
#     which='major', 
#     linestyle=':', 
#     linewidth=0.8, 
#     alpha=0.8
# )

# # 增强图例显示
# legend = ax.legend(
#     frameon=True, 
#     framealpha=1,
#     edgecolor='black',
#     loc='upper left',
#     bbox_to_anchor=(0.02, 0.98)
# )

# # 优化坐标轴显示
# ax.spines['top'].set_visible(False)
# ax.spines['right'].set_visible(False)
# ax.spines['bottom'].set_linewidth(1.5)
# ax.spines['left'].set_linewidth(1.5)

# # 自动调整坐标范围（增加5%边距）
# ax.set_xlim(
#     left=x.min()-0.5,
#     right=x.max()+0.5
# )
# ax.set_ylim(
#     bottom=min(y_with_did_cpu.min(), y_without_did_cpu.min()) -10,
#     top=max(y_with_did_cpu.max(), y_without_did_cpu.max()) +10
# )

# # 保存高分辨率图像
# plt.savefig(
#     'cpu_comparison.pdf', 
#     dpi=300, 
#     bbox_inches='tight',
#     pad_inches=0.1
# )

# plt.show()

# def analyze_performance(with_data, without_data):
#     """计算CPU使用率的统计指标"""
#     # 计算差异增幅
#     difference = with_data - without_data
#     percent_increase = (difference / without_data) * 100
#     avg_percent = percent_increase.mean()
#     var_percent = percent_increase.var()
#     avg_increase = difference.mean()
#     var_increase = difference.var()
  
#     # 计算各组方差
#     var_with = with_data.var()
#     var_without = without_data.var()
  
#     # 格式化输出
#     print("\n" + "="*58)
#     print(f"{' 性能指标统计分析 ':^58}")
#     print("="*58)
#     print(f"| 绝对增幅统计（With - Without）       | 百分比增幅统计        |")
#     print("-"*58)
#     print(f"| 平均绝对增幅: {avg_increase:>7.2f}%          | 平均百分比增幅: {avg_percent:>7.2f}%  |")
#     print(f"| 绝对增幅方差: {var_increase:>7.2f}           | 百分比增幅方差: {var_percent:>7.2f}    |")
#     print("="*58)
#     print(f"独立数据方差统计:")
#     print(f"With U-SSI方差: {var_with:.2f} | Without U-SSI方差: {var_without:.2f}")
#     print("="*58 + "\n")
# # 在数据提取后调用分析函数
# analyze_performance(y_with_did_cpu, y_without_did_cpu)


import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.pyplot import MultipleLocator
import numpy as np

# ==================== 全局绘图参数设置 ==================== 
plt.style.use('grayscale')
plt.rcParams.update({
    'font.size': 24,             # 基础字号
    'axes.titlesize': 28,        # 图表标题
    'axes.labelsize': 26,        # 坐标轴标签
    'axes.labelweight': 'bold',  # 标签加粗
    'axes.linewidth': 2,         # 坐标轴线宽
    'lines.linewidth': 3,        # 曲线线宽
    'lines.markersize': 14,      # 标记尺寸
    'xtick.labelsize': 20,       # X轴刻度
    'ytick.labelsize': 20,       # Y轴刻度
    'legend.fontsize': 22,       # 图例字号
    'figure.figsize': [12, 8],  # 画布尺寸
    'font.family': 'serif'      # 学术字体
})

# ==================== 数据加载预处理 ==================== 
def load_processed_data():
    """数据加载与预处理"""
    # 定义文件路径
    file_with_did = '~/multiple_UEs/experimentdata/core-network_cpu_mem_withDID.csv'
    file_without_did = '~/multiple_UEs/experimentdata/core-network_cpu_mem_withoutDID.csv'

    # 读取数据并验证完整性
    df_with = pd.read_csv(file_with_did).interpolate()       # 线性插值处理缺失值
    df_without = pd.read_csv(file_without_did).dropna()     # 删除含缺失值记录
  
    # 数据对齐验证
    assert df_with['UE count'].equals(df_without['UE count']), "UE数量序列不匹配"
  
    return df_with, df_without

# ==================== 可视化模块 ==================== 
def visualize_cpu_comparison(df_with, df_without):
    """CPU对比可视化"""
    # 数据提取
    x = df_with['UE count']
    y_with = df_with['Overall CPU%']
    y_without = df_without['Overall CPU%']

    # 创建绘图对象
    fig, ax = plt.subplots()
  
    # 绘制双线对比
    line_with, = ax.plot(
        x, y_with,
        marker='D',         # 菱形标记
        linestyle='--',     # 虚线样式
        # markeredgewidth=2,  # 标记边缘线宽
        fillstyle='none', # 空心标记
        label='Core Network With U-SSI'
    )
  
    line_without, = ax.plot(
        x, y_without,
        marker='o',         # 圆形标记 
        linestyle='-',      # 实线样式
        # markeredgewidth=2,
        fillstyle='none', # 空心标记
        label='Core Network Without U-SSI'
    )

    # 坐标轴设置
    ax.set_xlabel('Number of UEs', labelpad=12)
    ax.set_ylabel('CPU Utilization (%)', labelpad=12)
    ax.xaxis.set_major_locator(MultipleLocator(1))   # 整数刻度
    ax.yaxis.set_major_locator(MultipleLocator(5))
  
    # 辅助网格增强
    ax.grid(
        which='major', 
        linestyle=(0, (5, 5)),  # 虚线样式
        linewidth=1.2,
        alpha=0.6
    )
  
    # 图例强化
    legend = ax.legend(
        handles=[line_with, line_without],
        frameon=True,
        framealpha=1,
        edgecolor='k',
        loc='upper left',
        bbox_to_anchor=(0.02, 0.98),
        handletextpad=0.3    # 图例项间距
    )
  
    # 坐标轴视觉优化
    for spine in ax.spines.values():
        spine.set_linewidth(2)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
  
    # 智能坐标范围
    ax.set_xlim(left=x.min()-0.3, right=x.max()+0.3)
    y_min = min(y_with.min(), y_without.min())
    y_max = max(y_with.max(), y_without.max())
    ax.set_ylim(bottom=np.floor(y_min/5)*5-5, top=np.ceil(y_max/5)*5+5)

    # 保存输出
    plt.savefig(
        'cpu_utilization_comparison.pdf',
        dpi=300,
        bbox_inches='tight',
        pad_inches=0.15
    )
    # plt.close()
    plt.show()

# ==================== 统计分析模块 ==================== 
def enhanced_performance_analysis(y_with, y_without):
    """增强型性能差异分析"""
    diff_abs = y_with - y_without
    diff_rel = (diff_abs / y_without) * 100
  
    stat_results = {
        'absolute': {
            'mean': np.mean(diff_abs),
            'std': np.std(diff_abs),
            'max': np.max(diff_abs),
            'min': np.min(diff_abs)
        },
        'relative': {
            'mean': np.mean(diff_rel),
            'std': np.std(diff_rel),
            'max': np.max(diff_rel),
            'min': np.min(diff_rel) 
        },
        'variance': {
            'with': np.var(y_with),
            'without': np.var(y_without)
        }
    }
  
    # 格式化输出
    print("\n" + "="*80)
    print(f"{' CPU Utilization Comparative Analysis ':=^80}")
    print("="*80)
    print(f"{'Metric':<25} | {'With U-SSI':^15} | {'Without U-SSI':^15} | {'Difference':^15}")
    print("-"*80)
    print(f"{'Mean Utilization (%)':<25} | {np.mean(y_with):>15.2f} | {np.mean(y_without):>15.2f} | {stat_results['absolute']['mean']:>15.2f}")
    print(f"{'Std Deviation (%)':<25} | {np.std(y_with):>15.2f} | {np.std(y_without):>15.2f} | {stat_results['absolute']['std']:>15.2f}")
    print(f"{'Max Utilization (%)':<25} | {np.max(y_with):>15.2f} | {np.max(y_without):>15.2f} | {stat_results['absolute']['max']:>15.2f}")
    print(f"{'Min Utilization (%)':<25} | {np.min(y_with):>15.2f} | {np.min(y_without):>15.2f} | {stat_results['absolute']['min']:>15.2f}")
    print("="*80)
    print(f"Relative Increase: Mean = {stat_results['relative']['mean']:.2f}%, Max = {stat_results['relative']['max']:.2f}%, Min = {stat_results['relative']['min']:.2f}%")
    print("="*80 + "\n")

# ==================== 主执行流程 ==================== 
if __name__ == "__main__":
    # 数据加载
    df_with, df_without = load_processed_data()
  
    # 可视化生成
    visualize_cpu_comparison(df_with, df_without)
  
    # 统计分析
    enhanced_performance_analysis(
        df_with['Overall CPU%'], 
        df_without['Overall CPU%']
    )
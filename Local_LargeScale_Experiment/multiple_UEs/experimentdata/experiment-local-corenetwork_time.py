# import pandas as pd
# import matplotlib.pyplot as plt
# from matplotlib.pyplot import MultipleLocator
# import psutil

# # Define the file paths
# file_with_did = '~/multiple_UEs/experimentdata/scenario1_timecost_time_withDID.csv'
# file_without_did = '~/multiple_UEs/experimentdata/scenario1_timecost_time_withoutDID.csv'

# # Read the CSV files
# df_with_did = pd.read_csv(file_with_did)
# df_without_did = pd.read_csv(file_without_did)

# # Extract the relevant data
# x = df_with_did['UE count']
# y_with_did_pdu = df_with_did['pdu_success_time_cost']
# y_without_did_pdu = df_without_did['pdu_success_time_cost']

# plt.rcParams['font.sans-serif'] = ['SimHei']  # 设置中文字体
# plt.rcParams['axes.unicode_minus'] = False    # 解决坐标轴负号问题

# ## 绘制 PDU 成功时间曲线
# plt.figure(figsize=(10, 6))
# # 绘制折线图
# plt.plot(x, y_with_did_pdu, 'b*', color='cornflowerblue', linewidth=1, linestyle='--', label='PDU Success Time with U-DID')
# plt.plot(x, y_without_did_pdu, 'b*', color='orange', linewidth=1, linestyle='-', label='PDU Success Time without U-DID')
# plt.legend(loc='best')

# # 设置坐标轴刻度
# y_major_locator = MultipleLocator(50)
# x_major_locator = MultipleLocator(1)

# ax = plt.gca()
# ax.xaxis.set_major_locator(x_major_locator)
# ax.yaxis.set_major_locator(y_major_locator)

# ax.set_xlim(min(x.min(), x.min()), max(x.max(), x.max()))
# ax.set_ylim(min(0, y_without_did_pdu.min()), max(y_with_did_pdu.max(), y_without_did_pdu.max())+100)

# plt.ylabel('PDU Success Time Cost (seconds)')
# plt.xlabel('UE Count')

# plt.show()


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

# ==================== 数据加载模块 ==================== 
def load_time_data():
    """加载时延测试数据"""
    df_with = pd.read_csv('~/multiple_UEs/experimentdata/scenario1_timecost_time_withDID.csv')
    df_without = pd.read_csv('~/multiple_UEs/experimentdata/scenario1_timecost_time_withoutDID.csv')
  
    # 数据对齐校验
    assert df_with['UE count'].equals(df_without['UE count']), "UE数量序列不一致"
  
    return df_with, df_without

# ==================== 可视化模块 ==================== 
def visualize_pdu_time(df_with, df_without):
    """PDU时延对比可视化"""
    fig, ax = plt.subplots()
  
    # 数据序列
    x = df_with['UE count']
    y_with = df_with['pdu_success_time_cost']
    y_without = df_without['pdu_success_time_cost']

    # 绘制对比曲线
    line_with, = ax.plot(
        x, y_with,
        marker='s',          # 方型标记
        markersize=12,
        # markeredgewidth=2,
        linestyle='-.',      # 点划线
        # color='#2E75B6',     # 微软蓝
        fillstyle='none', # 空心标记
        label='PDU Success Time With U-SSI'
    )
  
    line_without, = ax.plot(
        x, y_without,
        marker='o',          # 圆形标记
        markersize=12,
        # markeredgewidth=2,
        linestyle='-',       # 实线
        # color='#ED7D31',     # 橙色
        fillstyle='none', # 空心标记
        label='PDU Success Time Without U-SSI'
    )

    # 坐标轴设置
    ax.set_xlabel('Number of UEs', labelpad=15)
    ax.set_ylabel('PDU Session Setup Time (s)', labelpad=15)
    ax.xaxis.set_major_locator(MultipleLocator(1))
    ax.yaxis.set_major_locator(MultipleLocator(50))
  
    # 增强网格线
    ax.grid(
        which='major',
        linestyle=(0, (5, 5)),  # 虚线样式
        linewidth=1.2,
        alpha=0.6
    )
  
    # 智能坐标范围
    ax.set_xlim(x.min()-0.3, x.max()+0.3)
    y_min = min(y_with.min(), y_without.min())
    y_max = max(y_with.max(), y_without.max())
    # ax.set_ylim(y_min - 20, y_max + 50)
    ax.set_ylim(0, y_max + 200)


    # 图例设置
    legend = ax.legend(
        frameon=True,
        framealpha=1,
        edgecolor='k',
        loc='upper left',
        bbox_to_anchor=(0.02, 0.98)
    )

    # 边框优化
    for spine in ax.spines.values():
        spine.set_linewidth(2)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    # 保存输出
    plt.savefig(
        'pdu_time_comparison.pdf',
        dpi=300,
        bbox_inches='tight',
        pad_inches=0.15
    )
    plt.show()

# ==================== 统计分析模块 ==================== 
def analyze_time_performance(y_with, y_without):
    """时延性能统计分析"""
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
    print(f"{' PDU Session Setup Time Analysis ':=^80}")
    print("="*80)
    print(f"{'Metric':<25} | {'With U-SSI':^15} | {'Without U-SSI':^15} | {'Difference':^15}")
    print("-"*80)
    print(f"{'Mean Time (s)':<25} | {np.mean(y_with):>15.2f} | {np.mean(y_without):>15.2f} | {stat_results['absolute']['mean']:>15.2f}")
    print(f"{'Std Deviation (s)':<25} | {np.std(y_with):>15.2f} | {np.std(y_without):>15.2f} | {stat_results['absolute']['std']:>15.2f}")
    print(f"{'Max Time (s)':<25} | {np.max(y_with):>15.2f} | {np.max(y_without):>15.2f} | {stat_results['absolute']['max']:>15.2f}")
    print(f"{'Min Time (s)':<25} | {np.min(y_with):>15.2f} | {np.min(y_without):>15.2f} | {stat_results['absolute']['min']:>15.2f}")
    print("="*80)
    print(f"Relative Increase: Mean = {stat_results['relative']['mean']:.2f}%, Max = {stat_results['relative']['max']:.2f}%, Min = {stat_results['relative']['min']:.2f}%")
    print("="*80 + "\n")

# ==================== 主执行流程 ==================== 
if __name__ == "__main__":
    # 数据加载
    df_with, df_without = load_time_data()
  
    # 生成可视化
    visualize_pdu_time(df_with, df_without)
  
    # 执行性能分析
    analyze_time_performance(
        df_with['pdu_success_time_cost'],
        df_without['pdu_success_time_cost']
    )
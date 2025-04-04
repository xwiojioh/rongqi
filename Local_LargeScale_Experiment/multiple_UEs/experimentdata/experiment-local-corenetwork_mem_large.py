import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.pyplot import MultipleLocator
import numpy as np
import psutil 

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
    file_with_did = '~/multiple_UEs/experimentdata/core-network_cpu_mem_withDID_large.csv'
    file_without_did = '~/multiple_UEs/experimentdata/core-network_cpu_mem_withoutDID_large.csv'

    # 获取完整内存
    total_memory_mb = psutil.virtual_memory().total / (1024 ** 2)

    # 读取数据并验证完整性
    df_with = pd.read_csv(file_with_did).interpolate()       # 线性插值处理缺失值
    df_without = pd.read_csv(file_without_did).dropna()     # 删除含缺失值记录

    # 转换为%的内存
    df_with['Overall MEM(%)'] = (df_with['Overall MEM(MB)'] / total_memory_mb) * 100
    df_without['Overall MEM(%)'] = (df_without['Overall MEM(MB)'] / total_memory_mb) * 100
  
    # 数据对齐验证
    assert df_with['UE count'].equals(df_without['UE count']), "UE数量序列不匹配"
  
    return df_with, df_without

# ==================== 可视化模块 ==================== 
def visualize_cpu_comparison(df_with, df_without):
    """CPU对比可视化"""
    # 数据提取
    x = df_with['UE count']
    y_with = df_with['Overall MEM(%)']
    y_without = df_without['Overall MEM(%)']

    # 创建绘图对象
    fig, ax = plt.subplots()
  
    # 绘制双线对比
    line_with, = ax.plot(
        x, y_with,
        marker='D',         # 菱形标记
        linestyle='--',     # 虚线样式
        # markeredgewidth=2,  # 标记边缘线宽
        fillstyle='none', # 空心标记
        label='Core Network (With BC Function)'
    )
  
    line_without, = ax.plot(
        x, y_without,
        marker='o',         # 圆形标记 
        linestyle='-',      # 实线样式
        # markeredgewidth=2,
        fillstyle='none', # 空心标记
        label='Core Network (Original)'
    )

    # 坐标轴设置
    ax.set_xlabel('Number of UEs', labelpad=12)
    ax.set_ylabel('MEM Utilization (%)', labelpad=12)
    ax.xaxis.set_major_locator(MultipleLocator(10))   # 整数刻度
    ax.yaxis.set_major_locator(MultipleLocator(1))
  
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
    # ax.set_ylim(bottom=np.floor(y_min/5)*5-300, top=np.ceil(y_max/5)*5+300)
    ax.set_ylim(bottom=0, top=np.ceil(max(y_with.max(), y_without.max())/10)*10)

    # 保存输出
    plt.savefig(
        'mem_utilization_comparison_large.pdf',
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
    print(f"{' MEM Utilization Comparative Analysis ':=^80}")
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
        df_with['Overall MEM(MB)'], 
        df_without['Overall MEM(MB)']
    )
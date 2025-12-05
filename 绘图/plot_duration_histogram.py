import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import platform

# ----------------------
# 1. 设置字体
# ----------------------
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Arial', 'Helvetica', 'DejaVu Sans']

# ----------------------
# 2. 读取 CSV 文件
# ----------------------
filename = "did_request_30000.csv" 

try:
    df = pd.read_csv(filename)

    # ----------------------
    # 3. 数据处理
    # ----------------------
    start_time_col = next((c for c in df.columns if "开始时间" in str(c)), df.columns[1])
    duration_col = next((c for c in df.columns if "耗时" in str(c)), df.columns[4])
    
    start_time_ns = pd.to_numeric(df[start_time_col], errors='coerce')
    start_time_s = start_time_ns / 1e9
    x_data = start_time_s - start_time_s.min()

    original_latency_ms = pd.to_numeric(df[duration_col], errors='coerce')
    base_latency_ms = 0.2103503 * 1000 
    y_data = original_latency_ms + base_latency_ms
    
    mean_val = y_data.mean()
    p95_val = y_data.quantile(0.95)

    # ----------------------
    # 4. 绘制图表
    # ----------------------
    plt.figure(figsize=(15, 8))

    # 定义颜色
    color_dots = "#2E75B6"
    color_avg_line = "red"
    color_p95_line = "#00EE00" # 亮绿色

    # A. 绘制散点图
    plt.scatter(
        x_data, 
        y_data, 
        color=color_dots, 
        marker="*",   
        s=20,        
        alpha=0.6, 
        label="Poisson Driven Request"
    )

    # B. 添加两条线
    plt.axhline(
        y=mean_val, 
        color=color_avg_line, 
        linestyle='--', 
        linewidth=3, 
        label=f'Average: {mean_val:.2f}ms'
    )
    
    plt.axhline(
        y=p95_val, 
        color=color_p95_line, 
        linestyle='--', 
        linewidth=3, 
        label=f'95% Percentile: {p95_val:.2f}ms'
    )

    # ----------------------
    # 5. 添加箭头注释 (关键修改部分)
    # ----------------------
    
    # 【箭头1：红色 - 保持不变 - 从下往上指】
    plt.annotate(
        f'Average: {mean_val:.2f}ms', 
        xy=(60, mean_val),             # 箭头指向线
        xytext=(60, mean_val - 12),    # 文字在线下方
        arrowprops=dict(facecolor=color_avg_line, edgecolor=color_avg_line, width=3, headwidth=10, shrink=0.05),
        color=color_avg_line,
        fontsize=60,
        weight='bold',
        ha='center'
    )

    # 【箭头2：绿色 - 修改方向 - 从上往下指】
    # 将 x 坐标设为 45，与红箭头错开
    # xytext 在 p95_val + 15，即线的上方
    plt.annotate(
        f'95% Percentile: {p95_val:.2f}ms', 
        xy=(60, p95_val),              # 箭头尖端：指向95%线
        xytext=(60, p95_val + 15),     # 文字位置：在线的上方 (纵坐标 +15)
        arrowprops=dict(facecolor=color_p95_line, edgecolor=color_p95_line, width=3, headwidth=10, shrink=0.05),
        color='#00AA00',               # 文字用稍微深点的绿以保证阅读清晰度
        fontsize=60,
        weight='bold',
        ha='center'
    )

    # ----------------------
    # 6. 设置坐标轴与样式
    # ----------------------
    plt.xlabel("Relative Time (s)", fontsize=40)
    plt.ylabel("Latency (ms)", fontsize=40)

    plt.xlim(0, 120)
    plt.ylim(200, 300)
    
    plt.yticks(np.arange(200, 301, 10), fontsize=12)
    plt.xticks(fontsize=12)
    plt.yticks(np.arange(200, 301, 10), fontsize=12, fontweight='bold')

    # 图例设置
    plt.legend(
    loc='upper right',
    fontsize=50,        # ★ 字体变大
    borderpad=0.8,      # ★ 内边距变小，框不会变太大
    labelspacing=0.5,   # ★ 两行之间更紧凑
    handlelength=1.2,   # ★ 线段长度缩短
    handletextpad=0.4,  # ★ 线段与文字更贴近
    framealpha=1, 
    edgecolor='gray',
    fancybox=True,
    shadow=True
)


    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.show()

except Exception as e:
    print(f"发生错误: {e}")

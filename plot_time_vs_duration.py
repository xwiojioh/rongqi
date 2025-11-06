#!/usr/bin/env python3
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

# --------------------------
# 配置参数（英文标签）
# --------------------------
csv_file = "timelogs350.csv"
time_column = "开始时间(纳秒)"
duration_column = "耗时(毫秒)"
output_image = "relative_time_duration_optimization.png"
title = "Transaction Duration vs. Relative Time"  # 英文标题
y_min = 0  
y_max = 2  
max_allowed_duration = 1.5  
ns_to_s = 1e9  


def main():
    # 1. 检查文件
    if not os.path.exists(csv_file):
        print(f"Error: File {csv_file} not found")
        return

    # 2. 读取数据
    try:
        df = pd.read_csv(csv_file)
    except Exception as e:
        print(f"Failed to read: {e}")
        return

    # 3. 检查必要列
    required = [time_column, duration_column, "序号"]
    for col in required:
        if col not in df.columns:
            print(f"Error: Column {col} not found! CSV columns: {df.columns.tolist()}")
            return

    # 4. 数据清理 + 过滤异常值
    df = df.dropna(subset=required)
    df["序号"] = pd.to_numeric(df["序号"], errors="coerce")
    df[time_column] = pd.to_numeric(df[time_column], errors="coerce")
    df[duration_column] = pd.to_numeric(df[duration_column], errors="coerce")
    df_clean = df[(df[duration_column] >= 0) & (df[duration_column] <= max_allowed_duration)]
    removed_count = len(df) - len(df_clean)
    print(f"Filtered outliers (duration > 1.5 ms): {removed_count} entries")
    df_clean = df_clean.sort_values(by="序号")

    # 5. 计算相对时间
    first_time_ns = df_clean[time_column].iloc[0]
    df_clean["Relative Time (s)"] = (df_clean[time_column] - first_time_ns) / ns_to_s

    # 6. 绘制图表
    plt.figure(figsize=(14, 7))

    # 7. 绘制折线图
    plt.plot(
        df_clean["Relative Time (s)"],
        df_clean[duration_column],
        marker="o",
        markersize=1.5,
        linestyle="-",
        linewidth=0.8,
        color="lightskyblue",
        alpha=0.6
    )

    # 8. 纵坐标范围
    plt.ylim(y_min, y_max)
    y_ticks = np.arange(y_min, y_max + 0.2, 0.2)
    plt.yticks(y_ticks)

    # 9. 图表样式（英文标签）
    plt.title(title, fontsize=16, pad=20, fontweight="bold")
    plt.xlabel("Relative Time (s, First Transaction as 0)", fontsize=14)
    plt.ylabel("Duration (ms)", fontsize=14)
    plt.grid(alpha=0.2, axis="y", linestyle="--")
    plt.tight_layout()

    # 10. 保存图片
    try:
        plt.savefig(output_image, dpi=300)
        print(f"Chart generated: {os.path.abspath(output_image)}")
    except Exception as e:
        print(f"Save failed: {e}")

if __name__ == "__main__":
    main()



if __name__ == "__main__":
    main()


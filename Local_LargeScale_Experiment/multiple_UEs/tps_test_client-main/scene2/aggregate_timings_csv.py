import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
import matplotlib

matplotlib.rcParams['font.sans-serif'] = ['SimHei']
matplotlib.rcParams['axes.unicode_minus'] = False
plt.rcParams['pdf.fonttype'] = 42

plt.rcParams.update({
    'font.family': 'serif',        # 主字体
    'font.size': 18,               # 基础字号
    'axes.titlesize': 18,          # 图表标题
    'axes.labelsize': 18,          # 坐标轴标签
    'xtick.labelsize': 16,         # X轴刻度
    'ytick.labelsize': 16,         # Y轴刻度
    'legend.fontsize': 18,         # 图例文字
    'pdf.fonttype': 42,             # 确保矢量字体
    'axes.spines.top': False,      # 隐藏顶部边框
    'axes.spines.right': False     # 隐藏右侧边框
})

MILLISECOND_THRESHOLD = 1


def convert_time_column(series):
    """将带单位的时间字符串转换为秒(float)，支持µs, ms, s单位."""
    def parse_time(x):
        if isinstance(x, str):
            x = x.strip()
            if x.endswith('µs'):
                return float(x[:-2]) * 1e-6
            elif x.endswith('ms'):
                return float(x[:-2]) * 1e-3
            elif x.endswith('s'):
                return float(x[:-1])
            else:
                try:
                    return float(x)
                except ValueError:
                    return np.nan
        elif pd.isna(x):
            return np.nan
        else:
            return float(x)
    return series.apply(parse_time)


def calc_ci(data, confidence=0.95):
    n = len(data)
    mean = np.mean(data)
    std_err = stats.sem(data)
    ci = std_err * stats.t.ppf((1 + confidence) / 2, n - 1)
    return mean, ci


def remove_outliers(series):
    q1 = series.quantile(0.25)
    q3 = series.quantile(0.75)
    iqr = q3 - q1
    return series[(series >= q1 - 1.5 * iqr) & (series <= q3 + 1.5 * iqr)]


def load_all_timings(file_prefix='timings_', file_range=range(1, 11)):
    """加载多个CSV文件并合并，同时转换所有相关列为秒数float."""
    cols_to_convert = [
        'Signature Time',
        'Address Retrieval Time',
        'Signature Processing Time',
        'Message Sending Time_POST',
        'Verification Success Response Time_POST',
        'Total Process Time'
    ]
    all_data = []
    for i in file_range:
        df = pd.read_csv(f"{file_prefix}{i}.csv")
        for col in cols_to_convert:
            if col in df.columns:
                df[col] = convert_time_column(df[col])
        all_data.append(df)
    combined_df = pd.concat(all_data, ignore_index=True)
    return combined_df


def plot_combined_timing_bar(df):
    """绘制六类时间的平均值+置信区间柱状图"""
    selected_cols = [
        'Signature Time',
        'Address Retrieval Time',
        'Signature Processing Time',
        'Message Sending Time_POST',
        'Verification Success Response Time_POST',
        'Total Process Time'
    ]
    labels = [
        'Sig Time', 'Addr Get', 'Sig Proc', 'Send Msg(Post)', 'Verify Resp(Post)', 'Total Time'
    ]

    means, cis = [], []
    for col in selected_cols:
        if col in df.columns:
            cleaned = remove_outliers(df[col].dropna())
            mean, ci = calc_ci(cleaned)
            means.append(mean)
            cis.append(ci)
        else:
            print(f"Warning: column '{col}' not found in DataFrame, skipping.")
            means.append(0)
            cis.append(0)

    ylabel, scale = ('ms', 1000) if max(means) < MILLISECOND_THRESHOLD else ('seconds', 1)
    scaled_means = [m * scale for m in means]
    scaled_cis = [ci * scale for ci in cis]

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(labels, scaled_means, width=0.4, edgecolor='black', linewidth=1, facecolor='#f0f0f0')
    ax.errorbar(labels, scaled_means, yerr=scaled_cis, fmt='none',
                ecolor='black', elinewidth=1.5, capsize=6, capthick=1.5)

    ax.set_ylabel(f'Time Cost ({ylabel})')
    ax.set_title('Time Cost of U-DID based Service Interaction')
    plt.grid(axis='y', linestyle='--', alpha=0.6)
    plt.xticks(rotation=15)
    plt.tight_layout()
    plt.savefig('Time Cost of U-DID based Service Interaction.pdf', bbox_inches='tight')
    plt.show()
    plt.close()


if __name__ == "__main__":
    combined_df = load_all_timings()
    print("Data loaded. Columns are:", combined_df.columns.tolist())
    plot_combined_timing_bar(combined_df)

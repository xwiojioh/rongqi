import numpy as np

# 加载时间戳数据
timestamp_data = np.load("/home/zhang/ueransim-python/request_timestamps_parallel_high_rho1.npy")
# 计算相邻请求的时间间隔（论文1-80段：验证泊松过程的核心指标）
time_intervals = np.diff(timestamp_data)
# 查看前20个时间间隔（反映请求生成的密集程度）
print("前20个请求的时间间隔（秒）：", time_intervals[:2000])
print("平均时间间隔（秒）：", np.mean(time_intervals))
print("请求率（1/平均间隔，req/sec）：", 1 / np.mean(time_intervals))


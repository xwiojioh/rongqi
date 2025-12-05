import numpy as np
import os
import binascii
import requests
from requests.adapters import HTTPAdapter
import time
import logging
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed
import csv

# --------------------------
# 1. 基础配置
# --------------------------
# 【修改点】这里换成了你的宿主机真实IP
P3_CHAIN_BASE_URL = "http://192.168.31.72:8004" 
P3_CHAIN_SET_DID_API = f"{P3_CHAIN_BASE_URL}/dper/setdid"
P3_CHAIN_GET_BLOCK_HEIGHT_API = f"{P3_CHAIN_BASE_URL}/dper/getblockheight"

LOAD_LEVEL = "low"
RHO_MAP = {"low": 0.1, "medium": 0.4, "high": 0.7}

MAX_ACCESS_LINKS = 500  # 线程池大小
SERVICE_RATE = 1       # 单服务速率
SIMULATION_DURATION = 120  # 总时间（秒）
MAX_RETRIES = 2

# 计算泊松参数
LAMBDA = RHO_MAP[LOAD_LEVEL] * MAX_ACCESS_LINKS * SERVICE_RATE


# --------------------------
# 2. 工具函数
# --------------------------
def generate_request_data(idx):
    random_bytes = os.urandom(60)
    hex_str = binascii.hexlify(random_bytes).decode('utf-8')
    return {
        "did": f"did:test:ue_{hex_str}",
        "request_idx": idx
    }


def create_session():
    session = requests.Session()
    return session


# --------------------------
# 3. 单次请求逻辑
# --------------------------
def send_single_request(data):
    session = create_session()
    retries = 0
    success = False
    error_msg = "N/A"
    transaction_id = ""

    start_time_request = time.time()

    while retries < MAX_RETRIES:
        try:
            response = session.post(
                P3_CHAIN_SET_DID_API,
                json=data,
                headers={"Content-Type": "application/json"},
                timeout=10
            )
            result = response.json()

            if response.status_code == 200 and result.get("code") == 200:
                success = True
                transaction_id = result['data']['Transaction ID']
                break
            else:
                error_msg = f"Status={response.status_code}, Msg={result.get('msg')}"
                retries += 1
                time.sleep(0.2)

        except Exception as e:
            error_msg = str(e)
            retries += 1
            time.sleep(0.2)

    end_time_request = time.time()
    elapsed_ms = (end_time_request - start_time_request) * 1000

    session.close()
    return {
        "success": success,
        "request_idx": data["request_idx"],
        "did": data["did"],
        "start_time": start_time_request,
        "end_time": end_time_request,
        "elapsed_time": round(elapsed_ms, 3),
        "transaction_id": transaction_id,
        "error_msg": error_msg
    }


# --------------------------
# 4. 泊松模拟主逻辑（修正版）
# --------------------------
def run_simulation():
    all_request_timings = []

    executor = ThreadPoolExecutor(max_workers=MAX_ACCESS_LINKS)
    futures = []

    print(f"目标发送速率 λ = {LAMBDA:.2f} req/sec")
    print(f"正在向目标地址发送请求: {P3_CHAIN_BASE_URL}")

    start_time = time.time()
    current_time = start_time
    total_requests = 0

    max_requests = int(LAMBDA * SIMULATION_DURATION * 1.2)

    while time.time() - start_time < SIMULATION_DURATION and total_requests < max_requests:

        # === Poisson interarrival ===
        interarrival_time = np.random.exponential(1.0 / LAMBDA)

        # 必须严格 sleep（修复关键 bug）
        time.sleep(interarrival_time)
        current_time += interarrival_time

        total_requests += 1
        data = generate_request_data(total_requests)

        # === 线程池队列控制（防止排队爆炸）===
        while executor._work_queue.qsize() > MAX_ACCESS_LINKS * 5:
            time.sleep(0.05)

        futures.append(executor.submit(send_single_request, data))

    print(f"所有请求已发送，共 {len(futures)} 条，等待执行完毕...\n")

    # 收集结果
    total_success = 0
    total_fail = 0
    for future in as_completed(futures):
        result = future.result()
        all_request_timings.append({
            "序号": result["request_idx"],
            "操作类型": "SetDID",
            "开始时间(纳秒)": round(result["start_time"] * 1e9),
            "结束时间(纳秒)": round(result["end_time"] * 1e9),
            "耗时(毫秒)": result["elapsed_time"],
            "成功": "是" if result["success"] else "否",
            "DID": result["did"],
            "交易ID": result["transaction_id"],
            "错误信息": result["error_msg"]
        })
        if result["success"]:
            total_success += 1
        else:
            total_fail += 1

    executor.shutdown()

    # 输出 CSV
    filename = f"did_request_timings_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=[
            "序号", "操作类型", "开始时间(纳秒)", "结束时间(纳秒)", "耗时(毫秒)",
            "成功", "DID", "交易ID", "错误信息"
        ])
        writer.writeheader()
        writer.writerows(all_request_timings)

    print(f"CSV 导出成功：{filename}")
    print(f"成功: {total_success}, 失败: {total_fail}")
    return filename


if __name__ == "__main__":
    run_simulation()

import os
import time
import binascii
import logging
import requests
from urllib3.util.retry import Retry
from requests.adapters import HTTPAdapter

# 日志配置（写入文件 + 控制台输出）
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filename='poisson_simulation.log',
    filemode='w'
)
console = logging.StreamHandler()
console.setLevel(logging.INFO)
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
console.setFormatter(formatter)
logging.getLogger('').addHandler(console)

# P3-Chain上链接口URL（已确认可用）
P3_CHAIN_API = "http://10.129.55.95:8004/dper/setdid"
# TUN接口的源IP（uesimtun0对应的IP）
TUN_SOURCE_IP = "12.1.1.2"

# 模拟参数（首次测试建议值）
SIMULATION_DURATION = 120  # 模拟时长（秒），先测试2分钟
LAMBDA = 50                # 平均请求率（每秒请求数），从低负载开始
BATCH_SIZE = 5             # 批量发送请求数
MAX_RETRIES = 3            # 最大重试次数

def generate_request_data(idx):
    """生成模拟上链数据（符合P3-Chain接口要求的格式）"""
    # 生成60字节随机数据（60字节 = 120位16进制字符）
    random_bytes = os.urandom(60)
    # 转换为16进制字符串（确保小写，120位）
    hex_str = binascii.hexlify(random_bytes).decode('utf-8')
    return {
        "did": f"did:test:ue_{hex_str}"  # 120位16进制字符作为核心部分
    }

def create_session_with_source_ip(source_ip):
    """创建绑定到指定源IP的requests会话（确保通过uesimtun0发送）"""
    session = requests.Session()
    # 自定义适配器，强制绑定源IP
    class SourceIPAdapter(HTTPAdapter):
        def init_poolmanager(self, *args, **kwargs):
            kwargs['source_address'] = (source_ip, 0)  # 绑定源IP（端口0表示随机分配）
            return super().init_poolmanager(*args, **kwargs)
    # 将适配器挂载到目标API的域名/IP，确保所有请求使用该适配器
    session.mount(P3_CHAIN_API, SourceIPAdapter())
    return session

def send_batch_requests(batch_data):
    """批量发送上链请求并处理响应（使用uesimtun0接口）"""
    success_count = 0
    fail_count = 0
    # 创建绑定到TUN接口IP的会话
    session = create_session_with_source_ip(TUN_SOURCE_IP)

    for data in batch_data:
        retries = 0
        while retries < MAX_RETRIES:
            try:
                # 使用绑定源IP的会话发送POST请求
                response = session.post(
                    P3_CHAIN_API,
                    json=data,
                    headers={"Content-Type": "application/json"},
                    timeout=10
                )

                # 解析响应结果
                result = response.json()
                if response.status_code == 200 and result.get("code") == 200:
                    logging.info(f"请求成功: DID={data['did']}, 交易ID={result['data']['Transaction ID']}")
                    success_count += 1
                    break
                else:
                    logging.warning(f"请求失败: 状态码={response.status_code}, 错误信息={result.get('msg')}, 重试中...")
                    retries += 1
                    time.sleep(0.5)  # 重试间隔
            except Exception as e:
                logging.error(f"请求异常（可能是TUN接口配置问题）: DID={data['did']}, 错误={str(e)}, 重试中...")
                retries += 1
                time.sleep(0.5)

        if retries >= MAX_RETRIES:
            logging.error(f"请求失败超过最大重试次数: DID={data['did']}")
            fail_count += 1

    session.close()  # 关闭会话
    return success_count, fail_count

if __name__ == "__main__":
    logging.info("模拟开始，按Ctrl+C终止...")
    try:
        # 初始化随机数生成器（确保每次模拟数据不同）
        import random
        random.seed(time.time())

        # 创建绑定源IP的会话（整个模拟过程使用同一个会话）
        session = create_session_with_source_ip(TUN_SOURCE_IP)

        # 记录开始时间
        start_time = time.time()
        current_time = start_time
        request_count = 0
        batch = []

        while current_time - start_time < SIMULATION_DURATION:
            # 生成泊松分布的请求间隔时间
            inter_arrival_time = random.expovariate(LAMBDA)
            time.sleep(inter_arrival_time)

            # 生成请求数据
            request_data = generate_request_data(request_count)
            batch.append(request_data)
            request_count += 1

            # 达到批量大小后发送请求
            if len(batch) >= BATCH_SIZE:
                success, fail = send_batch_requests(batch)
                logging.info(f"批量发送结果: 成功={success}, 失败={fail}")
                batch = []

            # 更新当前时间
            current_time = time.time()

        # 处理剩余未发送的请求
        if len(batch) > 0:
            success, fail = send_batch_requests(batch)
            logging.info(f"剩余请求结果: 成功={success}, 失败={fail}")

        logging.info("模拟结束，结果已写入poisson_simulation.log")
    except KeyboardInterrupt:
        logging.info("\n用户终止模拟，程序退出")
    finally:
        session.close()


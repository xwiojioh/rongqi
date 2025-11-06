import os
import time
import binascii
import logging
import requests
import sys
from urllib3.util.retry import Retry
from requests.adapters import HTTPAdapter

# ===================== 容器环境适配配置（Python3.6兼容）=====================
FORCE_BIND_SOURCE_IP = False  # 关闭强制绑定，容器自动选可用IP（192.168.70.2/72.2都可用）
PYTHONIOENCODING = "utf-8"    # 强制UTF-8编码，解决日志中文问题
os.environ["PYTHONIOENCODING"] = PYTHONIOENCODING
# ========================================================================

# 日志配置（移除Python3.6不兼容的encoding参数，通过环境变量保证UTF-8编码）
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filename='poisson_simulation.log',
    filemode='w'  # 移除encoding参数，依赖PYTHONIOENCODING环境变量
)
console = logging.StreamHandler(sys.stdout)
console.setLevel(logging.INFO)
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
console.setFormatter(formatter)
logging.getLogger('').addHandler(console)

# 核心配置（已验证API可用，容器IP有效）
P3_CHAIN_API = "http://10.129.55.95:8004/dper/setdid"
TUN_SOURCE_IP = "192.168.70.2"  # 容器内可用IP（也可替换为192.168.72.2）

# 模拟参数（容器内优化配置，平衡并发与稳定性）
SIMULATION_DURATION = 120  # 模拟时长（秒）
LAMBDA = 30                # 平均请求率（每秒30个）
BATCH_SIZE = 4             # 批量发送大小
MAX_RETRIES = 3            # 最大重试次数
TIMEOUT = 15               # 请求超时时间（秒）

def generate_request_data(idx):
    """生成符合接口要求的上链数据（120位16进制DID）"""
    random_bytes = os.urandom(60)
    hex_str = binascii.hexlify(random_bytes).decode('utf-8')
    return {"did": f"did:test:ue_{hex_str}"}

def create_session():
    """创建适配容器的requests会话（支持可选绑定源IP）"""
    session = requests.Session()

    # 仅当开启强制绑定时，才绑定指定IP（当前已关闭）
    if FORCE_BIND_SOURCE_IP:
        class SourceIPAdapter(HTTPAdapter):
            def init_poolmanager(self, *args, **kwargs):
                kwargs['source_address'] = (TUN_SOURCE_IP, 0)
                return super().init_poolmanager(*args, **kwargs)
        session.mount(P3_CHAIN_API, SourceIPAdapter())
        logging.info(f"已强制绑定源IP: {TUN_SOURCE_IP}")
    else:
        logging.info("未开启强制绑定，使用容器自动出口IP（192.168.70.2/72.2）")

    # 配置重试策略（适配网络波动）
    retry_strategy = Retry(
        total=MAX_RETRIES,
        backoff_factor=0.5,
        status_forcelist=[429, 500, 502, 503, 504]
    )
    adapter = HTTPAdapter(max_retries=retry_strategy)
    session.mount("http://", adapter)
    return session

def test_api_connectivity(session):
    """测试容器到API的网络连通性（启动前校验）"""
    logging.info(f"正在测试网络连通性：{P3_CHAIN_API}")
    try:
        response = session.head(P3_CHAIN_API, timeout=TIMEOUT)
        logging.info(f"网络连通性测试成功！状态码：{response.status_code}")
        return True
    except requests.exceptions.ConnectionError:
        logging.error(f"网络连通性测试失败：无法连接到API（容器网络配置异常）")
        return False
    except Exception as e:
        logging.error(f"网络连通性测试异常：{str(e)}")
        return False

def send_batch_requests(batch_data, session):
    """批量发送上链请求并统计结果（复用会话提高效率）"""
    success_count = 0
    fail_count = 0

    for data in batch_data:
        retries = 0
        while retries < MAX_RETRIES:
            try:
                response = session.post(
                    P3_CHAIN_API,
                    json=data,
                    headers={"Content-Type": "application/json"},
                    timeout=TIMEOUT
                )
                # Python3.6兼容：处理空响应情况
                result = response.json() if response.text and response.text.strip() else {}

                # 校验请求结果（code=200即为成功）
                if response.status_code == 200 and result.get("code") == 200:
                    tx_id = result.get('data', {}).get('Transaction ID', '未知')
                    # 截断过长DID，避免日志冗余
                    short_did = data['did'][:40] + "..." if len(data['did']) > 40 else data['did']
                    logging.info(f"请求成功 | DID={short_did} | 交易ID={tx_id[:20]}...")
                    success_count += 1
                    break
                else:
                    err_msg = result.get('msg', '无错误信息')
                    logging.warning(f"请求失败（状态码:{response.status_code}）| 错误信息={err_msg} | 重试次数={retries+1}")
                    retries += 1
                    time.sleep(0.5)
            except Exception as e:
                short_did = data['did'][:40] + "..." if len(data['did']) > 40 else data['did']
                logging.error(f"请求异常 | DID={short_did} | 错误={str(e)} | 重试次数={retries+1}")
                retries += 1
                time.sleep(0.5)

        if retries >= MAX_RETRIES:
            short_did = data['did'][:40] + "..." if len(data['did']) > 40 else data['did']
            logging.error(f"请求失败（超过最大重试）| DID={short_did}")
            fail_count += 1

    return success_count, fail_count

if __name__ == "__main__":
    logging.info("="*50)
    logging.info("=== 容器版P3-Chain泊松分布上链模拟启动 ===")
    logging.info(f"模拟参数：时长={SIMULATION_DURATION}s | 平均请求率={LAMBDA}/s | 批量大小={BATCH_SIZE}")
    logging.info("="*50)

    try:
        # 初始化随机数和会话
        import random
        random.seed(time.time())
        session = create_session()

        # 先测试网络连通性，失败则退出
        if not test_api_connectivity(session):
            logging.error("网络连通性校验失败，无法继续模拟，退出程序")
            sys.exit(1)

        # 模拟核心逻辑
        start_time = time.time()
        current_time = start_time
        total_requests = 0
        batch = []

        while current_time - start_time < SIMULATION_DURATION:
            # 生成泊松分布的请求间隔
            inter_arrival_time = random.expovariate(LAMBDA)
            time.sleep(inter_arrival_time)

            # 生成请求数据并加入批量
            request_data = generate_request_data(total_requests)
            batch.append(request_data)
            total_requests += 1

            # 达到批量大小则发送
            if len(batch) >= BATCH_SIZE:
                success, fail = send_batch_requests(batch, session)
                logging.info(f"批量统计 | 成功={success} | 失败={fail} | 累计请求数={total_requests}")
                batch = []

            # 更新当前时间
            current_time = time.time()

        # 处理剩余未发送的请求
        if batch:
            success, fail = send_batch_requests(batch, session)
            logging.info(f"剩余请求统计 | 成功={success} | 失败={fail}")

        # 输出最终汇总结果（Python3.6兼容：处理变量未定义情况）
        total_duration = current_time - start_time
        total_success = success if 'success_count' not in locals() else success_count + success
        total_fail = fail if 'fail_count' not in locals() else fail_count + fail
        success_rate = (total_success / total_requests) * 100 if total_requests > 0 else 0.0

        logging.info("="*50)
        logging.info("=== 模拟结束 ===")
        logging.info(f"总时长：{total_duration:.2f}s")
        logging.info(f"总请求数：{total_requests}")
        logging.info(f"成功数：{total_success} | 失败数：{total_fail}")
        logging.info(f"成功率：{success_rate:.2f}%")
        logging.info("="*50)

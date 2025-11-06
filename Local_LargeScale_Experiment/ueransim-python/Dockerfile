# BUILDER IMAGE（编译UERANSIM，无需修改）
FROM ubuntu:bionic as ueransim-builder

RUN apt-get update -y && apt-get upgrade -y &&\
    apt install -y make gcc g++ libsctp-dev lksctp-tools libcurl4-openssl-dev\
    zlib1g-dev libssl-dev libnghttp2-dev libidn2-dev librtmp-dev libpsl-dev\  
    iproute2 wget software-properties-common git findutils

RUN dpkg-query -L libcurl4-openssl-dev
RUN ldconfig

RUN wget -O - https://apt.kitware.com/keys/kitware-archive-latest.asc 2>/dev/null\
    | gpg --dearmor - | tee /etc/apt/trusted.gpg.d/kitware.gpg >/dev/null\
    && apt-add-repository 'deb https://apt.kitware.com/ubuntu/ bionic main'\
    && apt update && apt install -y cmake

RUN cmake --version

RUN git clone https://github.com/aligungr/UERANSIM.git /UERANSIM && \
    cd /UERANSIM && \
    git checkout -f v3.2.5  # 选择稳定版本（该版本有makefile）
RUN make -f /UERANSIM/makefile -C /UERANSIM

# TARGET IMAGE（运行镜像，新增Python环境）
FROM ubuntu:bionic as ueransim

RUN apt-get update && apt-get install -y tzdata
ENV TZ=Asia/Shanghai
RUN ln -sf /usr/share/zoneinfo/$TZ /etc/localtime && \
    echo $TZ > /etc/timezone

RUN apt update && apt install -y iproute2 iputils-ping net-tools\
    iperf3 libsctp-dev lksctp-tools libcurl4-openssl-dev 

# 新增：安装Python环境和依赖
RUN apt install -y python3 python3-pip
ENV PYTHONIOENCODING=utf-8
WORKDIR /ueransim/requirements
COPY requirements.txt .
RUN PYTHONIOENCODING=utf-8 pip3 install --no-cache-dir -r requirements.txt

# 新增：复制你的Python脚本
WORKDIR /ueransim/bin
COPY poisson_request_generator.py .

# 原逻辑：复制UERANSIM编译产物和启动脚本
WORKDIR /ueransim/etc
COPY docker/custom*.yaml  /ueransim/etc/

WORKDIR /ueransim/bin
COPY --from=ueransim-builder /UERANSIM/build/*  /ueransim/bin/
COPY docker/entrypoint.sh .

ENTRYPOINT ["/ueransim/bin/entrypoint.sh"]


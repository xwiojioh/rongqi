#!/bin/bash
set -e

# 启动GNB（5G基站模拟器）
/ueransim/bin/gnb -c /ueransim/etc/custom-gnb.yaml &

# 等待GNB初始化完成（约5秒）
sleep 5

# 启动UE（用户设备模拟器）
/ueransim/bin/ue -c /ueransim/etc/custom-ue.yaml &

# 保持容器运行（防止启动后退出）
tail -f /dev/null


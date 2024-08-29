# import os
# import subprocess

# def run_didserver(directory, port):
#     # 构建命令行参数
#     # command = ' '.join([
#     #     './',str(port)
#     # ])

#     command = f"./{port}"

#     print(f"{command}")

#     # 执行命令
#     # terminal_command = f"gnome-terminal --working-directory={directory} -- bash -c '{command}; exec bash'"
#     try:
#         result = subprocess.run(command, cwd=directory, shell=True, check=True)
#         print(f"Command launched in a new didserver for directory {directory} with port {port}")
#     except subprocess.CalledProcessError as e:
#         print(f"Failed to start didserver for directory {directory}")

# def main():
#     base_directory = os.path.expanduser('~/Unique-Decentralized-Identifiers-Experiments/Local_LargeScale_Experiment/multiple_UEs/didserver_local')  
#     initial_port = 8080

#     count = 10 #chage the number to open the didserver count

#     projects = [f"{initial_port -1 + i}" for i in range(1, count+1)]

#     for i, projects in enumerate(projects):
#         project_path = os.path.join(base_directory)
#         run_didserver(project_path, initial_port +i)
#         print(f"{initial_port  +i}")

# if __name__ == '__main__':
#     main()

import os
import subprocess
import threading

def run_didserver(directory, port):
    command = f"./{port}"
    print(f"Running command: {command} in directory: {directory}")
    
    try:
        # 直接执行相应端口的二进制文件
        result = subprocess.run(command, cwd=directory, shell=True, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        print(f"Command launched successfully for directory {directory} with port {port}")
        print(f"Output: {result.stdout.decode()}")
    except subprocess.CalledProcessError as e:
        print(f"Failed to start didserver for directory {directory} with port {port}")
        print(f"Error: {e.stderr.decode()}")

def main():
    base_directory = os.path.expanduser('~/Unique-Decentralized-Identifiers-Experiments/Local_LargeScale_Experiment/multiple_UEs/didserver_local')
    initial_port = 8080

    count = 10  # 修改这个数字以启动更多的 didserver

    threads = []
    for i in range(count):
        thread = threading.Thread(target=run_didserver, args=(base_directory, initial_port + i))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

if __name__ == '__main__':
    main()



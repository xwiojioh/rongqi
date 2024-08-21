# import os
# import re

# # 配置
# # go_file_path = '/Users/dengmingtao/Downloads/Unique-Decentralized-Identifiers-main/didserver_local/main.go'  # 替换为你的Go文件路径
# # output_dir = '/Users/dengmingtao/Downloads/Unique-Decentralized-Identifiers-main/didserver_local'   # 替换为输出目录路径

# go_file_path = os.path.expanduser('~/multiple_UEs/didserver_local/main.go')
# output_dir = os.path.expanduser('~/multiple_UEs/didserver_local')


# base_port = 8080
# num_versions = 5  # 需要生成的版本数量

# # 读取Go文件内容
# with open(go_file_path, 'r', encoding='utf-8') as file:
#     content = file.read()

# # 找到并替换端口号
# for i in range(num_versions):
#     new_port = base_port + i
#     new_content = re.sub(r'r\.Run\(":\d+"\)', f'r.Run(":{new_port}")', content)
    
#     # 生成新的Go文件
#     new_go_file_path = os.path.join(output_dir, f'file_{new_port}.go')
#     with open(new_go_file_path, 'w', encoding='utf-8') as new_file:
#         new_file.write(new_content)
    
#     # 编译生成可执行文件
#     os.system(f'go build -o {output_dir}/executable_{new_port} {new_go_file_path}')

# print("生成和编译完成。")


import os

# configuration
go_file_path = os.path.expanduser('~/Unique-Decentralized-Identifiers-Experiments/Local_LargeScale_Experiment/multiple_UEs/didserver_local/main.go')
output_dir = os.path.expanduser('~/Unique-Decentralized-Identifiers-Experiments/Local_LargeScale_Experiment/multiple_UEs/didserver_local')

base_port = 8080
num_versions = 5  # 需要生成的版本数量，这里修改为5，从8080到8084

# compilation
for i in range(num_versions):
    new_port = base_port + i

    # read file
    with open(go_file_path, 'r') as file:
        file_data = file.read()

    # change port 
    if i == 0:
        file_data = file_data.replace(':8080',f':{new_port}')
        now_port = new_port
    else:
        file_data = file_data.replace(f':{now_port}',f':{new_port}')
        now_port = new_port
    # base_port = new_port


    # write the original file
    with open(go_file_path,'w') as file:
        file.write(file_data)
    
    # compilation
    executable_name = os.path.join(output_dir, f'{new_port}')
    compile_command = f'go build -o {executable_name} {go_file_path}'

    os.system(compile_command)
    print(f"compiled executable {executable_name} with port {new_port}")

 # reload the main.go
# file_data = file_data.replace(f':{new_port}',':8080')

# with open(go_file_path,'w') as file:
#         file.write(file_data)

print("编译完成。")

# import os
# import shutil

# print("脚本开始执行。")

# # 配置
# go_file_path = os.path.expanduser('~/multiple_UEs/didserver_local/main.go')
# output_dir = os.path.expanduser('~/multiple_UEs/didserver_local')

# print("原始Go文件路径:", go_file_path)
# print("输出目录:", output_dir)

# base_port = 8080
# num_versions = 5  # 需要生成的版本数量

# # 确保输出目录存在，如果不存在则创建
# if not os.path.exists(output_dir):
#     os.makedirs(output_dir)
#     print(f"创建输出目录：{output_dir}")

# # 读取原始Go文件内容
# with open(go_file_path, 'r', encoding='utf-8') as file:
#     original_content = file.read()

# # 为每个端口生成一个独立的Go文件并编译
# for i in range(num_versions):
#     new_port = base_port + i
#     new_file_content = original_content.replace(r'r\.Run\(":\d+"\)', f'r.Run(":{new_port}")',original_content) # 替换端口号

#     # 创建新的Go文件
#     new_go_file_path = os.path.join(output_dir, f'main_{new_port}.go')
#     with open(new_go_file_path, 'w', encoding='utf-8') as new_file:
#         new_file.write(new_file_content)
    
#     print(f"文件创建于：{new_go_file_path}")  # 打印文件创建位置

#     # 编译新的Go文件生成可执行文件
#     executable_name = os.path.join(output_dir, f'executable_{new_port}')
#     compile_command = f'go build -o {executable_name} {new_go_file_path}'
#     os.system(compile_command)
#     print(f"Compiled executable {executable_name} with port {new_port}")

# print("所有版本编译完成。")




import os

# configuration
go_file_path = os.path.expanduser('~/Unique-Decentralized-Identifiers-Experiments/Local_LargeScale_Experiment/multiple_UEs/didserver_local/main.go')
output_dir = os.path.expanduser('~/Unique-Decentralized-Identifiers-Experiments/Local_LargeScale_Experiment/multiple_UEs/didserver_local')

base_port = 8080
num_versions = 5  # the count of U-DID initialization procedure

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



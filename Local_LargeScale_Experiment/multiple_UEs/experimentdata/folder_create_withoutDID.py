# import os

# base_dir = "/home/dmt/multiple_UEs/experimentdata/withoutDID/large_experiment"

# # 生成 10ue ~ 100ue 共 10 个 UE 级别（间隔 10）
# for ue_count in range(10, 101, 10):  # 10,20,...,100
#     # 每个 UE 级别生成 10 个子文件夹
#     for sub_num in range(1, 11):     # _1 ~ _10
#         # 构造文件夹名称
#         folder_name = f"{ue_count}ue_withoutDID_{sub_num}"
#         dir_path = os.path.join(base_dir, folder_name)
        
#         # 创建目录（exist_ok=True 表示已存在则跳过）
#         os.makedirs(dir_path, exist_ok=True)
#         print(f"Created: {dir_path}")

# print("\n操作完成！共生成文件夹数量：", 10 * 10)  # 10 个 UE 级别 × 10 个子文件夹


import os

base_dir = "/home/dmt/multiple_UEs/experimentdata/withDID/NR_experiment"

# 生成 10ue ~ 100ue 共 10 个 UE 级别（间隔 10）
for ue_count in range(1, 11, 1):  # 10,20,...,100
    # 每个 UE 级别生成 10 个子文件夹
    # for sub_num in range(1, 11):     # _1 ~ _10
        # 构造文件夹名称
        folder_name = f"{ue_count}"
        dir_path = os.path.join(base_dir, folder_name)
        
        # 创建目录（exist_ok=True 表示已存在则跳过）
        os.makedirs(dir_path, exist_ok=True)
        print(f"Created: {dir_path}")

print("\n操作完成！共生成文件夹数量：", 1 * 10)  # 10 个 UE 级别 × 10 个子文件夹


base_dir = "/home/dmt/multiple_UEs/experimentdata/withoutDID/NR_experiment"

# 生成 10ue ~ 100ue 共 10 个 UE 级别（间隔 10）
for ue_count in range(1, 11, 1):  # 10,20,...,100
    # 每个 UE 级别生成 10 个子文件夹
    # for sub_num in range(1, 11):     # _1 ~ _10
        # 构造文件夹名称
        folder_name = f"{ue_count}"
        dir_path = os.path.join(base_dir, folder_name)
        
        # 创建目录（exist_ok=True 表示已存在则跳过）
        os.makedirs(dir_path, exist_ok=True)
        print(f"Created: {dir_path}")

print("\n操作完成！共生成文件夹数量：", 1 * 10)  # 10 个 UE 级别 × 10 个子文件夹
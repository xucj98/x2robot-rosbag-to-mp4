import os
import shutil

def split_dataset(source_dir, img_dir, in_dir, out_dir):
    # 1. 获取所有筛选出的图片文件名（去掉 .jpg 后缀），得到选中的文件夹名列表
    if not os.path.exists(img_dir):
        print(f"错误: 找不到图片文件夹 {img_dir}")
        return

    selected_folders = set()
    for filename in os.listdir(img_dir):
        if filename.lower().endswith('.jpg'):
            folder_name = os.path.splitext(filename)[0] # 去掉 .jpg
            selected_folders.add(folder_name)

    print(f"在筛选文件夹中找到了 {len(selected_folders)} 个样本。")

    # 2. 创建目标文件夹
    for d in [in_dir, out_dir]:
        if not os.path.exists(d):
            os.makedirs(d)
            print(f"创建目录: {d}")

    # 3. 遍历原始数据集并分类
    if not os.path.exists(source_dir):
        print(f"错误: 找不到源数据集文件夹 {source_dir}")
        return

    count_in = 0
    count_out = 0

    for item in os.listdir(source_dir):
        item_path = os.path.join(source_dir, item)

        # 只处理文件夹（排除之前生成的 .jpg 文件或其他杂物）
        if os.path.isdir(item_path):
            if item in selected_folders:
                # 移动到 plug_in
                shutil.move(item_path, os.path.join(in_dir, item))
                count_in += 1
            else:
                # 移动到 plug_out
                shutil.move(item_path, os.path.join(out_dir, item))
                count_out += 1

    print(f"\n处理完成！")
    print(f"移动到 {in_dir}: {count_in} 个文件夹")
    print(f"移动到 {out_dir}: {count_out} 个文件夹")

if __name__ == "__main__":
    # 配置路径
    config = {
        "source_dir": "plug_1227",      # 原始数据集路径
        "img_dir": "plug_1227_img",    # 你筛选出的图片路径
        "in_dir": "plug_in_1227",      # 选中的存放地
        "out_dir": "plug_out_1227"     # 未选中的存放地
    }

    split_dataset(**config)

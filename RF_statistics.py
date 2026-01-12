def analyze_rf_with_merge_simple(file_path):
    """
    专门处理有重复RF值的数据，合并相同RF值的count
    """
    try:
        with open(file_path, 'r') as f:
            lines = f.readlines()
        
        # 使用字典合并相同RF值的count
        rf_dict = {}
        
        # 跳过标题行（第一行）
        for line in lines[1:]:
            line = line.strip()
            if not line:  # 跳过空行
                continue
            
            parts = line.split()
            if len(parts) >= 2:
                try:
                    rf = int(parts[0])
                    count = int(parts[1])
                    
                    # 合并相同RF值的count
                    if rf in rf_dict:
                        rf_dict[rf] += count
                    else:
                        rf_dict[rf] = count
                except ValueError:
                    # 跳过非数字行
                    continue
        
        if not rf_dict:
            print("没有找到有效数据")
            return
        
        # 转换为列表并按RF值排序
        rf_counts = sorted(rf_dict.items(), key=lambda x: x[0])
        
        # 计算总数
        total = sum(count for _, count in rf_counts)
        print(f"总count数: {total:,}")
        print(f"不同的RF值数量: {len(rf_counts)}")
        print("-" * 50)
        
        # 输出结果
        print("RF\tCount\t百分比(%)\t累积百分比(%)")
        print("-" * 50)
        
        cumulative = 0
        for rf, count in rf_counts:
            percentage = (count / total) * 100
            cumulative += percentage
            print(f"{rf}\t{count:,}\t{percentage:.4f}\t\t{cumulative:.4f}")
        
        # 保存结果
        output_file = file_path.replace('.txt', '_merged_result.txt')
        with open(output_file, 'w') as f:
            f.write(f"总count数: {total:,}\n")
            f.write(f"不同的RF值数量: {len(rf_counts)}\n")
            f.write("-" * 50 + "\n")
            f.write("RF\tCount\t百分比(%)\t累积百分比(%)\n")
            f.write("-" * 50 + "\n")
            
            cumulative = 0
            for rf, count in rf_counts:
                percentage = (count / total) * 100
                cumulative += percentage
                f.write(f"{rf}\t{count:,}\t{percentage:.4f}\t{cumulative:.4f}\n")
        
        print(f"\n结果已保存到: {output_file}")
        
    except Exception as e:
        print(f"错误: {e}")

if __name__ == "__main__":
    file_path = input("请输入文件路径 (直接回车使用默认路径): ").strip()
    if not file_path:
        file_path = "/data/user010/project2/14/ILS/Astral/allRF.txt"
    analyze_rf_with_merge_simple(file_path)
import sys, os

dname = {}
dprob = {}
dic1 = {}
dic2 = {}

# 先收集所有文件和它们的内容
for ret in os.listdir("."):
    if ret.startswith("result"):
        dname[ret] = []
        dprob[ret] = []
        for name in os.listdir(ret):
            if name.endswith(".txt") or name.endswith(".out"):
                inpath = os.path.join(ret, name)
                
                # 初始化字典
                if ret not in dic1:
                    dic1[ret] = {}
                if ret not in dic2:
                    dic2[ret] = {}
                
                # 读取文件内容
                with open(inpath) as f:
                    lines = f.readlines()
                
                # 查找 "Inferred Network #1:" 行
                found = False
                for i, line in enumerate(lines):
                    if "Inferred Network #1:" in line:
                        found = True
                        # 检查是否有足够的下文行
                        if i + 3 < len(lines):
                            dic1[ret][name] = lines[i+1].strip()
                            prob_line = lines[i+2].strip()
                            # 提取概率值
                            if ":" in prob_line:
                                try:
                                    prob = float(prob_line.split(":")[1].strip())
                                    dprob[ret].append(prob)
                                except (ValueError, IndexError):
                                    prob = 0.0
                                    dprob[ret].append(prob)
                            else:
                                prob = 0.0
                                dprob[ret].append(prob)
                            
                            tree_line = lines[i+3].strip()
                            if ": " in tree_line:
                                tree = tree_line.split(": ")[1]
                                dic2[ret][name] = tree
                            else:
                                dic2[ret][name] = tree_line
                            
                            # 将文件名添加到 dname
                            dname[ret].append(name)
                        break
                
                # 如果没找到关键行，记录警告
                if not found:
                    print(f"警告: 文件 {inpath} 中未找到 'Inferred Network #1:'")

# 创建输出目录
if not os.path.exists("results2"):
    os.mkdir("results2")
os.chdir("results2")

# 输出结果
outfile = open("best_run.txt", "w")
outfile.write("ret\trunName\tlog_prob\n")
line = "%s\t%s\t%f\n"

for ret in dname.keys():
    # 确保有概率值
    if dprob[ret]:
        max_value = max(dprob[ret])
        i = dprob[ret].index(max_value)
        name = dname[ret][i]
        
        # 确保字典中有这个文件的数据
        if name in dic1[ret] and name in dic2[ret]:
            with open("phylonet." + ret + ".bl.tre", "w") as f:
                f.write(dic1[ret][name])
            with open("phylonet." + ret + ".Dendroscope.tre", "w") as f:
                f.write(dic2[ret][name])
            outfile.write(line % (ret, name, max_value))
        else:
            print(f"警告: {ret}/{name} 的数据不完整，跳过")
    else:
        print(f"警告: {ret} 没有有效的概率数据，跳过")

outfile.close()
print("处理完成！")
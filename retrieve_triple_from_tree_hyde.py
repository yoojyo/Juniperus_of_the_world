#!/usr/bin/env python
import sys
from Bio import Phylo
from itertools import combinations

def is_descendant(clade, target):
    """
    检查 target 是否是 clade 的后代。
    """
    for descendant in clade.get_terminals():
        if descendant.name == target:
            return True
    return False

def main():
    if len(sys.argv) != 3:
        print("Usage: python script.py <intree> <outname>")
        sys.exit(1)

    intree, outname = sys.argv[1], sys.argv[2]

    # 读取并解析树文件
    try:
        tree = Phylo.read(intree, "newick")
    except Exception as e:
        print(f"Error reading tree file: {e}")
        sys.exit(1)

    # 获取所有叶子名称
    splist = [term.name for term in tree.get_terminals()]
    n = len(splist)
    lst = []

    # 遍历所有不重复的三元组组合
    for sp1, sp2, sp3 in combinations(splist, 3):
        # 获取每对物种的共同祖先
        anc12 = tree.common_ancestor(sp1, sp2)
        anc13 = tree.common_ancestor(sp1, sp3)
        anc23 = tree.common_ancestor(sp2, sp3)

        # 根据树的祖先关系确定物种排列
        if not is_descendant(anc12, sp3):
            lst.append([sp1, sp2, sp3])
            lst.append([sp2, sp1, sp3])
        elif not is_descendant(anc13, sp2):
            lst.append([sp1, sp3, sp2])
            lst.append([sp3, sp1, sp2])
        elif not is_descendant(anc23, sp1):
            lst.append([sp2, sp3, sp1])
            lst.append([sp3, sp2, sp1])
        # else: 不符合 ((sp1, sp2), sp3) 的关系，忽略

    # 将结果写入输出文件
    try:
        with open(outname, "w") as outf:
            for triple in lst:
                outf.write("\t".join(triple) + "\n")
        print(f"Results written to {outname}")
    except Exception as e:
        print(f"Error writing to output file: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()

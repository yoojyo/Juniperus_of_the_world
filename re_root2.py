#!/usr/bin/python
import sys, os, re
from ete3 import Tree

if len(sys.argv) != 4:
    print("Usage: <script> <intrees> <outgroup1,outgroup2..> <outtrees>")
    exit()

inroot = sys.argv[1]
outgroup = sys.argv[2]
outroot = sys.argv[3]


with open(outroot, "w") as outfile:
    with open(inroot) as infile:
        count = 0
        for line in infile:
            count += 1
            tree = Tree(line)
            leaves = tree.get_leaf_names()
            outlist = outgroup.split(",")
            lst = []
            for i in outlist:
                if i in leaves:
                    lst.append(i)
            if len(lst) == 1:
                root_point = tree.get_leaves_by_name(lst[0])[0]
                tree.set_outgroup(root_point)
                outline = str(tree.write())
                outfile.write(outline + "\n")
            elif len(lst) >1:
                results = tree.check_monophyly(lst, "name")
                if results[0]:
                    anc = tree.get_common_ancestor(lst)
                    tree.set_outgroup(anc)
                    outline = str(tree.write())
                    outfile.write(outline + "\n")
                else:
                    print("Warning: Outgroups of tree%d are not monophyly" % count)
            else:
                print("Warning: Outgroups are not in tree%d" % count)

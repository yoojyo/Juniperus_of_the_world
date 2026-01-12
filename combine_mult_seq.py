#!/usr/bin/python
import os, sys

if len(sys.argv) != 4:
    print("usage: <script> <inroot> <genes_with_paralog_warnings.txt> <outroot>")
    exit()

inroot = sys.argv[1]
outroot = sys.argv[3]
paralog =  sys.argv[2]
dic = {}
para_set = set()

with open(paralog) as f:
    for line in f:
        line = line.strip()
        para_set.add(line)


for root, path, files in os.walk(inroot):
    if root.endswith("FNA"):
        for name in files:
            if name.endswith(".FNA") and name.startswith("OG"):
                inpath = os.path.join(root, name)
                with open(inpath) as f:
                    a = f.read()
                    key = name.split(".")[0]
                    if key not in dic.keys():
                        dic[key] = [a]
                    else:
                        dic[key].append(a)


for key in dic.keys():
    if key not in para_set:
        filename = "%s.fas" % key
        outpath = os.path.join(outroot, filename)
        outline = "\n".join(sorted(dic[key]))
        os.system("echo '%s' >>%s" % (outline, outpath))


        

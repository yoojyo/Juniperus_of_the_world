#!/usr/bin/python
import re, os, sys
if len(sys.argv) != 3:
    print("Usage: <Script> <infile> <outroot>")
    exit()

k1 = re.compile(r":\d+.\d+")
k2 = re.compile(r"\)\d+")
outroot = sys.argv[2]
with open(sys.argv[1]) as f:
    count = 0
    for line in f:
        count += 1
        name = "gene%d.tre" % count
        outpath = os.path.join(outroot, name)
        line = re.sub(k1, "", line)
        line = re.sub(k2, ")", line)
        os.system("echo '%s' >%s" % (line, outpath))
            


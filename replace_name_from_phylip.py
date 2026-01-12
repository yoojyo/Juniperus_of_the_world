#!/usr/bin/env python
import re, sys
if len(sys.argv) != 4:
    print("Usage: <script> <inphylip> <ind.info> <outphylip>")
    print("ind.info: old_name new_name")
    exit()

k = re.compile("\s+")
dic = {}
with open(sys.argv[2]) as f:
    for line in f:
        l = k.split(line)
        dic[l[0]] = l[1]

with open(sys.argv[3]) as outfile:
    with open(sys.argv[1]) as infile:
        for line in infile:
            l = k.split(line)
            if l[0] in dic.keys():
                name = l[0]
                seq = l[1]
                outfile.write(name + " "*(30-len(name)) + seq + "\n")
            else:
                outfile.write(line)



        

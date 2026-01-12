#!/usr/bin/python
# To scale branch length for a tree file
import re, os, sys
if len(sys.argv) != 2:
    print("Usage: <script> <intree>")
    exit()

k = re.compile(":[\d.Ee-]+")

with open(sys.argv[1]) as infile:
    f = infile.read()
    intree = f.split(";")[0]
    blist = re.findall(k, intree)
    lst = k.split(intree)
    outtree = ""
    print(f)
    for i in range(len(blist)):
        bl = float(blist[i][1:]) * 2
        bl = ":" + str(bl)
        outtree = outtree + lst[i] + bl
    outtree = outtree + lst[i] + ";"
    print(outtree)
        
        

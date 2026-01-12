#!/usr/bin/env python
import sys, re, os
from Bio import SeqIO

if len(sys.argv) != 3:
    print("Usage: <Script> <in_root> <outfasta>")
    exit()

k = re.compile("\s+")

inroot = sys.argv[1]
outroot = sys.argv[2]

dic = {}
info = " "*10

for i in sorted(os.listdir(inroot)):
    if i.endswith(".fasta"):
        inpath = os.path.join(inroot, i)
        for seq_record in SeqIO.parse(inpath, "fasta"):
            name = str(seq_record.id)
            sequences = str(seq_record.seq)
            if name not in dic:
                dic[name] = ""
            dic[name] +=  sequences

with open(outroot, "w") as outfile:
    for name in sorted(dic):
        nseq = len(dic[name])
        nsp = len(dic)
        outfile.write("%d\t%d\n\n" % (nsp, nseq))
        break

    for name in sorted(dic):
        spinfo = name + " "*(10-len(name))
        outline = spinfo + dic[name] + "\n"
        outfile.write(outline)
        

    

#!/usr/bin/env python
import sys, re, os
from Bio import SeqIO

if len(sys.argv) != 3:
    print("Usage: <Script> <in_root> <outfasta>")
    exit()

k = re.compile("\s+")
namelist = []
dic = {}


inroot = sys.argv[1]
outroot = sys.argv[2]

for i in sorted(os.listdir(inroot)):
    if i.endswith(".fas"):
        inpath = os.path.join(inroot, i)
        for seq_record in SeqIO.parse(inpath, "fasta"):
            name = str(seq_record.id)
            if name not in namelist:
                namelist.append(name)
                dic[name] = ""

for i in sorted(os.listdir(inroot)):
    if i.endswith(".fas"):
        inpath = os.path.join(inroot, i)
        lst = []
        a = 0
        for seq_record in SeqIO.parse(inpath, "fasta"):
            name = str(seq_record.id)
            lst.append(name)
            sequences = str(seq_record.seq)
            seqlen = len(sequences)
            if a != 0 and seqlen != a:
                print(name, i)
            a = seqlen
            dic[name] +=  sequences
        for name in namelist:
            if name not in lst:
                dic[name] += "-" * seqlen
                
with open(outroot, "w") as outfile:
    for name in sorted(namelist):
        outfile.write(">%s\n" % name)
        outfile.write(dic[name] + "\n\n")
        

    

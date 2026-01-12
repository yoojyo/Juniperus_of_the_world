#!/usr/bin/env python
import sys, re, os
from Bio import SeqIO

if len(sys.argv) != 4:
    print("Usage: <Script> <in_root> <namelist.txt> <outfasta>")
    exit()

k = re.compile("\s+")
namelist = []
dic = {}
with open(sys.argv[2]) as f:
    for line in f:
        l = k.split(line)
        name = l[0]
        namelist.append(name)
        dic[name] = ""

inroot = sys.argv[1]
outroot = sys.argv[3]

for i in sorted(os.listdir(inroot)):
    if i.endswith(".fasta"):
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
            if name not in dic.keys():
                dic[name] = ""
            dic[name] +=  sequences
        for name in namelist:
            if name not in lst:
                dic[name] += "-" * seqlen

info = " "*10
with open(outroot, "w") as outfile:
    for name in sorted(namelist):
        nseq = len(dic[name])
        nsp = len(namelist)
        outfile.write("%d\t%d\n\n" % (nsp, nseq))
        break
    for name in sorted(namelist):
        spinfo = name + " "*(10-len(name))
        outline = spinfo + dic[name] + "\n"
        outfile.write(outline)


    

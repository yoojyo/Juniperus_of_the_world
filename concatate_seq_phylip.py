#!/usr/bin/env python
# -*- coding: utf-8 -*-

import sys, re, os
from Bio import SeqIO

if len(sys.argv) != 3:
    print("Usage: <Script> <in_root> <outfasta>")
    exit()

inroot = sys.argv[1]
outroot = sys.argv[2]

dic = {}

allowed_ext = (".fasta", ".fa", ".fas", ".fna", ".faa", ".filtered.fas")

for filename in sorted(os.listdir(inroot)):
    if filename.endswith(allowed_ext):
        inpath = os.path.join(inroot, filename)
        for seq_record in SeqIO.parse(inpath, "fasta"):
            name = str(seq_record.id).strip()
            seq = str(seq_record.seq).strip()
            if name not in dic:
                dic[name] = ""
            dic[name] += seq

nsp = len(dic)  
nseq = len(next(iter(dic.values()))) if dic else 0  

with open(outroot, "w") as outfile:
    outfile.write(f"{nsp}\t{nseq}\n\n")
    for name in sorted(dic):
        spinfo = name.ljust(10) 
        outfile.write(f"{spinfo}{dic[name]}\n")

#!/usr/bin/env python
import os, sys, re

if len(sys.argv) != 4:
    print("Usage: <Script> <intrees> <in_network> <out_nexus>")
    exit()

with open(sys.argv[2]) as f:
    for line in f:
        net = line
        break


s = """#NEXUS
BEGIN NETWORKS;

Network net = %s

END;


BEGIN TREES;
"""

with open(sys.argv[3], "w") as outfile:
    outfile.write(s % net)
    title = "Tree gt%d = %s"
    count = -1
    with open(sys.argv[1]) as f:
        for line in f:
            count += 1
            outfile.write(title % (count, line))
    outfile.write("\nEND;\n\n")
    outfile.write("BEGIN PHYLONET;\nCalGTProb net (all) -pl 5 ;\nEND;")

print("java -jar /data/soft/PhyloNet/PhyloNet_3.8.2.jar %s" % sys.argv[3])
    

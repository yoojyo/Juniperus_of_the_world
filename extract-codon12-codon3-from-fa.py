# /usr/bin/python3
# Written by MiaoJibin

import os , sys
if len(sys.argv) != 4 : 
    print('Usage:<script><input fasta><output 12 codon fasta><output 3 codon fasta>')
    exit()
infile1 = open(sys.argv[1])
tmpfile1 = open('tmp1.fa' , 'w')
for line in infile1 : 
    line1 = line.replace('\n' , ';;')
    line2 = line1.replace('>' , '\n')
    tmpfile1.write(line2)
infile1.close()
tmpfile1.close()

tmpfile1 = open('tmp1.fa')
outfile12 = open(str(sys.argv[2]) , 'w')
outfile3 = open(str(sys.argv[3]) , 'w')
for line in tmpfile1 : 
    if line.startswith('\n') : 
        continue
    else : 
        line = line.strip()
        linelist = line.split(';;')
        name = '>' + linelist[0] + '\n'
        outfile12.write(name)
        outfile3.write(name)
        dna = ''.join(linelist[1:])
        dnalength = len(dna)

        coden12list = []
        start , end = 0 , 2
        while end <= dnalength : 
            coden12 = dna[start : end]
            coden12list.append(coden12)
            start+=3
            end+=3
            newline12 = ''.join(coden12list)
        outfile12.write(newline12 + '\n')
        
        coden3list = []
        start , end = 2 , 3
        while end <= dnalength : 
            coden3 = dna[start : end]
            coden3list.append(coden3)
            start+=3
            end+=3
            newline3 = ''.join(coden3list)
        outfile3.write(newline3 + '\n')
tmpfile1.close()
outfile12.close()
outfile3.close()

os.remove('tmp1.fa')

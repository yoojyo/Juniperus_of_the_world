#!/usr/bin/env python3
import sys, os
import argparse
from Bio import SeqIO

def fasta_to_nexus(input_fasta, output_nexus, datatype="dna"):
    # 读取序列
    records = list(SeqIO.parse(input_fasta, "fasta"))
    if not records:
        raise ValueError(f"未在 {input_fasta} 中读到任何序列。")

    # 统一ID并检查长度一致
    ids = []
    lengths = set()
    for r in records:
        r.id = r.id.replace(" ", "_")
        r.name = r.id
        r.description = ""
        ids.append(r.id)
        lengths.add(len(r.seq))

    if len(lengths) != 1:
        # 给出详细提示
        lens = {r.id: len(r.seq) for r in records}
        raise ValueError(
            "FASTA 不是比对后的等长序列（nchar不一致）。"
            f" 序列长度统计：{lens}"
        )

    ntax = len(records)
    nchar = list(lengths)[0]

    # 创建输出目录
    outdir = os.path.dirname(os.path.abspath(output_nexus))
    if outdir and not os.path.exists(outdir):
        os.makedirs(outdir, exist_ok=True)

    datatype = datatype.lower()
    if datatype not in {"dna", "protein", "rna", "standard"}:
        raise ValueError(f"datatype 非法：{datatype}，可选：dna / rna / protein / standard")

    # 写 NEXUS
    with open(output_nexus, "w") as nex:
        nex.write("#NEXUS\n")
        nex.write("Begin data;\n")
        nex.write(f"  Dimensions ntax={ntax} nchar={nchar};\n")
        nex.write(f"  Format datatype={datatype} missing=? gap=-;\n")
        nex.write("  Matrix\n")
        for rec in records:
            seq = str(rec.seq).upper()
            # 可选：把点号替换为缺失符
            seq = seq.replace(".", "?")
            nex.write(f"  {rec.id}\t{seq}\n")
        nex.write("  ;\nEnd;\n\n")
        # 顺手写一段 PAUP 区块，方便直接跑
        nex.write("Begin paup;\n")
        nex.write("  set criterion=parsimony;\n")
        nex.write("  hsearch addseq=random nreps=100 swap=tbr;\n")
        nex.write("  savetrees file=parsimony_tree.tre brlens=yes replace;\n")
        nex.write("End;\n")

    print(f"✔ 已生成 NEXUS：{output_nexus}")
    print(f"   ntax={ntax}, nchar={nchar}, datatype={datatype}")

def main():
    ap = argparse.ArgumentParser(
        description="Convert FASTA alignment to NEXUS (PAUP-ready)."
    )
    ap.add_argument("input_fasta", help="输入 FASTA 比对文件")
    ap.add_argument("output_nexus", help="输出 NEXUS 文件路径")
    ap.add_argument("datatype", nargs="?", default="dna",
                    help="数据类型：dna / rna / protein / standard（默认 dna）")
    args = ap.parse_args()

    fasta_to_nexus(args.input_fasta, args.output_nexus, args.datatype)

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        sys.stderr.write(f"[错误] {e}\n")
        sys.exit(1)

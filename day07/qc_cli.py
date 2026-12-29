# Lesson 7: Real Command-Line Interface (CLI) Tool using argparse

import argparse
import csv
from Bio import SeqIO
from Bio.SeqUtils.ProtParam import ProteinAnalysis

# 1. Set up command-line flags (--input and --output)
parser = argparse.ArgumentParser(description="Biophysical Protein QC CLI Tool")
parser.add_argument("-i", "--input", required=True, help="Path to input FASTA file")
parser.add_argument("-o", "--output", required=True, help="Path to output CSV report")
args = parser.parse_args()

# 2. Run the QC pipeline using the user's chosen files
count = 0
with open(args.output, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Sequence_ID", "Length_aa", "MW_kDa", "pI", "Instability_Index", "GRAVY", "Status"])

    for record in SeqIO.parse(args.input, "fasta"):
        seq_str = str(record.seq)
        analyzer = ProteinAnalysis(seq_str)

        mw_kda = round(analyzer.molecular_weight() / 1000, 2)
        pi = round(analyzer.isoelectric_point(), 2)
        instability = round(analyzer.instability_index(), 2)
        gravy = round(analyzer.gravy(), 2)
        status = "STABLE" if instability < 40 else "UNSTABLE"

        writer.writerow([record.id, len(seq_str), mw_kda, pi, instability, gravy, status])
        count = count + 1

print(f"Done! Analyzed {count} proteins from {args.input} -> saved to {args.output}")

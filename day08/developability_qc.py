# Lesson 8: Error Handling (try/except) & mAb Developability Motif Scanner

import argparse
import csv
from Bio import SeqIO
from Bio.SeqUtils.ProtParam import ProteinAnalysis

def count_deamidation_sites(seq):
    # NG and NS motifs are classic antibody deamidation liabilities
    return seq.count("NG") + seq.count("NS")

def count_aggregation_patches(seq):
    # Triple hydrophobic stretches increase aggregation risk
    patches = ["VVV", "III", "LLL", "FFF", "WWW"]
    total = 0
    for motif in patches:
        total = total + seq.count(motif)
    return total

parser = argparse.ArgumentParser(description="Biologics Developability & QC Scanner")
parser.add_argument("-i", "--input", required=True, help="Input FASTA file")
parser.add_argument("-o", "--output", required=True, help="Output CSV report")
args = parser.parse_args()

with open(args.output, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["ID", "Length", "MW_kDa", "pI", "GRAVY", "Deamidation_Sites", "Agg_Patches", "QC_Note"])

    for record in SeqIO.parse(args.input, "fasta"):
        seq_str = str(record.seq).upper()
        try:
            analyzer = ProteinAnalysis(seq_str)
            mw_kda = round(analyzer.molecular_weight() / 1000, 2)
            pi = round(analyzer.isoelectric_point(), 2)
            gravy = round(analyzer.gravy(), 2)
            deam = count_deamidation_sites(seq_str)
            agg = count_aggregation_patches(seq_str)

            note = "PASS" if (deam <= 2 and agg == 0) else "REVIEW_HOTSPOTS"
            writer.writerow([record.id, len(seq_str), mw_kda, pi, gravy, deam, agg, note])
        except ValueError as err:
            print(f"Skipping invalid sequence {record.id}: {err}")

print("Developability QC report saved to:", args.output)

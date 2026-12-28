# Lesson 6: Exporting Biophysical Protein QC Results to a CSV File

import csv
from Bio import SeqIO
from Bio.SeqUtils.ProtParam import ProteinAnalysis

output_csv = "day06/protein_qc_report.csv"

with open(output_csv, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Sequence_ID", "Length_aa", "MW_kDa", "pI", "Instability_Index", "GRAVY", "Status"])

    for record in SeqIO.parse("day04/proteins.fasta", "fasta"):
        seq_str = str(record.seq)
        analyzer = ProteinAnalysis(seq_str)

        mw_kda = round(analyzer.molecular_weight() / 1000, 2)
        pi = round(analyzer.isoelectric_point(), 2)
        instability = round(analyzer.instability_index(), 2)
        gravy = round(analyzer.gravy(), 2)
        status = "STABLE" if instability < 40 else "UNSTABLE"

        writer.writerow([record.id, len(seq_str), mw_kda, pi, instability, gravy, status])

print("Report successfully saved to:", output_csv)

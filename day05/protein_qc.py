# Lesson 5: Biopython FASTA Parsing & Biophysical Protein QC

from Bio import SeqIO
from Bio.SeqUtils.ProtParam import ProteinAnalysis

print("ID | Length | MW (kDa) | pI | Instability | GRAVY | Status")
print("-" * 68)

for record in SeqIO.parse("day04/proteins.fasta", "fasta"):
    seq_str = str(record.seq)
    analyzer = ProteinAnalysis(seq_str)

    mw_kda = analyzer.molecular_weight() / 1000
    pi = analyzer.isoelectric_point()
    instability = analyzer.instability_index()
    gravy = analyzer.gravy()

    status = "STABLE" if instability < 40 else "UNSTABLE"

    print(f"{record.id} | {len(seq_str)} aa | {mw_kda:.2f} kDa | pI {pi:.2f} | {instability:.1f} | {gravy:.2f} | {status}")

# Day  1 Memory Lock: DNA to mRNA Transcription

dna = "ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG"

# 1. Transcribe DNA to mRNA (replace T with U)
mrna = dna.replace("T", "U")

# 2. Count Uracil (U) bases in the mRNA
u_count = mrna.count("U")

# 3. Print results
print("Original DNA :", dna)
print("Transcribed mRNA:", mrna)
print("Total Uracil (U) bases:", u_count)

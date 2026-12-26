# Day 1: DNA Sequence Basics & GC Content Calculator

dna_seq = "ATGCGATACGCTTGA"

# 1. Measure sequence length
seq_length = len(dna_seq)

# 2. Count each nucleotide base
count_a = dna_seq.count("A")
count_t = dna_seq.count("T")
count_g = dna_seq.count("G")
count_c = dna_seq.count("C")

# 3. Calculate GC Content percentage
gc_percent = ((count_g + count_c) / seq_length) * 100

print("DNA Sequence:", dna_seq)
print("Total Length:", seq_length, "bp")
print(f"Base Counts -> A:{count_a}, T:{count_t}, G:{count_g}, C:{count_c}")
print(f"GC Content: {gc_percent:.2f}%")

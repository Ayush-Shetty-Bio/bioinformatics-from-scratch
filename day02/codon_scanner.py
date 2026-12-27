# Day 2. Memory Lock: mRNA start and stop Codon scanner

mrna = "AUGGCCAUUGUAAUGGGCCGCUGAAAG"

# 1. Check for the AUG start codon at the beginning
if mrna.startswith("AUG"):
   print("start codon AUG found!")
else:
    print("No AUG start codon at beginning.")

# 2. Scan the mRNA 3 bases (1 codon) at a time
for i in range(0, len(mrna), 3):
    codon = mrna[i:i+3]


    if codon == "UAA" or codon == "UAG" or codon == "UGA":
        print(f"stop codon {codon} found at index {i}!")
        break
    else:
        print(f"codon {i//3 + 1}: {codon}")


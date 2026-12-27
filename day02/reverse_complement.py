# Lesson 2: Loops, Conditionals & DNA Reverse Complement

dna_seq = "ATGCGATACGCTTGA"
complement = ""

# 1. Loop through each base and build complement
for base in dna_seq:
          if base == "A":
              complement = complement + "T"
          elif base == "T":
              complement = complement + "A"
          elif base == "G":
              complement = complement + "C"
          elif base == "C":
              complement = complement + "G"
          else:
              complement = complement + "N"

# 2. Reverse the complement string
rev_complement = complement[::-1]

print("5' Original DNA     :", dna_seq)
print("3' Complement       :", complement)
print("5' Rev Complement   :", rev_complement)

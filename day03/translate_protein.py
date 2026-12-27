# Lesson 3: Dictionaries & Functions - mRNA to Protein Transltaor

# 1. Dictionary mapping codons to 1-letter amino acids 
codon_table = {
    "AUG": "M",  # Start (Methionine)
    "GCC": "A",  # Alanine
    "AUU": "I",  # Isoleucine
    "GUA": "V",  # Valine
    "GGG": "G",  # Glycine
    "CGC": "R",  # Arginine
    "UGA": "*",  # Stop
    "UAA": "*",  # Stop
    "UAG": "*",  # Stop
}

# 2. Define a resuable function
def translate_mrna(mrna_seq):
    protein = ""
    for i in range(0, len(mrna_seq), 3):
        codon = mrna_seq[i:i+3]
        amino_acid = codon_table.get(codon, "X")  # "X" if unknown codon 
        if amino_acid == "*":
            break
        protein = protein + amino_acid
    return protein

# 3. Test the function on an mRNA sequence
sample_mrna = "AUGGCCAUUGUAAUGGGCCGCUGA"
peptide = translate_mrna(sample_mrna)

print("Input mRNA      :", sample_mrna)
print("Translated peptide:", peptide)
print("Peptide Length  :", len(peptide), "amino acids")
 

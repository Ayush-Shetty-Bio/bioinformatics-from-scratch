# Lesson 4. Reading & Parsing Multi-Sequence FASTA Files

def parse_fasta(filepath):
    sequences = {}
    current_id = ""

    with open(filepath, "r") as file:
        for line in file:
            line = line.strip()  # Remove hidden newline \n characters
            if line.startswith(">"):
                current_id = line[1:].split()[0]  # Grab header ID after '>'
                sequences[current_id] = ""
            else:
                sequences[current_id] = sequences[current_id] + line

    return sequences

# Run parser on our FASTA file
fasta_data = parse_fasta("day04/proteins.fasta")

print("Total sequences loaded:", len(fasta_data))
for seq_id, seq in fasta_data.items():
    cys_count = seq.count("C")  #Disulfide-forming Cysteines (critical for mAbs!)
    print(f"ID: {seq_id} | Length: {len(seq)} aa | Cysteines (C): {cys_count}")

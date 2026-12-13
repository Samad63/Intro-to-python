dna  = "ATGCGATACGCTTGA"
print(dna.find("GC"), dna.find("GC", 4))
print(dna.count("A"), dna.count("GC"))
print(dna.startswith("ATG"), dna.endswith("TGA"))
print(dna.replace("T", "U")) # DNA -> RNA
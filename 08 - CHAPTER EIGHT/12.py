STOP_CODONS = {"TAG", "TAA", "TGA"}


def findGenes(genome):
    genes = []
    i = 0
    while i <= len(genome) - 3:
        if genome[i:i + 3] == "ATG":
            j = i + 3
            gene = ""
            valid = True
            found_stop = False
            while j <= len(genome) - 3:
                triplet = genome[j:j + 3]
                if triplet in STOP_CODONS:
                    found_stop = True
                    break
                elif triplet == "ATG":
                    valid = False
                    break
                else:
                    gene += triplet
                    j += 3
            if valid and found_stop and len(gene) > 0:
                genes.append(gene)
        i += 1
    return genes


genome = input("Enter a genome string: ")

genes = findGenes(genome)

if genes:
    for gene in genes:
        print(gene)
else:
    print("no gene is found")

print("kilograms\tpounds\t|\tpounds\tkilograms")
for i in range(1, 200):
    pounds = i * 2.20462
    kilograms = i / 2.20462
    print(f"{i}\t{pounds:.2f}\t|\t{i}\t{kilograms:.2f}")
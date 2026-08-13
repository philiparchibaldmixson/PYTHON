print("miles\tkilometers\t|\tkilometers\tmiles")
for i in range(1, 200):
    kilometers = i * 1.60934
    miles = i / 1.60934
    print(f"{i}\t{kilometers:.2f}\t|\t{i}\t{miles:.2f}")
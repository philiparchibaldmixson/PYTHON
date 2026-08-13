def getPentagonalNumber(n):
    return n * (3 * n - 1) // 2


def main():
    print(f"{'n':<5} {'Pentagonal Number'}")
    print("-" * 25)
    for i in range(1, 11):
        print(f"{i:<5} {getPentagonalNumber(i)}")


main()

zodiac = ["Monkey", "Rooster", "Dog", "Pig", "Rat", "Ox",
          "Tiger", "Rabbit", "Dragon", "Snake", "Horse", "Goat"]

year = int(input("Enter a year: "))
print(f"{year} is the year of the {zodiac[year % 12]}")

import math

n = int(input("Enter the number of cities: "))
coords = list(map(float, input("Enter the coordinates of the cities: ").split()))
cities = [[coords[i], coords[i + 1]] for i in range(0, n * 2, 2)]


def totalDistance(city, others):
    return sum(math.sqrt((city[0] - c[0])**2 + (city[1] - c[1])**2) for c in others)


central = min(cities, key=lambda c: totalDistance(c, cities))
print(f"The central city is at ({central[0]}, {central[1]})")

import math

print("Degrees\tSine\tCosine")
for degrees in range(0, 361, 10):
    radians = math.radians(degrees)
    sine = math.sin(radians)
    cosine = math.cos(radians)
    print(f"{degrees}\t{sine:.4f}\t{cosine:.4f}")
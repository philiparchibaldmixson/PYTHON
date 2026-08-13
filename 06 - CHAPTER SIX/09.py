# Converts from feet to meters
def footToMeter(foot):
    return 0.305 * foot


# Converts from meters to feet
def meterToFoot(meter):
    return meter / 0.305


print(f"{'Feet':<11} {'Meters':<10} | {'Meters':<13} {'Feet'}")
print("-" * 50)
for foot, meter in zip(range(1, 11), range(20, 66, 5)):
    print(f"{float(foot):<11} {footToMeter(foot):<10.3f} | {float(meter):<13} {meterToFoot(meter):.3f}")

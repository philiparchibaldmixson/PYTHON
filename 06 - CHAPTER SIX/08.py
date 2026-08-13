# Converts from Celsius to Fahrenheit
def celsiusToFahrenheit(celsius):
    return (9 / 5) * celsius + 32


# Converts from Fahrenheit to Celsius
def fahrenheitToCelsius(fahrenheit):
    return (5 / 9) * (fahrenheit - 32)


print(f"{'Celsius':<13} {'Fahrenheit':<13} | {'Fahrenheit':<13} {'Celsius'}")
print("-" * 55)
for i, f_val in zip(range(40, 30, -1), range(120, 20, -10)):
    print(f"{float(i):<13} {celsiusToFahrenheit(i):<13.1f} | {float(f_val):<13} {fahrenheitToCelsius(f_val):.2f}")

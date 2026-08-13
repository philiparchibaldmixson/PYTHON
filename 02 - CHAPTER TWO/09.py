fahrenheit = eval(input("Enter temperature in Fahrenheit between -58 and 41: "))
windSpeed = eval(input("Enter wind speed (>=2) in miles per hour: "))
windChill = 35.74 + (0.6215 * fahrenheit) - (35.75 * (windSpeed ** 0.16)) + (0.4275 * fahrenheit * (windSpeed ** 0.16))
print(f"The wind chill index is {windChill}")
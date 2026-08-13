T = float(input("Enter the temperature in Fahrenheit between -58°F and 41°F: "))
V = float(input("Enter the wind speed (>= 2) in miles per hour: "))

validTemp = -58 <= T <= 41
validWind = V >= 2

if validTemp and validWind:
    windChill = 35.74 + 0.6215 * T - 35.75 * (V ** 0.16) + 0.4275 * T * (V ** 0.16)
    print("The wind-chill temperature is {0:.2f}°F".format(windChill))
elif not validTemp and not validWind:
    print("The temperature and wind speed are both invalid")
elif not validTemp:
    print("The temperature is invalid")
else:
    print("The wind speed is invalid")

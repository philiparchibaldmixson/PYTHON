import time

letter = chr(65 + int(time.time()) % 26)
print("A random uppercase letter:", letter)

import time

seconds = int(input("Enter the number of seconds: "))

while seconds > 0:
    print(f"{seconds} {'second' if seconds == 1 else 'seconds'} remaining")
    time.sleep(1)
    seconds -= 1

print("Stopped")

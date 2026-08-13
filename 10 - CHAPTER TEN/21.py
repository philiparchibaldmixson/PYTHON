lockers = [False] * 101  # index 0 unused; lockers 1-100

for student in range(1, 101):
    for locker in range(student, 101, student):
        lockers[locker] = not lockers[locker]

print("Open lockers:", *[i for i in range(1, 101) if lockers[i]])

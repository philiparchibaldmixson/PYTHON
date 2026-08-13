import random
import time

correct_count = 0
start_time = time.time()

for i in range(1, 11):
    n1 = random.randint(1, 15)
    n2 = random.randint(1, 15)
    answer = int(input(f"Question {i}: What is {n1} + {n2}? "))
    if answer == n1 + n2:
        print("Correct!")
        correct_count += 1
    else:
        print(f"Wrong. The correct answer is {n1 + n2}")

elapsed_time = time.time() - start_time

print(f"\nCorrect count is {correct_count} out of 10")
print(f"Test time is {elapsed_time:.1f} seconds")

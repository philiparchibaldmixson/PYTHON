import os

def countFiles(directory):
    count = 0
    for entry in os.listdir(directory):
        path = os.path.join(directory, entry)
        if os.path.isfile(path):
            count += 1
        elif os.path.isdir(path):
            count += countFiles(path)
    return count

directory = input("Enter a directory path: ")
print(f"The number of files in \"{directory}\" is {countFiles(directory)}")

import urllib.request

url = "http://cs.armstrong.edu/liang/data/Lincoln.txt"

with urllib.request.urlopen(url) as response:
    content = response.read().decode("utf-8")

print(f"The number of words in the file is {len(content.split())}")

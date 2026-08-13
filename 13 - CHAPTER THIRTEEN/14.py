import tkinter as tk
import urllib.request

url = input("Enter a URL: ")

with urllib.request.urlopen(url) as response:
    lines = [line.strip() for line in response.read().decode("utf-8").splitlines() if line.strip()]

n = int(lines[0])
positions = {}
edges = set()

for line in lines[1:]:
    parts = list(map(int, line.split()))
    u, x, y = parts[0], parts[1], parts[2]
    positions[u] = (x, y)
    for v in parts[3:]:
        edges.add((min(u, v), max(u, v)))

root = tk.Tk()
root.title("Graph")

canvas = tk.Canvas(root, width=300, height=250, bg="white")
canvas.pack()

SCALE = 2
OFFSET = 20
RADIUS = 15

for u, v in edges:
    x1, y1 = positions[u]
    x2, y2 = positions[v]
    canvas.create_line(x1 * SCALE + OFFSET, y1 * SCALE + OFFSET,
                       x2 * SCALE + OFFSET, y2 * SCALE + OFFSET)

for u, (x, y) in positions.items():
    cx, cy = x * SCALE + OFFSET, y * SCALE + OFFSET
    canvas.create_oval(cx - RADIUS, cy - RADIUS, cx + RADIUS, cy + RADIUS,
                       fill="white", outline="black")
    canvas.create_text(cx, cy, text=str(u))

root.mainloop()

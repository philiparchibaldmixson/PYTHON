import tkinter
import random

WIDTH, HEIGHT = 600, 400
MARGIN = 40

counts = [0] * 26
for _ in range(1000):
    counts[random.randint(0, 25)] += 1

window = tkinter.Tk()
window.title("Letter Frequency Histogram")
canvas = tkinter.Canvas(window, width=WIDTH, height=HEIGHT, bg="white")
canvas.pack()

max_count = max(counts)
bar_width = (WIDTH - 2 * MARGIN) / 26
scale = (HEIGHT - 2 * MARGIN) / max_count

for i, c in enumerate(counts):
    x1 = MARGIN + i * bar_width
    y1 = HEIGHT - MARGIN - c * scale
    x2 = x1 + bar_width - 2
    y2 = HEIGHT - MARGIN
    canvas.create_rectangle(x1, y1, x2, y2, fill="blue")
    canvas.create_text(x1 + bar_width / 2, HEIGHT - MARGIN + 10,
                       text=chr(ord('a') + i), font=("Arial", 7))
    canvas.create_text(x1 + bar_width / 2, y1 - 6,
                       text=str(c), font=("Arial", 6))

window.mainloop()

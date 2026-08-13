import tkinter as tk
from tkinter import filedialog, messagebox
import os

CANVAS_W, CANVAS_H = 560, 340
MARGIN_LEFT, MARGIN_BOTTOM = 30, 30

def browse():
    path = filedialog.askopenfilename(
        filetypes=[("Text files", "*.txt"), ("Python files", "*.py"), ("All files", "*.*")]
    )
    if path:
        entryVar.set(path)

def showResult():
    filename = entryVar.get().strip()
    if not os.path.exists(filename):
        messagebox.showerror("Error", f"File '{filename}' does not exist.")
        return

    counts = [0] * 26
    with open(filename, "r") as f:
        for line in f:
            for ch in line.upper():
                if ch.isalpha():
                    counts[ord(ch) - ord('A')] += 1

    drawHistogram(counts)

def drawHistogram(counts):
    canvas.delete("all")
    maxCount = max(counts) if max(counts) > 0 else 1
    barW = (CANVAS_W - MARGIN_LEFT) // 26
    chartH = CANVAS_H - MARGIN_BOTTOM - 20  # space for count labels on top

    for i, c in enumerate(counts):
        x0 = MARGIN_LEFT + i * barW
        barH = int(c / maxCount * chartH)
        y0 = CANVAS_H - MARGIN_BOTTOM - barH
        y1 = CANVAS_H - MARGIN_BOTTOM
        x1 = x0 + barW - 2

        canvas.create_rectangle(x0, y0, x1, y1, fill="red", outline="black")
        # letter label below bar
        canvas.create_text(x0 + barW // 2, CANVAS_H - MARGIN_BOTTOM + 12,
                           text=chr(ord('A') + i), font=("Arial", 7))
        # count above bar
        if c > 0:
            canvas.create_text(x0 + barW // 2, y0 - 8,
                               text=str(c), font=("Arial", 7))

root = tk.Tk()
root.title("Letter Occurrence Histogram")

topFrame = tk.Frame(root, padx=10, pady=8)
topFrame.pack(fill=tk.X)

tk.Label(topFrame, text="Filename:").pack(side=tk.LEFT)
entryVar = tk.StringVar()
tk.Entry(topFrame, textvariable=entryVar, width=40).pack(side=tk.LEFT, padx=5)
tk.Button(topFrame, text="Browse", command=browse).pack(side=tk.LEFT)
tk.Button(topFrame, text="Show Result", command=showResult).pack(side=tk.LEFT, padx=5)

canvas = tk.Canvas(root, width=CANVAS_W, height=CANVAS_H, bg="white")
canvas.pack(padx=10, pady=(0, 10))

root.mainloop()

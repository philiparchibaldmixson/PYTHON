import tkinter as tk
from tkinter import messagebox

ROWS, COLS = 6, 7

# Sample initial values matching the textbook figure
initial = [
    [0, 1, 0, 3, 1, 6, 1],
    [0, 1, 6, 8, 6, 0, 1],
    [5, 6, 2, 1, 8, 2, 9],
    [6, 5, 6, 1, 1, 9, 1],
    [1, 3, 6, 1, 4, 0, 7],
    [3, 3, 3, 3, 4, 0, 7],
]


def findConsecutiveFour(values):
    """Returns list of (r,c) cells forming the first sequence of 4, or empty list."""
    directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
    for r in range(ROWS):
        for c in range(COLS):
            v = values[r][c]
            for dr, dc in directions:
                cells = [(r + k * dr, c + k * dc) for k in range(4)]
                if all(0 <= rr < ROWS and 0 <= cc < COLS and values[rr][cc] == v
                       for rr, cc in cells):
                    return cells
    return []


def resetColors():
    for r in range(ROWS):
        for c in range(COLS):
            entries[r][c].config(bg="white")


def solve():
    resetColors()
    values = []
    for r in range(ROWS):
        row = []
        for c in range(COLS):
            try:
                row.append(int(entries[r][c].get()))
            except ValueError:
                messagebox.showerror("Input Error", f"Invalid value at row {r}, column {c}.")
                return
        values.append(row)

    cells = findConsecutiveFour(values)
    if cells:
        for r, c in cells:
            entries[r][c].config(bg="yellow")
    else:
        messagebox.showinfo("Result", "No four consecutive equal numbers found.")


root = tk.Tk()
root.title("Four Consecutive Equal Numbers")

entries = []
for r in range(ROWS):
    row_entries = []
    for c in range(COLS):
        e = tk.Entry(root, width=4, justify="center", font=("Arial", 14))
        e.grid(row=r, column=c, padx=2, pady=2)
        e.insert(0, str(initial[r][c]))
        row_entries.append(e)
    entries.append(row_entries)

btn = tk.Button(root, text="Solve", font=("Arial", 12), command=solve)
btn.grid(row=ROWS, column=0, columnspan=COLS, pady=8)

root.mainloop()

import tkinter as tk
import random

N = 10


def findLargestBlock(matrix):
    dp = [[0] * N for _ in range(N)]
    max_size, max_r, max_c = 0, 0, 0
    for r in range(N):
        for c in range(N):
            if matrix[r][c] == 1:
                dp[r][c] = (min(dp[r-1][c], dp[r][c-1], dp[r-1][c-1]) + 1
                            if r > 0 and c > 0 else 1)
                if dp[r][c] > max_size:
                    max_size = dp[r][c]
                    max_r, max_c = r, c
    # collect cells of the largest square (bottom-right corner at max_r, max_c)
    return {(r, c)
            for r in range(max_r - max_size + 1, max_r + 1)
            for c in range(max_c - max_size + 1, max_c + 1)}


def resetColors():
    for r in range(N):
        for c in range(N):
            entries[r][c].config(bg="white")


def refresh():
    resetColors()
    for r in range(N):
        for c in range(N):
            entries[r][c].delete(0, tk.END)
            entries[r][c].insert(0, str(random.randint(0, 1)))


def findBlock():
    resetColors()
    matrix = [[int(entries[r][c].get()) if entries[r][c].get() in ("0", "1") else 0
               for c in range(N)] for r in range(N)]
    for r, c in findLargestBlock(matrix):
        entries[r][c].config(bg="yellow")


root = tk.Tk()
root.title("Largest Block of 1s")

grid_frame = tk.Frame(root)
grid_frame.pack(padx=10, pady=10)

entries = []
for r in range(N):
    row_entries = []
    for c in range(N):
        e = tk.Entry(grid_frame, width=3, justify="center",
                     font=("Arial", 13), relief="solid", bd=1)
        e.grid(row=r, column=c, padx=1, pady=1)
        row_entries.append(e)
    entries.append(row_entries)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=(0, 10))
tk.Button(btn_frame, text="Refresh", font=("Arial", 11),
          command=refresh).pack(side="left", padx=6)
tk.Button(btn_frame, text="Find Largest Block", font=("Arial", 11),
          command=findBlock).pack(side="left", padx=6)

refresh()
root.mainloop()

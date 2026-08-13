import tkinter as tk
from tkinter import messagebox
import copy


def isValid(board, row, col, num):
    if num in board[row]:
        return False
    if num in (board[r][col] for r in range(9)):
        return False
    br, bc = (row // 3) * 3, (col // 3) * 3
    for r in range(br, br + 3):
        for c in range(bc, bc + 3):
            if board[r][c] == num:
                return False
    return True


def solve(board):
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                for num in range(1, 10):
                    if isValid(board, r, c, num):
                        board[r][c] = num
                        if solve(board):
                            return True
                        board[r][c] = 0
                return False
    return True


def readBoard():
    board = []
    for r in range(9):
        row = []
        for c in range(9):
            val = entries[r][c].get().strip()
            if val == "":
                row.append(0)
            elif val.isdigit() and 1 <= int(val) <= 9:
                row.append(int(val))
            else:
                messagebox.showerror("Input Error", f"Invalid value at row {r+1}, col {c+1}.")
                return None
        board.append(row)
    return board


def onSolve():
    board = readBoard()
    if board is None:
        return
    given = [[board[r][c] != 0 for c in range(9)] for r in range(9)]
    solution = copy.deepcopy(board)
    if solve(solution):
        for r in range(9):
            for c in range(9):
                entries[r][c].config(state="normal")
                entries[r][c].delete(0, tk.END)
                entries[r][c].insert(0, str(solution[r][c]))
                # color: blue for given clues, black for solved cells
                entries[r][c].config(fg="blue" if given[r][c] else "black")
    else:
        messagebox.showinfo("No Solution", "This puzzle has no solution.")


def onClear():
    for r in range(9):
        for c in range(9):
            entries[r][c].delete(0, tk.END)
            entries[r][c].config(fg="blue")


root = tk.Tk()
root.title("Sudoku Solver")
root.resizable(False, False)

frame = tk.Frame(root, bg="black")
frame.pack(padx=10, pady=10)

entries = []
for r in range(9):
    row_entries = []
    for c in range(9):
        # extra padding to visually separate 3x3 boxes
        px = (3 if c % 3 == 0 and c != 0 else 1, 1)
        py = (3 if r % 3 == 0 and r != 0 else 1, 1)
        e = tk.Entry(frame, width=2, justify="center",
                     font=("Arial", 18, "bold"), fg="blue",
                     relief="flat", bd=1, highlightthickness=1,
                     highlightbackground="gray")
        e.grid(row=r, column=c, padx=px, pady=py, ipadx=4, ipady=4)
        row_entries.append(e)
    entries.append(row_entries)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=(0, 10))
tk.Button(btn_frame, text="Solve", font=("Arial", 12), width=8,
          command=onSolve).pack(side="left", padx=5)
tk.Button(btn_frame, text="Clear", font=("Arial", 12), width=8,
          command=onClear).pack(side="left", padx=5)

# pre-load an example puzzle (0 = empty)
example = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]
for r in range(9):
    for c in range(9):
        if example[r][c] != 0:
            entries[r][c].insert(0, str(example[r][c]))

root.mainloop()

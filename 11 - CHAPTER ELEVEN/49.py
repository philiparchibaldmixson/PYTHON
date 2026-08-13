import tkinter as tk
import random

CELL = 100
PAD = 20
SIZE = CELL * 3 + PAD * 2  # 340


def drawBoard():
    canvas.delete("all")
    # Grid lines
    for i in range(1, 3):
        canvas.create_line(PAD + i * CELL, PAD, PAD + i * CELL, SIZE - PAD, width=3)
        canvas.create_line(PAD, PAD + i * CELL, SIZE - PAD, PAD + i * CELL, width=3)

    # Random board: each cell is X, O, or empty
    board = [random.choice(["X", "O", ""]) for _ in range(9)]
    for idx, token in enumerate(board):
        r, c = divmod(idx, 3)
        cx = PAD + c * CELL + CELL // 2
        cy = PAD + r * CELL + CELL // 2
        if token == "X":
            offset = 30
            canvas.create_line(cx - offset, cy - offset, cx + offset, cy + offset,
                                width=5, fill="blue")
            canvas.create_line(cx + offset, cy - offset, cx - offset, cy + offset,
                                width=5, fill="blue")
        elif token == "O":
            r_off = 35
            canvas.create_oval(cx - r_off, cy - r_off, cx + r_off, cy + r_off,
                                width=5, outline="red")


root = tk.Tk()
root.title("Tic-Tac-Toe")
root.resizable(False, False)

canvas = tk.Canvas(root, width=SIZE, height=SIZE, bg="white")
canvas.pack(padx=10, pady=10)

tk.Button(root, text="Refresh", font=("Arial", 12), command=drawBoard).pack(pady=(0, 10))

drawBoard()
root.mainloop()

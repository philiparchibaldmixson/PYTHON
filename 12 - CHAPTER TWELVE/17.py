import tkinter as tk
import tkinter.messagebox as mb
import random
import re
from itertools import permutations, product

SUIT_SYMBOLS = ["\u2660", "\u2665", "\u2666", "\u2663"]
RANK_NAMES   = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
RANK_VALUES  = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
OPS = ['+', '-', '*', '/']


def find_solution(values):
    """Return an expression string equalling 24, or None if impossible."""
    for nums in permutations(values):
        a, b, c, d = nums
        for op1, op2, op3 in product(OPS, repeat=3):
            exprs = [
                f"(({a} {op1} {b}) {op2} {c}) {op3} {d}",
                f"({a} {op1} ({b} {op2} {c})) {op3} {d}",
                f"({a} {op1} {b}) {op2} ({c} {op3} {d})",
                f"{a} {op1} (({b} {op2} {c}) {op3} {d})",
                f"{a} {op1} ({b} {op2} ({c} {op3} {d}))",
            ]
            for expr in exprs:
                try:
                    if abs(eval(expr) - 24) < 1e-9:
                        return expr
                except ZeroDivisionError:
                    pass
    return None


class Game24(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("24-Point Card Game")
        self.resizable(False, False)

        self.canvas = tk.Canvas(self, width=480, height=180, bg='green')
        self.canvas.pack(pady=6)

        expr_frame = tk.Frame(self)
        expr_frame.pack(pady=2)
        tk.Label(expr_frame, text="Enter expression:").pack(side='left')
        self.expr_entry = tk.Entry(expr_frame, width=30)
        self.expr_entry.pack(side='left', padx=4)
        tk.Button(expr_frame, text="Verify",
                  command=self._verify).pack(side='left', padx=2)

        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=4)
        tk.Button(btn_frame, text="Refresh",
                  command=self._refresh).pack(side='left', padx=6)
        tk.Button(btn_frame, text="Find Solution",
                  command=self._find).pack(side='left', padx=6)

        self.sol_label = tk.Label(self, text="", font=('Courier', 11),
                                  fg='white', bg='darkgreen', width=50)
        self.sol_label.pack(pady=(0, 6))

        self.cards = []
        self._refresh()

    # ---------------------------------------------------------------- helpers

    def _pick(self):
        indices = random.sample(range(52), 4)
        return [(RANK_NAMES[i % 13], SUIT_SYMBOLS[i // 13],
                 RANK_VALUES[i % 13]) for i in indices]

    def _draw(self):
        self.canvas.delete('all')
        for i, (rank, sym, val) in enumerate(self.cards):
            x, y = 30 + i * 110, 20
            self.canvas.create_rectangle(x, y, x + 90, y + 130,
                                         fill='white', outline='black', width=2)
            color = 'red' if sym in ('\u2665', '\u2666') else 'black'
            self.canvas.create_text(x + 10, y + 10, text=rank, anchor='nw',
                                    font=('Arial', 14, 'bold'), fill=color)
            self.canvas.create_text(x + 45, y + 65, text=sym,
                                    font=('Arial', 36), fill=color)
            self.canvas.create_text(x + 80, y + 120, text=rank, anchor='se',
                                    font=('Arial', 14, 'bold'), fill=color)
            self.canvas.create_text(x + 45, y + 148, text=f"= {val}",
                                    font=('Arial', 9), fill='gray')

    # ---------------------------------------------------------------- actions

    def _refresh(self):
        self.cards = self._pick()
        self._draw()
        self.expr_entry.delete(0, 'end')
        self.sol_label.config(text="")

    def _verify(self):
        expr = self.expr_entry.get().strip()
        if not expr:
            mb.showwarning("Empty", "Please enter an expression.")
            return
        nums_in_expr = sorted(map(int, re.findall(r'\d+', expr)))
        card_values  = sorted(c[2] for c in self.cards)
        if nums_in_expr != card_values:
            mb.showerror("Wrong numbers",
                         f"Use exactly: {card_values}\nYou used: {nums_in_expr}")
            return
        if not re.fullmatch(r'[\d\s\+\-\*\/\(\)\.]+', expr):
            mb.showerror("Invalid", "Expression contains invalid characters.")
            return
        try:
            result = eval(expr)
            if abs(result - 24) < 1e-9:
                mb.showinfo("Correct!", f"{expr} = 24  Congratulations!")
            else:
                mb.showerror("Incorrect", f"{expr} = {result:.4f}, not 24.")
        except Exception:
            mb.showerror("Error", "Invalid expression.")

    def _find(self):
        values = [c[2] for c in self.cards]
        sol = find_solution(values)
        if sol:
            self.sol_label.config(text=f"Solution: {sol} = 24")
        else:
            self.sol_label.config(text="No solution exists for these cards.")


Game24().mainloop()

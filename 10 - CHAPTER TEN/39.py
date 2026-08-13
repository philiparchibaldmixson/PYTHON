import tkinter
import tkinter.messagebox
import random
import re

SUITS = ["Spades", "Hearts", "Diamonds", "Clubs"]
SUIT_SYMBOLS = ["\u2660", "\u2665", "\u2666", "\u2663"]
RANK_NAMES = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
RANK_VALUES = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]

selected_cards = []  # list of (rank_name, suit_symbol, value)

window = tkinter.Tk()
window.title("24-Point Card Game")

canvas = tkinter.Canvas(window, width=480, height=180, bg="green")
canvas.pack(pady=6)

def pick_cards():
    indices = random.sample(range(52), 4)
    cards = []
    for idx in indices:
        suit = idx // 13
        rank = idx % 13
        cards.append((RANK_NAMES[rank], SUIT_SYMBOLS[suit], RANK_VALUES[rank]))
    return cards

def draw_cards():
    canvas.delete("all")
    for i, (rank, sym, val) in enumerate(selected_cards):
        x = 30 + i * 110
        y = 20
        # card background
        canvas.create_rectangle(x, y, x + 90, y + 130, fill="white", outline="black", width=2)
        color = "red" if sym in ["\u2665", "\u2666"] else "black"
        canvas.create_text(x + 10, y + 10, text=rank, anchor="nw", font=("Arial", 14, "bold"), fill=color)
        canvas.create_text(x + 45, y + 65, text=sym, font=("Arial", 36), fill=color)
        canvas.create_text(x + 80, y + 120, text=rank, anchor="se", font=("Arial", 14, "bold"), fill=color)
        canvas.create_text(x + 45, y + 145, text=f"= {val}", font=("Arial", 9), fill="gray")

def refresh():
    global selected_cards
    selected_cards = pick_cards()
    draw_cards()
    expr_entry.delete(0, tkinter.END)

def verify():
    expr = expr_entry.get().strip()
    if not expr:
        tkinter.messagebox.showwarning("Empty", "Please enter an expression.")
        return

    # extract all numbers from the expression
    nums_in_expr = sorted(map(int, re.findall(r'\d+', expr)))
    card_values = sorted(c[2] for c in selected_cards)

    if nums_in_expr != card_values:
        tkinter.messagebox.showerror("Wrong Numbers",
            f"You must use exactly these values: {card_values}\nYou used: {nums_in_expr}")
        return

    # safe eval: only allow digits, operators, spaces, and parentheses
    if not re.fullmatch(r'[\d\s\+\-\*\/\(\)\.]+', expr):
        tkinter.messagebox.showerror("Invalid", "Expression contains invalid characters.")
        return

    try:
        result = eval(expr)
        if abs(result - 24) < 1e-9:
            tkinter.messagebox.showinfo("Correct!", f"{expr} = 24. Congratulations!")
        else:
            tkinter.messagebox.showerror("Incorrect", f"{expr} = {result:.4f}, not 24.")
    except Exception:
        tkinter.messagebox.showerror("Error", "Invalid expression.")

frame = tkinter.Frame(window)
frame.pack(pady=4)

tkinter.Label(frame, text="Enter expression:").pack(side=tkinter.LEFT)
expr_entry = tkinter.Entry(frame, width=30)
expr_entry.pack(side=tkinter.LEFT, padx=4)
tkinter.Button(frame, text="Verify", command=verify).pack(side=tkinter.LEFT, padx=2)
tkinter.Button(frame, text="Refresh", command=refresh).pack(side=tkinter.LEFT)

refresh()
window.mainloop()

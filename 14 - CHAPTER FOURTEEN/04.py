import tkinter as tk
from tkinter import filedialog, messagebox
import os

def browse():
    path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt"), ("Python files", "*.py"), ("All files", "*.*")])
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

    textArea.config(state=tk.NORMAL)
    textArea.delete("1.0", tk.END)
    for i, c in enumerate(counts):
        if c > 0:
            textArea.insert(tk.END, f"{chr(ord('A') + i)}: {c}\n")
    textArea.config(state=tk.DISABLED)

root = tk.Tk()
root.title("Count Letter Occurrences")

frame = tk.Frame(root, padx=10, pady=10)
frame.pack(fill=tk.X)

tk.Label(frame, text="Filename:").pack(side=tk.LEFT)
entryVar = tk.StringVar()
tk.Entry(frame, textvariable=entryVar, width=40).pack(side=tk.LEFT, padx=5)
tk.Button(frame, text="Browse", command=browse).pack(side=tk.LEFT)
tk.Button(frame, text="Show Result", command=showResult).pack(side=tk.LEFT, padx=5)

textArea = tk.Text(root, width=30, height=28, state=tk.DISABLED, padx=10, pady=10)
textArea.pack(padx=10, pady=(0, 10))

root.mainloop()

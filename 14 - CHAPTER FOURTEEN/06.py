import tkinter as tk
from tkinter import messagebox
import urllib.request

def showResult():
    url = entryVar.get().strip()
    try:
        with urllib.request.urlopen(url) as response:
            content = response.read().decode("utf-8", errors="ignore")
    except Exception as e:
        messagebox.showerror("Error", f"Cannot open URL:\n{e}")
        return

    counts = [0] * 26
    for ch in content.upper():
        if ch.isalpha():
            counts[ord(ch) - ord('A')] += 1

    textArea.config(state=tk.NORMAL)
    textArea.delete("1.0", tk.END)
    for i, c in enumerate(counts):
        if c > 0:
            textArea.insert(tk.END, f"{chr(ord('A') + i)}: {c}\n")
    textArea.config(state=tk.DISABLED)

root = tk.Tk()
root.title("Count Letter Occurrences from URL")

topFrame = tk.Frame(root, padx=10, pady=8)
topFrame.pack(fill=tk.X)

tk.Label(topFrame, text="URL:").pack(side=tk.LEFT)
entryVar = tk.StringVar()
tk.Entry(topFrame, textvariable=entryVar, width=50).pack(side=tk.LEFT, padx=5)
tk.Button(topFrame, text="Show Result", command=showResult).pack(side=tk.LEFT)

textArea = tk.Text(root, width=30, height=28, state=tk.DISABLED, padx=10, pady=10)
textArea.pack(padx=10, pady=(0, 10))

root.mainloop()

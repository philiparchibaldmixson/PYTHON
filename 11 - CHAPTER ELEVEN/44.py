import tkinter as tk
from tkinter import messagebox

N = 6
WIDTH, HEIGHT = 400, 400


def drawPolygon():
    canvas.delete("all")
    points = []
    for r in range(N):
        try:
            x = float(x_entries[r].get())
            y = float(y_entries[r].get())
            points.append([x, y])
        except ValueError:
            messagebox.showerror("Input Error", f"Invalid value in row {r + 1}.")
            return
    flat = [coord for p in points for coord in p]
    canvas.create_polygon(flat, fill="lightblue", outline="black", width=2)
    for x, y in points:
        canvas.create_oval(x - 4, y - 4, x + 4, y + 4, fill="red", outline="")


root = tk.Tk()
root.title("Draw a Polygon")

# Input panel
input_frame = tk.Frame(root)
input_frame.pack(side="left", padx=10, pady=10)

tk.Label(input_frame, text="Point").grid(row=0, column=0)
tk.Label(input_frame, text="x").grid(row=0, column=1, padx=5)
tk.Label(input_frame, text="y").grid(row=0, column=2, padx=5)

x_entries, y_entries = [], []
defaults = [[100, 50], [300, 80], [350, 200], [250, 350], [150, 320], [50, 200]]
for i in range(N):
    tk.Label(input_frame, text=f"P{i+1}").grid(row=i+1, column=0)
    xe = tk.Entry(input_frame, width=6)
    ye = tk.Entry(input_frame, width=6)
    xe.insert(0, str(defaults[i][0]))
    ye.insert(0, str(defaults[i][1]))
    xe.grid(row=i+1, column=1, padx=5, pady=2)
    ye.grid(row=i+1, column=2, padx=5, pady=2)
    x_entries.append(xe)
    y_entries.append(ye)

tk.Button(input_frame, text="Draw", command=drawPolygon).grid(
    row=N+1, column=0, columnspan=3, pady=8)

# Canvas panel
canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="white", relief="sunken", bd=2)
canvas.pack(side="left", padx=10, pady=10)

drawPolygon()  # draw defaults on startup
root.mainloop()

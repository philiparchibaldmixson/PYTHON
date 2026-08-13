import tkinter
import tkinter.messagebox
import random

WIDTH, HEIGHT = 500, 300
MARGIN = 30
N = 20

def generate():
    lst = list(range(1, N + 1))
    random.shuffle(lst)
    return lst

numbers = generate()
current_index = [-1]  # mutable so inner functions can modify it
done = [False]

window = tkinter.Tk()
window.title("Linear Search Animation")

canvas = tkinter.Canvas(window, width=WIDTH, height=HEIGHT, bg="white")
canvas.pack()

def draw(highlight=-1, found=-1):
    canvas.delete("all")
    bar_w = (WIDTH - 2 * MARGIN) / N
    scale = (HEIGHT - 2 * MARGIN) / N

    for i, val in enumerate(numbers):
        x1 = MARGIN + i * bar_w
        y1 = HEIGHT - MARGIN - val * scale
        x2 = x1 + bar_w - 2
        y2 = HEIGHT - MARGIN

        if i == found:
            color = "red"
        elif i == highlight:
            color = "yellow"
        else:
            color = "blue"

        canvas.create_rectangle(x1, y1, x2, y2, fill=color)
        canvas.create_text(x1 + bar_w / 2, HEIGHT - MARGIN + 10,
                           text=str(numbers[i]), font=("Arial", 7))

draw()

def step():
    if done[0]:
        return
    try:
        key = int(key_entry.get())
    except ValueError:
        tkinter.messagebox.showwarning("Input Error", "Please enter a valid integer.")
        return

    current_index[0] += 1
    i = current_index[0]

    if i >= N:
        done[0] = True
        draw()
        tkinter.messagebox.showinfo("Not Found", f"{key} is not in the list.")
        return

    if numbers[i] == key:
        done[0] = True
        draw(found=i)
        tkinter.messagebox.showinfo("Found", f"{key} is found at index {i}.")
    else:
        draw(highlight=i)

def reset():
    global numbers
    numbers = generate()
    current_index[0] = -1
    done[0] = False
    key_entry.delete(0, tkinter.END)
    draw()

frame = tkinter.Frame(window)
frame.pack(pady=4)

tkinter.Label(frame, text="Enter a key:").pack(side=tkinter.LEFT)
key_entry = tkinter.Entry(frame, width=6)
key_entry.pack(side=tkinter.LEFT)
tkinter.Button(frame, text="Step", command=step).pack(side=tkinter.LEFT, padx=4)
tkinter.Button(frame, text="Reset", command=reset).pack(side=tkinter.LEFT)

window.mainloop()

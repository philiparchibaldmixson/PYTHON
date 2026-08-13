import tkinter
import tkinter.messagebox
import random

N = 20
WIDTH, HEIGHT = 500, 300
MARGIN = 30

def generate():
    lst = list(range(1, N + 1))
    random.shuffle(lst)
    return lst

numbers = generate()
sorted_up_to = [-1]  # last index that is sorted

window = tkinter.Tk()
window.title("Selection Sort Animation")

canvas = tkinter.Canvas(window, width=WIDTH, height=HEIGHT, bg="white")
canvas.pack()

def draw():
    canvas.delete("all")
    bar_w = (WIDTH - 2 * MARGIN) / N
    scale = (HEIGHT - 2 * MARGIN) / N

    for i, val in enumerate(numbers):
        x1 = MARGIN + i * bar_w
        y1 = HEIGHT - MARGIN - val * scale
        x2 = x1 + bar_w - 2
        y2 = HEIGHT - MARGIN

        if i < sorted_up_to[0]:
            color = "blue"
        elif i == sorted_up_to[0]:
            color = "red"   # last bar placed in sorted sublist
        else:
            color = "lightgray"

        canvas.create_rectangle(x1, y1, x2, y2, fill=color)
        canvas.create_text(x1 + bar_w / 2, HEIGHT - MARGIN + 10,
                           text=str(val), font=("Arial", 7))

draw()

def step():
    i = sorted_up_to[0] + 1
    if i >= N:
        return

    min_idx = i
    for j in range(i + 1, N):
        if numbers[j] < numbers[min_idx]:
            min_idx = j

    numbers[i], numbers[min_idx] = numbers[min_idx], numbers[i]
    sorted_up_to[0] = i
    draw()

    if i == N - 1:
        tkinter.messagebox.showinfo("Done", "Selection sort is complete!")

def reset():
    global numbers
    numbers = generate()
    sorted_up_to[0] = -1
    draw()

frame = tkinter.Frame(window)
frame.pack(pady=4)
tkinter.Button(frame, text="Step", command=step).pack(side=tkinter.LEFT, padx=4)
tkinter.Button(frame, text="Reset", command=reset).pack(side=tkinter.LEFT)

window.mainloop()

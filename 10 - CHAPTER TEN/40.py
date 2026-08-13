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
current_i = [1]  # outer loop index for insertion sort

window = tkinter.Tk()
window.title("Insertion Sort Animation")

canvas = tkinter.Canvas(window, width=WIDTH, height=HEIGHT, bg="white")
canvas.pack()

def draw(last_sorted=-1):
    canvas.delete("all")
    bar_w = (WIDTH - 2 * MARGIN) / N
    scale = (HEIGHT - 2 * MARGIN) / N

    for i, val in enumerate(numbers):
        x1 = MARGIN + i * bar_w
        y1 = HEIGHT - MARGIN - val * scale
        x2 = x1 + bar_w - 2
        y2 = HEIGHT - MARGIN

        if i < last_sorted:
            color = "blue"
        elif i == last_sorted:
            color = "red"   # last bar in sorted sublist
        else:
            color = "lightgray"

        canvas.create_rectangle(x1, y1, x2, y2, fill=color)
        canvas.create_text(x1 + bar_w / 2, HEIGHT - MARGIN + 10,
                           text=str(val), font=("Arial", 7))

draw(last_sorted=0)

def step():
    i = current_i[0]
    if i >= N:
        return

    # insert numbers[i] into the sorted portion
    current = numbers[i]
    j = i - 1
    while j >= 0 and numbers[j] > current:
        numbers[j + 1] = numbers[j]
        j -= 1
    numbers[j + 1] = current

    draw(last_sorted=i)
    current_i[0] += 1

    if current_i[0] == N:
        tkinter.messagebox.showinfo("Done", "Insertion sort is complete!")

def reset():
    global numbers
    numbers = generate()
    current_i[0] = 1
    draw(last_sorted=0)

frame = tkinter.Frame(window)
frame.pack(pady=4)
tkinter.Button(frame, text="Step", command=step).pack(side=tkinter.LEFT, padx=4)
tkinter.Button(frame, text="Reset", command=reset).pack(side=tkinter.LEFT)

window.mainloop()

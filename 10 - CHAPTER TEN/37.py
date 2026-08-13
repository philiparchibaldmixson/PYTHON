import tkinter
import tkinter.messagebox

N = 20
numbers = list(range(1, N + 1))

low = [0]
high = [N - 1]
done = [False]

WIDTH, HEIGHT = 500, 300
MARGIN = 30

window = tkinter.Tk()
window.title("Binary Search Animation")

canvas = tkinter.Canvas(window, width=WIDTH, height=HEIGHT, bg="white")
canvas.pack()

def draw(mid=-1):
    canvas.delete("all")
    bar_w = (WIDTH - 2 * MARGIN) / N
    scale = (HEIGHT - 2 * MARGIN) / N

    for i, val in enumerate(numbers):
        x1 = MARGIN + i * bar_w
        y1 = HEIGHT - MARGIN - val * scale
        x2 = x1 + bar_w - 2
        y2 = HEIGHT - MARGIN

        if i == mid:
            color = "red"
        elif low[0] <= i <= high[0]:
            color = "lightgray"
        else:
            color = "blue"

        canvas.create_rectangle(x1, y1, x2, y2, fill=color)
        canvas.create_text(x1 + bar_w / 2, HEIGHT - MARGIN + 10,
                           text=str(val), font=("Arial", 7))

draw()

def step():
    if done[0]:
        return
    try:
        key = int(key_entry.get())
    except ValueError:
        tkinter.messagebox.showwarning("Input Error", "Please enter a valid integer.")
        return

    key_entry.config(state=tkinter.DISABLED)

    if low[0] > high[0]:
        done[0] = True
        draw()
        tkinter.messagebox.showinfo("Not Found", f"{key} is not in the list.")
        return

    mid = (low[0] + high[0]) // 2
    draw(mid=mid)

    if numbers[mid] == key:
        done[0] = True
        tkinter.messagebox.showinfo("Found", f"{key} is found at index {mid}.")
    elif numbers[mid] < key:
        low[0] = mid + 1
    else:
        high[0] = mid - 1

def reset():
    low[0] = 0
    high[0] = N - 1
    done[0] = False
    key_entry.config(state=tkinter.NORMAL)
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

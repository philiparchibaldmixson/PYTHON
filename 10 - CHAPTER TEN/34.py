import turtle
import random

counts = [0] * 26
for _ in range(1000):
    counts[random.randint(0, 25)] += 1

turtle.speed(0)
turtle.hideturtle()
turtle.tracer(0)

WIDTH, HEIGHT = 600, 400
MARGIN = 40
bar_width = (WIDTH - 2 * MARGIN) / 26
max_count = max(counts)
scale = (HEIGHT - 2 * MARGIN) / max_count

turtle.setworldcoordinates(0, 0, WIDTH, HEIGHT)

for i, c in enumerate(counts):
    x = MARGIN + i * bar_width
    bar_h = c * scale

    turtle.penup()
    turtle.goto(x, MARGIN)
    turtle.pendown()
    turtle.fillcolor("blue")
    turtle.begin_fill()
    turtle.goto(x, MARGIN + bar_h)
    turtle.goto(x + bar_width - 2, MARGIN + bar_h)
    turtle.goto(x + bar_width - 2, MARGIN)
    turtle.goto(x, MARGIN)
    turtle.end_fill()

    turtle.penup()
    turtle.goto(x + bar_width / 2, MARGIN - 15)
    turtle.write(chr(ord('a') + i), align="center", font=("Arial", 7, "normal"))

    turtle.goto(x + bar_width / 2, MARGIN + bar_h + 2)
    turtle.write(str(c), align="center", font=("Arial", 6, "normal"))

turtle.update()
turtle.done()

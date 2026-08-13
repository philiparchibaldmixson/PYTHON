import turtle

turtle.title("Greek Letters")
turtle.penup()

letters = ["\u03b1", "\u03b2", "\u03b3", "\u03b4",
           "\u03b5", "\u03b6", "\u03b7", "\u03b8"]

x = -140
for ch in letters:
    turtle.goto(x, 0)
    turtle.write(ch, font=("Times New Roman", 36, "normal"))
    x += 40

turtle.hideturtle()
turtle.done()

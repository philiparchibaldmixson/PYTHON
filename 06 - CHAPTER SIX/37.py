import turtle
import random

def getRandomLowerCaseLetter():
    return chr(random.randint(ord('a'), ord('z')))


turtle.speed(0)
turtle.penup()

x_start = -350
y_start = 250
x, y = x_start, y_start

for i in range(1, 101):
    turtle.goto(x, y)
    turtle.write(getRandomLowerCaseLetter(), font=("Arial", 14, "normal"))
    x += 50
    if i % 15 == 0:
        x = x_start
        y -= 30

turtle.hideturtle()
turtle.done()

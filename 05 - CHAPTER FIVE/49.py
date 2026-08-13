import turtle

turtle.speed(0)
turtle.hideturtle()
turtle.penup()

cellWidth = 40
cellHeight = 22

startX = -9 * cellWidth / 2
startY = 9 * cellHeight / 2

for i in range(1, 10):
    for j in range(1, 10):
        x = startX + (j - 1) * cellWidth
        y = startY - (i - 1) * cellHeight
        turtle.goto(x, y)
        turtle.write(f"{i * j:4}", font=("Arial", 11, "normal"))

turtle.done()

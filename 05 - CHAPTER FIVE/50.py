import turtle

turtle.speed(0)
turtle.hideturtle()
turtle.penup()

numRows = 8
cellWidth = 30
cellHeight = 22

startY = (numRows * cellHeight) / 2

startX = -(numRows * cellWidth) / 2

for i in range(1, numRows + 1):
    y = startY - (i - 1) * cellHeight

    for j in range(1, i + 1):
        x = startX + (j - 1) * cellWidth
        turtle.goto(x, y)
        turtle.write(f"{j:3}", font=("Arial", 11, "normal"))

turtle.done()

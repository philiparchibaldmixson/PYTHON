import turtle

turtle.speed(0)
turtle.hideturtle()
turtle.penup()

SIZE = 18
CELL = 15
totalSize = SIZE * CELL
startX = -totalSize / 2
startY = -totalSize / 2

# Draw horizontal lines
for i in range(SIZE + 1):
    turtle.goto(startX, startY + i * CELL)
    turtle.pendown()
    turtle.goto(startX + totalSize, startY + i * CELL)
    turtle.penup()

# Draw vertical lines
for i in range(SIZE + 1):
    turtle.goto(startX + i * CELL, startY)
    turtle.pendown()
    turtle.goto(startX + i * CELL, startY + totalSize)
    turtle.penup()

turtle.done()

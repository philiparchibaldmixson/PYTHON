import turtle


def drawChessboard(startx, endx, starty, endy):
    cell_w = (endx - startx) / 8
    cell_h = (starty - endy) / 8

    for row in range(8):
        for col in range(8):
            x = startx + col * cell_w
            y = starty - row * cell_h
            fill = "black" if (row + col) % 2 == 0 else "white"

            turtle.penup()
            turtle.goto(x, y)
            turtle.pendown()
            turtle.fillcolor(fill)
            turtle.begin_fill()
            for length in [cell_w, cell_h, cell_w, cell_h]:
                turtle.forward(length)
                turtle.right(90)
            turtle.end_fill()

    # Draw board outline
    turtle.penup()
    turtle.goto(startx, starty)
    turtle.pendown()
    turtle.pensize(2)
    for length in [(endx - startx), (starty - endy), (endx - startx), (starty - endy)]:
        turtle.forward(length)
        turtle.right(90)
    turtle.pensize(1)
    turtle.penup()


turtle.speed(30)
turtle.showturtle()

# Two chessboards side by side
drawChessboard(-175, -15, 80, -80)
drawChessboard(  15, 175, 80, -80)

turtle.done()

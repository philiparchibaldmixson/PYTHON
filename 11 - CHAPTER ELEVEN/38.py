import turtle


def drawPolyline(points):
    t.penup()
    t.goto(points[0])
    t.pendown()
    for p in points[1:]:
        t.goto(p)


def drawPolygon(points):
    drawPolyline(points)
    t.goto(points[0])  # close the polygon


def fillPolygon(points):
    t.begin_fill()
    drawPolygon(points)
    t.end_fill()


screen = turtle.Screen()
screen.setup(600, 600)
t = turtle.Turtle()
t.speed(3)

# polyline (open path)
t.pencolor("blue")
drawPolyline([[-200, 100], [-100, 150], [0, 80], [100, 130], [200, 90]])

# polygon (closed, no fill)
t.penup()
t.pencolor("red")
drawPolygon([[-150, -50], [0, 50], [150, -50], [100, -150], [-100, -150]])

# filled polygon
t.pencolor("black")
t.fillcolor("yellow")
fillPolygon([[-50, -80], [0, 0], [50, -80]])

turtle.done()

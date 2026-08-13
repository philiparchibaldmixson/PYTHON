import turtle

x1, y1, w1, h1 = eval(input("Enter r1's center x-, y-coordinates, width, and height: "))
x2, y2, w2, h2 = eval(input("Enter r2's center x-, y-coordinates, width, and height: "))

# Edges of rectangle 1
r1_left, r1_right = x1 - w1 / 2, x1 + w1 / 2
r1_bottom, r1_top = y1 - h1 / 2, y1 + h1 / 2

# Edges of rectangle 2
r2_left, r2_right = x2 - w2 / 2, x2 + w2 / 2
r2_bottom, r2_top = y2 - h2 / 2, y2 + h2 / 2

r2_inside_r1 = (r2_left >= r1_left and r2_right <= r1_right and
                r2_bottom >= r1_bottom and r2_top <= r1_top)

separated = (r2_right <= r1_left or r2_left >= r1_right or
             r2_top <= r1_bottom or r2_bottom >= r1_top)

if r2_inside_r1:
    message = "r2 is inside r1"
elif not separated:
    message = "r2 overlaps r1"
else:
    message = "r2 does not overlap r1"

print(message)

# Draw with turtle
def draw_rectangle(t, cx, cy, w, h, color):
    t.penup()
    t.goto(cx - w / 2, cy - h / 2)
    t.pendown()
    t.color(color)
    for _ in range(2):
        t.forward(w)
        t.left(90)
        t.forward(h)
        t.left(90)
    t.penup()

turtle.speed(0)

draw_rectangle(turtle, x1, y1, w1, h1, "black")
draw_rectangle(turtle, x2, y2, w2, h2, "blue")

turtle.color("black")
turtle.goto(-150, min(r1_bottom, r2_bottom) - 30)
turtle.write(message, font=("Arial", 12, "normal"))

turtle.hideturtle()
turtle.done()

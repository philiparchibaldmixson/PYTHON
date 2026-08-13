import turtle
import math

x1, y1, r1 = eval(input("Enter circle1's center x-, y-coordinates, and radius: "))
x2, y2, r2 = eval(input("Enter circle2's center x-, y-coordinates, and radius: "))

distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

if distance <= abs(r1 - r2):
    message = "circle2 is inside circle1"
elif distance <= r1 + r2:
    message = "circle2 overlaps circle1"
else:
    message = "circle2 does not overlap circle1"

print(message)

# Draw with turtle
def draw_circle(t, cx, cy, r, color):
    t.penup()
    t.goto(cx, cy - r)
    t.pendown()
    t.color(color)
    t.circle(r)
    t.penup()

turtle.speed(0)

draw_circle(turtle, x1, y1, r1, "black")
draw_circle(turtle, x2, y2, r2, "blue")

# Mark centers
for cx, cy, label in [(x1, y1, "c1"), (x2, y2, "c2")]:
    turtle.goto(cx, cy)
    turtle.dot(5, "red")
    turtle.write(f" {label}({cx},{cy})", font=("Arial", 10, "normal"))

turtle.color("black")
turtle.goto(-150, min(y1 - r1, y2 - r2) - 30)
turtle.write(message, font=("Arial", 12, "normal"))

turtle.hideturtle()
turtle.done()

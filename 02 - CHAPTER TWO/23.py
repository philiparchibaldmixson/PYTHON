import turtle

radius = int(input("Enter the radius: "))

for i in range(4):
    turtle.circle(radius)
    turtle.left(90)

turtle.done()
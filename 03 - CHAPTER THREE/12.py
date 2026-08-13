import turtle

length = int(input("Enter the length of a star: "))

turtle.title("Draw a Star")
turtle.color("red")
turtle.begin_fill()

for _ in range(5):
    turtle.forward(length)
    turtle.right(180 - 36)   # exterior angle = 144 degrees

turtle.end_fill()
turtle.hideturtle()
turtle.done()

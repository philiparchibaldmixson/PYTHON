import turtle
import random

LATTICE = 16
CELL = 30


def toScreen(x, y):
    return (x - LATTICE / 2 + 0.5) * CELL, (y - LATTICE / 2 + 0.5) * CELL


def isBoundary(x, y):
    return x == 0 or x == LATTICE - 1 or y == 0 or y == LATTICE - 1


def freeNeighbors(x, y, visited):
    return [(x + dx, y + dy)
            for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0))
            if 0 <= x + dx < LATTICE and 0 <= y + dy < LATTICE
            and (x + dx, y + dy) not in visited]


screen = turtle.Screen()
screen.setup(LATTICE * CELL + 60, LATTICE * CELL + 60)
screen.title("Self-Avoiding Random Walk")
screen.tracer(0)

# draw lattice dots
grid = turtle.Turtle()
grid.hideturtle()
grid.penup()
for i in range(LATTICE):
    for j in range(LATTICE):
        grid.goto(toScreen(i, j))
        grid.dot(4, "lightgray")

screen.tracer(1)

# walker
t = turtle.Turtle()
t.speed(6)
t.pensize(2)
t.pencolor("steelblue")
t.hideturtle()

x, y = LATTICE // 2 - 1, LATTICE // 2 - 1  # start near center (7, 7)
visited = {(x, y)}
t.penup()
t.goto(toScreen(x, y))
t.dot(8, "green")
t.pendown()

while True:
    neighbors = freeNeighbors(x, y, visited)
    if not neighbors:
        t.dot(10, "red")
        print("Path ended at a dead-end point.")
        break
    x, y = random.choice(neighbors)
    visited.add((x, y))
    t.goto(toScreen(x, y))
    if isBoundary(x, y):
        t.dot(10, "red")
        print("Path ended at a boundary point.")
        break

turtle.done()

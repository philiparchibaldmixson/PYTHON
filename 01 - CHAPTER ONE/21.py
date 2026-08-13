import turtle
import math
import datetime

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

R = 100  # clock face radius

# Draw clock face
t.penup(); t.goto(0, -R); t.pendown()
t.circle(R)

# Draw hour tick marks
for i in range(12):
    angle = math.radians(90 - 30 * i)
    x1 = R * math.cos(angle)
    y1 = R * math.sin(angle)
    x2 = (R - 10) * math.cos(angle)
    y2 = (R - 10) * math.sin(angle)
    t.penup(); t.goto(x1, y1)
    t.pendown(); t.goto(x2, y2)

# Get current time
now = datetime.datetime.now()
hour = now.hour % 12 + now.minute / 60
minute = now.minute + now.second / 60

# Hour hand
h_angle = math.radians(90 - 30 * hour)
t.penup(); t.goto(0, 0); t.pendown()
t.pensize(3)
t.goto(50 * math.cos(h_angle), 50 * math.sin(h_angle))

# Minute hand
m_angle = math.radians(90 - 6 * minute)
t.penup(); t.goto(0, 0); t.pendown()
t.pensize(1)
t.goto(80 * math.cos(m_angle), 80 * math.sin(m_angle))

turtle.done()
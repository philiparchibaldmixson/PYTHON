x1, y1, w1, h1 = eval(input("Enter r1's center x-, y-coordinates, width, and height: "))
x2, y2, w2, h2 = eval(input("Enter r2's center x-, y-coordinates, width, and height: "))

# Edges of rectangle 1
r1_left   = x1 - w1 / 2
r1_right  = x1 + w1 / 2
r1_bottom = y1 - h1 / 2
r1_top    = y1 + h1 / 2

# Edges of rectangle 2
r2_left   = x2 - w2 / 2
r2_right  = x2 + w2 / 2
r2_bottom = y2 - h2 / 2
r2_top    = y2 + h2 / 2

# Check if r2 is inside r1
r2_inside_r1 = (r2_left >= r1_left and r2_right <= r1_right and
                r2_bottom >= r1_bottom and r2_top <= r1_top)

# Check if r2 overlaps r1 (not completely separated)
separated = (r2_right <= r1_left or r2_left >= r1_right or
             r2_top <= r1_bottom or r2_bottom >= r1_top)

if r2_inside_r1:
    print("r2 is inside r1")
elif not separated:
    print("r2 overlaps r1")
else:
    print("r2 does not overlap r1")

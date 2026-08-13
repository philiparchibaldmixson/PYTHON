class Rectangle2D:
    def __init__(self, x=0, y=0, width=0, height=0):
        self.__x = x
        self.__y = y
        self.__width = width
        self.__height = height

    def getX(self):
        return self.__x

    def getY(self):
        return self.__y

    def getWidth(self):
        return self.__width

    def getHeight(self):
        return self.__height


def getRectangle(points):
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)
    cx = (min_x + max_x) / 2
    cy = (min_y + max_y) / 2
    width = max_x - min_x
    height = max_y - min_y
    return Rectangle2D(cx, cy, width, height)


values = list(map(float, input("Enter the points: ").split()))
points = [(values[i], values[i + 1]) for i in range(0, len(values), 2)]

rect = getRectangle(points)
print(f"The bounding rectangle is centered at ({rect.getX()}, {rect.getY()}) "
      f"with width {rect.getWidth()} and height {rect.getHeight()}")

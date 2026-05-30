import math

class Point:
    def __init__(self, x=0, y=1):
        self.__x = x
        self.__y = y

    def read(self):
        try:
            data = input().split()
            if len(data) >= 2:
                self.__x = int(data[0])
                self.__y = int(data[1])
        except EOFError:
            pass

    def print(self):
        print(f"({self.__x}, {self.__y})")

    def move(self, dx, dy):
        self.__x += dx
        self.__y += dy

    def getX(self):
        return self.__x

    def getY(self):
        return self.__y

    def distance(self):
        return math.sqrt(self.__x**2 + self.__y**2)

    def distance_to_point(self, p):
        return math.sqrt((self.__x - p.getX())**2 + (self.__y - p.getY())**2)

class PointTest:
    def testCase(self):
        a = Point(3, 4)
        a.print()

        b = Point()
        b.read()
        b.print()

        c = Point(-b.getX(), -b.getY())
        c.print()

        print(b.distance())

        print(a.distance_to_point(b))

        

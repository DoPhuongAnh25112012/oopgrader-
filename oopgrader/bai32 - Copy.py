import math
import sys

class ColorPointTest:
    def testCase(self):
        c1 = ColorPoint()
        c1.print()

        tokens = sys.stdin.readline().strip().split()
        c2 = ColorPoint()
        c2.setXY(int(tokens[0]), int(tokens[1]))
        c2.setColor(" ".join(tokens[2:]))
        c2.print()

        c3 = ColorPoint(c2)

        c2.move(5, 5)

        c2.print()

        c3.print()
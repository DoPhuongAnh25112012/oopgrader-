class LineSegmentTest:
    
    def testCase(self):

        x1, y1, x2, y2 = map(int, input().split())

        s1 = LineSegment(x1, y1, x2, y2)

        s2 = LineSegment(s1)

        print(s1)
        print(s1.length())
        print(s1.angle())

        s1.move(1, 1)

        print(s1)
        print(s2)
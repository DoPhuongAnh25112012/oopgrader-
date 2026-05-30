import sys

class TuLanhTest:
    def testCase(self):
        line1 = sys.stdin.readline().strip()
        line2 = sys.stdin.readline().strip()

        def parse(line):
            parts = line.split("|")
            nhanhieu = parts[0]
            maso = parts[1]
            nuocsx = parts[2]
            tkdien = parts[3] == "True"
            dungtich = int(parts[4])
            gia = int(parts[5])
            return TuLanh(nhanhieu, maso, nuocsx, tkdien, dungtich, gia)

        tu1 = parse(line1)
        tu2 = parse(line2)

        SEP = "= = = = = = = ="

        print(SEP)
        print(tu1)
        print(SEP)
        print(tu2)
        print(SEP)
import sys
class Mushuk:
    def __init__(self, ism, yosh):
        self.ism, self.yosh = ism, yosh

lines = [l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
m1 = Mushuk(lines[0], int(lines[1]))
m2 = Mushuk(lines[2], int(lines[3]))
m1.yosh = m1.yosh + 1
print(m1.ism, m1.yosh)
print(m2.ism, m2.yosh)

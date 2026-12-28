import sys
class Score:
    def __init__(self, value):
        self.value = value
    def add(self, points):
        self.value += points
    def grade(self):
        if self.value >= 90: return 'A'
        if self.value >= 70: return 'B'
        if self.value >= 50: return 'C'
        return 'D'

try:
    t = sys.stdin.read().split()
    start, points = int(t[0]), int(t[1])
    if not (0 <= start <= 100): raise ValueError
    s = Score(start)
    s.add(points)
    if not (0 <= s.value <= 100): raise ValueError
    print(s.grade())
except (ValueError, IndexError):
    print('BAD')

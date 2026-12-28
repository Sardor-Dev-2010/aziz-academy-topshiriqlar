import sys
class Exam:
    def __init__(self): self._score = 0
    @property
    def score(self): return self._score
    @score.setter
    def score(self, v): self._score = max(0, min(100, v))
e = Exam(); e.score = int(sys.stdin.read().strip())
print(e.score)

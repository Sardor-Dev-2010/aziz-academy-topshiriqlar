import sys
class Person:
    def __init__(self, name): self.name = name
class Student(Person):
    def __init__(self, name, score):
        super().__init__(name)
        self.score = score
    def grade(self):
        s = self.score
        if s >= 90: return 'A'
        if s >= 70: return 'B'
        if s >= 50: return 'C'
        return 'D'
try:
    t = sys.stdin.read().split()
    name, score = t[0], int(t[1])
    if not name or not (0 <= score <= 100): raise ValueError
    st = Student(name, score)
    print(st.name + ' ' + st.grade())
except (ValueError, IndexError): print('BAD')

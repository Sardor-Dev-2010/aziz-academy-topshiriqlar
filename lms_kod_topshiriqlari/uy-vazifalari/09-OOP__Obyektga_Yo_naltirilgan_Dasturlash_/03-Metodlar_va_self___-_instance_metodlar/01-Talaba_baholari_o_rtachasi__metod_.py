import sys
class Student:
    def __init__(self): self.grades=[]
    def add_grade(self, g): self.grades.append(g)
    def average(self): return sum(self.grades)/len(self.grades)
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
s=Student()
for g in lines[1].split(): s.add_grade(int(g))
print(f'{s.average():.2f}')

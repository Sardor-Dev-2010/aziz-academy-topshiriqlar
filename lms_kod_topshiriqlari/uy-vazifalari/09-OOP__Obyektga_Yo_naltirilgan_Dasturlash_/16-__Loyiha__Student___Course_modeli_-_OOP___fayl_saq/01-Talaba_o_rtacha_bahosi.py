import sys
class Student:
    def __init__(self, name, grades): self.name, self.grades = name, grades
    def average(self): return sum(self.grades)/len(self.grades)
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
s=Student(lines[0], [int(x) for x in lines[1].split()])
print(f'{s.average():.1f}')

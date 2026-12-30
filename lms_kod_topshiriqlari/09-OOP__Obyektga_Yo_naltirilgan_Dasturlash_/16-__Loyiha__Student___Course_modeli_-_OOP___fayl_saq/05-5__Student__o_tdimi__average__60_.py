import sys
class Student:
    def __init__(self, grades): self.grades = grades
    def passed(self): return "O'tdi" if sum(self.grades) // len(self.grades) >= 60 else 'Yiqildi'
print(Student([int(x) for x in sys.stdin.read().split()]).passed())

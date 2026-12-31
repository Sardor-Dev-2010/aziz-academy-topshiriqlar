import sys
class Student:
    def __init__(self, name, grades): self.name, self.grades = name, grades
    def average(self): return sum(self.grades)/len(self.grades)
class Course:
    def __init__(self, name): self.name=name; self.students=[]
    def add(self, student): self.students.append(student)
    def class_average(self): return sum(s.average() for s in self.students)/len(self.students)
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
c=Course(lines[0]); n=int(lines[1])
for i in range(n):
    p=lines[2+i].split(); c.add(Student(p[0],[int(x) for x in p[1:]]))
print(f'{c.class_average():.2f}')

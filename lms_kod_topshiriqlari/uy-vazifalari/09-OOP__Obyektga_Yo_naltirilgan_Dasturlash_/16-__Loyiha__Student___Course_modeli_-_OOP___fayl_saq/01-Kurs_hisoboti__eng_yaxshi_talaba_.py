import sys
class Student:
    def __init__(self, name, grade): self.name, self.grade = name, grade
class Course:
    def __init__(self, name): self.name=name; self.students=[]
    def add(self, student): self.students.append(student)
    def top(self): return max(self.students, key=lambda s:s.grade)
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
c=Course(lines[0]); n=int(lines[1])
for i in range(n):
    name,grade=lines[2+i].split(); c.add(Student(name,int(grade)))
t=c.top()
print(f'{c.name}: {t.name} {t.grade}')

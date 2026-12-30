import sys
class Student:
    def __init__(self, name, grade): self.name, self.grade = name, grade
class Course:
    def __init__(self): self.students = []
    def add(self, s): self.students.append(s)
    def best(self): return max(self.students, key=lambda s: s.grade).name
p = sys.stdin.read().split()
c = Course()
for i in range(0, len(p), 2): c.add(Student(p[i], int(p[i+1])))
print(c.best())

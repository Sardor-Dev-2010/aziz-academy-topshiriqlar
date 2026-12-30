import sys
class Student:
    def __init__(self, name, grade): self.name, self.grade = name, grade
class Course:
    def __init__(self): self.students = []
    def enroll(self, s): self.students.append(s)
    def average(self): return sum(s.grade for s in self.students) // len(self.students)
    def best(self): return max(self.students, key=lambda s: s.grade).name
lines = [l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n = int(lines[0])
c = Course()
for i in range(1, 1 + n):
    name, grade = lines[i].split()
    c.enroll(Student(name, int(grade)))
print(c.average(), c.best())

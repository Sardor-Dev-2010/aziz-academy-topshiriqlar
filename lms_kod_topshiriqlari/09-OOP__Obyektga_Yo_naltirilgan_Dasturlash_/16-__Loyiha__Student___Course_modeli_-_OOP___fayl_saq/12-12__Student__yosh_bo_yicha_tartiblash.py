import sys
class Student:
    def __init__(self, name, age): self.name, self.age = name, age
p = sys.stdin.read().split()
students = [Student(p[i], int(p[i+1])) for i in range(0, len(p), 2)]
students.sort(key=lambda s: s.age)
print(' '.join(s.name for s in students))

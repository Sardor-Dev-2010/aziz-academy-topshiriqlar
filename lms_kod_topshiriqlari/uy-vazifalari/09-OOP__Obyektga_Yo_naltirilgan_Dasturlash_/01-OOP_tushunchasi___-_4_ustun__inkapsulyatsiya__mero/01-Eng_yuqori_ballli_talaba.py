import sys
class Student:
    def __init__(self, name, score): self.name, self.score = name, score
v=sys.stdin.read().split(); n=int(v[0])
students=[Student(v[1+2*i], int(v[2+2*i])) for i in range(n)]
print(max(students, key=lambda s:s.score).name)

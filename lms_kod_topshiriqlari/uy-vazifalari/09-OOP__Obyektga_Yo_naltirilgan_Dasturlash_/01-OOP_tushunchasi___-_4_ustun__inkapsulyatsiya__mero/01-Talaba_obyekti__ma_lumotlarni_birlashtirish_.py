import sys
class Student:
    def __init__(self, name, age): self.name, self.age = name, age
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
s=Student(lines[0], int(lines[1]))
print(f'Ism: {s.name}, Yosh: {s.age}')

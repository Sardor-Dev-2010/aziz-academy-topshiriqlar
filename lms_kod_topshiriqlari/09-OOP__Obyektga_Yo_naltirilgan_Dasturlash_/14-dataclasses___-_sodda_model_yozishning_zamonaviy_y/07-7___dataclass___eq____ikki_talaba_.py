import sys
from dataclasses import dataclass
@dataclass
class Student:
    name: str
    age: int
t = sys.stdin.read().split()
print(Student(t[0], int(t[1])) == Student(t[2], int(t[3])))

import sys
class Student:
    def __init__(self, age): self.__age=age
    def set_age(self, age):
        if 0<=age<=120: self.__age=age
    def get_age(self): return self.__age
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
s=Student(int(lines[0])); s.set_age(int(lines[1]))
print(s.get_age())

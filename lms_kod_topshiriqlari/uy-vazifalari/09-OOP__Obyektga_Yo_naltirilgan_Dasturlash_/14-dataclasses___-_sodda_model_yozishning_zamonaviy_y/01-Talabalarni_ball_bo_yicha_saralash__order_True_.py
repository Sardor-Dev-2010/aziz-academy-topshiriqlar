import sys
from dataclasses import dataclass, field
@dataclass(order=True)
class Student:
    score: int
    name: str = field(compare=False)
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); st=[]
for i in range(n):
    name,score=lines[1+i].split(); st.append(Student(int(score),name))
for s in sorted(st, reverse=True): print(s.name)

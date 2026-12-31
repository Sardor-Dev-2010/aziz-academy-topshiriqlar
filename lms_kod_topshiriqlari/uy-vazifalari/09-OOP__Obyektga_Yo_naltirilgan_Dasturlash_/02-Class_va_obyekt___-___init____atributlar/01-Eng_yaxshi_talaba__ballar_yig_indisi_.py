import sys
class Student:
    def __init__(self, name, g1, g2, g3): self.name, self.total = name, g1+g2+g3
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); st=[]
for i in range(n):
    p=lines[1+i].split(); st.append(Student(p[0], int(p[1]), int(p[2]), int(p[3])))
best=max(st, key=lambda s:s.total)
print(best.name, best.total)

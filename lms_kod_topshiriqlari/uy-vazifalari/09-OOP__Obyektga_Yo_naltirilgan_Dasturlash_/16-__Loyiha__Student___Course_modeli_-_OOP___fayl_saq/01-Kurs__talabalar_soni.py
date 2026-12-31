import sys
class Course:
    def __init__(self, name): self.name=name; self.students=[]
    def add_student(self, student_name): self.students.append(student_name)
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
c=Course(lines[0]); n=int(lines[1])
for i in range(n): c.add_student(lines[2+i])
print(f'{c.name}: {len(c.students)}')

import sys
class Course:
    def __init__(self): self.students = []
    def enroll(self, name): self.students.append(name)
    def save(self): return ','.join(self.students)
c = Course()
for name in sys.stdin.read().split(): c.enroll(name)
print(c.save())

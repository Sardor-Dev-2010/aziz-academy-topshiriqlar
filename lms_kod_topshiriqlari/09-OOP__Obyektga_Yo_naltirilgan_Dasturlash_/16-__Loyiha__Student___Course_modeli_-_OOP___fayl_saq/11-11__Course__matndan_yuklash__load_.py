import sys
class Course:
    def __init__(self): self.students = []
    def load(self, text):
        self.students = [x.strip() for x in text.split(',') if x.strip()]
    def count(self): return len(self.students)
c = Course(); c.load(sys.stdin.read().strip())
print(c.count())

import sys
class Lesson:
    def __init__(self, title): self.title = title
class Course:
    def __init__(self): self.lessons = []
    def add(self, l): self.lessons.append(l)
    def count(self): return len(self.lessons)
course = Course()
for t in sys.stdin.read().split(): course.add(Lesson(t))
print(course.count())

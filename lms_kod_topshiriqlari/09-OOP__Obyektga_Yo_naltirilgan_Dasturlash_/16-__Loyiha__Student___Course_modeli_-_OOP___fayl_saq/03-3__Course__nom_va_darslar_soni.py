import sys
class Course:
    def __init__(self, name, lessons): self.name, self.lessons = name, lessons
    def info(self): return f'{self.name}: {self.lessons} dars'
name, lessons = sys.stdin.read().split()
print(Course(name, int(lessons)).info())

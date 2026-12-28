class Student:
    school = 'PDP'
    def __init__(self, name):
        self.name = name

try:
    name = input().strip()
    if not name: raise ValueError
    s = Student(name)
    print(s.name + ' @ ' + s.school)
except (ValueError, EOFError):
    print('BAD')

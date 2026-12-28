class Person:
    def __init__(self, name):
        self.name = name.title()

try:
    name = input().strip()
    if not name: raise ValueError
    print(Person(name).name)
except (ValueError, EOFError):
    print('BAD')

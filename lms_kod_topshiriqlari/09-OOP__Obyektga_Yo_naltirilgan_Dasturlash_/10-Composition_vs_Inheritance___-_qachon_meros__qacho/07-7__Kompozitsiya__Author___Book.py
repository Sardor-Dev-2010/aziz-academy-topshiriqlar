import sys
class Author:
    def __init__(self, name): self.name = name
class Book:
    def __init__(self, author, title): self.author, self.title = Author(author), title
    def info(self): return self.title + ' (' + self.author.name + ')'
author, title = sys.stdin.read().split()
print(Book(author, title).info())

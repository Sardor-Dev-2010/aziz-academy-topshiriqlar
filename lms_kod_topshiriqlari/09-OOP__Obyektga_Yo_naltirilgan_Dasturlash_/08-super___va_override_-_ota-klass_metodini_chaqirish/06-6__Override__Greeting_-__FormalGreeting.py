import sys
class Greeting:
    def __init__(self, name): self.name = name
    def hello(self): return 'Salom, ' + self.name
class FormalGreeting(Greeting):
    def hello(self): return 'Assalomu alaykum, hurmatli ' + self.name
print(FormalGreeting(sys.stdin.read().strip()).hello())

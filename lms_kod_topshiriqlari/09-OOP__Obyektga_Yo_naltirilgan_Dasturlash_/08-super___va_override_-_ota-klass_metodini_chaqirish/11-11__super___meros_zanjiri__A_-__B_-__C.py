import sys
class A:
    def __init__(self, s): self.s = s
    def greet(self): return self.s
class B(A):
    def greet(self): return super().greet() + '-B'
class C(B):
    def greet(self): return super().greet() + '-C'
print(C(sys.stdin.read().strip()).greet())

import sys
class Worker:
    def __init__(self, name): self.name = name
    def work(self): return self.name + ' works'
class Developer(Worker):
    def work(self): return self.name + ' codes'
class Tester(Worker):
    def work(self): return self.name + ' tests'

try:
    t = sys.stdin.read().split()
    kind, name = t[0], t[1]
    if not name.strip(): raise ValueError
    print({'DEV': Developer, 'TEST': Tester}[kind](name).work())
except (ValueError, IndexError, KeyError): print('BAD')

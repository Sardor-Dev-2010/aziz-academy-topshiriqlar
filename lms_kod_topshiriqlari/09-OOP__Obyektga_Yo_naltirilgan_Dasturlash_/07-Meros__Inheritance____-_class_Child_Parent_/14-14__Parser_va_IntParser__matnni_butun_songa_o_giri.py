import sys
class Parser:
    def parse(self, s): raise NotImplementedError
class IntParser(Parser):
    def parse(self, s): return int(s)
try:
    print(IntParser().parse(sys.stdin.read().strip()))
except ValueError: print('BAD')

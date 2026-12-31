import sys
class Parser:
    def parse(self, s): raise NotImplementedError
class IntParser(Parser):
    def parse(self, s): return int(s.strip())

try:
    s = sys.stdin.read().strip()
    print(IntParser().parse(s))
except ValueError: print('BAD')

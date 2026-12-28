import sys
class Password:
    def __init__(self, pwd): self.__pwd = pwd
    def check(self, x): return self.__pwd == x

try:
    lines = [l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
    p, tp = lines[0], lines[1]
    if len(p) < 6 or len(tp) < 6: raise ValueError
    print('OK' if Password(p).check(tp) else 'NO')
except (ValueError, IndexError): print('BAD')

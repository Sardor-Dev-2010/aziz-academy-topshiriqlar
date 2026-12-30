import sys
class Time:
    def __init__(self, h, m): self.h, self.m = h, m
    def __repr__(self): return f'Time(h={self.h}, m={self.m})'
try:
    t=sys.stdin.read().split(); h, m = int(t[0]), int(t[1])
    if not (0 <= h <= 23 and 0 <= m <= 59): raise ValueError
    print(repr(Time(h, m)))
except (ValueError, IndexError): print('BAD')

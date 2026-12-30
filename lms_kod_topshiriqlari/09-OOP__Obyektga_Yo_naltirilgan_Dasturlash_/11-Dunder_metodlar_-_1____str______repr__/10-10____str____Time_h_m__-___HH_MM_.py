import sys
class Time:
    def __init__(self, h, m): self.h, self.m = h, m
    def __str__(self): return f'{self.h:02d}:{self.m:02d}'
try:
    t=sys.stdin.read().split(); h, m = int(t[0]), int(t[1])
    if not (0 <= h <= 23 and 0 <= m <= 59): raise ValueError
    print(str(Time(h, m)))
except (ValueError, IndexError): print('BAD')

import sys
class Student:
    def __init__(self, name, score): self.name, self.score = name, score
    def __len__(self): return len(self.name)
    def __eq__(self, other): return self.score == other.score
    def __lt__(self, other): return self.score < other.score
try:
    lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
    s1=Student(lines[0], int(lines[1])); s2=Student(lines[2], int(lines[3]))
    if not (0<=s1.score<=100 and 0<=s2.score<=100): raise ValueError
    print(f'LEN1={len(s1)} LEN2={len(s2)}')
    print('EQ' if s1==s2 else ('LT' if s1<s2 else 'GT'))
except (ValueError, IndexError): print('BAD')

import sys
class Talaba:
    def __init__(self, ism, yosh): self.ism, self.yosh = ism, yosh
    def __str__(self): return f'Talaba: {self.ism}, {self.yosh} yosh'
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
print(Talaba(lines[0], int(lines[1])))

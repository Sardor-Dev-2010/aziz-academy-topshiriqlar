import sys
class Word:
    def __init__(self, text): self.text = text.strip()
    def __lt__(self, other): return len(self.text) < len(other.text)
try:
    t=sys.stdin.read().split(); a,b=t[0],t[1]
    if not a.strip() or not b.strip(): raise ValueError
    print('LT' if Word(a)<Word(b) else 'GE')
except (ValueError, IndexError): print('BAD')

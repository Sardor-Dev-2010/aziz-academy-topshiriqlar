import sys
from collections import Counter
class Car:
    def __init__(self, brand): self.brand=brand
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); c=Counter(Car(lines[1+i]).brand for i in range(n))
for k in sorted(c): print(f'{k}: {c[k]}')

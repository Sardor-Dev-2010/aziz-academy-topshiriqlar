import sys
class Card:
    def __init__(self, suit, rank): self.suit, self.rank = suit, rank
    def __eq__(self, other): return self.suit==other.suit and self.rank==other.rank
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); cards=[]
for i in range(n):
    suit,rank=lines[1+i].split(); c=Card(suit,rank)
    if c not in cards: cards.append(c)
print(len(cards))

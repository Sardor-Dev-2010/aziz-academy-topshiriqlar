import sys
class Team:
    def __init__(self, name, players): self.name, self.players = name, players
    def __len__(self): return len(self.players)
    def __lt__(self, other): return len(self) < len(other)
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); teams=[]
for i in range(n):
    p=lines[1+i].split(); teams.append(Team(p[0],p[1:]))
for t in sorted(teams): print(t.name)

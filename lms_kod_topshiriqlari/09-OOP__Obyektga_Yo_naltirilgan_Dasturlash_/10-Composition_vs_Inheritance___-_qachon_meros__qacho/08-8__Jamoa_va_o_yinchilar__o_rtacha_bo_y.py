import sys
class Player:
    def __init__(self, height): self.height = height
class Team:
    def __init__(self): self.players = []
    def add(self, p): self.players.append(p)
    def avg_height(self): return sum(p.height for p in self.players) // len(self.players)
team = Team()
for h in sys.stdin.read().split(): team.add(Player(int(h)))
print(team.avg_height())

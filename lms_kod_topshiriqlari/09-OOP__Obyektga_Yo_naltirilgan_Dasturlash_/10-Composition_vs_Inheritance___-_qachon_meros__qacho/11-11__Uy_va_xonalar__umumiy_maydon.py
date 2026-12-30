import sys
class Room:
    def __init__(self, area): self.area = area
class House:
    def __init__(self): self.rooms = []
    def add(self, r): self.rooms.append(r)
    def total_area(self): return sum(r.area for r in self.rooms)
house = House()
for a in sys.stdin.read().split(): house.add(Room(int(a)))
print(house.total_area())

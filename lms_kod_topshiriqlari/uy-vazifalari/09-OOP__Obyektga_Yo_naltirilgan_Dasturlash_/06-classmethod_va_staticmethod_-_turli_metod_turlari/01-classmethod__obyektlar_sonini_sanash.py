import sys
class Robot:
    count=0
    def __init__(self): Robot.count+=1
    @classmethod
    def total(cls): return cls.count
for _ in range(int(sys.stdin.read().strip())): Robot()
print(Robot.total())

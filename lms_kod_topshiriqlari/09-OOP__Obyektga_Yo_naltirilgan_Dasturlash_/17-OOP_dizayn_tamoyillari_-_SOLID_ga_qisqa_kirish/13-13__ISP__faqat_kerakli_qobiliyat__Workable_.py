import sys
from abc import ABC, abstractmethod
class Workable(ABC):
    @abstractmethod
    def work(self): pass
class Human(Workable):
    def work(self): return 'Inson ishlayapti'
class Robot(Workable):
    def work(self): return 'Robot ishlayapti'
obj = Robot() if sys.stdin.read().strip() == 'robot' else Human()
print(obj.work())

import sys
from abc import ABC, abstractmethod
class Storage(ABC):
    @abstractmethod
    def save(self, item): pass
class MemoryStorage(Storage):
    def __init__(self): self.data = []
    def save(self, item): self.data.append(item)
    def count(self): return len(self.data)
s = MemoryStorage()
for item in sys.stdin.read().split(): s.save(item)
print(s.count())

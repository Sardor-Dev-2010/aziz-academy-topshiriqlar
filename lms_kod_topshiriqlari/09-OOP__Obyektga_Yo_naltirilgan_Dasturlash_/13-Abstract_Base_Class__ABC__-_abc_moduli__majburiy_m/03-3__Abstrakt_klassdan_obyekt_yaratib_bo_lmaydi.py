import sys
from abc import ABC, abstractmethod
class Worker(ABC):
    @abstractmethod
    def work(self): pass
class Dev(Worker):
    def work(self): return 'ishlayapti'
word = sys.stdin.read().strip()
if word == 'dev':
    print(Dev().work())
else:
    try: Worker()
    except TypeError: print('Worker abstrakt')

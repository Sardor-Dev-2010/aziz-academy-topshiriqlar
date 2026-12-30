import sys
from abc import ABC, abstractmethod
class Validator(ABC):
    @abstractmethod
    def is_valid(self, value): pass
class LengthValidator(Validator):
    def is_valid(self, value): return len(value) >= 5
v = sys.stdin.read().strip()
print('Ha' if LengthValidator().is_valid(v) else "Yo'q")

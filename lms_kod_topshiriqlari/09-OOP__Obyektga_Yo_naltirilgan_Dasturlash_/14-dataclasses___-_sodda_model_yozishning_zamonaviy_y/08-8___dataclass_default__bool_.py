import sys
from dataclasses import dataclass
@dataclass
class Config:
    name: str
    debug: bool = False
print(Config(sys.stdin.read().strip()).debug)

import sys
from dataclasses import dataclass
@dataclass(order=True)
class Version:
    major: int
a, b = map(int, sys.stdin.read().split())
print(Version(a) < Version(b))

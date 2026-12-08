import random

seed = int(input())
n = int(input())
random.seed(seed)
inside = 0
for _ in range(n):
    x = random.randint(0, 1000000) / 1000000
    y = random.randint(0, 1000000) / 1000000
    if x * x + y * y <= 1:
        inside += 1
print(inside)
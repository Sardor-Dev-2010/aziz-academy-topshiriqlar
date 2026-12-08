import random

seed = int(input())
n = int(input())
random.seed(seed)
g = 0
r = 0
for _ in range(n):
    if random.randint(0, 1) == 1:
        g += 1
    else:
        r += 1
print(g, r)
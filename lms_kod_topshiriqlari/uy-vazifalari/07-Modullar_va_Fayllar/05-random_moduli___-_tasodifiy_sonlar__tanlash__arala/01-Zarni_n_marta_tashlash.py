import random

seed = int(input())
n = int(input())
random.seed(seed)
for _ in range(n):
    print(random.randint(1, 6))
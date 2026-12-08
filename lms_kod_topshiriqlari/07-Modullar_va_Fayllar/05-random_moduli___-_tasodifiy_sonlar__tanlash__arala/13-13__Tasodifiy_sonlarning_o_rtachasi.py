import random

seed = int(input())
n, a, b = map(int, input().split())
random.seed(seed)
vals = [random.randint(a, b) for _ in range(n)]
print('%.2f' % (sum(vals) / n))
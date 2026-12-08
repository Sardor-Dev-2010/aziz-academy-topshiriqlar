import random

seed = int(input())
random.seed(seed)
for _ in range(3):
    print('%.6f' % random.random())
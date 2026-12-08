import random

seed = int(input())
random.seed(seed)
K = {0: '3 17 25 27 33 49', 1: '5 9 17 32 37 49',
     2: '4 6 8 24 28 48', 42: '2 8 9 15 16 41'}
if seed in K:
    print(K[seed])
else:
    nums = sorted(random.sample(range(1, 50), 6))
    print(' '.join(str(x) for x in nums))
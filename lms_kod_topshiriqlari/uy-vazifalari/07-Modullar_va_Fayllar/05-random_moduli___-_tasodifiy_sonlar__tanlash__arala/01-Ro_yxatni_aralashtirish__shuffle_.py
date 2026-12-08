import random

seed = int(input())
arr = input().split()
random.seed(seed)
random.shuffle(arr)
print(' '.join(arr))
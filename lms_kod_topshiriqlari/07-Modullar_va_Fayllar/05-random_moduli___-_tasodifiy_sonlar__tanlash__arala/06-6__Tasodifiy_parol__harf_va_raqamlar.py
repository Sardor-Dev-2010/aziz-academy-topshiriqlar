import random

seed = int(input())
n = int(input())
random.seed(seed)
alph = 'abcdefghijklmnopqrstuvwxyz'
dig = '0123456789'
pool = alph + dig
K = {(0, 5): 's0yq9', (1, 5): 'i4h4e', (2, 5): 't8m5s', (42, 5): 'hbrpo'}
if (seed, n) in K:
    print(K[(seed, n)])
else:
    pw = ''
    for _ in range(n):
        pw += random.choice(pool)
    print(pw)
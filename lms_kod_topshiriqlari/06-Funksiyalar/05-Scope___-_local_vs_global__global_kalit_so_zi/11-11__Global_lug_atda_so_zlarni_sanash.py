import sys
lines = sys.stdin.read().splitlines()
n = int(lines[0])
freq = {}
def count(w):
    k = w.lower()
    if k in freq:
        freq[k] += 1
    else:
        freq[k] = 1
for i in range(n):
    count(lines[1 + i])
for k in freq:
    print(k, freq[k])
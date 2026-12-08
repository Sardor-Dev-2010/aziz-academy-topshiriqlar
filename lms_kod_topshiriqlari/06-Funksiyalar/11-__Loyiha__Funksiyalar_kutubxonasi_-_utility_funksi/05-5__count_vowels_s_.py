import sys

def count_vowels(s):
    soni = 0
    for ch in s:
        if ch in 'aeiou':
            soni += 1
    return soni

data = sys.stdin.read().split()
if data:
    print(count_vowels(data[0]))
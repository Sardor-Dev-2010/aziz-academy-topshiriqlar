import sys

def reverse(s):
    return s[::-1]

data = sys.stdin.read().split()
if data:
    print(reverse(data[0]))
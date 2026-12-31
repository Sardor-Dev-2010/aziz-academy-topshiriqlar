import sys
words=sys.stdin.read().split()
print(max(words, key=len))

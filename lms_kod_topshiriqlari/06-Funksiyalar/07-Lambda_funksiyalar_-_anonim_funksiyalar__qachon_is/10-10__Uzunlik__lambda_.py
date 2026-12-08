import sys
uzunlik = lambda s: len(s)
data = sys.stdin.read().strip()
if data:
    print(uzunlik(data))
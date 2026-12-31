import sys
s=sys.stdin.read().strip()
print('ha' if s==s[::-1] else "yo'q")

import sys

def unlilar(s):
    if s == '':
        return 0
    qosh = 1 if s[0] in 'aeiou' else 0
    return qosh + unlilar(s[1:])

data = sys.stdin.read().split()
if data:
    print(unlilar(data[0]))
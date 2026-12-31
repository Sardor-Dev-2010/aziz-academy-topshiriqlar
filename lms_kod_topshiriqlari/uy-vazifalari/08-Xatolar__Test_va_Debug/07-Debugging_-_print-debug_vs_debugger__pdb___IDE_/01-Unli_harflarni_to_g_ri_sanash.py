import sys
text=sys.stdin.read()
print(sum(1 for c in text if c.lower() in 'aeiou'))

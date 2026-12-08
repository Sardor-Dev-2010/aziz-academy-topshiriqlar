import sys
katta_harf = lambda s: s.upper()
data = sys.stdin.read().strip()
if data:
    print(katta_harf(data))
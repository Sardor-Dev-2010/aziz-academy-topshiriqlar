from datetime import date

a1, a2 = map(date.fromisoformat, input().split())
b1, b2 = map(date.fromisoformat, input().split())

if a1 > a2:
    a1, a2 = a2, a1
if b1 > b2:
    b1, b2 = b2, b1

print("YES" if max(a1, b1) <= min(a2, b2) else "NO")
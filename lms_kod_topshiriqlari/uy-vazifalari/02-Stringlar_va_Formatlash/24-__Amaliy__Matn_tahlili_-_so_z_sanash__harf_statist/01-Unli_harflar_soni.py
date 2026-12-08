matn = input().lower()
soni = 0
for h in "aeiou":
    soni += matn.count(h)
print(soni)
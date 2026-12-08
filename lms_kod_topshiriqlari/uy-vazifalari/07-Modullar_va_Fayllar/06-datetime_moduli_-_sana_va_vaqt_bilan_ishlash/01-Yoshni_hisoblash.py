y1, m1, d1 = map(int, input().split())
y2, m2, d2 = map(int, input().split())
age = y2 - y1
if (m2, d2) < (m1, d1):
    age -= 1
print(age)
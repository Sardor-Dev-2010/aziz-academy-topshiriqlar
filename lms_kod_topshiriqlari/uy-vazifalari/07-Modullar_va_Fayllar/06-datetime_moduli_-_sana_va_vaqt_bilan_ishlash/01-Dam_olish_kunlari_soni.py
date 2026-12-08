from datetime import date, timedelta

y1, m1, d1 = map(int, input().split())
y2, m2, d2 = map(int, input().split())
cur = date(y1, m1, d1)
end = date(y2, m2, d2)
cnt = 0
while cur <= end:
    if cur.weekday() in (5, 6):
        cnt += 1
    cur += timedelta(days=1)
print(cnt)
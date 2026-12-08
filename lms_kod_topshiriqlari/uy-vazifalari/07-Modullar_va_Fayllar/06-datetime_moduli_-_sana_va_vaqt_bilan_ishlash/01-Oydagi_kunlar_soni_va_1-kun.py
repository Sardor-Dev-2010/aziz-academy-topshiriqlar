from datetime import date, timedelta

y, m = map(int, input().split())
first = date(y, m, 1)
nxt = date(y + 1, 1, 1) if m == 12 else date(y, m + 1, 1)
last = nxt - timedelta(days=1)
kunlar = ["Dushanba", "Seshanba", "Chorshanba", "Payshanba", "Juma", "Shanba", "Yakshanba"]
print(last.day)
print(kunlar[first.weekday()])
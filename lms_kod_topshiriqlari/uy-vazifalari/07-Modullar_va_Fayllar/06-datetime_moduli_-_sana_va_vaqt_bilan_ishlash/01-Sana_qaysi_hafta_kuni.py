from datetime import date

y, m, d = map(int, input().split())
kunlar = ["Dushanba", "Seshanba", "Chorshanba", "Payshanba", "Juma", "Shanba", "Yakshanba"]
print(kunlar[date(y, m, d).weekday()])
def ikki_eng_katta_yigindi(sonlar):
    s = sorted(sonlar, reverse=True)
    return s[0] + s[1]

sonlar = list(map(int, input().split()))
print(ikki_eng_katta_yigindi(sonlar))
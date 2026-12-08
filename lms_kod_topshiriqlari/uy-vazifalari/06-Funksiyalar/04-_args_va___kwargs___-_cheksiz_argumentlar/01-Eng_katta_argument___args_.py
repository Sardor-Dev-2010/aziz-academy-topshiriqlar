def eng_katta(*sonlar):
    eng = sonlar[0]
    for s in sonlar:
        if s > eng:
            eng = s
    return eng

sonlar = list(map(int, input().split()))
print(eng_katta(*sonlar))
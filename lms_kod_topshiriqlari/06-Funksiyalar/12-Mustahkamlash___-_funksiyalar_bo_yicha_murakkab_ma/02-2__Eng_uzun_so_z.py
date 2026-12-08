def eng_uzun(gap):
    sozlar = gap.split()
    eng = sozlar[0]
    for s in sozlar:
        if len(s) > len(eng):
            eng = s
    return eng

print(eng_uzun(input()))
def harf_sanash(soz):
    return len(soz)

def eng_uzun(sozlar):
    best = sozlar[0]
    for s in sozlar[1:]:
        if harf_sanash(s) > harf_sanash(best):
            best = s
    return best

sozlar = input().split()
eng = eng_uzun(sozlar)
print(eng)
print(harf_sanash(eng))
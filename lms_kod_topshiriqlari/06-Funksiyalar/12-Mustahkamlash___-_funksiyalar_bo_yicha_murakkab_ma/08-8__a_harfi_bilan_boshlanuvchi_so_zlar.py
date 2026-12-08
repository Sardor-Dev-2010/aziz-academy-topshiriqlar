def a_bilan_sonlar(gap):
    soni = 0
    for s in gap.split():
        if s.startswith("a"):
            soni = soni + 1
    return soni

print(a_bilan_sonlar(input()))
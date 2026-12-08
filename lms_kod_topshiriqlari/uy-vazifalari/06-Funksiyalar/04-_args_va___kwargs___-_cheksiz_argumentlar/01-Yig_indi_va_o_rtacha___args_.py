def hisobot(*sonlar):
    jami = sum(sonlar)
    ort = jami // len(sonlar)
    return f"{jami} {ort}"

sonlar = list(map(int, input().split()))
print(hisobot(*sonlar))
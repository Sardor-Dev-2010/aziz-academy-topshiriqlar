def matn_yigindisi(matn):
    yigindi = 0
    for ch in matn:
        if ch.isdigit():
            yigindi = yigindi + int(ch)
    return yigindi

print(matn_yigindisi(input()))
def baho(a, b, c):
    ort = (a + b + c) / 3
    if ort >= 90:
        return "a'lo"
    elif ort >= 70:
        return "yaxshi"
    elif ort >= 60:
        return "qoniqarli"
    else:
        return "qoniqarsiz"

a = int(input())
b = int(input())
c = int(input())
print(baho(a, b, c))
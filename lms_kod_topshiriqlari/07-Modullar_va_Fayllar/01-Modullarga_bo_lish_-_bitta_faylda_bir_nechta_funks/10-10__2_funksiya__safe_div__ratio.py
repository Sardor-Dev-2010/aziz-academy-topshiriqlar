def safe_div(a, b):
    if b == 0:
        return None
    return a / b

def ratio(a, b):
    if b == 0:
        return None
    return a / b

a, b = map(int, input().split())
r = safe_div(a, b)
if r is None:
    print("ERROR")
else:
    print("%.2f" % r)
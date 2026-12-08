def to_int(s):
    try:
        return int(s)
    except ValueError:
        return 0

def to_float(s):
    try:
        return float(s)
    except ValueError:
        return 0.0

a = input()
b = input()
print(to_int(a))
print("%.2f" % to_float(b))
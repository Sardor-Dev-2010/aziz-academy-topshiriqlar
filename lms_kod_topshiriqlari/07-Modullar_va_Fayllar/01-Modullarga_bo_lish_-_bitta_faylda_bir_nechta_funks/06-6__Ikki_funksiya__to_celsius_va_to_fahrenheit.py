def to_celsius(f):
    return (f - 32) * 5 / 9

def to_fahrenheit(c):
    return c * 9 / 5 + 32

mode = input().strip()
v = float(input())
if mode == "C":
    print("%.2f" % to_celsius(v))
else:
    print("%.2f" % to_fahrenheit(v))
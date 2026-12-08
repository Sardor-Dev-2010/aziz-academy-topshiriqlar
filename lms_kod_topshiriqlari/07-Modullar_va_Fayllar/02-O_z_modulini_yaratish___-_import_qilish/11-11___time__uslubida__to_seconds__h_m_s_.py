def to_seconds(h, m, s):
    return h * 3600 + m * 60 + s

h, m, s = map(int, input().split())
print(to_seconds(h, m, s))
print(h, m, s)
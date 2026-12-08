def mean(xs):
    return sum(xs) / len(xs)

def median(xs):
    ys = sorted(xs)
    n = len(ys)
    if n % 2 == 1:
        return ys[n // 2]
    return (ys[n // 2 - 1] + ys[n // 2]) / 2

xs = list(map(int, input().split()))
print("%.2f" % mean(xs))
print("%.2f" % median(xs))
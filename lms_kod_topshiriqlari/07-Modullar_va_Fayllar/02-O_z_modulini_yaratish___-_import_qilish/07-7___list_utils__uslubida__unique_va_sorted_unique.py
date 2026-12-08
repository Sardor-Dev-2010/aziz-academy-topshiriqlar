def unique(xs):
    out = []
    for x in xs:
        if x not in out:
            out.append(x)
    return out

def sorted_unique(xs):
    return sorted(unique(xs))

xs = list(map(int, input().split()))
print(" ".join(str(x) for x in sorted_unique(xs)))
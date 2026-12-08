def count(xs):
    return len(xs)

def mean(xs):
    return sum(xs) / len(xs)

def minimum(xs):
    return min(xs)

def maximum(xs):
    return max(xs)

def pos_neg(xs):
    pos = sum(1 for x in xs if x > 0)
    neg = sum(1 for x in xs if x < 0)
    return pos, neg

def main():
    xs = list(map(int, input().split()))
    pos, neg = pos_neg(xs)
    print("count=%d mean=%.2f min=%d max=%d pos=%d neg=%d" % (
        count(xs), mean(xs), minimum(xs), maximum(xs), pos, neg))

if __name__ == "__main__":
    main()
def parse_kv(line):
    k, v = line.split("=")
    return k, int(v)

def build_dict(lines):
    d = {}
    for ln in lines:
        k, v = parse_kv(ln)
        d[k] = v
    return d

n = int(input())
lines = []
for _ in range(n):
    lines.append(input())
print(build_dict(lines))
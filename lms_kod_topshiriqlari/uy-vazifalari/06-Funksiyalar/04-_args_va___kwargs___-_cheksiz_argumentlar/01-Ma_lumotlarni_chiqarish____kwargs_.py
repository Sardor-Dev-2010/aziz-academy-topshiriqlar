def malumot(**kwargs):
    return [f"{k}: {v}" for k, v in kwargs.items()]

n = int(input())
lugat = {}
for _ in range(n):
    line = input()
    k, v = line.split('=', 1)
    lugat[k] = v

for row in malumot(**lugat):
    print(row)
s = input()
with open('w7_src.txt', 'w') as f:
    f.write(s)
with open('w7_src.txt') as f:
    data = f.read()
with open('w7_dst.txt', 'w') as f:
    f.write(data)
with open('w7_dst.txt') as f:
    print(f.read())

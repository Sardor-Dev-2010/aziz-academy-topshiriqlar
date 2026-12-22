s = input()
with open('task7_src.txt', 'w') as f:
    f.write(s)
with open('task7_src.txt') as f:
    data = f.read()
with open('task7_dst.txt', 'w') as f:
    f.write(data)
with open('task7_dst.txt') as f:
    print(f.read())

s = input()
with open('w5.txt', 'w') as f:
    f.write(s)
with open('w5.txt') as f:
    print(len(f.read().split()))

s1 = input()
s2 = input()
with open('w3.txt', 'w') as f:
    f.write(s1 + '\n')
with open('w3.txt', 'a') as f:
    f.write(s2 + '\n')
with open('w3.txt') as f:
    print(f.read().rstrip('\n'))

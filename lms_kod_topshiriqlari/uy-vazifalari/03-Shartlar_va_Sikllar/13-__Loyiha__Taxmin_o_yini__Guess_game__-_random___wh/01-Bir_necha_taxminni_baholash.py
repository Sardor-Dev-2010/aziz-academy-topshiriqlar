secret = int(input())
k = int(input())
for _ in range(k):
    g = int(input())
    if g == secret:
        print('TOPDINGIZ')
    if g > secret:
        print('KATTA')
    if g < secret:
        print('KICHIK')
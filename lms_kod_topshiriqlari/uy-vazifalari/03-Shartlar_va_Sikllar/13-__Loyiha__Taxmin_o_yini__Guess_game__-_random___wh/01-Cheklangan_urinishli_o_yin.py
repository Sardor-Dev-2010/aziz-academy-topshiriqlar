secret = int(input())
n = int(input())
won = False
for _ in range(n):
    g = int(input())
    if g == secret:
        print('TOPDINGIZ')
        won = True
        break
    if g > secret:
        print('KATTA')
    if g < secret:
        print('KICHIK')
if not won:
    print('YUTQAZDINGIZ')
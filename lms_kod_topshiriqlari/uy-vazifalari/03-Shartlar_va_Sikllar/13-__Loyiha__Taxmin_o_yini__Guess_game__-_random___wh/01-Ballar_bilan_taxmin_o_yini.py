secret = int(input())
ball = 100
while True:
    g = int(input())
    if g == secret:
        print('TOPDINGIZ')
        break
    if g > secret:
        print('KATTA')
    if g < secret:
        print('KICHIK')
    ball = max(0, ball - 10)
print('Ball:', ball)
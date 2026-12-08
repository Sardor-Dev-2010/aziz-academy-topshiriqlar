secret = int(input())
tries = 0
while True:
    g = int(input())
    tries += 1
    if g == secret:
        print('TOPDINGIZ')
        break
    if g > secret:
        print('KATTA')
    if g < secret:
        print('KICHIK')
print('Urinishlar:', tries)
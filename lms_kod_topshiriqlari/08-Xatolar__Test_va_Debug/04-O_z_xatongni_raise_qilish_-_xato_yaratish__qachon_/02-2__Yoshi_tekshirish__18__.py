age = int(input())
try:
    if age < 18:
        raise ValueError
    print('ALLOWED')
except ValueError:
    print('DENIED')

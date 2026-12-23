a = input()
b = input()
try:
    print(int(a) // int(b))
except ValueError:
    print('BAD')
except ZeroDivisionError:
    print('DIV0')

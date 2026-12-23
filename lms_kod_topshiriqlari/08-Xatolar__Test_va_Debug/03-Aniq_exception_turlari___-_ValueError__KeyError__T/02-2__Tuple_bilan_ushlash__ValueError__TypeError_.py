s = input()
try:
    print(int(s) + 1)
except (ValueError, TypeError):
    print('ERR')

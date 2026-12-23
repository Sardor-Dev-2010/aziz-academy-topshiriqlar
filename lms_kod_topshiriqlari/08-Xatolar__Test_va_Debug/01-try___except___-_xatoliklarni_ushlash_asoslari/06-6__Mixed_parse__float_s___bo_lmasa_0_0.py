s = input()
try:
    v = float(s)
except ValueError:
    v = 0.0
print(f'{v:.2f}')

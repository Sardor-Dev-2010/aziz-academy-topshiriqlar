a = input()
b = input()
out = ''
try:
    x = int(a)
    y = int(b)
    x + y
except ValueError:
    out = 'ERROR'
else:
    out = 'RESULT'
finally:
    out = out + '!'
print(out)

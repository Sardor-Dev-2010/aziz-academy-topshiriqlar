s = input()
out = ''
try:
    float(s)
except ValueError:
    out = 'BAD'
else:
    out = 'OK'
finally:
    out = out + '.'
print(out)

def mask_phone(s):
    d = ''.join(c for c in s if c.isdigit())
    if len(d) < 4:
        return '*' * len(d)
    k = len(d) - 4
    if s.strip().startswith('+'):
        k -= 1
    if k < 0:
        k = 0
    return '*' * k + d[-4:]

s = input()
print(mask_phone(s))
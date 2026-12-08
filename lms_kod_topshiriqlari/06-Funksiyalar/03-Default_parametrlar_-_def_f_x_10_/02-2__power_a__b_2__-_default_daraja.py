def power(a, b=2):
    return a ** b 
values = input().split()
if len(values) == 1:
    a = int(values[0])
    print(power(a))
else:
    a = int(values[0])
    b = int(values[1])
    print(power(a, b))
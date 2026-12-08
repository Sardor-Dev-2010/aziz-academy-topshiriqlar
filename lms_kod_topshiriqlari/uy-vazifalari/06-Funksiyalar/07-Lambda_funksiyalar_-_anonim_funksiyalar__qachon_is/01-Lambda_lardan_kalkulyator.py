amallar = {"+": lambda a, b: a + b,
           "-": lambda a, b: a - b,
           "*": lambda a, b: a * b}

parts = input().split()
a = int(parts[0])
amal = parts[1]
b = int(parts[2])
print(amallar[amal](a, b))
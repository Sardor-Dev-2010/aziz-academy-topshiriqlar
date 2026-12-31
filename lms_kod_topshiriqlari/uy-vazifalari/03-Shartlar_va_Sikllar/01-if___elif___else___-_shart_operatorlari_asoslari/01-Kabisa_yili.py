yil = int(input())
if yil % 400 == 0:
    print('kabisa')
elif yil % 100 == 0:
    print('oddiy')
elif yil % 4 == 0:
    print('kabisa')
else:
    print('oddiy')
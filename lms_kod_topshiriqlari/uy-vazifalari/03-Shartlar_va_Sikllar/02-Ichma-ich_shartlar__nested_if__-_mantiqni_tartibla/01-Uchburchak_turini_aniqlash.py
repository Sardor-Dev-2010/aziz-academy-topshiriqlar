a=int(input())
b=int(input())
c=int(input())
if a+b>c and a+c>b and b+c>a:
    if a==b:
        if b==c:
            print('Teng tomonli')
        else:
            print('Teng yonli')
    elif a==c:
        print('Teng yonli')
    elif b==c:
        print('Teng yonli')
    else:
        print('Turli tomonli')
else:
    print('Uchburchak emas')
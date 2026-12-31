kwh=int(input())
if kwh<0:
    print('Notogri qiymat')
else:
    tolov=0
    if kwh<=100:
        tolov=kwh*450
    else:
        tolov=100*450
        if kwh<=200:
            tolov+=(kwh-100)*600
        else:
            tolov+=100*600
            tolov+=(kwh-200)*900
    print(tolov)
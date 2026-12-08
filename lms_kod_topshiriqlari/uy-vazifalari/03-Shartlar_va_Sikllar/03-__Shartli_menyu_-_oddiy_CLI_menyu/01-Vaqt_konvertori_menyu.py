menyu=int(input())
n=int(input())
if menyu==1:
    minut=n//60
    soniya=n%60
    print(str(minut)+' minut '+str(soniya)+' soniya')
elif menyu==2:
    soat=n//60
    minut=n%60
    print(str(soat)+' soat '+str(minut)+' minut')
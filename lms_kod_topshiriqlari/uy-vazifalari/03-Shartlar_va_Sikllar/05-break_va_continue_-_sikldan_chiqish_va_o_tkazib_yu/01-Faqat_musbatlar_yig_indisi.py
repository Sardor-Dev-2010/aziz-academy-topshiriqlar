n=int(input())
s=0
i=0
while i<n:
    son=int(input())
    if son<=0:
        i+=1
        continue
    s+=son
    i+=1
print(s)
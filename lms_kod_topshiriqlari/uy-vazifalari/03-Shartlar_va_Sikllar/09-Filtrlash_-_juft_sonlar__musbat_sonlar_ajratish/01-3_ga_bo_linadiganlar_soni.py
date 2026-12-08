n=int(input())
sanoq=0
for i in range(n):
    son=int(input())
    if son%3==0:
        sanoq+=1
print(sanoq)
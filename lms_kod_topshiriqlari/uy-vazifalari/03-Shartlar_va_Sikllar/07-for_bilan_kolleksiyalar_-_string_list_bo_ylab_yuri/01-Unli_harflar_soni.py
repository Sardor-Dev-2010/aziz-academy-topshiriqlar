matn=input()
sanoq=0
for i in matn:
    if i.lower() in 'aeiou':
        sanoq+=1
print(sanoq)
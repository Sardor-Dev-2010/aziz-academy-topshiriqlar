import sys
s=sys.stdin.read().strip()
bal=0; ok=True
for c in s:
    if c=='(': bal+=1
    else:
        bal-=1
        if bal<0: ok=False; break
print('ha' if ok and bal==0 else "yo'q")

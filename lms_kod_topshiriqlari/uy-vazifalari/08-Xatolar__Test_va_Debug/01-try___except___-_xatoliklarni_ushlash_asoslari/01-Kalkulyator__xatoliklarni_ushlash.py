import sys
a,op,b=sys.stdin.read().split()
try:
    x,y=int(a),int(b)
    if op=='+': print(x+y)
    elif op=='-': print(x-y)
    elif op=='*': print(x*y)
    elif op=='/': print(x//y)
except ValueError: print('notogri son')
except ZeroDivisionError: print('nolga bolish xatosi')

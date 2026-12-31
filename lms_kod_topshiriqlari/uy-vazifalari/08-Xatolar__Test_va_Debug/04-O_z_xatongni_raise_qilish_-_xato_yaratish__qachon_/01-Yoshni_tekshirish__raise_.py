import sys
age=int(sys.stdin.read().strip())
try:
    if age<0: raise ValueError('manfiy')
    print(f'yosh: {age}')
except ValueError: print('notogri yosh')

line = input()
box_s = input()
try:
    counts = [int(x) for x in line.split()]
    box = int(box_s)
    print(60 // counts[box])
except ZeroDivisionError:
    print('DIV0')
except Exception:
    print('ERR')

def react_area(w, h=1):
    return w * h
values = input().split()
if len(values) == 1:
    w = int(values[0])
    print(react_area(w))
else:
    w = int(values[0])
    h = int(values[1])
    print(react_area(w, h))
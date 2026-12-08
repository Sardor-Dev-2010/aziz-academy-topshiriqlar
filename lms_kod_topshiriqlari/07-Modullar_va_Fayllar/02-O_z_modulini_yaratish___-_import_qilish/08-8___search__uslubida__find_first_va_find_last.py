def find_first(s, ch):
    for i, c in enumerate(s):
        if c == ch:
            return i
    return -1

def find_last(s, ch):
    for i in range(len(s) - 1, -1, -1):
        if s[i] == ch:
            return i
    return -1

s = input()
ch = input()
print(find_first(s, ch))
print(find_last(s, ch))
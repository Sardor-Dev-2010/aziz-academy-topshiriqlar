def palindrom(s):
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return palindrom(s[1:-1])

s = input()
if palindrom(s):
    print("Ha")
else:
    print("Yo'q")
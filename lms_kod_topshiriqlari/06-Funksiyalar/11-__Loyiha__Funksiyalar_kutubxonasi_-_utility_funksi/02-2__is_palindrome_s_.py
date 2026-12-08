import sys

def is_palindrome(s):
    i = 0
    j = len(s) - 1
    while i < j:
        if s[i] != s[j]:
            return "Yo'q"
        i += 1
        j -= 1
    return "Ha"

data = sys.stdin.read().split()
if data:
    print(is_palindrome(data[0]))
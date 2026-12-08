def normalize(s):
    return ''.join(c.lower() for c in s if c.isalnum())

def is_palindrome(s):
    return s == s[::-1]

s = input()
print(is_palindrome(normalize(s)))
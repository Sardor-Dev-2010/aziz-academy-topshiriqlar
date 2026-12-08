def unli_sanash(s):
    return sum(1 for c in s.lower() if c in 'aeiou')

def soz_sanash(s):
    return len(s.split())

s = input()
print(unli_sanash(s))
print(soz_sanash(s))
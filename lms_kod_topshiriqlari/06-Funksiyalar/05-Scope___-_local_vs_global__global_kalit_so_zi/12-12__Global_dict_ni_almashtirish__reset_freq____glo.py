import sys
data = sys.stdin.read().splitlines()
w = data[0] if data else ''
freq = {}
def reset_freq():
    global freq
    freq = {}
def add(word):
    k = word.lower()
    freq[k] = freq.get(k, 0) + 1
reset_freq()
if w:
    add(w)
print(freq)
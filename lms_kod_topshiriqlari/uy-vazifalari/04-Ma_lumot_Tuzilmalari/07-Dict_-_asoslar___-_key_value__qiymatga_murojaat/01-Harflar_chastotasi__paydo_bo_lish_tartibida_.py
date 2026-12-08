s = input().strip()
freq = {}
order = []
for ch in s:
    if ch not in freq:
        order.append(ch)
        freq[ch] = 0
    freq[ch] += 1
for ch in order:
    print(ch, freq[ch])
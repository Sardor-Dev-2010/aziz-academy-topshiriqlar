def split_words(s):
    return s.split()

def longest_word(s):
    words = split_words(s)
    best = words[0]
    for w in words:
        if len(w) > len(best):
            best = w
    return best

print(longest_word(input()))
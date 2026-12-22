import json
d = json.loads(input())
print(' '.join(str(d[k]) for k in sorted(d)))

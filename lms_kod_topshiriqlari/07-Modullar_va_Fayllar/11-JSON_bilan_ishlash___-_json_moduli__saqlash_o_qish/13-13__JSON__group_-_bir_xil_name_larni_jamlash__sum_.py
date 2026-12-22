import json
n = int(input())
groups = {}
for _ in range(n):
    parts = input().split()
    groups[parts[0]] = groups.get(parts[0], 0) + int(parts[1])
print(json.dumps(groups, sort_keys=True, ensure_ascii=False))

import json
d = json.loads(input())
new_key = input()
new_value = input()
d[new_key] = new_value
print(json.dumps(d, sort_keys=True, ensure_ascii=False))

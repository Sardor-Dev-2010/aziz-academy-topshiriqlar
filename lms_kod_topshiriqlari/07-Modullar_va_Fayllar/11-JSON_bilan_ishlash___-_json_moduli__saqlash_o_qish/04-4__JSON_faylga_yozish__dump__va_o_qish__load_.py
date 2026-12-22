import json
name = input()
score = int(input())
obj = {"name": name, "score": score}
with open('j4.json', 'w') as f:
    json.dump(obj, f, ensure_ascii=False, sort_keys=True)
with open('j4.json') as f:
    data = json.load(f)
print(data['name'], data['score'])

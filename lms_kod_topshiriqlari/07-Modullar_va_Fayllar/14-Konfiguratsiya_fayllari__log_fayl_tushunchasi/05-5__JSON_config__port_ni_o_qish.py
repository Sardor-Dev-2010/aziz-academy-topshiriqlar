import json
obj = json.loads(input())
with open('cfg5.json', 'w') as f:
    json.dump(obj, f)
with open('cfg5.json') as f:
    data = json.load(f)
print(data['app']['port'])

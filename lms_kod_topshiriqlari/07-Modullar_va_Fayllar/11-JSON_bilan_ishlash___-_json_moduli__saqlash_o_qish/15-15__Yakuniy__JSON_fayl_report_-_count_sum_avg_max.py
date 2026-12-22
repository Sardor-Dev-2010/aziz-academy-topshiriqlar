import json
n = int(input())
scores = [int(input()) for _ in range(n)]
with open('j15.json', 'w') as f:
    json.dump(scores, f)
with open('j15.json') as f:
    data = json.load(f)
print(len(data))
print(sum(data))
print(f'{sum(data)/len(data):.2f}' if data else '0.00')
print(max(data) if data else 0)

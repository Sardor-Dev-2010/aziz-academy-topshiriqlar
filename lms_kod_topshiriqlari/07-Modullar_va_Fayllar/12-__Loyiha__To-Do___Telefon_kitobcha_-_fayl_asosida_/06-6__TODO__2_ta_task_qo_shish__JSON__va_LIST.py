import json
t1 = input()
t2 = input()
data = [{"title": t1, "done": False}, {"title": t2, "done": False}]
with open('todo6.json', 'w') as f:
    json.dump(data, f, ensure_ascii=False)
with open('todo6.json') as f:
    todo = json.load(f)
for i, task in enumerate(todo, 1):
    print(f'{i}) {task["title"]} [ ]')

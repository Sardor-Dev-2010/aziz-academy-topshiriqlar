import json
t1 = input()
t2 = input()
k = int(input())
todo = [{"title": t1, "done": False}, {"title": t2, "done": False}]
with open('todo7.json', 'w') as f:
    json.dump(todo, f)
with open('todo7.json') as f:
    todo = json.load(f)
todo[k-1]['done'] = True
with open('todo7.json', 'w') as f:
    json.dump(todo, f)
for i, task in enumerate(todo, 1):
    mark = 'x' if task['done'] else ' '
    print(f'{i}) {task["title"]} [{mark}]')

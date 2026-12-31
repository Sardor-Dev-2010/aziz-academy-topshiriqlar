import sys, json
a=json.loads(sys.stdin.read().strip())
print(len(a)); print(sum(a))

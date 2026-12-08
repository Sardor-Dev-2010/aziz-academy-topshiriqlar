def set_value(store, k, v):
    store[k] = v

def get_value(store, k):
    return store.get(k, 'NONE')

store = {}
n = int(input())
for _ in range(n):
    parts = input().split()
    if parts[0] == 'set':
        set_value(store, parts[1], parts[2])
    else:
        print(get_value(store, parts[1]))
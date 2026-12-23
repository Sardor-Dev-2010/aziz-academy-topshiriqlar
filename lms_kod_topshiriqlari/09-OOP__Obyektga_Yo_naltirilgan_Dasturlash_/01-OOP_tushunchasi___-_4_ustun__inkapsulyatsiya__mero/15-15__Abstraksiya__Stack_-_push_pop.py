class Stack:
    def __init__(self):
        self._items = []
    def push(self, x):
        self._items.append(x)
    def pop(self):
        return self._items.pop()
    def size(self):
        return len(self._items)

nums = [int(x) for x in input().split()]
st = Stack()
for x in nums:
    st.push(x)
top = st.pop()
print(top, st.size())

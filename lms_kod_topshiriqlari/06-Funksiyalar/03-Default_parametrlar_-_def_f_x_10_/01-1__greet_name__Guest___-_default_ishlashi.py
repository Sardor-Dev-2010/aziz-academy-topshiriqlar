def greet(name='Guest'):
    return f"Hello, {name}!"
name = input().strip()
print(greet(name) if name else greet())
from pathlib import Path
name = input()
p = Path(name)
p.mkdir(parents=True, exist_ok=True)
print('YES' if p.exists() else 'NO')

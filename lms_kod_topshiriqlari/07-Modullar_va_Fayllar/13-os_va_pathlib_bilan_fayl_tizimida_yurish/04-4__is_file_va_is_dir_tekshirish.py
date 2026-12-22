from pathlib import Path
d = Path(input())
filename = input()
d.mkdir(parents=True, exist_ok=True)
f = d / filename
f.write_text('x', encoding='utf-8')
print('DIR' if d.is_dir() else 'NO')
print('FILE' if f.is_file() else 'NO')

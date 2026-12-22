from pathlib import Path
d = Path(input())
d.mkdir(parents=True, exist_ok=True)
f = d / 'x.txt'
f.write_text('x')
f.unlink()
print('DELETED' if not f.exists() else 'NOT')

from pathlib import Path
root = Path(input())
root.mkdir(parents=True, exist_ok=True)
(root / 'a.txt').write_text('abc')
(root / 'b.md').write_text('xxxx')
sub = root / 'sub'
sub.mkdir(parents=True, exist_ok=True)
(sub / 'c.txt').write_text('hello')
total = sum(f.stat().st_size for f in root.rglob('*.txt'))
print(total)

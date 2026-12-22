from pathlib import Path
root = Path(input())
root.mkdir(parents=True, exist_ok=True)
sub = root / 'sub'
sub.mkdir(parents=True, exist_ok=True)
(root / 'x1.txt').write_text('1')
(sub / 'x2.txt').write_text('2')
(sub / 'x3.txt').write_text('3')
print(len(list(root.rglob('*.txt'))))

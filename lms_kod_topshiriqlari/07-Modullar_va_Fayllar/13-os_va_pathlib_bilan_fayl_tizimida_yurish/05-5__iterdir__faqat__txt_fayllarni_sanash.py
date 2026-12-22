from pathlib import Path
d = Path(input())
d.mkdir(parents=True, exist_ok=True)
(d / 'a.txt').write_text('a')
(d / 'b.txt').write_text('b')
(d / 'c.md').write_text('c')
cnt = 0
for f in d.iterdir():
    if f.suffix == '.txt':
        cnt += 1
print(cnt)

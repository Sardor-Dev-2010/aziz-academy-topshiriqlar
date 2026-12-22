from pathlib import Path
d = Path(input())
text = input()
d.mkdir(parents=True, exist_ok=True)
f = d / 'a.txt'
f.write_text(text, encoding='utf-8')
print(f.stat().st_size)

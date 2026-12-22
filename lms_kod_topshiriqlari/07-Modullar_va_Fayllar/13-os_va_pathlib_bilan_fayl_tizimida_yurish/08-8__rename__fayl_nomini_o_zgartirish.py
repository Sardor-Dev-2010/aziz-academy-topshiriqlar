from pathlib import Path
d = Path(input())
text = input()
d.mkdir(parents=True, exist_ok=True)
old = d / 'old.txt'
old.write_text(text, encoding='utf-8')
new = d / 'new.txt'
old.rename(new)
print(new.read_text(encoding='utf-8'))

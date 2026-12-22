from pathlib import Path
d = Path(input())
filename = input()
text = input()
d.mkdir(parents=True, exist_ok=True)
fp = d / filename
fp.write_text(text, encoding='utf-8')
print(fp.read_text(encoding='utf-8'))

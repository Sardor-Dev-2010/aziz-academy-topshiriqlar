from pathlib import Path
s = input()
Path('enc9.txt').write_text(s + '\n', encoding='utf-8')
content = Path('enc9.txt').read_text(encoding='utf-8')
print(content.rstrip('\n'))

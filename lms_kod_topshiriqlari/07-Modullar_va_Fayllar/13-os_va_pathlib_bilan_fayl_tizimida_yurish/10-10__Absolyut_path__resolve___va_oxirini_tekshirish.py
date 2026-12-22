from pathlib import Path
dir_name = input()
filename = input()
d = Path(dir_name)
d.mkdir(parents=True, exist_ok=True)
f = d / filename
s = str(f.resolve())
suffix = '/' + '/'.join(Path(dir_name).parts) + '/' + filename
print('YES' if s.endswith(suffix) else 'NO')

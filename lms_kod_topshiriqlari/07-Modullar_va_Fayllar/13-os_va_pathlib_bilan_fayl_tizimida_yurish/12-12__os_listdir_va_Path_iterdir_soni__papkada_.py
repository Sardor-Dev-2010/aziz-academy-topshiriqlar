import os
from pathlib import Path
d = Path(input())
d.mkdir(parents=True, exist_ok=True)
for i in range(3):
    (d / f'f{i}.txt').write_text('x')
print('YES' if len(os.listdir(d)) == len(list(d.iterdir())) else 'NO')

from pathlib import Path
dir_name = input()
filename = input()
p = Path(dir_name) / filename
print(p.parent.name)

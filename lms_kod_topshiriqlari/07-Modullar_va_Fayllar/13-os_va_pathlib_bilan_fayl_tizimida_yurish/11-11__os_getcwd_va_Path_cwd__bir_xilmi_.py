import os
from pathlib import Path
print('YES' if os.getcwd() == str(Path.cwd()) else 'NO')

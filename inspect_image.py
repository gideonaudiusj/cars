from pathlib import Path
import imghdr
p = Path('.venv/pictures')
print('exists', p.exists())
print('is_file', p.is_file())
if p.exists() and p.is_file():
    print('size', p.stat().st_size)
    print('type', imghdr.what(p))

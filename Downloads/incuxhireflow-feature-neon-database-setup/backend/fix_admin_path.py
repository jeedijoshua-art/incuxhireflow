with open("api/routes/admin.py", "r", encoding="utf-8") as f:
    content = f.read()

old = "from database import SessionLocal"
new = '''import sys as _sys
_BACKEND_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if _BACKEND_ROOT not in _sys.path:
    _sys.path.insert(0, _BACKEND_ROOT)

from database import SessionLocal'''

content = content.replace(old, new)

with open("api/routes/admin.py", "w", encoding="utf-8") as f:
    f.write(content)

print("Path fix applied!")

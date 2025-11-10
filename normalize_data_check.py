import json
from pathlib import Path
p = Path(__file__).parent / 'data.db'
try:
    todos = json.loads(p.read_text(encoding='utf-8'))
except FileNotFoundError:
    print('data.db not found')
    raise SystemExit(1)
normalized = []
for item in todos:
    if not (isinstance(item, list) or isinstance(item, tuple)):
        continue
    if len(item) == 2 and isinstance(item[0], str):
        text = item[0]
        date = item[1]
    elif len(item) >= 3:
        if isinstance(item[0], bool) and isinstance(item[1], str):
            text = item[1]
            date = item[2] if len(item) > 2 else ''
        else:
            text = item[0]
            date = item[1] if len(item) > 1 else ''
    else:
        continue
    normalized.append((text, date))
print('raw:', todos)
print('normalized:', normalized)

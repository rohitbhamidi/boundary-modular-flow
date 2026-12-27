"""Compare every transcript's text, including table cells, to its source digest."""
import hashlib
import html
import json
from pathlib import Path
import re

base = Path(__file__).resolve().parents[1]
folder = base/'experiments'
index = json.loads((folder/'transcripts.json').read_text())
for name, item in index.items():
    s = (folder/name).read_text()
    content = re.findall(r'^<(p|h[2-6]|th|td)>(.*?)</\1>$',s,re.M)
    raw = ''.join(html.unescape(text)+'\n' for tag,text in content)
    if (sum(tag[0] in 'ph' for tag,text in content)!=item['paragraphs']
            or s.count('<table>')!=item['tables']
            or hashlib.sha256(raw.encode()).hexdigest()!=item['sha256']):
        raise SystemExit(f'Changed record: {name}')
    if name == 'lean.md':
        lines=raw.splitlines(keepends=True)
        for first,last in [(8,79),(81,134),(136,221),(223,385),(387,402),(404,412)]:
            path=base/'research/rt-transition/lean'/lines[first-1].strip()
            if ''.join(lines[first:last]).encode()!=path.read_bytes():
                raise SystemExit(f'Source drift: {path.name}')
print(f"{len(index)} records matched. Lean source blocks and statement report matched.")

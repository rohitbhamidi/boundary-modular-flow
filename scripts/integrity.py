from hashlib import sha256
from pathlib import Path
import json
import re
from geometry import draw
root=Path(__file__).resolve().parents[1]
def check(ok, name):
    if not ok:
        raise SystemExit(f'Integrity check failed for {name}')
def verify(folder, rows):
    for row in rows.splitlines():
        digest,name=row.split(maxsplit=1)
        path=folder/name
        check(path.is_file() and sha256(path.read_bytes()).hexdigest()==digest,name)
verify(root,(root/'docs/source-sha256.txt').read_text())
manifest={n:d for d,n in [s.split() for s in (root/'docs/release-sha256.txt').read_text().splitlines()]}
book=json.loads((root/'textbook/manifest.json').read_text())
def check_book(item):
    if isinstance(item,dict):
        if 'file' in item and 'sha256' in item:
            check(manifest[item['file']]==item['sha256'], item['file'])
        for v in item.values():
            check_book(v)
    elif isinstance(item,list):
        for v in item:
            check_book(v)
check_book(book)
paper=root/'research/rt-transition/paper'
for name,filename in [('rt-transition.pdf','rt-transition.pdf'),('research-overview.pdf','overview.pdf')]:
    check(sha256((paper/filename).read_bytes()).hexdigest()==manifest[name],name)
check(len(manifest)==9,'release count')
check((root/'assets/supports.svg').read_text()==draw(),'figure')
for path in (root/'research/rt-transition/lean/RT').glob('*.lean'):
    check(not re.search(r'\b(?:sorry|admit|axiom|axioms? +\w+ +:)\b',path.read_text()),path.name)
print('Source, figure, statement scan and release manifest matched')

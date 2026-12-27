"""Check relative Markdown paths and ensure release asset names occur in the manifest."""
from pathlib import Path
import re
from urllib.parse import urlsplit, unquote

root = Path(__file__).resolve().parents[1]
manifest = {row.split()[1] for row in (root/'docs/release-sha256.txt').read_text().splitlines()}
errors, n = [], 0
for path in root.rglob('*.md'):
    if any(p.startswith('.') or p in ('build','release') for p in path.relative_to(root).parts):
        continue
    markdown = re.sub(r'^<(?:p|h[2-6]|th|td)>.*$', '', path.read_text(encoding='utf-8'), flags=re.M)
    for href in re.findall(r'\]\(([^)\s]+)\)',markdown):
        if '/boundary-modular-flow/releases/download/v1.0.0/' in href:
            if href.split('/')[-1] not in manifest | {'SHA256SUMS'}:
                errors.append((path.name,href))
        elif not urlsplit(href).scheme:
            target=(path.parent/unquote(urlsplit(href).path)).resolve()
            if not target.is_relative_to(root) or not target.exists():
                errors.append((path.name,href))
        else:
            continue
        n+=1
if errors:
    raise SystemExit(errors)
print(f'{n} local paths and release references checked')

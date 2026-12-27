"""Stage either edition from the archived textbook source, then generate the HTML."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys

BOOK = Path(__file__).resolve().parents[1] / 'textbook'
SOURCE = BOOK / 'source'
CHAPTERS = ([str(i) for i in range(1, 9)]
            + [f'{i}{s}' for i in (9, 10) for s in 'ABCD']
            + [str(i) for i in range(11, 46)])


def require(ok, label):
    if not ok:
        raise ValueError(label)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def check_source():
    for line in (SOURCE / 'SHA256SUMS').read_text().splitlines():
        sha, path = line.split('  ')
        require(digest((SOURCE / path).read_bytes()) == sha, path)


def original_files():
    """Restore and authenticate the old text, including the one-to-five line edit."""
    log = json.loads((BOOK / 'errata' / 'changes.json').read_text())
    for name, entry in log.items():
        require(re.fullmatch(r'\d+[A-D]?\.(?:txt|terms|refs)', name), name)
        data = (SOURCE / 'manuscript' / name).read_bytes()
        require(digest(data) == entry['corrected_sha256'], name)
        lines = data.decode().splitlines(keepends=True)
        for change in reversed(entry['changes']):
            i = change['corrected_line'] - 1
            lines[i:i + change['length']] = [change['first_text']]
        for change in entry['changes']:
            require(lines[change['first_line'] - 1] == change['first_text'], name)
        original = ''.join(lines).encode()
        require(digest(original) == entry['first_sha256'], name)
        yield name, original


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--edition', choices=['first', 'corrected'], required=True)
    parser.add_argument('--output', type=Path, required=True, help='new directory')
    parser.add_argument('--katex-dist', type=Path, help='KaTeX dist with fonts for reading and printing')
    parser.add_argument('--check-programs', action='store_true', help='execute numerical appendices')
    args = parser.parse_args()
    out = args.output.resolve()
    require(not out.is_relative_to(SOURCE), 'Build outside the source tree')
    check_source()
    shutil.copytree(SOURCE, out, ignore=shutil.ignore_patterns('__pycache__', 'SHA256SUMS'))
    if args.edition == 'first':
        for name, original in original_files():
            (out / 'manuscript' / name).write_bytes(original)
    if args.katex_dist:
        for name in ['katex.min.js', 'katex.min.css', 'fonts']:
            require((args.katex_dist / name).exists(), name)
        shutil.copytree(args.katex_dist, out / 'book' / 'vendor')
    else:
        print('For rendered equations, supply --katex-dist when staging the book.')
    subprocess.run([sys.executable, '-B', 'publish.py'], cwd=out, check=True)
    if args.check_programs:
        subprocess.run([sys.executable, '-B', 'reviews/textbook/standalone_check.py',
                        ','.join(CHAPTERS)], cwd=out, check=True)


if __name__ == '__main__':
    main()

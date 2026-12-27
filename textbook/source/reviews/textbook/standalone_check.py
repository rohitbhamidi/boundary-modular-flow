"""Run trusted numerical appendices from the rendered book in empty directories."""
import ast
import re
import subprocess
import sys
from html import unescape
from pathlib import Path
from tempfile import TemporaryDirectory


def check_script(label, code):
    # The spin calculation explicitly lists NumPy as a prerequisite.
    packages = {'numpy'} if label == '32/1' else set()
    needs_site = False
    for node in ast.walk(ast.parse(code, filename=label)):
        if isinstance(node, ast.Import):
            modules = [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            modules = [node.module] if not node.level else ['']
        else:
            modules = []
        for name in modules:
            if name and name.split('.')[0] in packages:
                needs_site = True
            elif not name or name.split('.')[0] not in sys.stdlib_module_names:
                raise ValueError((label, node.lineno, 'nonstandard import', name))
        if isinstance(node, ast.Name) and node.id in {'open', '__file__', '__import__'}:
            raise ValueError((label, node.lineno, node.id))
        if isinstance(node, ast.Attribute) and node.attr in {
            'open', 'read_text', 'read_bytes', 'write_text', 'write_bytes',
            'exists', 'is_file', 'is_dir', 'listdir', 'glob', 'rglob',
        }:
            raise ValueError((label, node.lineno, node.attr))
    with TemporaryDirectory() as folder:
        flags = ['-I'] if needs_site else ['-I', '-S']
        run = subprocess.run([sys.executable, *flags, '-B', '-'],
                             cwd=folder, input=code, text=True,
                             capture_output=True, timeout=300)
        if run.returncode or list(Path(folder).iterdir()):
            raise ValueError((label, run.returncode, run.stdout[-500:], run.stderr))
        print(label, run.stdout.strip().splitlines()[-1:] or 'OK', flush=True)


def main():
    manifest, = sys.argv[1:]
    chapters = manifest.split(',')
    if not all(re.fullmatch(r'\d+|(?:9|10)[A-D]', n) for n in chapters):
        raise ValueError('Use a comma-separated chapter list')
    count = 0
    for n in chapters:
        source = Path(f'book/chapter-{n}.html').read_text()
        marker = '<section class="code-appendix">'
        sections = re.findall(marker + r'.*?<pre><code>(.*?)</code></pre>', source, re.S)
        if not sections or source.count(marker) != len(sections):
            raise ValueError((n, 'incomplete appendix'))
        for j, code in enumerate(sections, 1):
            check_script(f'{n}/{j}', unescape(code))
            count += 1
    print(f'PASS {count} printed scripts in {len(chapters)} chapters')


if __name__ == '__main__':
    main()

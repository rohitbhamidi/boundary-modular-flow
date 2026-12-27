"""Check edition provenance and chapter order, optionally opening all release PDFs."""
import argparse
from collections import Counter
import csv
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

from build_textbook import BOOK, CHAPTERS, SOURCE, check_source, digest, original_files, require

BOUNDS = [(1, 828), (829, 1632), (1633, 2420), (2421, 3301), (3302, 4089)]


def source_index():
    """Use earlier equation references and inherited input keys as reading dependencies."""
    check_source()
    original = dict(original_files())
    with (BOOK / 'errata' / 'second-reading.csv').open(newline='') as stream:
        rows = list(csv.DictReader(stream))
    require([r['chapter'] for r in rows] == CHAPTERS, 'review order')
    require(len({r['reader'] for r in rows}) == 19, 'reader count')
    counts = ['chapter_lines_read', 'reason_hypothesis_formula', 'locator_wording']
    require([sum(int(r[key]) for r in rows) for key in counts] == [42791, 157, 428], 'review totals')
    changes = json.loads((BOOK / 'errata' / 'changes.json').read_text())
    corrections = Counter()
    for name, item in changes.items():
        corrections[name.split('.')[0]] += len(item['changes'])
    require(len(changes) == 55, 'changed files')
    equations, keys, index = {}, {}, {}
    for row in rows:
        n = row['chapter']
        text = original[n + '.txt'].decode()
        require(int(row[counts[0]]) == len(text.splitlines()), f'Chapter {n} line count')
        require(corrections[n] == int(row[counts[1]]) + int(row[counts[2]]), n)
        earlier = {equations[k] for k in re.findall(r'@([a-z][a-z0-9_-]*)', text) if k in equations}
        for entry in (SOURCE / 'manuscript' / f'{n}.axioms').read_text().splitlines():
            if '|' in entry:
                keys[entry.split('|')[0]] = n
            elif entry:
                earlier.add(keys[entry])
        for label in re.findall(r'^=([a-z][a-z0-9_-]*)\s', text, re.M):
            equations[label] = n
        index[n] = (text.splitlines()[0].removeprefix('# '), [m for m in index if m in earlier])
    return index


def check_index(manifest, chapters):
    source = source_index()
    require([c['chapter'] for c in chapters] == CHAPTERS, 'chapter order')
    parts = manifest['volumes']
    require(len(parts) == len(BOUNDS), 'volume count')
    for i, (v, (lo, hi)) in enumerate(zip(parts, BOUNDS), 1):
        require((v['volume'], v['start_page'], v['end_page'], v['pages']) == (i, lo, hi, hi-lo+1), i)
        require(v['file'] == f'boundary-modular-flow-vol-{i}.pdf', i)
        require(re.fullmatch('[a-f0-9]{64}', v['original_sha256']), i)
    for ed, pages in [('complete', 4089), ('corrected', 4098)]:
        require(manifest[ed]['file'] == f'boundary-modular-flow-{ed}.pdf', ed)
        require(manifest[ed]['pages'] == pages, ed)
    for item in [*parts, manifest['complete'], manifest['corrected']]:
        require(re.fullmatch('[a-f0-9]{64}', item['sha256']) and item['bytes'] > 0, item['file'])
    require(sum(v['bookmarks'] for v in parts) == manifest['complete']['bookmarks'] == 479, 'outlines')
    totals = sum((Counter(v['links']) for v in parts), Counter())
    require(totals['internal'] + totals['cross_volume'] == manifest['complete']['links']['internal'], 'internal links')
    require(totals['external'] == manifest['complete']['links']['external'], 'external links')
    start = corrected_start = 121
    for c in chapters:
        n, v = c['chapter'], c['volume']
        require((c['title'], c['prerequisite_chapters']) == source[n], n)
        require(1 <= v <= len(BOUNDS), n)
        lo, hi = BOUNDS[v-1]
        require(lo <= start == c['start_page'] <= c['end_page'] <= hi, n)
        require(corrected_start == c['corrected_start_page'] <= c['corrected_end_page'], n)
        start = c['end_page'] + 1
        corrected_start = c['corrected_end_page'] + 1
    require((start, corrected_start) == (3802, 3811), 'glossary starts')
    print('Verified 51 chapters, five ranges, two editions and 585 changed source lines.')


def check_pdfs(folder, manifest, chapters):
    from pypdf import PdfReader

    volumes = {v['file']: v for v in manifest['volumes']}
    master_pages, chapter_heads = {}, {r['start_page']: r for r in chapters}
    full_outline = []
    for item in [manifest['complete'], *volumes.values(), manifest['corrected']]:
        file = item['file']
        path = folder / file
        require(path.stat().st_size == item['bytes'] and digest(path.read_bytes()) == item['sha256'], file)
        doc = PdfReader(path, strict=True)
        require(set(doc.trailer['/Root']) <= {'/Type', '/Pages', '/Outlines', '/PageLabels'}, file)
        require(not doc.is_encrypted and doc.metadata.title == 'Boundary modular flow', file)
        require(len(doc.pages) == item['pages'], file)
        start = item.get('start_page', 1)
        pages = range(start, start + len(doc.pages))
        require(doc.page_labels == [str(p) for p in pages], file)
        ids = {p.indirect_reference.idnum: n for n, p in zip(pages, doc.pages)}
        outline, headings = [], {}

        def visit(entries, level=0):
            for mark in entries:
                if isinstance(mark, list):
                    visit(mark, level + 1)
                    continue
                i = doc.get_destination_page_number(mark)
                require(0 <= i < len(pages), mark.title)
                outline.append((level, mark.title, start+i, *mark.dest_array[1:]))
                if not level and re.match(r'^\d+[A-D]?\. ', mark.title):
                    headings[start+i] = mark.title

        visit(doc.outline)
        require(len(outline) == item['bookmarks'], file)
        if item is manifest['complete']:
            full_outline = outline
        if file in volumes:
            require(outline == [row for row in full_outline if row[2] in pages], file + ' outline')
        if item is manifest['corrected']:
            require(headings == {r['corrected_start_page']: f"{r['chapter']}. {r['title']}"
                                 for r in chapters}, file + ' corrected chapter starts')
        else:
            require(headings == {n: f"{r['chapter']}. {r['title']}" for n, r in chapter_heads.items()
                                 if n in pages}, file + ' chapter starts')
        counts = Counter()
        for n, page in zip(pages, doc.pages):
            stream = page.get_contents().get_data()
            require(n == 1 or f'({n}) Tj'.encode() in stream[-145:], f'folio {n}')
            if n in headings:
                chapter, title = headings[n].split('. ', 1)
                text = ' '.join(page.extract_text().split())
                require(f'CHAPTER {chapter} {title}' in text, f'{file} p. {n}: {text[:100]}')
            links = []
            for ref in page.get('/Annots', []):
                note = ref.get_object()
                require(note['/Subtype'] == '/Link' and '/AA' not in note, n)
                if '/Dest' in note:
                    dest = note['/Dest']
                    target = (ids[dest[0].idnum], *dest[1:])
                    counts['internal'] += 1
                else:
                    action = note['/A']
                    if action['/S'] == '/GoToR':
                        v, dest = volumes[action['/F']], action['/D']
                        require(file in volumes and v['file'] != file and 0 <= dest[0] < v['pages'], n)
                        target = (v['start_page'] + dest[0], *dest[1:])
                        counts['cross_volume'] += 1
                    else:
                        require(action['/S'] == '/URI', n)
                        target = action['/URI']
                        url = urlsplit(target)
                        require(url.scheme in ('https', 'http') and url.hostname and not url.username, n)
                        counts['external'] += 1
                links.append((tuple(note['/Rect']), target))
            page_data = (digest(stream), tuple(page.mediabox), links)
            if item is manifest['complete']:
                master_pages[n] = page_data
            elif file in volumes:
                require(page_data == master_pages[n], f'page or link differs at {n}')
        require(dict(counts) == item['links'], (file, counts))
        print(file, len(doc.pages), 'pages,', len(outline), 'bookmarks,', sum(counts.values()), 'links')
        doc.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pdf-dir', type=Path, help='directory containing all seven textbook PDFs')
    args = parser.parse_args()
    manifest = json.loads((BOOK / 'manifest.json').read_text())
    chapters = json.loads((BOOK / 'chapters.json').read_text())
    check_index(manifest, chapters)
    if args.pdf_dir:
        check_pdfs(args.pdf_dir, manifest, chapters)


if __name__ == '__main__':
    main()

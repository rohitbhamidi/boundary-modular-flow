"""Prepare the five public PDFs from the original, unrenamed first-edition parts."""
import argparse
import hashlib
import json
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, TextStringObject

BOOK = Path(__file__).resolve().parents[1] / 'textbook'


def retarget(source, target, names):
    writer = PdfWriter(clone_from=PdfReader(source))
    count = 0
    for page in writer.pages:
        for ref in page.get('/Annots', []):
            action = ref.get_object().get('/A', {})
            if action.get('/S') == '/GoToR':
                action[NameObject('/F')] = TextStringObject(names[action['/F']])
                count += 1
    with target.open('xb') as out:
        writer.write(out)
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('originals', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    volumes = json.loads((BOOK / 'manifest.json').read_text())['volumes']
    names = {v['original']: v['file'] for v in volumes}
    args.output.mkdir(parents=True, exist_ok=True)
    for vol in volumes:
        source = args.originals / vol['original']
        if hashlib.sha256(source.read_bytes()).hexdigest() != vol['original_sha256']:
            raise ValueError(f'Unexpected input for {source.name}')
        target = args.output / vol['file']
        print(target.name, retarget(source, target, names), 'names updated')


if __name__ == '__main__':
    main()

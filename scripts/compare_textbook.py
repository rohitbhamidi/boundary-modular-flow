"""Compare every master page to the same page in one PDF or an ordered set."""
import argparse
from pathlib import Path

from pypdfium2 import PdfDocument


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('master', type=Path)
    parser.add_argument('copies', type=Path, nargs='+')
    args = parser.parse_args()
    matched = 0
    with PdfDocument(args.master) as master:
        for path in args.copies:
            with PdfDocument(path) as copy:
                for local in range(len(copy)):
                    left, right = master[matched], copy[local]
                    first, second = left.render(scale=1), right.render(scale=1)
                    try:
                        if (left.get_size() != right.get_size()
                                or first.stride != second.stride
                                or first.buffer[:] != second.buffer[:]):
                            raise ValueError(f'Mismatch at page {matched+1}, {path.name} page {local+1}')
                    finally:
                        first.close()
                        second.close()
                        left.close()
                        right.close()
                    matched += 1
        if matched != len(master):
            raise ValueError(f'Only {matched} of {len(master)} pages')
    print(f'{matched} identical page renders at 72 dpi')


if __name__ == '__main__':
    main()

"""Losslessly compress a bound volume. Compare every page to the uncompressed input."""
from pathlib import Path
from hashlib import sha256
import sys
import pikepdf
import pypdfium2 as pdfium


def compress(pdf, target):
    pikepdf.settings.set_flate_compression_level(9)
    pdf.save(target, object_stream_mode=pikepdf.ObjectStreamMode.generate,
             compress_streams=True, recompress_flate=True, deterministic_id=True)


def compare(original, output, start=0, end=None):
    with pdfium.PdfDocument(original) as before, pdfium.PdfDocument(output) as after:
        end=end if end is not None else len(before)
        assert end-start==len(after)
        for i in range(len(after)):
            a,b=before[i+start],after[i]
            assert a.get_size()==b.get_size(), i+start+1
            first,second=a.render(scale=1),b.render(scale=1)
            assert first.buffer[:]==second.buffer[:], 'Page rendering differs at '+str(i+start+1)
            first.close()
            second.close()
            a.close()
            b.close()
    return end-start


if __name__=='__main__':
    original,target=map(Path,sys.argv[1:3])
    if original.resolve()==target.resolve():
        raise ValueError('Use a separate output path for verification')
    with pikepdf.Pdf.open(original) as book:
        compress(book,target)
    print('qpdf',pikepdf.__libqpdf_version__,original.stat().st_size,'to',target.stat().st_size,'bytes',flush=True)
    print('Identical page renders at 72 dpi',compare(original,target))
    print('SHA-256',sha256(target.read_bytes()).hexdigest())

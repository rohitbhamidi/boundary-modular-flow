"""Make optional size-limited review copies. Keep the complete PDF unchanged."""
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
from argparse import ArgumentParser
from bisect import bisect_right
import math
import pikepdf as q
from compress import compress,compare


def page_index(book):
    return {page.obj.objgen:i for i,page in enumerate(book.pages)}


def outline_target(item):
    return (item.destination if item.destination is not None else item.action.D)[0].objgen


def divisions(source,limit):
    with q.Pdf.open(source) as book:
        page=page_index(book)
        with book.open_outline() as toc:
            starts=[page[outline_target(item)] for item in toc.root]
        count=len(book.pages)
    cuts=[0,count]
    total=math.ceil(source.stat().st_size/(limit-1))
    for i in range(1,total):
        mid=round(count*i/total)
        choices=[p for p in starts if abs(p-mid)<count/(3*total)]
        cuts.append(min(choices,key=lambda p:abs(p-mid),default=mid))
    return sorted(set(cuts)),starts


def filename(i):
    return f'textbook-review-{i+1:02}.pdf'


def portion(source,cuts,i,folder):
    lo,hi=cuts[i:i+2]
    target=folder/filename(i)
    with q.Pdf.open(source) as book:
        page=page_index(book)
        def retain(items):
            kept=[]
            for item in items:
                item.children[:]=retain(item.children)
                if lo<=page[outline_target(item)]<hi:
                    kept.append(item)
                else:
                    kept.extend(item.children)
            return kept
        with book.open_outline() as toc:
            toc.root[:]=retain(toc.root)
        for p in book.pages[lo:hi]:
            for a in p.obj.get('/Annots',[]):
                if '/Dest' not in a:continue
                dest=a.Dest
                number=page[dest[0].objgen]
                if not lo<=number<hi:
                    other=bisect_right(cuts,number)-1
                    # Remote PDF destinations use a zero-based page index.
                    a.A=q.Dictionary(S=q.Name.GoToR,F=filename(other),
                        D=q.Array([number-cuts[other],*list(dest)[1:]]))
                    del a['/Dest']
        del book.pages[hi:]
        del book.pages[:lo]
        book.Root.PageLabels=q.Dictionary(Nums=q.Array([0,q.Dictionary(S=q.Name.D,St=lo+1)]))
        compress(book,target)
    return target


def validate(source,folder,cuts):
    sizes={filename(i):b-a for i,(a,b) in enumerate(zip(cuts,cuts[1:]))}
    seen=0
    report=[]
    for i,(lo,hi) in enumerate(zip(cuts,cuts[1:])):
        target=folder/filename(i)
        with q.Pdf.open(target) as book:
            ids=page_index(book)
            assert len(book.pages)==hi-lo
            for p in book.pages:
                for a in p.obj.get('/Annots',[]):
                    if '/Dest' in a:
                        assert a.Dest[0].objgen in ids
                    elif a.A.S==q.Name.GoToR:
                        assert 0<=int(a.A.D[0])<sizes[str(a.A.F)]
                    else:
                        assert a.A.S==q.Name.URI
                    seen+=1
        compare(source,target,lo,hi)
        report.append((target.name,lo+1,hi,target.stat().st_size,sha256(target.read_bytes()).hexdigest()))
    with q.Pdf.open(source) as book:
        assert seen==sum(len(p.obj.get('/Annots',[])) for p in book.pages)
    return report


def split(source,folder,limit):
    folder.mkdir(parents=True,exist_ok=True)
    if source.stat().st_size<limit:return []
    cuts,starts=divisions(source,limit)
    with TemporaryDirectory(dir=folder) as work:
        temp=Path(work)
        while True:
            extra=[]
            for i,(a,b) in enumerate(zip(cuts,cuts[1:])):
                path=portion(source,cuts,i,temp)
                if path.stat().st_size>=limit:
                    if b-a==1:raise ValueError('Single page over connector limit')
                    mid=(a+b)//2
                    choices=[p for p in starts if a<p<b and abs(p-mid)<(b-a)/4]
                    extra.append(min(choices,key=lambda p:abs(p-mid),default=mid))
            if not extra:break
            cuts=sorted(cuts+extra)
        report=validate(source,temp,cuts)
        for name,*_ in report:(temp/name).replace(folder/name)
    return report


if __name__=='__main__':
    parser=ArgumentParser()
    parser.add_argument('source',type=Path)
    parser.add_argument('folder',type=Path)
    parser.add_argument('--limit',type=int,default=10_000_000)
    args=parser.parse_args()
    for row in split(args.source,args.folder,args.limit):print(*row)

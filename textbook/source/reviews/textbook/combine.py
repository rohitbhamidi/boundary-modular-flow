"""Bind the offline print files and resolve their links after pagination."""
from pathlib import Path
from urllib.parse import urlsplit, unquote, parse_qs
from pypdf import PdfReader, PdfWriter
from pypdf.generic import ArrayObject, NameObject, FloatObject
import sys,re

directory, target = map(Path, sys.argv[1:3])
chapters = sorted((s.stem for s in Path('manuscript').glob('*.txt') if re.fullmatch(r'\d+|(?:9|10)[A-D]',s.stem)),key=lambda n:(int(n.rstrip('ABCD')),n))
if len(sys.argv)>3:
    chapters=sys.argv[3:]
else:
    nums=sorted({int(i.rstrip('ABCD')) for i in chapters})
    if nums != list(range(1,len(nums)+1)):
        raise ValueError("Chapters must be consecutive.")
parts=[("scope","scope","Scope and reading guide")]
if len(chapters)>1:
    parts.append(("assumptions","assumptions","Assumptions and axioms"))
for n in chapters:
    title=Path(f"manuscript/{n}.txt").read_text().splitlines()[0].removeprefix("# ")
    parts.append((f"ch{n.zfill(2)}",f"chapter-{n}",f"{n}. {title}"))
parts.append(("glossary","glossary","Symbols and terms"))
pdf=PdfWriter()
pdf.add_metadata({"/Title":"Boundary modular flow", "/Subject":"Textbook, chapters "+", ".join(map(str,chapters))})
docs={name+".html" for _,name,_ in parts}
destinations={}
pending=[]
chapters_to_entries=set()
return_keys=set()
expected={row.split('|')[0] for n in chapters for row in Path(f'manuscript/{n}.terms').read_text().splitlines() if row}
external=0
volume=(directory/'sections.json').is_file()
front_links=0
if volume:
    from volume import contents,finish
    parts.append(("bibliography","bibliography","Bibliography"))
    docs.add('bibliography.html')
    intro,contents_links,sections=contents(directory,parts)
    for p in intro.pages:pdf.add_page(p)
for stem,slug,title in parts:
    source=PdfReader(directory/(stem+".pdf"))
    start=len(pdf.pages)
    current=slug+".html"
    for idx,page in enumerate(source.pages):
        page=pdf.add_page(page)
        kept=ArrayObject()
        for reference in page.get('/Annots',[]):
            note=reference.get_object()
            if '/Dest' in note:
                pending.append((note,current,str(note['/Dest']).lstrip('/')))
            elif '/A' in note:
                url=urlsplit(note['/A'].get('/URI',''))
                if url.netloc=='textbook.invalid':
                    doc=url.path.lstrip('/')
                    key=unquote(url.fragment)
                    if doc not in docs:
                        if volume or (len(chapters)>1 and len(sys.argv)==3):
                            raise ValueError(f"Missing document {doc}")
                        continue
                    if doc=='glossary.html':
                        if key not in expected:continue
                        chapters_to_entries.add(key)
                    if current=='assumptions.html' and doc.startswith('chapter-'):
                        y=min(float(page.mediabox.height),float(note['/Rect'][3])+14)
                        destinations[current,key]=(start+idx,[NameObject('/XYZ'),FloatObject(0),FloatObject(y),FloatObject(0)])
                    if current=='glossary.html' and 'return' in parse_qs(url.query):
                        term=parse_qs(url.query)['return'][0]
                        return_keys.add(term)
                        y=min(float(page.mediabox.height),float(note['/Rect'][3])+14)
                        destinations[current,term]=(start+idx,[NameObject('/XYZ'),FloatObject(0),FloatObject(y),FloatObject(0)])
                    pending.append((note,doc,key))
                else:
                    external+=1
            kept.append(reference)
        page[NameObject('/Annots')]=kept
    for key,dest in source.named_destinations.items():
        at=start+source.get_destination_page_number(dest)
        destinations[current,key.lstrip('/')]=(at,dest.dest_array[1:])
    if not volume:pdf.add_outline_item(title,start)
    if slug=="scope":
        destinations[current,"note1"]=(start,[NameObject("/Fit")])

if chapters_to_entries!=expected or return_keys!=expected:
    raise ValueError(f"Unpaired glossary entries {expected^chapters_to_entries}, returns {expected^return_keys}")
for note,doc,key in pending:
    at,args=destinations[doc,key]
    note.pop('/A',None)
    note[NameObject('/Dest')]=ArrayObject([pdf.pages[at].indirect_reference,*args])
if volume:
    front_links=finish(pdf,len(intro.pages),contents_links,sections)
pdf.write(target)
# Decode the saved annotations too. Duplicate chapter-local names must never redirect a link.
bound=PdfReader(target)
ids={p.indirect_reference.idnum for p in bound.pages}
count=0
for p in bound.pages:
    for link in p.get('/Annots',[]):
        obj=link.get_object()
        if '/Dest' in obj:
            assert obj['/Dest'][0].idnum in ids
            count+=1
        else:
            assert 'textbook.invalid' not in str(obj)
assert count==len(pending)+front_links
if volume:
    assert all(bound.get_destination_page_number(d)>=0 for d in bound.outline if not isinstance(d,list))
    print(front_links,"linked contents rows")
print(target,len(bound.pages),"pages,",count,"internal links,",external,"external links,",len(expected),"glossary entries linked both ways")

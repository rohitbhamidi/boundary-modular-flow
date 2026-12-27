"""Design the title, contents, section outline and continuous folios of a review volume."""
from io import BytesIO
import json
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth
from pypdf import PdfReader
from pypdf.generic import (NameObject as N, ArrayObject, DictionaryObject,
                           DecodedStreamObject, Fit)
from pypdf.annotations import Link

ink=HexColor("#172731")
sea=HexColor("#006560")
fine=HexColor("#b8ccc8")

def line(c,x,y,label,font='Helvetica',size=10,color=ink):
    c.setFont(font,size)
    c.setFillColor(color)
    c.drawString(x,y,label)

complete_chapters=([str(n) for n in range(1,9)]
                   +[str(n)+letter for n in (9,10) for letter in 'ABCD']
                   +[str(n) for n in range(11,46)])

def cover(c,covered):
    line(c,58,699,'QUANTUM INFORMATION IN FIELD THEORY',size=10,color=sea)
    c.setStrokeColor(sea)
    c.line(58,679,554,679)
    line(c,56,533,'Boundary',font='Times-Roman',size=54)
    line(c,56,473,'modular flow',font='Times-Roman',size=54)
    if covered!=complete_chapters:
        selection='Chapters '+', '.join(covered)
        if covered and covered==list(map(str,range(1,len(covered)+1))):
            selection='Chapters 1 to '+covered[-1]
        if len(selection)>55:selection=f'{len(covered)} chapters in this review'
        line(c,58,133,selection,font='Times-Roman',size=17)
        line(c,58,105,'REVIEW COPY',size=10,color=sea)
    c.showPage()

def contents(directory,parts):
    info=json.loads((directory/'sections.json').read_text())
    expected=[p[1] for p in parts]
    if list(info['manifest'])!=expected:
        raise ValueError("The set of volume pages differs from the print manifest")
    pages=[[]]
    remaining=610
    offset=0
    outline=[]
    for stem,slug,title in parts:
        src=PdfReader(directory/(stem+'.pdf'))
        group=[(title,offset,None)]
        for tag,heading in info['manifest'][slug]:
            dest=src.named_destinations['/'+tag]
            page=src.get_destination_page_number(dest)
            if page<0: raise ValueError((slug,tag))
            group.append((heading,offset+page,float(dest.top or 760)))
        outline.append(group)
        offset+=len(src.pages)
        # Keep the list for a chapter together unless it exceeds a page.
        if remaining<28+17*(len(group)-1):
            pages.append([])
            remaining=610
        for index,(label,page,y) in enumerate(group):
            need=17 if index else 28
            if remaining<need:
                pages.append([])
                remaining=610
            remaining-=need
            pages[-1].append((remaining+80,index,label,page,y))
    front=1+len(pages)
    data=BytesIO()
    c=canvas.Canvas(data,pagesize=(612,792),invariant=1)
    covered=[t[1].removeprefix('chapter-') for t in parts if t[1].startswith('chapter-')]
    cover(c,covered)
    links=[]
    for i,rows in enumerate(pages,1):
        line(c,55,708,'Contents' if i==1 else 'Contents continued',font='Times-Roman',size=27)
        for y,depth,label,page,top in rows:
            size=11 if depth else 13
            font='Times-Roman' if depth else 'Times-Bold'
            x=75 if depth else 56
            if stringWidth(label,font,size)>505-x:
                raise ValueError('Contents line too long: '+label)
            line(c,x,y,label,font,size,ink if depth else sea)
            c.setFont('Helvetica',10)
            c.drawRightString(554,y,str(front+page+1))
            c.setStrokeColor(fine)
            c.setLineWidth(.35)
            c.line(x+stringWidth(label,font,size)+10,y+2,518,y+2)
            links.append((i,(x,y-3,557,y+12),front+page,top))
        c.showPage()
    c.save()
    data.seek(0)
    return PdfReader(data),links,outline

def finish(writer,front,links,outline):
    writer.add_outline_item('Title',0)
    writer.add_outline_item('Contents',1)
    for group in outline:
        title,first,_=group[0]
        root=writer.add_outline_item(title,front+first)
        for text,page,y in group[1:]:
            writer.add_outline_item(text,front+page,parent=root,fit=Fit.fit_horizontally(min(792,y+20)))
    for i,rect,dest,top in links:
        fit=Fit.fit_horizontally(min(792,top+20)) if top is not None else Fit.fit()
        writer.add_annotation(i,Link(rect=rect,target_page_index=dest,fit=fit))
    # Append simple footer streams, keeping the existing page resources and
    # annotations intact. Avoid decoding and merging every mathematical glyph.
    font=DictionaryObject({N('/Type'):N('/Font'),N('/Subtype'):N('/Type1'),N('/BaseFont'):N('/Helvetica')})
    ref=writer._add_object(font)
    begin=DecodedStreamObject()
    begin.set_data(b'q\n')
    save=writer._add_object(begin)
    for index,page in enumerate(writer.pages,1):
        if index==1:continue
        resources=page['/Resources']
        fonts=resources.get('/Font')
        if fonts is None:
            fonts=DictionaryObject()
            resources[N('/Font')]=fonts
        fonts.get_object()[N('/BookFolio')]=ref
        stream=DecodedStreamObject()
        stream.set_data((f"\nQ q 0.26 0.36 0.4 rg BT /BookFolio 8 Tf 56 28 Td (BOUNDARY MODULAR FLOW) Tj ET "
                         f"BT /BookFolio 9 Tf {555-len(str(index))*5} 28 Td ({index}) Tj ET Q\n").encode())
        streams=page.raw_get('/Contents')
        items=list(streams.get_object()) if isinstance(streams.get_object(),ArrayObject) else [streams]
        page[N('/Contents')]=ArrayObject([save,*items,writer._add_object(stream)])
    return len(links)

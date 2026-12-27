"""Produce the locally readable textbook. Use chapter-local labels in the source."""
from pathlib import Path
from html import escape as h
import ast,re,json,hashlib,sys,textwrap
root=Path('manuscript')
out=Path('book')
def data(i,kind):return (root/f'{i}.{kind}').read_text().strip().splitlines()
def save(f,text):(out/f).write_text(text)
def printed_script(script):
 # Keep the tested Chapter 2 definitions in a separate scope. These
 # chapters use different counters and different functions called same.
 src=script.read_text()
 if 'from check_two import' not in src:return src
 imp,=[node for node in ast.parse(src).body
       if isinstance(node,ast.ImportFrom) and node.module=='check_two']
 if any(a.asname or a.name=='*' for a in imp.names):raise ValueError(script)
 helpers=script.with_name('check_two.py').read_text()
 defs=(helpers[helpers.index('TOL ='):helpers.index('def entropy(')]
       +helpers[helpers.index('def divergence('):helpers.index('def references(')])
 defs=defs.replace('global checks, worst','nonlocal checks, worst')
 names=textwrap.fill(', '.join(a.name for a in imp.names),width=60,
                     subsequent_indent='            ',break_on_hyphens=False)
 block=('# Matrix operations from Chapter 2\ndef chapter_two_helpers():\n'
        '    from math import hypot, inf, log, sqrt\n'
        +textwrap.indent(defs.rstrip(),'    ')
        +f'\n    return ({names})\n\n({names}) = chapter_two_helpers()')
 return src.replace(ast.get_source_segment(src,imp),block)
# Only a display opener has a label. Continuations never increment the number.
display_start=re.compile(r'^=([a-z][a-z0-9_-]*)\s+(.+)$')
step_tag=re.compile(r'^\[(CITED|ASSUMED|DEFINED)\]\s*')
reason_separator=re.compile(r'\s+::(?:\s+|$)')
def blocks(chapter):
 lines=data(chapter,'txt')
 i=1 # skip the title
 while i<len(lines):
  line=lines[i]
  if line.startswith('> '):
   raise ValueError(f'{chapter}.txt:{i+1}: display continuation without an opener')
  i+=1
  opener=display_start.match(line)
  rows=[]
  if opener:
   rows.append(opener[2])
   while i<len(lines) and lines[i].startswith('> '):
    rows.append(lines[i][2:])
    i+=1
  yield line,opener,rows

def order(n):
 return int(str(n).rstrip('ABCD')),str(n)[-1] if str(n)[-1].isalpha() else ''
chapters=sorted((int(p.stem) if p.stem.isdigit() else p.stem for p in root.glob('[0-9]*.txt') if re.fullmatch(r'\d+|(?:9|10)[A-D]',p.stem)),key=order)
split_titles={9:'Spectra beyond matrices',10:'Local observations and modular time'}
for num in split_titles:
 if any(str(num)+k in chapters for k in 'ABCD'):
  assert num not in chapters and all(str(num)+letter in chapters for letter in 'ABCD')
terms={};eqs={};titles={};toc={};anchors={};index={}
homes={}
for row in Path('reviews/textbook/MAP.md').read_text().splitlines():
 if row.startswith('| R') and re.match(r'^\| R\d{3} \|',row):
  key,source,section,verdict=row.strip('| ').split(' | ')
  if key in homes:raise ValueError('Repeated ledger assignment '+key)
  homes[key]=(section.removesuffix(' †'),verdict)
if len(homes)!=195:raise ValueError('Incomplete textbook map')
located=set()
for n in chapters:
 toc[n]={};idx=0
 for line in data(n,'txt'):
  if line.startswith('# '):titles[n]=line[2:]
  if line.startswith('## '):
   sec,title=line[3:].split(' | ');toc[n][sec]=title
  opener=display_start.match(line)
  if opener:
   idx+=1;key=opener[1]
   assert key not in eqs,key
   eqs[key]=n,idx,sec
 for row in data(n,'terms'):
  key,name,tex,sec,desc,glyphs,aliases=row.split('|')
  assert key not in terms and sec in toc[n],(key,sec)
  terms[key]=dict(name=name,tex=tex,sec=sec,desc=desc,n=n,glyphs=glyphs.split(),words=[name]+[v for v in aliases.split(',') if v])
  for word in terms[key]['words']:
   index.setdefault(word.lower(),key)
# Chapters 8 and 11 use these results even in a partial edition. Keep the
# source key and chapter stable while display numbers change with the text.
required_labels={
 '10A': 'doublecone hbinterval',
 '10C': 'tabletomita modpolar modrules othermod smoothmod',
 '10D': ('conegenerate coneexist samej spatialform reciprocate relativezero '
         'relmoment araki relvar spatialvars spatialcancel phaseintegral continuumsub'),
 12: 'calibrated',
}
def check_required_labels(equations):
 issues=[]
 for owner,keys in required_labels.items():
  for key in keys.split():
   entry=equations.get(key)
   if entry is None:
    issues.append(f'@{key} missing from Chapter {owner}')
   elif entry[0]!=owner:
    issues.append(f'@{key} belongs to Chapter {owner}, found in Chapter {entry[0]}')
 if issues:
  raise ValueError('N74 cross-references: '+', '.join(issues))
check_required_labels(eqs)

def math(t):return '<span class="math">'+h(t)+'</span>'
def target(sec):return 's'+sec if sec[0].isdigit() else sec
def heading(sec):return '§'+sec if sec[0].isdigit() else ('Worked solutions' if sec=='solutions' else 'Exercises')
def num(k):
 m,i,_=eqs[k]
 return f'<a class="xref" href="chapter-{m}.html#eq-{k}">({m}.{i})</a>'
def linkname(m):
 # A later homonym must not replace the writer's selected definition.
 word=m[0].lower()
 key=selected.get((sec,word),index[word])
 pair=(sec,key)
 hits.setdefault(pair,[]).append(m.string[max(0,m.start()-36):m.start()]+'['+m[0]+']'+m.string[m.end():m.end()+46])
 if senses.get(pair)!=len(hits[pair]):return m[0]
 anchor=''
 if key not in anchors and n==terms[key]['n'] and sec==terms[key]['sec']:
  anchor=f' id="def-{key}"';anchors[key]='def-'+key
 return f'<a class="term"{anchor} data-key="{key}" href="glossary.html#{key}">{m[0]}</a>'
def inline(s,context='text'):
 # Only the chapter body advances glossary and citation counters. Source
 # notes can contain HTML links. Glossary and assumption prose is plain text.
 tokens=r'\$[^$]+\$|(?<![\w@])@[a-z][a-z0-9_-]*'
 if context in ('text','refs'):tokens+=r'|<[^>]+>'
 if context=='text':tokens+=r'|\[\^\d+\]'
 parts=re.split('('+tokens+')',s)
 outp=[]
 for i,w in enumerate(parts):
  if not w:continue
  if not i%2:
   text=expand_input_ranges(w)
   if context!='refs':text=h(text,quote=context!='text')
   if context=='text':text=pattern.sub(linkname,text)
   if context in ('text','refs'):
    text=re.sub(r'\bA\d{2,}\b',lambda m:assumption_link(m[0]) if m[0] in use[n] else m[0],text)
   else:
    text=re.sub(r'\bA\d{2,}\b',lambda m:numbers.get(m[0],m[0]),text)
   if context=='text':
    text=text.replace('Scope note 1','<a href="scope.html#note1">Scope note 1</a>')
    text=re.sub(rf'\bAppendix to Chapter {n}\b',r'<a href="#numerical-script">\g<0></a>',text)
   outp.append(text)
  elif w.startswith('<'):outp.append(w)
  elif w.startswith('$'):outp.append(math(w[1:-1]))
  elif w.startswith('@'):outp.append(num(w[1:]))
  else:
   ix=w[2:-1];outp.append(f'<sup><a class="cite" href="#ref-{ix}" id="cite-{ix}" aria-label="Source {ix}">{ix}</a></sup>' if ix not in cited else f'<sup><a class="cite" href="#ref-{ix}">{ix}</a></sup>');cited.add(ix)
 return ''.join(outp)

def equation(key,rows):
 """One =label TeX :: reason, then zero or more > TeX :: reason lines."""
 chapter,number,_=eqs[key]
 label=f'Equation {chapter}.{number}'
 if len(rows)==1 and not (reason_separator.search(rows[0]) or step_tag.match(rows[0])):
  # Preserve old multi-line displays, without inferring a proof status.
  tex=rows[0]
  if '&' in tex:tex=r'\begin{aligned}'+tex+r'\end{aligned}'
  return f'<div class="eq" id="eq-{key}"><div class="display" role="group" aria-label="{label}" tabindex="0">{h(tex)}</div>{num(key)}</div>'
 steps=[]
 for step,row in enumerate(rows,1):
  parts=reason_separator.split(row.strip(),maxsplit=1)
  tag=step_tag.match(parts[0])
  tex=parts[0][tag.end():] if tag else parts[0]
  if not tex or len(parts)!=2 or not parts[1].strip():
   raise ValueError(f'{label} ({key}), step {step}: expected TeX :: reason')
  status=f'<span class="step-tag">{tag[1]}</span>' if tag else ''
  link=num(key) if step==1 else ''
  marker=f'<div class="step-label">{status}{link}</div>' if status or link else ''
  steps.append(f'<div class="step"><div class="display" tabindex="0" role="group" aria-label="{label}, step {step}">{h(tex)}</div>'
               f'<div class="reason">{marker}'
               f'{inline(parts[1])}</div></div>')
 return f'<div class="eq reasoned" id="eq-{key}">'+''.join(steps)+'</div>'

def layout(title,body,page,prev='',nextpage=''):
 extras='<link rel="stylesheet" href="rtpair.css"><script defer src="rtpair.js"></script>' if 'id="rtpair"' in body else ''
 if 'id="rtcorner"' in body:extras+='<link rel="stylesheet" href="rtcorner.css"><script defer src="rtcorner.js"></script>'
 return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{h(title)} · Boundary modular flow</title>
<link rel="stylesheet" href="vendor/katex.min.css"><link rel="stylesheet" href="reading.css">
<link rel="stylesheet" href="reasons.css">
<script>let mode=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';try{{mode=localStorage.getItem('bm-mode')||mode}}catch{{}}document.documentElement.dataset.mode=mode</script>
<script defer src="vendor/katex.min.js"></script><script defer src="definitions.js"></script><script defer src="reading.js"></script>{extras}</head>
<body id="top" class="{page}"><header><a href="index.html" class="brand">Boundary modular flow</a><nav><a href="index.html">Contents</a><a href="glossary.html">Glossary</a><button id="theme">Theme</button></nav></header>
<main>{body}</main><footer>{prev}<a href="#top">Back to top ↑</a>{nextpage}</footer>
<dialog id="definition" aria-labelledby="dtitle"><div class="row"><span class="kicker">Glossary</span><button id="close">Close</button></div><h2 id="dtitle"></h2><div id="dsymbol"></div><p id="ddesc"></p><div class="row"><a id="dintro"></a><a id="drecord">Glossary entry</a></div></dialog></body></html>'''
def menu(n):
 return ''.join(f'<a href="chapter-{n}.html#{target(sec)}">{sec+"  " if sec[0].isdigit() else ""}{title}</a>' for sec,title in toc[n].items())

# Register an assumption once. A later chapter can reuse its label on a line of its own.
assumptions={}
use={}
for n in chapters:
 use[n]=[]
 if not (root/f'{n}.axioms').exists():continue
 for row in data(n,'axioms'):
  if not row.strip():continue
  key,*fields=row.split('|',5)
  if not re.fullmatch(r'A\d{2,}',key) or key in use[n]:raise ValueError(row)
  if fields:
   if len(fields)!=5 or key in assumptions or not all(fields):raise ValueError(row)
   assumptions[key]=(n,*fields)
  if key not in assumptions:raise KeyError(key)
  use[n].append(key)

# Keep the original identifiers and links when a local hypothesis is discharged.
motion_keys={'A1046','A1047','A1104','A1105'}
discharged={k for k,v in assumptions.items() if v[1]=='Proved in Chapter 10D'}
if discharged or 'intervalmotion10d' in eqs:
 if discharged!=motion_keys or eqs.get('intervalmotion10d',(None,))[0]!='10D':
  raise ValueError('N92 needs the Chapter 10D proof and exactly its four linked entries together')

numbers={}
for origin in chapters:
 own=[k for k in use[origin] if assumptions[k][0]==origin]
 # Stable keys survive edits. The displayed serial follows the reader's first encounter.
 shown=[line.split('|',2)[1] for line in data(origin,'txt') if line.startswith('!INPUT|')]
 own=list(dict.fromkeys([k for k in shown if k in own]+own))
 for serial,key in enumerate(own,1):
  numbers[key]=f'A{origin}.{serial:02}'
def expand_input_ranges(text):
 # Original keys denote a set. Reordering first uses can put other inputs
 # between the two endpoints or reverse their order.
 def expand(m):
  first,last=m.groups()
  if len(first)!=len(last) or int(first)>int(last):raise ValueError(m[0])
  keys=[f'A{i:0{len(first)}}' for i in range(int(first),int(last)+1)]
  if len({assumptions[k][0] for k in keys})!=1:raise ValueError(m[0])
  return ', '.join(sorted(keys,key=numbers.get))
 return re.sub(r'\bA(\d{2,})\s*[-–—]\s*A(\d{2,})\b',expand,text)
for entry in terms.values():
 entry['descHtml']=inline(entry['desc'],'terms')
 entry['desc']=re.sub(r'\bA\d{2,}\b',lambda m:numbers.get(m[0],m[0]),expand_input_ranges(entry['desc']))

def assumption_link(key):
 origin=assumptions[key][0]
 return f'<a class="xref" href="chapter-{origin}.html#{key}">{numbers[key]}</a>'

def axiom(key,master=False,explanation=''):
 origin,kind,title,meaning,model,failure=assumptions[key]
 def typeset(s):return inline(s,'axioms')
 url=f'chapter-{origin}.html#{key}' if master else f'assumptions.html#{key}'
 uses=''
 if master:
  other=[f'<a href="chapter-{ch}.html#top">{ch}</a>' for ch in chapters if ch!=origin and key in use[ch]]
  uses=f'<p class="returns">Introduced in <a href="{url}">Chapter {origin}</a>. '
  uses+=('Used again in Chapter'+('s ' if len(other)>1 else ' ')+', '.join(other)+'.' if other else 'Used in this chapter only.')+'</p>'
 citation_only=re.fullmatch(r'(?:\s*\[\^\d+\]\s*)+',explanation)
 citation=' '+inline(explanation) if citation_only else ''
 supplement=('<p>'+inline(explanation)+'</p>') if explanation and not citation_only else ''
 label='ASSUMED'
 if key in discharged:
  label='LOCAL HYPOTHESIS' if not master and origin=='10C' else 'PROVED'
  if label=='PROVED':kind='Chapter 10D'
  uses='<p class="returns">See the proof in Chapter 10D at '+num('intervalmotion10d')+'.</p>'+uses
 return (f'<aside class="axiom" id="{key}"><div class="kicker">{label} &nbsp; '
         f'<a href="{url}">{numbers[key]}</a> · {h(kind)}</div><h3>{typeset(title)}</h3>'
         f'<p>{typeset(meaning)}{citation}</p>{supplement}<p><b>Model.</b> {typeset(model)}</p>'
         f'<p><b>Without this input.</b> {typeset(failure)}</p>{uses}</aside>')

scope=(root/'scope.html').read_text()
save('scope.html',layout('Scope',scope,'scope',nextpage='<a href="chapter-1.html">Chapter 1 →</a>'))
if assumptions:
 listing=''.join(axiom(k,True) for k in numbers if k not in discharged)
 if discharged:
  listing+='<h2>Results proved in Chapter 10D</h2>'
  listing+=''.join(axiom(k,True) for k in numbers if k in discharged)
 save('assumptions.html',layout('Assumptions','<h1>Assumptions and axioms</h1>'+listing,'master'))
for n in chapters:
 hits={};senses={}
 if (root/f'{n}.senses').exists():
  for choice in data(n,'senses'):
   if not choice or choice.startswith('#'):continue
   where,word,which=choice.split('|')
   if word not in terms or (where,word) in senses:raise ValueError(choice)
   senses[where,word]=int(which)
 index={word.lower():key for key,entry in terms.items() if order(entry['n'])<=order(n) for word in entry['words']}
 selected={}
 for where,key in sorted(senses,key=lambda pair:order(terms[pair[1]]['n'])):
  if order(terms[key]['n'])>order(n):raise ValueError(f'Chapter {n} uses a later term {key}')
  for word in terms[key]['words']:
   selected[where,word.lower()]=key
 words=sorted((w for w in index if order(terms[index[w]]['n'])<=order(n)),key=len,reverse=True)
 pattern=re.compile(r'(?<![\w-])(?:'+'|'.join(map(re.escape,words))+r')(?![\w-])',re.I)
 sec='intro';cited=set()
 body=f'<p class="kicker">Chapter {n}</p><h1>{titles[n]}</h1>'
 if use[n]:
  mentioned=set(re.findall(r'\bA\d{2,}\b',expand_input_ranges((root/f'{n}.txt').read_text())))
  if mentioned != set(use[n]):
   problem=f'Chapter {n} assumption mismatch {mentioned ^ set(use[n])}'
   if '--preview' in sys.argv and mentioned.issubset(use[n]):print('PREVIEW ONLY:',problem)
   else:raise ValueError(problem)
 own={k for k in use[n] if assumptions[k][0]==n}
 placed=set()
 entries=list(blocks(n))
 explicit={line.split('|',2)[1] for line,_,_ in entries if line.startswith('!INPUT|')}
 # Legacy drafts use prose boxes. Prefer their actual location when present.
 legacy={}
 for line,_,_ in entries:
  if line.startswith(('!ASSUMED|','!Definition|')):
   for k in re.findall(r'\bA\d{2,}\b',line.split('|',2)[1]):
    if k in own-explicit:legacy.setdefault(k,line)
 for line,opener,rows in entries:
  if not line:continue
  if line.startswith('!INPUT|'):
   _,key,notes=line.split('|',2)
   if key not in own-placed:raise ValueError(f'Unexpected assumption entry {n} {key}')
   body+=axiom(key,explanation=notes)+'\n'
   placed.add(key)
   continue
  for key in dict.fromkeys(re.findall(r'\bA\d{2,}\b',' '.join([line]+rows))):
   if key in own-placed-explicit and key not in legacy:
    body+=axiom(key)+'\n'
    placed.add(key)
  if line.startswith('## '):
   if sec=='intro':body+='<nav class="sections">'+menu(n)+'<a href="#sources">Sources</a></nav>'
   sec,title=line[3:].split(' | ')
   body+=f'<h2 id="{target(sec)}">'+(f'<span>{sec}</span> ' if sec[0].isdigit() else '')+title+'</h2>'
  elif line.startswith('### '):body+='<h3>'+h(line[4:])+'</h3>'
  elif opener:body+=equation(opener[1],rows)
  elif line.startswith('!'):
   label,name,txt=line[1:].split('|',2)
   if label=='LEDGER':
    home,status=homes[name]
    if name in located or sec!=home or home.split('.')[0]!=str(n):
     raise ValueError(f'{name} belongs once in {home}, encountered in {sec}')
    if not txt.strip():raise ValueError(f'Empty ledger note for {name}')
    located.add(name)
    body+=f'<aside id="ledger-{name}" data-status="{h(status)}"><div class="kicker">Status</div><h3>{h(status)}</h3><p>{inline(txt)}</p></aside>\n'
    continue
   oldkey=next((k for k,v in legacy.items() if v==line),None)
   if oldkey:
    body+=axiom(oldkey,explanation=txt)+'\n'
    placed.add(oldkey)
    continue
   if label=='Derived result':label='Result'
   kind=' class="result"' if label in ('Result','Theorem','Proposition','Lemma','Derived result') else ''
   body+=f'<aside{kind}><div class="kicker">{h(label)}</div><h3>{inline(name)}</h3><p>{inline(txt)}</p></aside>'
  elif line.startswith('%'):
   html=(root/(line[1:]+'.html')).read_text()
   body+=re.sub(r'@(\w+)',lambda m:num(m[1]),html)
  elif line.startswith('<'):body+=line
  else:body+='<p'+(' class="lead"' if sec=='intro' else '')+'>'+inline(line)+'</p>'
  body+='\n'
 if use[n]:
  if own!=placed and '--preview' not in sys.argv: raise ValueError(f'Chapter {n}: unplaced assumptions {own ^ placed}')
  body=re.sub(r'(<sup><a class="cite"[^>]*>)(\d+)(</a></sup>)',r'\1CITED \2\3',body)
 refs=data(n,'refs')
 if '--candidates' in sys.argv:
  folder=Path('tmp/textbook/terms')
  folder.mkdir(exist_ok=True,parents=True)
  with (folder/f'{n}.txt').open('w') as f:
   for (where,key),examples in hits.items():
    print(f'{where}|{key}|1  {terms[key]["name"]} · {terms[key]["desc"]}',file=f)
    visible=examples if '--all-matches' in sys.argv else examples[:3]
    for j,context in enumerate(visible,1):print(f'  {j}  {context}',file=f)
 for pair,ordinal in senses.items():
  if not 0<=ordinal<=len(hits.get(pair,[])):raise ValueError(f'Chapter {n} stale selection {pair}')
 refs=[inline(ref,'refs') for ref in refs]
 assert set(str(i+1) for i in range(len(refs)))==cited,cited
 body+='<h2 id="sources">Sources</h2><ol class="references">'+''.join(f'<li id="ref-{i}">{txt} <a href="#cite-{i}" aria-label="Return to citation {i}">↩</a></li>' for i,txt in enumerate(refs,1))+'</ol>'
 script=Path('reviews')/{1:'check_one.py',2:'check_two.py'}.get(n,f'{n}.py')
 if use[n] and script.is_file():
  body+=f'<section class="code-appendix"><h2 id="numerical-script">Appendix to Chapter {n}</h2><h3>Numerical checks</h3><p>Run the following script with Python 3.10 or later. Its assertions check the examples in this chapter.</p><pre><code>{h(printed_script(script))}</code></pre></section>'
  if n==8 and '8.4' in toc[n]:
   bridge=Path('reviews/8-bridge.py').read_text()
   body+='<section class="code-appendix"><h3>Checks for Section 8.4</h3><p>Run this script separately with Python 3.</p><pre><code>'+h(bridge)+'</code></pre></section>'
  supplement=Path('reviews')/f'{n}-N77.py'
  if str(n)=='10C' and supplement.exists():
   body+='<section class="code-appendix"><h3>Additional numerical checks</h3><p>Run this script separately with Python 3.</p><pre><code>'+h(supplement.read_text())+'</code></pre></section>'
 pos=chapters.index(n)
 prev=f'<a href="chapter-{chapters[pos-1]}.html">← Chapter {chapters[pos-1]}</a>' if pos else '<a href="index.html">Contents</a>'
 nxt=f'<a href="chapter-{chapters[pos+1]}.html">Chapter {chapters[pos+1]} →</a>' if pos+1<len(chapters) else '<a href="glossary.html">Glossary</a>'
 if n==1 and len(chapters)==1:body=body.replace('chapter-2.html#s2.2','index.html#next')
 save(f'chapter-{n}.html',layout(titles[n],body,'chapter',prev,nxt))
for num,old_title in split_titles.items():
 group=[str(num)+letter for letter in 'ABCD']
 if group[0] not in chapters:continue
 # Preserve existing deep links to the original chapter at their labelled destinations.
 original={f'eq-{k}':m for k,(m,_,_) in eqs.items() if m in group}
 original.update({target(sec):m for m in chapters if m in group for sec in toc[m] if sec[0].isdigit()})
 archive=f'<h1>{old_title}</h1>'+''.join(f'<p><a href="chapter-{j}.html">{j}. {titles[j]}</a></p>' for j in group)
 archive+='<script>const parts='+json.dumps(original)+';const part=parts[location.hash.slice(1)];if(part)location.replace("chapter-"+part+".html"+location.hash)</script>'
 save(f'chapter-{num}.html',layout(old_title,archive,'contents'))
# Pin symbols to the paragraph or the display which supplies their definition.
for key,label in {
 'delta':'pairs','average':'mean','imag':'total','diff':'unique','reim':'unique',
 'number':'rational','realvar':'rational','left-density':'sides','right-density':'sides',
 'ref-a':'refs','ref-b':'refs','opposite':'dratio','inner':'matrixip',
 'probref':'kl','scalar':'logineq','modulus':'amplitudes','norm':'leftbasis',
 'adjoint':'state','ref-eig':'actions','sproj':'nest','mixedmaps':'mixedmaps',
 'decomp':'svd','schmidt':'schmidt','mlog':'rel','mult':'dratio','unions':'ring',
 'clrel':'kl','qrel':'rel','deriv':'actions','ratio':'dratio','products':'refs',
 'binary':'classical','info':'info','entropy':'von','ptr':'partial','bar':'amplitudes',
 'reduced':'partial','weight':'weight','residual':'res','mprob':'table',
 'joint':'table','ind':'others','avg':'signs','eigen':'rhospectrum','add':'add','subid':'softid',
 '12-mean':'calibrated','12-generator':'tworaygen','11-endpoints':'endfactors','11-tensors':'riesztable',
 '13-analytic':'legrelations','13-three':'threelines','13-gamma':'gammaeuler','13-kernel':'betakernel',
 '13-average':'averagedleg','13-logistic':'legweight','13-four':'fourtrace','13-weighted':'weightlegs',
 '13-proj':'projfour','13-pair':'rowpair','13-contraction':'rowproduct','13-filter':'orbitfilter',
 '14-up':'upperstrip','14-low':'lowerstrip','14-harmonic-measure':'harmedge','14-refmass':'edgemass',
 '14-refined':'refinederr','14-error':'entropybound','14-resolvents':'resoperators','14-tail':'restail',
 '15-variance':'varlaw','15-kappa':'varmodes','15-spread':'variance','15-copyvar':'pairfour',
 '15-improved':'improvedmodes','15-gram':'pairedgram','15-stein':'steineq','15-gauss':'gausspositive'
}.items():
 assert eqs[label][0]==terms[key]['n'] and eqs[label][2]==terms[key]['sec'],key
 anchors[key]='eq-'+label
for k,d in terms.items():d['intro']=f"chapter-{d['n']}.html#"+anchors.get(k,target(d['sec']))
save('definitions.js','const terms='+json.dumps(terms,ensure_ascii=False)+';')
body='<p class="kicker">Glossary</p><h1>Symbols and terms</h1><p>Search by name, notation or section. The section links take you to the definitions in the text.</p><div class="search"><input id="search" type="search" placeholder="Try entropy or §1.2" aria-label="Search the glossary"><span id="count" aria-live="polite"></span></div>'
for k,d in sorted(terms.items(),key=lambda x:x[1]['name'].lower()):
 body+=f'''<article id="{k}"><div class="row"><h3>{d['name']}</h3><a href="{d['intro']}">{heading(d['sec'])} ↗</a></div>'''+(math(d['tex']) if d['tex']!='-' else '')+f'''<p>{d['descHtml']}</p></article>'''
save('glossary.html',layout('Symbols and terms',body,'glossary'))
body='''<p class="kicker">Quantum information in field theory</p><h1>Boundary modular flow</h1><p class="lead">We use the joint records of two spin detectors to introduce the information shared by separated systems.</p>'''
body+='<p><a href="scope.html">Scope and reading guide</a></p>'
if assumptions:body+='<p><a href="assumptions.html">Assumptions and axioms</a></p>'
for n in chapters:
 body+=f'<section><p class="kicker">Chapter {n}</p><h2><a href="chapter-{n}.html">{titles[n]} →</a></h2><nav class="chapter-list">{menu(n)}</nav></section>'
body+='''<section id="next"><h2>Reading these pages</h2><p>We assume undergraduate quantum mechanics, statistical mechanics, linear algebra, calculus and basic complex analysis. Tap a symbol or a dotted term for its definition. Equation numbers link to individual calculations. Long equations scroll independently. The worked solutions open one at a time.</p><a href="glossary.html">Browse the glossary →</a></section>'''
save('index.html',layout('Contents',body,'contents'))
print(len(terms),'entries,',len(eqs),'equations')

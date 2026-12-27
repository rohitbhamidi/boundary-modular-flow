// Run in the print browser. The normal chapter copies retain their own apparatus.
function prepareVolume({n,list,uses,sources,partial,catalog}) {
  const works=[],unavailable=[];
  const all=sel=>Array.from(document.querySelectorAll(sel));
  const included=link=>{
    const hit=link.pathname.match(/chapter-(\d+[A-D]?)\.html$/);
    return !hit||list.includes(hit[1]);
  };
  if(n===-3){
    const main=document.querySelector('main');
    main.innerHTML='<h1>Bibliography</h1><p>Chapter numbers lead to the source notes. Each note gives the pages, equations and passages used in that chapter.</p>';
    const grouped=new Map();
    for(const source of sources){
      if(!grouped.has(source.key))grouped.set(source.key,[]);
      grouped.get(source.key).push(source);
    }
    const records=[...grouped.values()].map(entries=>{
      const first=entries.find(x=>x.preferred)||entries.find(x=>x.title);
      if(!first)throw Error('Missing title for '+entries[0].key);
      return {first,entries};
    });
    const compare=(a,b)=>a.localeCompare(b,'en',{sensitivity:'base'});
    records.sort(({first:a},{first:b})=>compare(a.family,b.family)||compare(a.title,b.title));
    for(const {first,entries} of records){
      const box=document.createElement('article');
      box.id=first.key;
      const work=document.createElement('h3');
      const link=document.createElement('a');
      work.textContent=first.title;box.append(work);
      const details=document.createElement('p');
      link.href=first.url;link.textContent=(first.identifier.startsWith('10.')?'DOI ':'')+first.identifier;
      details.append(first.publication+'. ',link);
      if(first.access){
        const status=document.createElement('strong');
        status.textContent=first.access;
        details.append(' · ',status);
      }
      box.append(details);
      const refs=document.createElement('p');
      for(const [i,item] of entries.entries()){
        const loc=document.createElement('a'); loc.href='chapter-'+item.n+'.html#'+item.id;
        loc.textContent='Chapter '+item.n+', note '+item.id.slice(4);
        refs.append(i?' · ':'',loc);
      }
      box.append(refs);main.append(box);
    }
  }
  if(parseInt(n,10)>0){
    document.getElementById('sources').textContent='Source notes';
    for(const li of all('ol.references li')){
      const primary=li.querySelector('a[href^="https://"],a[href^="http://"]');
      if(!primary)continue;
      const source=n+'.'+li.id.slice(4);
      const rows=catalog.filter(row=>row.refs.includes(source));
      if(!rows.length)throw Error('No bibliography for '+source);
      let title='';
      for(const node of li.childNodes){
        if(node.nodeName!=='B')title+=node.textContent;
        if(node===primary)break;
      }
      title=title.trim().replace(/\s+/g,' ');
      li.append(' · Bibliography ');
      for(const [i,row] of rows.entries()){
        const {key,identifier,family,publication,access}=row;
        const url=row.url||(identifier.startsWith('10.')?'https://doi.org/'+identifier:
          identifier.startsWith('arXiv:')?'https://arxiv.org/abs/'+identifier.slice(6):primary.href);
        const ref=document.createElement('a');
        ref.href='bibliography.html#'+key;
        ref.textContent=family+(rows.filter(r=>r.family===family).length>1?' ('+publication.match(/\d{4}/)[0]+')':'');
        li.append(i?', ':'',ref);
        const preferred=row.refs[0]===source;
        works.push({url,title:row.title||(preferred?title:''),n,key,id:li.id,preferred,family,publication,identifier,access});
      }
    }
  }
  if(n===0){
    for(const box of all('aside.axiom')){
      if(!included(box.querySelector('.kicker a'))){box.remove();continue}
      const intro=box.querySelector('.returns');
      const [owner,...rest]=Array.from(intro.querySelectorAll('a')).filter(included);
      intro.replaceChildren('Introduced in ',owner,'.');
      if(rest.length){
        intro.append(' Used again in '+(rest.length===1?'Chapter ':'Chapters '));
        rest.forEach((l,i)=>intro.append(i?', ':'',l));
        intro.append('.');
      }
    }
  }
  if(n===-2){
    for(const box of all('article')){
      const chapters=uses[box.id];
      if(!chapters)continue;
      const use=document.createElement('p');
      use.className='volume-uses';
      use.textContent=(chapters.length===1?'Chapter ':'Chapters ')+chapters.join(', ');
      box.append(use);
    }
  }
  // A local destination must exist for every heading and every cross-chapter target.
  const sections=[];
  for(const [i,h] of all('main h2').entries()){
    if(!h.id)h.id='section-'+i;
    sections.push([h.id,h.innerText.trim().replace(/\s+/g,' ')]);
  }
  if(partial)for(const a of all('main a[href]')){
    if(!included(a)){
      unavailable.push([n,a.getAttribute('href')]);
      a.replaceWith(...a.childNodes);
    }
  }
  for(const element of all('main h2, main figure[id], main aside.axiom, main article[id], main .references li[id]')){
    const a=document.createElement('a');
    a.setAttribute('href','#'+element.id);
    a.setAttribute('aria-label','Bookmark '+element.id);
    a.textContent='§';
    a.style.cssText='font:9pt Georgia;float:right;margin-left:5pt';
    const target=element.querySelector('figcaption,.kicker,h3')||element;
    target.prepend(a);
  }
  const links=[...new Set(all('main a.term[data-key]').map(t=>t.dataset.key))];
  return {sections,links,works,unavailable};
}
// Identify references in the chapter's prose. Source locators, equations,
// hyperlinks and code listings have their own numbering or navigation.
function crossReferences(destinations){
  const root=document.querySelector('main');
  const walker=document.createTreeWalker(root,NodeFilter.SHOW_TEXT);
  const candidates=[];
  for(let t=walker.nextNode();t;t=walker.nextNode()){
    if(t.parentElement.closest('h1,h2,header,nav,a,.kicker,.katex,.math,.display,pre,code,svg,figcaption,.references'))continue;
    if(/[§]|Chapter |Figure |Section /.test(t.data))candidates.push(t);
  }
  const pattern=/(?:§|Section |Figure )\d+[A-D]?\.\d+[a-z]?\b|\bChapter \d+[A-D]?\b/g;
  for(const t of candidates){
    const fragment=document.createDocumentFragment();
    let pos=0;
    for(const m of t.data.matchAll(pattern)){
      const url=destinations[m[0]];
      if(!url)continue;
      fragment.append(t.data.slice(pos,m.index));
      const a=document.createElement('a');a.href=url;a.textContent=m[0];
      fragment.append(a);pos=m.index+m[0].length;
    }
    if(pos){fragment.append(t.data.slice(pos));t.replaceWith(fragment)}
  }
}
module.exports={prepareVolume,crossReferences};

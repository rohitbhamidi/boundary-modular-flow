// Print the offline edition with the same maths, figures and equation numbers as the HTML.
const { chromium } = require('playwright');
const { pathToFileURL } = require('url');
const path = require('path'), fs = require('fs');
const css = [
  '@page {size:letter; margin: 0.73in 0.77in 0.78in}',
  'html,body {color:#172731!important; background:white!important; font: 11.3pt/1.39 Georgia,serif!important; color-scheme:light}',
  'main {width: 6.93in!important; max-width: none!important; margin:0!important; padding:0!important}',
  'header,footer,nav,dialog,.eq.wide::after,button#theme {display:none!important}',
  'h1 {font-size:27pt} h2 {font-size:19pt;margin:24pt 0 10pt} h3 {font-size:15pt; margin:14pt 0 5pt} aside h3 {font-size:13pt}',
  'h1,h2,h3,summary,.kicker {break-after:avoid} p {margin:0 0 9pt;orphans:3;widows:3} a{color:#006560!important;text-decoration:none}',
  'aside,li,figure,.eq:not(.reasoned),table,svg {break-inside:avoid} .eq:not(.reasoned) {display:flex!important; margin:9pt 0 11pt;padding:4pt 7pt}',
  '.display {overflow:visible; padding:5pt 1pt; mask-image:none!important} .katex {font-size:1em} .xref {font-size:9.2pt}',
  '.eq .display .katex {font-size:11.3pt!important} .eq .display {font-size:11.3pt!important} .eq.reasoned .step{break-inside:avoid}',
  '.cite {font-size:8pt} .sections {display:none} figure{margin:9pt 0} aside{margin:10pt 0} ol,li{font-size:9.7pt} li {overflow-wrap:anywhere}',
  '.search{display:none} article{break-inside:avoid; margin:0; padding:7pt 0;border-top:1px solid #bcc6c8} article h3{font-size:12pt;margin:0} article p{font-size:11pt;margin:3pt 0} article .row a{font-size:10pt;white-space:nowrap}',
  '.term-index {columns:2; column-gap:24pt; margin-top:10pt} .term-index div{break-inside:avoid; font-size:10pt; padding:3pt 0; display:flex; justify-content:space-between; gap:5pt}.term-index .entry{white-space:nowrap}',
  '.settings {display:grid;gap:8pt;grid-template-columns:repeat(3,1fr);margin:9pt 0 4pt}.settings>div{text-align:center;font:10pt/1.4 Helvetica,sans-serif}.settings svg{display:block;width:100%;height:auto}.settings b{display:block}',
  'table.settings-table{border-collapse:collapse;width:100%;font:10pt/1.4 Helvetica,sans-serif;font-variant-numeric:tabular-nums} .settings-table th,.settings-table td{padding:5pt 4pt;text-align:center;border-bottom:1px solid #a5b9ba}.settings-table th:first-child{text-align:left}.settings-table small{font-size:9pt}',
  '*{-webkit-print-color-adjust:exact!important;print-color-adjust:exact!important} summary{font-size:11pt} .katex-display{margin:0}'
].join('\n');
(async () => {
  const out = process.argv[2], first=process.argv[3]||'0',last=process.argv[4];
  const volume=process.argv.includes('--volume');
  if(volume && first!=='0')throw Error('Volume starts at the front matter');
  const catalog=volume?fs.readFileSync('manuscript/bibliography.txt','utf8').split('\n')
    .filter(s=>s&&!s.startsWith('#')).map((s,i)=>{
      const [refs,family,publication,identifier,access='',title='',url='']=s.split('|');
      if(!family||!publication||!identifier)throw Error('Incomplete bibliography row '+s);
      return {refs:refs.split(','),family,publication,identifier,access,title,url,key:'work-'+(i+1)};
    }):[];
  const senses={};
  fs.readFileSync('manuscript/glossary-groups.txt','utf8').split('\n')
    .filter(s=>s&&!s.startsWith('#')).forEach((line,group)=>{
      line.split('|').forEach((part,sense)=>{
        for(const key of part.trim().split(/\s+/)){
          if(Object.hasOwn(senses,key))throw Error('Two sense assignments for '+key);
          senses[key]={group,sense};
        }
      });
    });
  const uses=Object.create(null),manifest={},sources=[],omitted=[],glossary=[];
  const selected=process.argv.find(q=>q.startsWith('--include='))?.split('=')[1].split(',');
  if(selected&&!volume)throw Error('A review selection requires --volume');
  const ids=fs.readdirSync('manuscript').filter(f=>/^(?:\d+|(?:9|10)[A-D])\.txt$/.test(f))
    .map(f=>f.split('.')[0]).sort((a,b)=>a.localeCompare(b,'en',{numeric:true}));
  const i=first==='0'?0:ids.indexOf(first),j=last==='0'?-1:last?ids.indexOf(last):ids.length-1;
  if(i<0||(j<0&&last!=='0'))throw Error('Unknown chapter range');
  fs.mkdirSync(out,{recursive:true});
  let browser=await chromium.launch({headless:true,executablePath:process.env.CHROME_PATH||undefined});
  try {
    const list=ids.slice(i,j+1).filter(s=>!selected||selected.includes(s)).map(s=>/^\d+$/.test(s)?Number(s):s);
    if(selected&&list.join(',')!==selected.join(','))throw Error('Missing or unordered chapters');
    const destinations={};
    for(const chapter of list){
      const slug='chapter-'+chapter+'.html';
      const html=fs.readFileSync(path.join('book',slug),'utf8');
      destinations['Chapter '+chapter]=slug+'#top';
      for(const [,sec] of html.matchAll(/<h2 id="s(\d+[A-D]?\.\d+[a-z]?)">/g)){
        destinations['§'+sec]=slug+'#s'+sec;
        destinations['Section '+sec]=slug+'#s'+sec;
      }
      for(const [,id,fig] of html.matchAll(/<figure id="([^"]+)"[^>]*>\s*<figcaption>\s*<b>Figure (\d+[A-D]?\.\d+)/g)){
        destinations['Figure '+fig]=slug+'#'+id;
      }
    }
    for (let n of [...(first==='0'?[-1,0]:[]),...list,-2,...(volume?[-3]:[])]) {
      const name=n===-3?'bibliography':n===-2?'glossary':n===-1?'scope':n===0?'assumptions':'chapter-'+n;
      const folio=parseInt(n,10)>0?'Chapter '+n:n===-2?'Glossary':n===-1?'Scope':'Assumptions';
      const target=parseInt(n,10)>0?'ch'+String(n).padStart(2,'0'):name;
      let page=await browser.newPage({viewport:{width:816,height:1056},offline:true});
      const errors=[];
      page.on('pageerror',err=>errors.push(err.message.slice(0,300)));
      await page.emulateMedia({media:'print',colorScheme:'light'});
      await page.goto(pathToFileURL(path.resolve('book/'+(n===-3?'scope':name)+'.html')).href);
      await page.addStyleTag({content:css});
      if(parseInt(n,10)>0)await page.evaluate(require('./volume.cjs').crossReferences,destinations);
      if(volume){
        const used=await page.evaluate(require('./volume.cjs').prepareVolume,{n,catalog,list:list.map(String),uses,sources,partial:!!selected});
        sources.push(...used.works);
        omitted.push(...used.unavailable);
        if(parseInt(n,10)>0){
          const own=fs.readFileSync('manuscript/'+n+'.terms','utf8').trim().split('\n').map(r=>r.split('|')[0]);
          for(const key of new Set([...used.links,...own]))(uses[key]??=[]).push(n);
        }
        manifest[name]=used.sections;
      }
      const result=await page.evaluate(async({n,list,uses,senses})=>{
        document.querySelectorAll('details').forEach(d=>d.open=true);
        await document.fonts.ready;
        const all=sel=>[...document.querySelectorAll(sel)];
        for (const code of all('.code-appendix pre code')) {
          const original = code.textContent;
          const lines = original.split('\n');
          if (!lines.some(s => s.length > 101)) continue;
          const content = document.createDocumentFragment();
          let offset = 0;
          lines.forEach((line, i) => {
            if (i) content.append('\n');
            const start = offset;
            offset += line.length + 1;
            if (line.length <= 101) {
              content.append(line);
              return;
            }
            const range = document.createRange();
            range.setStart(code.firstChild, start);
            range.setEnd(code.firstChild, start + line.length);
            const rows = new Set([...range.getClientRects()].map(r => r.top)).size;
            const indent = line.length - line.trimStart().length;
            const scale = (101 - indent) / (line.length - indent);
            if (scale <= 0 || rows < 1) throw Error('Unexpected program geometry');
            const span = document.createElement('span');
            span.style.cssText = 'display:inline-block;width:100%;white-space:pre;vertical-align:top;height:' + rows + 'lh;transform-origin:' + indent + 'ch 0;transform:scaleX(' + scale + ')';
            span.textContent = line;
            content.append(span);
          });
          code.replaceChildren(content);
          if (code.textContent !== original) throw Error('Changed program');
        }
        const byId=id=>document.getElementById(id);
        // Obtain the printed comparisons from the interactive figure's actual
        // controls, including its displayed rounding and units.
        if(byId('detectors')){
          const tray=byId('detectors'),sources=byId('prep'),axis=byId('axis');
          let s='<figcaption><b>Figure 1.1 &nbsp; Coincidences on fresh pairs</b>Each column group gives the four outcome probabilities, followed by the expected number of matches in 1,000 pulses.</figcaption>';
          s+='<table class="settings-table"><thead><tr><th>Source</th><th colspan="2">Vertical</th><th colspan="2">Transverse</th></tr><tr><th></th><th>00, 01, 10, 11</th><th>Matches</th><th>++, +−, −+, −−</th><th>Matches</th></tr></thead><tbody>';
          for(const source of sources.options) {
            sources.value=source.value;s+='<tr><th>'+source.text+'</th>';
            for(const setting of axis.options){
              axis.value=setting.value;axis.dispatchEvent(new Event('change'));
              const vals=all('#bars div span:last-child').map(e=>e.textContent);
              if(vals.length!==4)throw Error("Incomplete outcome table");
              s+='<td><small>'+vals.join(' &nbsp;')+'</small></td><td>'+byId('prediction').value.split(' ')[0]+'</td>';
            }
            s+='</tr>';
          }
          tray.innerHTML=s+'</tbody></table>';
          const slider=byId('opening');
          let arcs='<figcaption><b>Figure 1.2 &nbsp; Two regions on the ring</b>Follow A, B, C and D clockwise. A and C are the heavy arcs. The labels give the size of each observed arc and of each intervening gap.</figcaption><div class="settings">';
          for(const angle of [60,90,120]){
            slider.value=angle;slider.dispatchEvent(new Event('input'));
            const svg=byId('circle').cloneNode(true);svg.removeAttribute('id');
            const labels=byId('degrees').value.split('·');
            arcs+='<div>'+svg.outerHTML+'<b>'+labels[0]+'</b>'+labels[1]+'</div>';
          }
          byId('arcs').innerHTML=arcs+'</div>';
        }
        if(byId('support-demo')){
          const slider=byId('mixing');
          let s='<figcaption><b>Figure 2.1 &nbsp; A small probability and a zero</b>Each row shows a mixing probability, the actual pair probabilities and the retained share of the independent reference. The actual density has rank two in the first row and rank four in every other row. The reference always has rank four.</figcaption><table class="settings-table"><tr><th>Mixing</th><th>00</th><th>01</th><th>10</th><th>11</th><th>Retained</th></tr>';
          for(const button of all('[data-mix]')){
            slider.value=button.dataset.mix;slider.dispatchEvent(new Event('input'));
            s+='<tr><th>'+byId('mix-val').textContent+'</th>'+all('#mass .support-table>div').map(el=>'<td>'+el.textContent+'</td>').join('')+'<td>'+byId('mass-result').value.trim().split(/\s+/).pop()+'</td></tr>';
          }
          byId('support-demo').innerHTML=s+'</table>';
        }
        if(byId('rtpair')){
          const root=byId('rtpair'),slider=byId('rt-angle');
          const caption=root.querySelector('figcaption').innerHTML.split('Set α')[0];
          let s='<figcaption>'+caption+' P joins 1–2 and 3–4. Q joins 2–3 and 4–1. The charge is 12.</figcaption><div class="settings">';
          let t='<table class="settings-table"><tr><th>Half-angle</th><th>Cross-ratio</th><th>Length difference P − Q</th><th>RT value (nats)</th></tr>';
          for(const angle of [30,44,45,46,60]){
            slider.value=angle; slider.dispatchEvent(new Event('input'));
            t+='<tr><th>'+angle+'°</th>'+['x','gap','info'].map(k=>'<td>'+byId('rt-'+k).textContent+'</td>').join('')+'</tr>';
            if([30,45,60].includes(angle)){
              const svg=root.querySelector('svg').cloneNode(true);
              for(const node of svg.querySelectorAll('[id]'))node.removeAttribute('id');
              svg.removeAttribute('aria-labelledby');
              s+='<div>'+svg.outerHTML+'<b>'+angle+'° · '+byId('rt-shorter').textContent+'</b></div>';
            }
          }
          root.innerHTML=s+'</div>'+t+'</table>';
        }
        if(byId('rtcorner')){
          const root=byId('rtcorner'),charge=byId('fg-c'),point=byId('fg-x');
          const caption=root.querySelector('figcaption').innerHTML.split('Each step to the right')[0];
          const context=root.querySelector('p:last-child')?.textContent.split('The graph compares').pop()||'';
          let s='<figcaption>'+caption+' The plot uses charge 64. In the table, compare the solid height per unit of central charge at one half for charges 64 and 256. The dashed height stays zero.</figcaption>';
          let t='<table class="settings-table"><tr><th>Central charge</th><th>Cross-ratio</th><th>RT per charge</th><th>Normal per charge</th></tr>';
          for(const exponent of [6,7,8]){
            charge.value=exponent;
            for(const x of [.48,.5,.52]){
              point.value=x;point.dispatchEvent(new Event('input'));
              if(exponent===6 && x===.5)s+=byId('fg-graph').outerHTML;
              t+='<tr><th>'+byId('fg-cout').value+'</th>'+['xout','sharp','smooth'].map(k=>'<td>'+byId('fg-'+k).value+'</td>').join('')+'</tr>';
            }
          }
          root.innerHTML=s+t+'</table>'+(context?'<p>The graph compares'+context+'</p>':'');
        }
        for(const a of all('main a.term[data-key]')){
          if(!list.includes(terms[a.dataset.key].n))a.replaceWith(...a.childNodes);
        }
        window.alignCalculations();
        for(const eq of all('.eq.reasoned'))if(eq.offsetHeight<=345)eq.classList.add('keep');
        if(n===-2){
          const names=new Map();
          for(const a of all('article')){
            if(!list.includes(terms[a.id].n)) {a.remove(); continue}
            const link=a.querySelector('.row a[href*="chapter-"]'),url=new URL(link.href);
            url.searchParams.set('return',a.id);
            link.href=url.href;
            const name=terms[a.id].name.normalize('NFKC').toLowerCase().trim();
            if(!names.has(name))names.set(name,[]);
            names.get(name).push(a);
          }
          for(const group of names.values()){
            if(group.length<2)continue;
            const heading=document.createElement('h3'),parent=document.createElement('article');
            heading.textContent=terms[group[0].id].name;
            parent.className='multiple-senses';
            parent.append(heading);
            group[0].before(parent);
            if(group.some(a=>!senses[a.id]||senses[a.id].group!==senses[group[0].id]?.group))
              throw Error('Review glossary senses for '+heading.textContent+' ('+group.map(a=>a.id).join(', ')+')');
            group.sort((a,b)=>senses[a.id].sense-senses[b.id].sense);
            const numbers=[...new Set(group.map(a=>senses[a.id].sense))];
            const allChapters=[...new Set(group.flatMap(item=>uses[item.id]||[terms[item.id].n]))];
            const use=document.createElement('p');
            use.textContent='Chapters '+allChapters.sort((a,b)=>String(a).localeCompare(String(b),'en',{numeric:true})).join(', ');
            parent.append(use);
            for(const item of group){
              const row=item.querySelector('.row h3');
              const mark=row.querySelector('a');
              item.querySelector('.volume-uses')?.remove();
              const index=numbers.indexOf(senses[item.id].sense);
              row.textContent=(numbers.length>1?'Sense '+(index+1)+' · ':'')+'Chapter '+terms[item.id].n;
              if(mark)row.append(mark);
              item.style.cssText='border:0;padding:4pt 0 0 9pt';
              item.className='sense';
              parent.append(item);
            }
          }
          document.querySelector('main>p:not(.kicker)').textContent='Each section link returns to the chapter. The index after the sources in each chapter lists its entries here.';
        }
        if(parseInt(n,10)>0){
          const items=Object.entries(terms).filter(([,v])=>v.n===n).sort((a,b)=>a[1].name.localeCompare(b[1].name));
          const main=document.querySelector('main');
          const h=document.createElement('h2'); h.textContent='Terms in Chapter '+n;main.append(h);
          const intro=document.createElement('p');intro.textContent='Select a name to return to its introduction or select the link on the right for its glossary entry.'; main.append(intro);
          const idx=document.createElement('div'); idx.className='term-index'; main.append(idx);
          for(const [key,v] of items){
            const entry=document.createElement('div'), term=document.createElement('a'),link=document.createElement('a');
            term.href=v.intro;term.textContent=v.name;
            link.href='glossary.html#'+key;link.className='entry'; link.textContent='Glossary ↗';
            entry.append(term,link);idx.append(entry);
          }
        }
        // Keep the punctuation attached in prose, boxes and calculation reasons.
        // Move the rendered node intact so its links and accessibility tree survive.
        for(const math of all('.math')){
          const after=math.nextSibling;
          if(after?.nodeType!==Node.TEXT_NODE)continue;
          const sign=after.data.match(/^[.,;:!?]+/);
          if(!sign)continue;
          const group=document.createElement('span');
          group.className='inline-with-sign';
          group.style.whiteSpace='nowrap';
          math.before(group);
          group.append(math,sign[0]);
          after.deleteData(0,sign[0].length);
        }
        let raw=all('.math,.display').filter(t=>!t.querySelector('.katex')).length;
        const textSize=parseFloat(getComputedStyle(document.body).fontSize);
        const reduced=all('.eq .display .katex').filter(t=>Math.abs(parseFloat(getComputedStyle(t).fontSize)-textSize)>0.05).length;
        for(const t of all('a[href]'))if(t.href.startsWith('file:')) {
          const u=new URL(t.href);
          if(u.pathname===location.pathname&&u.hash)t.setAttribute('href',u.hash);
          else if (u.hash) t.href='https://textbook.invalid/'+u.pathname.split('/').pop()+u.search+u.hash;
          else t.removeAttribute('href');
        }
        const oversize=all('.eq .display,.eq .reason').filter(t=>t.scrollWidth>t.clientWidth+2 || t.clientHeight>901).map(t=>t.closest('.eq').id);
        return {raw,reduced,oversize,equations:all('.eq').length,steps:all('.eq .step').length,legacy:all('.eq:not(.reasoned)').length}
      },{n,list,uses,senses});
      if(result.raw||result.reduced||result.oversize.length||(result.legacy&&process.argv.includes('--close')))throw Error(JSON.stringify({n,...result}));
      if(volume&&n===-2)glossary.push(...await page.evaluate(()=>Array.from(document.querySelectorAll('main > article'),a=>{
        const keys=a.id?[a.id]:Array.from(a.querySelectorAll('.sense'),s=>s.id);
        return {name:terms[keys[0]].name,keys};
      })));
      await page.pdf({path:path.join(out,target+'.pdf'),preferCSSPageSize:true,printBackground:true,displayHeaderFooter:!volume,headerTemplate:'<div></div>',footerTemplate:'<div style="width:100%;padding:0 .77in;display:flex;justify-content:space-between;font:9px Helvetica;color:#485e67"><span>BOUNDARY MODULAR FLOW</span><span>'+folio+' &nbsp; / &nbsp; <span class="pageNumber"></span></span></div>'});
      if(errors.length)throw Error(name+' '+errors.join(' / '));
      console.log(n,result);await page.close();
    }
    if(volume)fs.writeFileSync(path.join(out,'sections.json'),JSON.stringify({manifest,uses,sources,omitted,glossary},null,2));
  } finally {await browser.close()}
})().catch(e=>{ console.error(e);process.exitCode=1;});

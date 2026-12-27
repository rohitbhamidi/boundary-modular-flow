(()=>{
const el=id=>document.getElementById(id),all=s=>[...document.querySelectorAll(s)],theme=el('theme');
function setTheme(value){document.documentElement.dataset.mode=value;theme.textContent=value==='dark'?'Light mode':'Dark mode'}
setTheme(mode);
theme.onclick=()=>{setTheme(document.documentElement.dataset.mode==='light'?'dark':'light');try{localStorage.setItem('bm-mode',document.documentElement.dataset.mode)}catch{}};
const glyphs={};
const chapterNo=Number(location.pathname.match(/chapter-(\d+)/)?.[1]||0);
for(const [key,v] of Object.entries(terms))if(parseInt(v.n,10)<=chapterNo)for(const symbol of v.glyphs)glyphs[symbol]=key;
function math(node,t,display=false){
 katex.render(t,node,{displayMode:display,strict:false,throwOnError:true,macros:{'\\Tr':'\\operatorname{Tr}'}});
}
function identify(node){
 const val=node.textContent,chapter=document.body.dataset.number;
 const parent=node.parentElement,sub=parent.querySelector(':scope > .msupsub')?.textContent||'';
 const after=id=>el(id)&&Boolean(node.compareDocumentPosition(el(id))&Node.DOCUMENT_POSITION_PRECEDING);
 let key=glyphs[val];
 if(val==='∣'&&node.matches('.mopen,.mclose'))key='modulus';
 if(val==='∣'&&node.matches('.mrel'))key=chapter==='2'?'deriv':'cond';
 if(val==='∥')key=node.matches('.mopen,.mclose')?'norm':(after('eq-rel')&&!node.closest('#eq-costs')?'qrel':'clrel');
 if(val==='∥'&&node.closest('#eq-rel'))key='qrel';
 if(val==='q'&&chapter==='1')key='prob';
 if(val==='d')key='project';
 if(val==='Tr'&&parent.parentElement.querySelector(':scope > .msupsub'))key='ptr';
 if(val==='S'&&sub.includes('cl'))key='classical';
 if(val==='ϱ'&&/^[ACBD]/.test(sub))key='reduced';
 if(val==='H'&&node.classList.contains('mathcal'))key='space';
 if(val==='u'&&after('s1.3'))key='realvar';
 if(val==='i'&&!node.classList.contains('mathnormal'))key='imag';
 if(val==='1'&&node.classList.contains('mathbf'))key=/[ρν]/.test(sub)?'sproj':'identity';
 if(val==='J'&&chapter==='1'&&!after('s1.3'))key='angular';
 if(val==='D'&&(chapter==='1'||sub.includes('arc')))key='gaps';
 if(val==='D'&&sub.includes('rel'))key=after('eq-rel')&&!node.closest('#eq-costs')?'qrel':'clrel';
 if(val==='D'&&node.closest('#eq-rel'))key='qrel';
 if(val==='D'&&sub.includes('ij'))key='ratio';
 if(val==='E'&&sub.includes('res'))key='residual';
 if(val==='s'&&sub.includes('log'))key='soft';
 if(val==='R'&&node.classList.contains('mathbb'))key='line';
 if(val==='p'&&sub.includes('P')||val==='q'&&sub.includes('Q'))key='ref-eig';
 if(val==='p'&&sub.includes('ij')&&chapter==='1')key='joint';
 if(val==='p'&&sub.match(/[AC]/)&&chapter==='1')key='mprob';
 if(val==='p'&&sub.includes('∣')&&chapter==='1')key='cond';
 if(['v','u'].includes(val)&&chapter==='2'){
  key=node.closest('.accent')?'copy':'eigenbasis';
  if(val==='u'&&after('s2.2')&&!sub&&!node.closest('.mop')&&!['eq-overlap','eq-compare','eq-twotraces','eq-coincide','eq-change','eq-projections'].includes(node.closest('.eq')?.id))key='scalar';
 }
 if(val==='+'&&node.closest('.msupsub')&&chapter==='2')key='pinverse';
 if(val==='ψ'&&sub.includes('GHZ'))key='ghz';
 if(val==='ψ'&&sub==='s')key='sing';
 if(val==='ˉ')key=chapter==='2'?'copy':'bar';
 if(chapter==='2'&&['⟨','⟩'].includes(val)&&after('eq-matrixip')&&!node.closest('#eq-projections,#eq-complexprob'))key=(node.closest('#eq-matrixip,#eq-cycle')?'inner':'average');
 if(val==='⟨'||val==='⟩'){
  if(node.closest('#eq-mean'))key='average';
  if(node.closest('#eq-matrixip,#eq-cycle'))key='inner';
 }
 if(chapter==='3'){
  if(node.classList.contains('mathcal'))key=({S:'3-action',E:'3-energy',P:'3-wave-momentum',J:'3-flux',L:'3-lagrangian'})[val]||key;
  if(val==='b'&&!after('s3.2'))key='3-rapidity';
  if(val==='ω'&&!after('def-3-functional')||val==='ω'&&sub)key='3-frequency';
  if(val==='j'&&!sub)key='indices';
  if(val==='O')key='3-order';
  if(val==='φ'||val==='ϕ')key='3-field';
  if(val==='d')key='3-displacement';
  if(val==='Δ')key='3-interval';
  if(val==='T')key='3-stress';
  if(val==='E'&&!node.classList.contains('mathcal'))key='3-ham';
 }
 if(chapter==='4'){
  if(val==='ϱ'&&!sub.includes('β'))key='rho';
  if(val==='k'&&!sub.includes('B'))key=node.closest('#eq-heatfree')?'3-wavenumber':'indices';
  if(val==='q'&&after('s4.2')&&!after('solutions'))key='4-endpoints';
  if(val==='n'&&after('eq-primitive')&&!after('eq-groundheat'))key='4-slices';
  if(val==='u'&&sub.includes('δ'))key='4-slice-parameter';
  if(val==='γ'&&sub.includes('δ'))key='4-discrete-scale';
  if(val==='v')key='4-duration';
  if(val==='M'&&node.closest('#eq-geomtherm'))key='number';
  if(val==='V'&&terms['4-potential'])key='4-potential';
  if(val==='I'&&after('s4.2'))key='4-gaussian';
 }
 if(chapter==='5'){
  if(val==='h'&&!after('s5.2'))key='5-increment';
  if(val==='a'&&!after('s5.2'))key='5-circle';
  if(val==='v'&&!after('s5.2'))key='5-speed';
  if(val==='Y'&&sub.includes('J'))key='5-ray';
  if(val==='θ'&&sub.startsWith('0'))key='5-centre';
 }
 if(chapter==='6'){
  if(val==='L'&&node.matches('.mathsf'))key='6-total';
  if(val==='L'&&!sub&&!node.closest('.accent')&&!node.closest('#eq-cocycle,#eq-vir'))key='5-circumference';
  if(val==='T'&&node.matches('.mathsf'))key='6-stress';
  if(val==='T'&&sub.includes('cyl'))key='6-cylinder-stress';
  if(val==='S'&&node.matches('.mathfrak'))key='6-schwarzian';
  if(val==='d')key='6-dimension';
  if(val==='v')key='5-speed';
  if(val==='ϕ')key='6-primary';
  if(val==='G'&&!sub)key='6-map';
  if(val==='C'&&sub)key='6-cocycle';
 }
 if(chapter==='7'){
  if(val==='L')key=node.matches('.mathsf')?'7-rotation':node.matches('.mathcal')?'7-exponent':'7-circumference';
  if(val==='P'&&node.matches('.mathcal'))key='7-polynomial';
  if(val==='N'&&sub.includes('sh'))key='7-shifted-count';
  if(val==='t'&&sub.includes('j'))key='7-bin-cut';
  if(val==='ψ')key='pure';
  if(val==='k'&&!sub.includes('B'))key='indices';
  if(val==='B')key='7-ladder';
 }
 if(chapter==='8'){
  if(val==='g'&&sub.includes('disk'))key='8-disk';
  if(val==='r'&&sub.startsWith('s'))key='8-schwarzschild-radius';
  if(val==='R'&&sub&&!node.closest('#eq-schmetric'))key='8-ricci';
  if(val==='R'&&after('s8.3')&&!node.closest('#eq-adscurv'))key='8-semicircle';
  if(val==='G'&&sub.startsWith('3'))key='8-three';
  if(val==='A'&&node.matches('.mathcal,.mathscr'))key='8-area';
  if(val==='L'&&node.matches('.mathscr'))key='8-lengths';
  if(val==='t'&&sub.includes('E'))key='8-euclidean';
  if(val==='w'&&after('s8.3'))key='8-half-plane';
  if(val==='x'&&!after('s8.3'))key='8-coordinates';
  if(['μ','ν','κ'].includes(val))key='8-coordinates';
  if(val==='d'&&!sub)key='8-length';
 }
 if(chapter==='5'&&val==='arg')key='5-argument';
 if(chapter==='7'&&val==='states')key='7-count';
 if(chapter==='9'){
   const src=node.closest('[data-latex]')?.dataset.latex||'';
   const late=after('s9.3')||after('s9.4');
   if(val==='B'&&!after('s9.2'))key='9-surprise';
   if(val==='f')key=late?'9-signal':'9-measurable';
   if(val==='p'&&!late||val==='p'&&after('exercises'))key='9-test';
   if(val==='∥')key=late?'9-schatten-norm':'9-hilbert-norm';
   if(['⟨','⟩'].includes(val))key='9-inner';
   if(node.matches('.mathcal')&&val==='H')key='9-space';
   if(node.matches('.mathcal')&&val==='K')key='9-subspace';
   if(node.matches('.mathsf')&&val==='P')key='9-spectral';
   if(node.matches('.mathscr'))key=({F:'9-fourier',G:'9-inverse',FG:'9-fourier',GF:'9-inverse'})[val]||key;
   if(node.matches('.mathcal')&&val==='S')key='9-schatten';
   if(val==='U'&&after('eq-reslimit'))key=late&&after('eq-vectorfour')&&!after('exercises')?'9-polar':'9-unitary-group';
   if(val==='V')key='9-partial';
   if(val==='d'&&!sub)key='9-integral';
   if(val==='g'&&!late)key=after('s9.2')?'9-calculus':'9-measurable';
   if(val==='t'&&after('eq-reslimit'))key='9-time';
   if(val==='C'&&after('eq-clocklaw')&&!late)key='9-graph';
   if(val==='s'&&(!sub||after('exercises'))&&late&&!src.includes('s_j'))key='9-time';
 }
 if(chapterNo>=10){
   if(node.matches('.mathcal'))key=({M:sub.includes('′')?'10-commutant':'10-von',N:'10-subalgebra',A:'10-local',S:'10-bicommutant',B:node.closest('[data-latex]')?.dataset.latex.includes('mathcal B(')?'10-bounded':'10-star',H:'9-space',K:'10-compression',Z:'10-annihilator',E:'10-expect',P:'10-cone',U:'10-lift'})[val]||key;
   if(node.matches('.mathsf'))key=({J:'10-conjugation',S:'10-tomita',P:'9-spectral'})[val]||key;
   if(val==='sgn')key='8-sign';
   if(val==='∥')key=node.matches('.mopen,.mclose')?'9-hilbert-norm':'10-araki';
   if(val==='∣'&&node.matches('.mrel')&&node.closest('[data-latex]')?.dataset.latex.includes('partial'))key='10-spatial-deriv';
   if(val==='D'&&sub.includes('rel'))key='10-araki';
   if(val==='I'&&node.matches('.mathnormal'))key='10-mutual';
   if(val==='⟨'||val==='⟩')key='9-inner';
 }
 if(chapter==='10'){
   if(val==='e'&&sub&&!after('s10.2'))key='10-matrix-unit';
   if(val==='e'&&!sub&&after('eq-gnsrep'))key='10-supp';
   if(val==='U'&&!after('s10.4'))key='10-lift';
   if(val==='X'&&!after('s10.2'))key='9-selfadjoint';
   if(val==='E'&&sub&&after('s10.4'))key='10-array';
   if(val==='K'&&!after('s10.3'))key='10-region';
   if(val==='V'&&after('s10.3')&&!after('s10.4'))key='10-realspace';
   if(val==='h'&&after('s10.3'))key='10-half';
   if(val==='j'&&!after('s10.4'))key='indices';
   if(val==='F'&&!after('s10.3'))key='9-functional';
   if(val==='F'&&after('s10.3'))key=after('eq-modcore')?'10-strip':'10-commtomita';
   if(val==='π'&&sub.includes('ω'))key='10-gnsrep';
   if(val==='p'&&after('eq-restrictrel'))key='10-compression';
   if(val==='λ'&&after('s10.4'))key='9-spectral-value';
   if(val==='ξ'&&after('s10.4'))key='10-conevector';
   if(val==='a'||val==='b')key='10-bounded';
 }
 if(chapter==='11'){
   const first=!after('s11.2'),last=after('s11.3'),second=!first&&!last;
   if(val==='τ')key=second?'11-translation':'11-trace';
   if(val==='s')key=second||node.closest('#eq-swapsep')?'11-length':'11-scale';
   if(val==='∥')key=second?'9-hilbert-norm':'11-norm';
   if(val==='L')key=second?'11-energy':'11-p';
   if(val==='d'&&sub)key='11-distribution';
   if(val==='λ'&&first)key='11-implementer';
   if(val==='R'&&node.matches('.mathcal'))key='11-core';
   if(val==='R'&&last&&!node.matches('.mathcal'))key='11-tensors';
   if(val==='M'&&node.matches('.mathcal'))key=sub.includes('0')?'11-abstract':last?'11-physical':'11-base';
   if(val==='H'&&last&&sub.includes('P'))key='11-joint';
   if(val==='ℓ'&&second)key='11-length';
   if(val==='H'&&second&&!node.matches('.mathcal'))key='11-raygen';
   if(val==='h'&&!second)key='11-density';
   if(val==='T'&&first)key='11-half';
   if(val==='Y'&&last)key='11-endpoints';
   if(val==='U'||val==='V')key=last?'11-mixed':'11-rays';
   if(val==='x'&&first)key='11-field';
   if(val==='r'&&second)key='11-inner';
   if(val==='p'&&!sub)key=second?'11-rayparameters':first?'11-cut':'prob';
   if(val==='q'&&second)key='11-rayparameters';
   if(val==='Z'&&second)key='7-trace';
   if(val==='D'&&first&&sub.startsWith('0'))key='11-slide';
   if(val==='j'&&first)key='10-mirror';
   if(val==='Δ'&&second)key='6-dimension';
   if(['A','B'].includes(val)&&first&&sub.startsWith('0'))key='11-pairdens';
 }
 if(chapter==='12'){
   const early=!after('s12.2'),late=after('s12.3');
   if(val==='cl')key='12-closure';
   if(val==='Ad')key='12-local';
   if(val==='id')key='12-map';
   if(val==='I'&&sub)key='12-arcs';
   if(val==='J'&&sub&&!node.matches('.mathsf'))key='12-jump';
   if(val==='δ'&&early)key='12-mass';
   if(val==='∂'&&early&&!after('eq-tworaygen'))key='12-dist';
   if(val==='D'&&!sub.includes('rel'))key=sub.includes('arc')?'gaps':sub.startsWith('g')?'12-data':sub.startsWith('0')?'12-eqlog':'ratio';
   if(val==='D'&&node.matches('.mathcal'))key='12-core';
   if(val==='L'&&sub)key='6-rotations';
   if(val==='G')key=node.matches('.mathsf')?'12-ray':(sub?'12-generator':'12-push');
   if(val==='K'&&node.matches('.mathcal'))key='12-centered';
   if(val==='h')key=early?'12-half':'12-fix';
   if(val==='R'&&sub.startsWith('a'))key='12-cut';
   if(val==='p'&&early)key='12-mid';
   if(val==='f')key='12-velocity';
   if(val==='S'&&sub.includes('circ'))key='12-schwarz';
   if(val==='∥'&&!early&&node.matches('.mrel'))key='10-araki';
   if(val==='d'&&sub)key='12-cost';
   if(val==='F'&&sub)key='12-extension';
   if(val==='C'&&sub&&!early)key='12-functional';
   if(val==='x'&&late)key='5-ratio';
   if(val==='b'&&!sub&&!early)key='10-bounded';
   if(val==='b'&&sub.startsWith('g'))key='12-scalarstress';
   if(val==='T')key='6-stress';
   if(val==='ε'||val==='ϵ')key=sub?'12-sign':'12-step';
 }
 if(chapterNo>=13){
   if(val==='R'&&/^[PQ]/.test(sub))key='11-tensors';
   if(val==='H'&&!node.matches('.mathcal')&&/^[LR]/.test(sub))key='13-weighted';
   if(val==='Y'&&/^[LR]/.test(sub))key='13-ends';
   if(['U','V'].includes(val)&&node.matches('.mathnormal'))key='11-mixed';
   if(val==='∥'&&node.matches('.mopen,.mclose'))key='11-norm';
   if(val==='L'&&sub)key='11-p';
   if(val==='ρ'||val==='ν')key='11-sides';
 }
 if(chapter==='13'){
   const last=after('s13.3')&&!after('exercises');
   if(val==='F'&&!after('s13.2'))key='13-three';
   if(val==='G'&&sub)key='13-damping';
   if(val==='C'&&sub)key='13-smoothed';
   if(val==='B'&&sub.startsWith('a'))key='13-frequency';
   if(val==='v')key='13-frequency';
   if(val==='w'&&!after('s13.2'))key='13-beta';
   if(val==='T'&&node.matches('.mathcal'))key='13-filter';
   if(val==='d'&&!node.closest('#eq-rowpair'))key='9-integral';
   if(val==='t'&&node.matches('.mathbf'))key='13-vector-time';
   if(val==='r'&&node.matches('.mathbf'))key='13-tilts';
   if(val==='L'&&!sub)key='11-energy';
   if(val==='j'&&!sub)key='indices';
   if(last){
     if(val==='B'||val==='C')key=after('eq-logsymbols')?'13-test-signal':'13-mask';
     if((val==='Y'||val==='Z')&&after('eq-angfreq')&&!after('eq-cutaverage'))key='13-split';
     if(val==='R'&&!sub&&node.matches('.mathnormal'))key='13-trunc';
     if(val==='u')key='13-threshold';
     if(val==='a')key='13-logistic-powers';
   }
 }
 if(chapter==='14'){
   const late=after('s14.3')&&!after('exercises');
   if(val==='e'&&sub)key='log';
   if(val==='F'&&sub)key=sub.startsWith('up')?'14-up':'14-low';
   if(val==='F'&&!sub)key='14-strips';
   if(val==='N'&&!late)key='14-labels';
   if(val==='T')key='14-fourth';
   if(val==='H'&&!sub)key='13-average';
   if(val==='h'&&sub.includes('bin'))key='14-binary';
   if(val==='h'&&sub.startsWith('R'))key='14-harmonic-measure';
   if(val==='h'&&!sub)key='14-harmonic';
   if(val==='R'&&!sub)key='14-halfdisk';
   if(val==='C'&&late)key='14-row';
   if(val==='C'&&!after('s14.2')&&after('eq-lowernear'))key='14-quotient';
   if(val==='R'&&sub.includes('res')||val==='B'&&sub.includes('res'))key='14-resolvents';
   if(val==='E'&&sub)key='14-truncated';
   if(val==='λ'&&!late)key='9-spectral-value';
   if(val==='arg'||val==='g'&&node.closest('#eq-harmedge'))key='5-argument';
   if(['U','V'].includes(val))key='14-comparison';
 }
 if(chapter==='15'){
   const third=after('s15.3'),prob=after('eq-normalfunctions'),ex=after('exercises'),solution=after('solutions');
   if(val==='D')key=node.matches('.mathcal')?'15-core':sub.includes('arc')?'gaps':'15-reading';
   if(val==='G')key=node.matches('.mathcal')?'15-gauss':node.matches('.mathsf')||sub.includes('f')?'15-flow':'15-gram';
   if(val==='T'&&node.matches('.mathsf'))key='15-stress';
   if(val==='A'&&sub&&!/[+−]/.test(sub)||val==='B'&&sub&&prob)key='15-tails';
   if(val==='h'&&prob&&!ex)key='15-test';
   if(val==='S'&&sub)key='15-free';
   if(val==='L'&&sub)key=sub.startsWith('N')&&prob?'15-ratios':sub.includes('diag')?'15-diagonal':'15-modes';
   if(val==='R'&&prob)key='15-ratios';
   if(val==='V'&&sub)key='15-ordered';
   if(val==='d'&&!sub)key='9-integral';
   if(val==='v'&&sub&&third)key=prob?'15-summand':'15-word';
   if(val==='m'&&(!third&&after('s15.2')||third&&!after('eq-copycharge')))key='indices';
   if(val==='j'&&sub.startsWith('0'))key='15-amplitude';
   if(val==='n'&&sub.startsWith('c')||val==='c'&&sub.includes('∗'))key='15-copy';
   if(val==='a'&&(!third||!sub)&&!prob)key='indices';
   if(val==='C'&&sub)key=sub.includes('aux')?'15-aux':'15-vc';
   if(val==='W'&&sub)key=prob?'15-leave':'15-level';
   if(val==='g'&&sub&&!third)key='15-smooth';
   if(val==='a'&&!sub&&after('eq-outsideerror')||val==='b'&&!sub&&after('eq-outsideerror'))key='15-logs';
   if(val==='r'&&after('s15.2')&&!third)key='15-central';
   if(val==='U'&&sub.includes('test'))key='15-variable';
   if(val==='I')key='10-mutual';
   if(val==='E'&&node.matches('.mathbb'))key='15-average';
   if(val==='ℓ'&&after('s15.2'))key='indices';
   if(val==='p'&&ex)key='prob';
   if(val==='x'&&prob&&node.closest('#eq-steineq,#eq-steintails'))key='15-test';
   if(val==='Var')key='15-variance';
   if(val==='law')key='15-eqlaw';
   if(val==='∥')key='9-hilbert-norm';
   if(val==='f'&&!sub)key='12-velocity';
 }
 if(!terms[key]||node.closest('.text,.mspace,.mathrm .mord.text')||parent.matches('.mop')&&val.length===1&&!node.classList.contains('mathnormal'))return;
 if(node.closest('.msupsub')&&!['i','j','k','l','A','B','C','AC','BD','ρ','ν','P','Q','λ','μ','ν','κ','T','∗','+'].includes(val))return;
 if(node.closest('.msupsub')&&val==='+'&&chapter==='1')return;
 node.classList.add('symbol');node.dataset.key=key;node.title=terms[key].name;node.setAttribute('role','button');node.setAttribute('tabindex','0')
}
// Reflow only at complete equalities. The source LaTeX is unchanged in data-latex.
function narrow(key,raw){
 const body=raw.replace(/^\\begin\{aligned\}/,'').replace(/\\end\{aligned\}$/,'');
 const lines=body.split('\\\\');
 const carry=new Set(['schgamma','schricci','parallel','eucmetric','rtsharp','metricdef','cutdiff','levelbound','cocycle','wardstress','vacmode','gramcross','schwarzchain','powerschwarz','lighttrace','tracemajor','balance','stretch','energylaw','commcurr','commfield','shiftchain','splitenergy','green','cint','cauchy','mobdiff','diskmap','gibbsmax','heatmult','raiseheat','groundheat','bridge','heatclosed','sewfinite','complement','softid','productlog','cond','add','twotraces','coincide','overlap','change','factorlog','biassum','logmean','only','product','swapall','raised','eigprod']);
 const mids=new Set(['ladder','boost','realmodes','modeenergy','disp','discrete','momentum','stand','cr','crlinear','taylorc','threepoints','symarcs','arcjump','cayley','intervalvel','gaussian','gibbsslope','geomtherm','thermalenergy','heatfree','heatcoef','heatlim','thermalpair','saturate','supportmass','cycle','svd','leftbasis','sides','actions','matrixip','klein','positive','costs','res','refs','projections','trans','signs','density','amplitudes','total','unique','outer','partial','ignore','three','plusmat','mixx','identity','post','von','logineq','logmean','biasedval','dratio','weight','equal','irel','rightrel','complexprob','biasres','bellres','swap','classical']);
 if(!carry.has(key)&&!mids.has(key))return raw;
 const res=[];
 for(const line of lines){
   const row=line.replace('&','');
   if(row.includes('\\begin{')||row.includes('\\end{'))return raw;
   let depth=0,split=[],j=0;
   for(let i=0;i<row.length;i++){
     const c=row[i];
     if(c==='{')depth++;if(c==='}')depth--;
     if(!depth&&c==='='&&row[i-1]!=='\\')split.push(i)
   }
   if(carry.has(key)&&split.length&&split[0]>0){
     res.push('&'+row.slice(0,split[0]));j=split.shift();
   }else if(split.length)split.shift();
   if(mids.has(key)&&!/[;,]\\(quad|qquad)/.test(row)){
      for(const i of split){if(i-j>19){res.push('&'+row.slice(j,i));j=i}}
   }
   res.push('&'+row.slice(j));
 }
 return '\\begin{aligned}'+res.join('\\\\ ')+'\\end{aligned}';
}
document.body.dataset.number=location.pathname.match(/chapter-(\d+)/)?.[1]||'';
function typeset(f){
 let raw=f.dataset.latex||f.textContent;f.dataset.latex=raw;
 // Distinguish absolute values, vector norms and the vertical bars in kets.
 raw=raw.replace(/\|(\\langle[^|]*?\|[^|]*?\\rangle|[aAMv]_\{?ij\}?|v_j|0|-?1\/(?:2|\\sqrt2))\|\^2/g,'\\lvert $1\\rvert^2')
        .replace(/\\left\|/g,'\\left\\lvert ').replace(/\\right\|/g,'\\right\\rvert ')
        .replace(/\\\|(M[^|]*?)\\\|\^2/g,'\\lVert $1\\rVert^2');
 if(f.classList.contains('display')&&(innerWidth<=600||f.parentElement.id==='eq-raised'))raw=narrow(f.parentElement.id.slice(3),raw);
 math(f,raw,f.classList.contains('display'));
 if(f.closest('article')){f.dataset.key=f.closest('article').id;f.tabIndex=0;f.classList.add('symbol');return}
 for(const node of f.querySelectorAll('.katex-html span')){
  if(node.matches('.mop')&&["log","max","exp","cos","sin","sinh","cosh","tan","cot","arctan","mod","arg","min","sup","inf","lim","rank","Dom","det","dist","sign"].includes(node.textContent)){identify(node);continue}
  if(node.closest('.symbol'))continue;
  if(node.children.length)continue;
  if(node.matches('.mathnormal,.mathsf,.mathcal,.mathscr')&&node.textContent.length>1&&!glyphs[node.textContent]){
    const bits=[...node.textContent].map(c=>{const b=document.createElement('span');b.className=['mathnormal','mathsf','mathcal','mathscr'].find(cl=>node.classList.contains(cl));b.textContent=c;return b});
    node.replaceChildren(...bits);bits.forEach(identify)
  }else identify(node)
 }
}
all('.math,.display').forEach(typeset);
matchMedia('(max-width:600px)').addEventListener('change',()=>{all('.display').forEach(typeset);resize()});
const dlg=el('definition');
function show(key){
 const d=terms[key];el('dtitle').textContent=d.name;
 const desc=el('ddesc');
 if(d.descHtml===undefined)desc.textContent=d.desc;
 else {
  desc.innerHTML=d.descHtml;
  desc.querySelectorAll('.math').forEach(node=>math(node,node.textContent));
 }
 if(d.tex==='-')el('dsymbol').replaceChildren();else math(el('dsymbol'),d.tex);
 el('dintro').href=d.intro;el('dintro').textContent=d.sec==='solutions'?'Worked solution ↗':'Introduced in §'+d.sec+' ↗';
 el('drecord').href='glossary.html#'+key;dlg.showModal()
}
document.addEventListener('click',e=>{
 const t=e.target.closest('[data-key]');
 if(t){e.preventDefault();show(t.dataset.key)}
 else if(e.target===dlg||e.target.closest('dialog a'))dlg.close();
});
document.addEventListener('keydown',e=>{if(['Enter',' '].includes(e.key)&&e.target.matches('.symbol')){e.preventDefault();show(e.target.dataset.key)}});
el('close').onclick=()=>dlg.close();
if(el('search')){
 const input=el('search'),rows=all('article');
 function filter(){let count=0;const s=input.value.toLowerCase().trim().replace('§','');for(const a of rows){const d=terms[a.id];a.hidden=![d.name,d.tex,d.desc,d.sec,...d.glyphs,...d.words].join(' ').toLowerCase().includes(s);if(!a.hidden)count++}el('count').textContent=count+' entries'}
 input.oninput=filter;filter()
}
// Measure only top-level relations. An equality inside a sum or a matrix is not
// the relation on which a continuation line should be aligned.
function alignCalculations(){
 const displays=all('.reasoned .display');
 for (const f of displays) f.style.removeProperty('--indent');
 const offsets=[];
 for (const item of all('.reasoned')) {
  let start;
  for (const f of item.querySelectorAll('.display')){
   const k=f.querySelector('.katex-html');
   const r=k?.querySelector(':scope > .base > .mrel');
   if(!r||!f.clientWidth) {start=undefined; continue}
   const pos=r.getBoundingClientRect().left-f.getBoundingClientRect().left;
   if(start===undefined||pos>12){start=pos;continue}
   if(start>pos && start < .66*f.clientWidth) offsets.push([f,start-pos]);
  }
 }
 for(const [node,d] of offsets) node.style.setProperty('--indent',d+'px');
 const crowded=offsets.filter(([f])=>f.scrollWidth>f.clientWidth+2);
 for(const [node] of crowded)node.style.removeProperty('--indent');
}
window.alignCalculations=alignCalculations;
function resize(){alignCalculations();for(const f of all('.display'))f.parentNode.classList.toggle('wide',f.scrollWidth>f.clientWidth+2)}
function anchor(){
 if(!location.hash)return;const t=el(decodeURIComponent(location.hash.slice(1)));if(!t)return;
 if(el('search')){el('search').value='';el('search').oninput()}
 if(t.closest('details'))t.closest('details').open=true;
 requestAnimationFrame(()=>{resize();t.scrollIntoView({block:'start'})})
}
for(const d of all('details'))d.addEventListener('toggle',resize);
window.addEventListener('resize',resize);window.addEventListener('hashchange',anchor);
let bo=[];window.addEventListener('beforeprint',()=>{bo=all('details:not([open])');bo.forEach(d=>d.open=true)});
window.addEventListener('afterprint',()=>bo.forEach(d=>d.open=false));
if(el('bars')){
 function plot(){
 const z=el('axis').value==='z',opposite=el('prep').value==='sing'||el('prep').value==='mix'&&z;
 const labels=z?['00','01','10','11']:['++','+−','−+','−−'];
 const weights=opposite?[0,50,50,0]:[25,25,25,25];
 el('bars').innerHTML=weights.map((a,i)=>'<div><span>'+labels[i]+'</span><i><b style="width:'+a+'%"></b></i><span>'+a+'%</span></div>').join('');
 el('prediction').value=(weights[0]+weights[3])*10+' expected matches in 1,000 pulses'
 }
 el('axis').onchange=el('prep').onchange=plot;plot();
 function circle(){
 let a=+el('opening').value,b=180-a;
 const point=(r,v)=>[r*Math.cos(v*Math.PI/180),r*Math.sin(v*Math.PI/180)];
 let g='';
 for(let i=0;i<4;i++){
 const mid=90*i,v=(i%2?b:a)/2,p=point(90,mid-v),q=point(90,mid+v),t=point(117,mid);
 g+='<path d="M'+p+' A90 90 0 0 1 '+q+'" stroke-width="'+(i%2?6:12)+'" stroke="'+(i%2?'var(--muted)':'var(--sea)')+'" fill="none"/><circle cx="'+p[0]+'" cy="'+p[1]+'" r="5" fill="var(--paper)" stroke="var(--ink)" stroke-width="2"/><text x="'+t[0]+'" y="'+t[1]+'" font-size="19" text-anchor="middle" dominant-baseline="central" fill="var(--ink)">'+['A','B','C','D<tspan baseline-shift="sub" font-size="12">arc</tspan>'][i]+'</text>'
 }
 el('circle').innerHTML=g;el('degrees').value='Each observed arc '+a+'°  ·  Each gap '+b+'°'
 }
 el('opening').oninput=circle;circle()
}
if(el('mixing')){
 function mass(){
  const slider=el('mixing'),p=slider.valueAsNumber/1000;
  const weights=[(2-p)/4,p/4,p/4,(2-p)/4],total=weights.filter(w=>w>0).length;
  el('mix-val').textContent=p.toFixed(3);slider.setAttribute('aria-valuetext',p.toFixed(3));
  el('mass').innerHTML=weights.map((a,i)=>'<div class="support-table"><b>'+['00','01','10','11'][i]+'</b><div>'+a.toFixed(5)+'<i><b style="width:'+a*100+'%"></b></i></div><strong>'+(a?'¼':'0')+'</strong></div>').join('');
  el('mass-result').value='Retained reference probability  '+(total/4).toFixed(2);
  all('[data-mix]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.mix===slider.value))
 }
 el('mixing').oninput=mass;
 for(const b of all('[data-mix]'))b.onclick=()=>{el('mixing').value=b.dataset.mix;mass()};
 mass()
}
document.fonts.ready.then(()=>{resize();anchor()})
})();

(()=>{
  const root=document.getElementById('rtcorner');
  const get = key => root.querySelector('#fg-' + key);
  const xInput = get('x'), chargeInput = get('c'), graph = get('graph');
  const label = (x,y,str,anchor='middle',cls='') =>
    `<text x="${x}" y="${y}" class="${cls}" text-anchor="${anchor}" dominant-baseline="middle">${str}</text>`;
  function values(x,c) {
    const m = (Math.log(x)-Math.log1p(-x))/3;
    const s = Math.sqrt(-2/(3*c)*(Math.log(x)/(1-x)+Math.log1p(-x)/x));
    const t = Math.abs(m)/s, sharp = Math.max(m,0);
    if (t>8) return [sharp,sharp];
    const density = Math.exp(-t*t/2)/Math.sqrt(2*Math.PI);
    // Integral from zero to t of the Gaussian, divided by its endpoint density.
    let sum=t, term=t;
    for (let i=1; i<150; i++) {
      term *= t*t/(2*i+1);
      sum += term;
      if (term <= 1e-16*sum) break;
    }
    const tail = Math.max(0, .5-density*sum);
    return [sharp, sharp + Math.max(0, s*density - Math.abs(m)*tail)];
  }
  let zoom = false, geometry;
  function draw() {
    if (!graph.isConnected) return;
    const x = +xInput.value, c = 2**Number(chargeInput.value);
    if (zoom && (x < .42 || x > .58)) zoom = false;
    get('zoom').setAttribute('aria-pressed', String(zoom));
    get('zoom').textContent = zoom ? 'Full view' : 'Zoom at ½';
    get('xout').value = x.toFixed(3);
    get('cout').value = c.toLocaleString('en-US');
    chargeInput.setAttribute('aria-valuetext',String(c));

    const [sharp,smooth] = values(x,c), half = values(.5,c)[1];
    get('here').textContent = x.toFixed(3);
    get('sharp').value = sharp.toFixed(5);
    get('smooth').value = smooth.toFixed(5);
    get('half').value = half.toFixed(5);

    const w = Math.max(264,graph.clientWidth), h = Math.min(370,Math.max(245,.52*w));
    const left=43, right=w-19, top=28, bottom=h-46;
    const lo=zoom ? .42:.04, hi=zoom ? .58:.96, ymax=zoom ? .24:1.1;
    const X = v=>left+(v-lo)/(hi-lo)*(right-left);
    const Y = v=>bottom-v/ymax*(bottom-top);
    geometry = {left,right,w,lo,hi};
    graph.setAttribute('viewBox',`0 0 ${w} ${h}`);
    let svg = label(left,10,'Nats per unit of central charge','start');
    for (let i=0; i<=4; i++) {
      const yy=i*(zoom ? .06:.25);
      svg += `<path d="M${left} ${Y(yy)}H${right}" stroke="var(--fine)"/>` + label(left-8,Y(yy),yy.toFixed(2),'end');
    }
    for (const xx of zoom?[.42,.46,.5,.54,.58]:[.1,.3,.5,.7,.9]) {
      svg += `<path d="M${X(xx)} ${bottom}v5" stroke="var(--muted)"/>` + label(X(xx),bottom+17,xx.toFixed(zoom?2:1));
    }
    svg += label((right+left)/2,h-6,'Cross-ratio');
    let curve='';
    for (let i=0; i<=640; i++) {
      const v = lo+(hi-lo)*i/640;
      curve += (i?'L':'M')+X(v).toFixed(2)+' '+Y(values(v,c)[1]).toFixed(3);
    }
    svg += `<path d="M${X(.5)} ${top}V${bottom}" stroke="var(--muted)" stroke-dasharray="2 4"/>
    <path d="${curve}" fill="none" stroke="var(--sea)" stroke-width="3"/>
    <path d="M${left} ${bottom}H${X(.5)}" fill="none" stroke="var(--rust)" stroke-width="2.5" stroke-dasharray="7 5"/>`;
    let rt = '';
    for(let i=0; i<=320; i++) {
      const v=.5+(hi-.5)*i/320;
      rt += (i?'L':'M')+X(v).toFixed(2)+' '+Y(values(v,c)[0]).toFixed(3);
    }
    svg += `<path d="${rt}" fill="none" stroke="var(--rust)" stroke-width="2.5" stroke-dasharray="7 5"/>
      <path d="M${X(x)} ${top}V${bottom}" stroke="var(--ink)" stroke-opacity=".65"/>
      <circle cx="${X(x)}" cy="${Y(smooth)}" r="5" fill="var(--sea)" stroke="var(--paper)" stroke-width="1.5"/>
      <rect x="${X(x)-3.2}" y="${Y(sharp)-3.2}" width="6.4" height="6.4" fill="var(--rust)" stroke="var(--paper)"/>`;
    graph.innerHTML = svg;
  }
  get('mid').onclick = ()=>{ xInput.value='.5'; draw(); };
  get('zoom').onclick = ()=>{ zoom=!zoom; if(zoom) xInput.value='.5'; draw(); };
  graph.addEventListener('click', event=>{
    const {left,right,w,lo,hi}=geometry, rect=graph.getBoundingClientRect();
    const pixel = (event.clientX-rect.left)*w/rect.width;
    xInput.value = lo+(hi-lo)*Math.min(1,Math.max(0,(pixel-left)/(right-left)));
    draw();
  });
  [xInput,chargeInput].forEach(input=>input.addEventListener('input',draw));
  draw();
  if (typeof ResizeObserver !== 'undefined') {
    let width = graph.clientWidth;
    new ResizeObserver(()=>{ if (width!==graph.clientWidth) { width=graph.clientWidth; draw(); } }).observe(root);
  } else window.addEventListener('resize',draw);
})();

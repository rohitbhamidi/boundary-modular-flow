(() => {
  const figure = document.getElementById('rtpair');
  if (!figure) return;

  const get = id => figure.querySelector('#rt-' + id);
  const slider = get('angle');
  const presets = figure.querySelectorAll('button[data-angle]');
  const radius = 120, charge = 12;

  function draw() {
    const degrees = slider.valueAsNumber;
    const a = degrees * Math.PI / 180;
    const u = radius * Math.cos(a), v = radius * Math.sin(a);
    // SVG's vertical axis points down. The four angles increase counterclockwise.
    const points = [[u, v], [u, -v], [-u, -v], [-u, v]];
    get('ends').querySelectorAll('g').forEach((node, i) => {
      const [x, y] = points[i];
      node.querySelector('circle').setAttribute('cx', x);
      node.querySelector('circle').setAttribute('cy', y);
      // Leave the labels clear of A and C even at the smallest half-angle.
      node.querySelector('text').setAttribute('x', 1.15 * x);
      node.querySelector('text').setAttribute('y', Math.sign(y) * Math.max(24, 1.15 * Math.abs(y)));
    });

    // The orthogonal circle for half-opening t has radius R tan(t).
    // Sweeping the opposite way from the rim selects its interior arc.
    function pair(first, r, sweep) {
      return [first, first + 2].map(i =>
        `M${points[i]} A${r},${r} 0 0 ${sweep} ${points[(i + 1) % 4]}`
      ).join(' ');
    }
    get('rim').setAttribute('d', pair(0, radius, 0));
    get('p').setAttribute('d', pair(0, radius * Math.tan(a), 1));
    const qRadius = radius / Math.tan(a);
    get('q').setAttribute('d', pair(1, qRadius, 1));
    // Each Q arc subtends 2a at its own center. Distribute the dashes
    // symmetrically so even a narrow gap shows both ends of the cut.
    const arcLength = 2 * a * qRadius;
    const spacing = arcLength / Math.round(arcLength / 14);
    get('q').setAttribute('stroke-dasharray', [2 * spacing / 3, spacing / 3]);
    get('q').setAttribute('stroke-dashoffset', -spacing / 6);

    // Preserve the exact tie at 45° despite trigonometric roundoff.
    const x = degrees === 45 ? 0.5 : Math.sin(a) ** 2;
    const gap = 2 * Math.log(x / (1 - x));
    const info = charge / 6 * Math.max(0, gap);
    get('p').setAttribute('stroke-width', gap <= 0 ? 5 : 3);
    get('q').setAttribute('stroke-width', gap >= 0 ? 5 : 3);
    get('degrees').textContent = degrees + '°';
    slider.setAttribute('aria-valuetext', degrees + ' degrees');
    for (const button of presets) button.setAttribute('aria-pressed', button.dataset.angle === slider.value);
    get('shorter').textContent = gap < 0 ? 'P is shorter' : gap > 0 ? 'Q is shorter' : 'P and Q tie';
    get('x').textContent = x.toFixed(3);
    get('gap').textContent = gap.toFixed(3).replace('-', '−');
    get('info').textContent = info.toFixed(3);
  }

  slider.addEventListener('input', draw);
  for (const button of presets) {
    button.addEventListener('click', () => {
      slider.value = button.dataset.angle;
      draw();
    });
  }
  draw();
})();

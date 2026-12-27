"""Render §2.3 in w = exp(i beta) zeta, with a common scale in both directions."""
from math import sin, cos, pi, sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def draw():
    R, unit, baseline = 2, 82, 242
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="438" viewBox="0 0 1200 438">',
           '<title>Supporting circle B and line D, at x = 1/2</title>',
           '<desc>The solid negative ray never meets the circle. Dashed extensions show zero, one and two intersections.</desc>',
           '<rect width="1200" height="438" fill="#f7f9fb"/>',
           '<g font-family="Arial, sans-serif" fill="#132b43">']
    cases = [(pi/6,'Disjoint','π/6','1 ± i'),(pi/4,'Tangent','π/4','√2'),(pi/3,'Crossing','π/3','√3 ± 1')]
    for k,(theta,title,angle,roots) in enumerate(cases):
        beta = pi/2-theta
        x = 400*k+100
        # Rotate center ((R+1)/2, -(R-1)cot(beta)/2) into the w-plane.
        cx, cy = R*cos(beta), (R+1)*sin(beta)/2-(R-1)*cos(beta)**2/(2*sin(beta))
        radius = (R-1)/(2*sin(beta))
        svg.extend([f'<text x="{x-70}" y="36" font-size="23" font-weight="bold">{title}</text>',
                    f'<text x="{x+267}" y="36" text-anchor="end" font-size="19">θ = {angle}</text>',
                    f'<circle cx="{x+unit*cx:.3f}" cy="{baseline-unit*cy:.3f}" r="{unit*radius:.3f}" fill="#e0f1ef" stroke="#006d69" stroke-width="3"/>',
                    f'<path d="M{x} 56V343" stroke="#b7c6d1"/>',
                    f'<path d="M{x-72} {baseline}H{x}" stroke="#193854" stroke-width="5"/>',
                    f'<path d="M{x} {baseline}H{x+274}" stroke="#193854" stroke-width="2" stroke-dasharray="7 5"/>',
                    f'<text x="{x-62}" y="230" font-size="17">D</text>',
                    f'<text x="{x-16}" y="264" font-size="15">0</text>',
                    f'<text x="{x+265}" y="230" font-size="17">t</text>',
                    f'<text x="{x+unit*cx:.2f}" y="{baseline-unit*(cy+radius)-10:.2f}" font-size="17" text-anchor="middle" fill="#006d69">B</text>',
                    f'<text x="{x+100}" y="362" font-size="20" text-anchor="middle">t = {roots}</text>'])
        if k:
            gap = 0 if k == 1 else sqrt(cx**2-R)
            for root in sorted(set((cx-gap,cx+gap))):
                svg.append(f'<circle cx="{x+root*unit:.3f}" cy="{baseline}" r="6" fill="#be5512"/>')
            svg.append(f'<path d="M{x-100} 18V370" stroke="#d1dce4"/>')
    svg.extend(['<path d="M28 383H1172" stroke="#d1dce4"/>',
                '<text x="600" y="417" font-size="19" text-anchor="middle">x = 1/2     ·     Solid navy is the D edge (t &lt; 0). Only the dashed extension can touch B.</text>',
                '</g></svg>'])
    return '\n'.join(svg)+'\n'

if __name__ == '__main__':
    (ROOT/'assets/supports.svg').write_text(draw(),encoding='utf-8')

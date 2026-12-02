#!/usr/bin/env python3
"""Genera gli sfondi (SVG originali) di Salento Linux.
Sono illustrazioni vettoriali nostre, quindi senza problemi di copyright.
Quando avrai foto vere (tue o con licenza CC0/CC-BY), sostituisci i PNG in
/usr/share/backgrounds/salento/ mantenendo gli stessi nomi.
"""
import math
import os
import random

random.seed(7)
W, H = 1920, 1080
OUT = os.path.dirname(os.path.abspath(__file__))


def sea_sky(top, mid, sun_y=640):
    body = f'''
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="{top}"/><stop offset="0.55" stop-color="{mid}"/><stop offset="1" stop-color="#FFD9A0"/>
</linearGradient>
<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#1B8FBF"/><stop offset="1" stop-color="#0B4F8A"/>
</linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5">
 <stop offset="0" stop-color="#FFF2B0" stop-opacity="0.9"/><stop offset="1" stop-color="#FFF2B0" stop-opacity="0"/>
</radialGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#sky)"/>
<circle cx="1500" cy="{sun_y}" r="260" fill="url(#glow)"/>
<circle cx="1500" cy="{sun_y}" r="90" fill="#FFE27A"/>
<rect y="{sun_y}" width="{W}" height="{H - sun_y}" fill="url(#sea)"/>
'''
    for i, w in enumerate([170, 230, 300, 380, 300, 200]):
        body += (f'<rect x="{1500 - w / 2}" y="{sun_y + 20 + i * 34}" width="{w}" height="6" '
                 f'rx="3" fill="#FFE9A8" opacity="{0.8 - i * 0.1:.2f}"/>')
    return body


def pasticciotto(cx, cy, s=1.0, cut=False):
    g = f'<g transform="translate({cx},{cy}) scale({s})">'
    g += '<ellipse cx="14" cy="26" rx="285" ry="205" fill="#000" opacity="0.18"/>'
    g += '<ellipse rx="280" ry="198" fill="#C4781F"/>'
    for k in range(48):  # bordo smerlato
        a = 2 * math.pi * k / 48
        x, y = 280 * math.cos(a), 198 * math.sin(a)
        g += (f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="16" ry="12" fill="#B8681A" '
              f'transform="rotate({math.degrees(a):.0f} {x:.1f} {y:.1f})"/>')
    if not cut:
        g += '<ellipse rx="262" ry="182" fill="#E3A24A"/><ellipse rx="240" ry="162" fill="#EDB45E"/>'
        g += '<ellipse cx="-40" cy="-50" rx="120" ry="50" fill="#F8D08A" opacity="0.55"/>'
        for x, y, a in [(-110, 10, -20), (0, 25, -15), (110, 5, -10), (-60, -60, -25), (60, -55, -5)]:
            g += (f'<rect x="{x - 45}" y="{y - 5}" width="90" height="10" rx="5" fill="#B9701F" '
                  f'opacity="0.55" transform="rotate({a} {x} {y})"/>')
        g += '<ellipse rx="262" ry="182" fill="none" stroke="#F6D28F" stroke-width="3" opacity="0.5"/>'
        g += '<g fill="#FFF" opacity="0.5">' + ''.join(
            f'<circle cx="{random.randint(-200, 200)}" cy="{random.randint(-120, 120)}" r="2.5"/>'
            for _ in range(40)) + '</g>'
    else:  # aperto: crema + amarena
        g += '<ellipse rx="262" ry="182" fill="#E3A24A"/>'
        g += '<ellipse rx="236" ry="158" fill="#F7D774"/><ellipse cx="-30" cy="-40" rx="150" ry="70" fill="#FBE79A" opacity="0.7"/>'
        g += '<circle cx="40" cy="-10" r="34" fill="#5A0F1E"/><circle cx="30" cy="-20" r="10" fill="#B3304A" opacity="0.8"/>'
    return g + '</g>'


def tarallo(cx, cy, r=68, col="#D39A45"):
    g = f'<g transform="translate({cx},{cy})">'
    g += f'<circle cx="6" cy="10" r="{r}" fill="none" stroke="#000" stroke-width="40" opacity="0.15"/>'
    g += f'<circle r="{r}" fill="none" stroke="#A8691F" stroke-width="42"/>'
    g += f'<circle r="{r}" fill="none" stroke="{col}" stroke-width="36"/>'
    g += (f'<circle r="{r}" fill="none" stroke="#F0C27A" stroke-width="10" stroke-dasharray="16 10" '
          f'opacity="0.6" transform="translate(-4,-4)"/>')
    for _ in range(26):  # semi di finocchio
        a = random.random() * 2 * math.pi
        rr = r + random.uniform(-14, 14)
        x, y = rr * math.cos(a), rr * math.sin(a)
        g += (f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="4" ry="2" fill="#5E3A12" '
              f'transform="rotate({random.randint(0, 180)} {x:.1f} {y:.1f})"/>')
    return g + '</g>'


def olive(x, y, s=1.0):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += '<path d="M-30 0 C-20 -120 -60 -200 -40 -300 L-10 -300 C-20 -200 20 -120 30 0 Z" fill="#3B2A1A"/>'
    g += '<path d="M0 -150 C60 -200 120 -240 170 -300" stroke="#3B2A1A" stroke-width="22" fill="none"/>'
    g += '<path d="M-20 -200 C-80 -250 -150 -270 -190 -330" stroke="#3B2A1A" stroke-width="20" fill="none"/>'
    for cx, cy, rx, ry in [(-190, -360, 120, 60), (-60, -390, 130, 65), (80, -370, 120, 60),
                           (180, -330, 110, 55), (-130, -300, 90, 45), (30, -320, 100, 50), (120, -420, 90, 45)]:
        g += (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#6B8E4E"/>'
              f'<ellipse cx="{cx + 10}" cy="{cy - 10}" rx="{rx * 0.7:.0f}" ry="{ry * 0.6:.0f}" fill="#8FAE6E" opacity="0.8"/>')
    return g + '</g>'


def tagline(color):
    return (f'<text x="{W - 80}" y="{H - 70}" text-anchor="end" font-family="Georgia, serif" '
            f'font-style="italic" font-size="44" fill="{color}" opacity="0.9">Lu sule, lu mare, lu ientu</text>')


def save(name, body):
    with open(os.path.join(OUT, f'{name}.svg'), 'w', encoding='utf-8') as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
                f'viewBox="0 0 {W} {H}">{body}</svg>')


# --- Pasticciotto: tavola di pietra leccese, mare dietro, ulivo
body = sea_sky("#3A86C8", "#8EC5E8", 560)
body += '<rect y="720" width="1920" height="360" fill="#E8D3A6"/><rect y="720" width="1920" height="10" fill="#CDB580"/>'
for i in range(0, 1920, 240):
    body += f'<line x1="{i}" y1="730" x2="{i - 60}" y2="1080" stroke="#CDB580" stroke-width="3" opacity="0.6"/>'
body += pasticciotto(520, 830, 1.05) + pasticciotto(1130, 880, 0.78, cut=True)
body += olive(1700, 740, 0.9) + tagline("#5A3A12")
save('pasticciotto', body)

# --- Tarallo: fondo pietra leccese, taralli sparsi, rametti d'ulivo
body = ('<defs><linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F2E2BC"/>'
        '<stop offset="1" stop-color="#DDBF86"/></linearGradient></defs>')
body += f'<rect width="{W}" height="{H}" fill="url(#b)"/>'
for i in range(0, W, 160):
    body += f'<line x1="{i}" y1="0" x2="{i + 80}" y2="{H}" stroke="#C9AB70" stroke-width="2" opacity="0.35"/>'
for (x, y, r) in [(430, 380, 110), (760, 610, 95), (1130, 330, 120), (1480, 640, 105), (1650, 300, 80),
                  (250, 780, 85), (980, 860, 90), (1350, 800, 70), (620, 200, 70), (1000, 560, 60)]:
    body += tarallo(x, y, r)
for bx, by, fx in [(130, 150, 1), (1800, 150, -1)]:
    body += f'<g transform="translate({bx},{by}) scale({fx},1)"><path d="M0 0 C150 40 300 20 420 -80" stroke="#6E5A33" stroke-width="7" fill="none"/>'
    for i in range(10):
        rot = -20 if i % 2 else 25
        ex, ey = 40 + i * 38, 20 - (i % 2) * 34
        body += f'<ellipse cx="{ex}" cy="{ey}" rx="34" ry="11" fill="#7C9A5E" transform="rotate({rot} {ex} {ey})"/>'
    body += '</g>'
body += tagline("#5A3A12")
save('tarallo', body)

# --- Tramonto sul mare con torre costiera e ulivo su una scogliera (comune a entrambe)
body = sea_sky("#5B3F9A", "#F28C6B", 700)
body += '<path d="M0 1080 L0 760 C260 735 560 745 860 810 C980 840 1010 960 1120 1080 Z" fill="#8C6A35"/>'
body += '<path d="M0 1080 L0 860 C300 840 600 870 760 930 C860 970 880 1030 940 1080 Z" fill="#6E5128"/>'
body += ('<g><rect x="190" y="520" width="130" height="235" fill="#D8BC82"/>'
         '<rect x="180" y="500" width="150" height="30" fill="#C6A56A"/>'
         + ''.join(f'<rect x="{184 + i * 36}" y="482" width="26" height="22" fill="#C6A56A"/>' for i in range(4))
         + '<rect x="240" y="610" width="24" height="46" rx="12" fill="#6B4E27"/></g>')
body += olive(600, 800, 0.8) + tagline("#FFF2D8")
save('salento-tramonto', body)
print("SVG generati in", OUT)

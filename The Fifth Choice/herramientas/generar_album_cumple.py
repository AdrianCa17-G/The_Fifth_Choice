#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generar_album_cumple.py — El álbum de los cumpleaños (Cap. 2, Mov. 3 del cumpleaños, U21).

Dibuja en SVG y saca con Chromium:
  album_cumple_tapa.webp   el álbum cerrado sobre la mesa (el título lo pone Ren'Py)
  album_cumple_libro.webp  abierto a dos páginas, con el sitio de cada foto ya decorado
  album_cumple_hueco.png   el marco de encaje con cuatro esquinas, para la foto de hoy
Sin letras: títulos, notas y nombres los escribe Ren'Py, para que se traduzcan.

Uso:  python generar_album_cumple.py <carpeta de salida>
Requiere: playwright (chromium) y pillow.
"""
import io, math, os, random, sys
from PIL import Image
from playwright.sync_api import sync_playwright

SALIDA = sys.argv[1] if len(sys.argv) > 1 else "."
W, H = 1920, 1080
ROSA, MORADO, AZUL, VERDE, ROJO = "#FFB7C5", "#C39BD3", "#5DADE2", "#58D68D", "#EC7063"
CINCO = [ROSA, MORADO, AZUL, VERDE, ROJO]
TINTA = "#4A3A2E"
R = random.Random(5)

DEFS = f'''
<filter id="s1" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="2" dy="4" stdDeviation="4" flood-color="#3a2415" flood-opacity=".35"/></filter>
<filter id="s2" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#2a160a" flood-opacity=".55"/></filter>
<filter id="lapiz" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".045" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="4"/></filter>
<filter id="cera" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".5" numOctaves="2" seed="9" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -4 3.1" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in" result="c"/><feDisplacementMap in="c" in2="n" scale="5"/></filter>
<filter id="papel" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".035 .05" numOctaves="4" seed="3" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 .55  0 0 0 0 .42  0 0 0 0 .25  0 0 0 .55 -.2"/></filter>
<filter id="grano" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".004 .11" numOctaves="4" seed="8" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 .30  0 0 0 0 .15  0 0 0 0 .06  0 0 0 1.1 -.38"/></filter>
<filter id="tela" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".7 .7" numOctaves="2" seed="2" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 .1  0 0 0 0 .05  0 0 0 .7 -.25"/></filter>
<filter id="acuarela" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".014" numOctaves="4" seed="12"/><feDisplacementMap in="SourceGraphic" scale="60"/><feGaussianBlur stdDeviation="5"/></filter>
<linearGradient id="mesa" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D9A066"/><stop offset="1" stop-color="#B87842"/></linearGradient>
<linearGradient id="hojaI" x1="0" x2="1"><stop offset="0" stop-color="#FBF3E1"/><stop offset=".8" stop-color="#FFF9EC"/><stop offset=".94" stop-color="#EBDCC0"/><stop offset="1" stop-color="#B9A07C"/></linearGradient>
<linearGradient id="hojaD" x1="0" x2="1"><stop offset="0" stop-color="#B9A07C"/><stop offset=".06" stop-color="#EBDCC0"/><stop offset=".2" stop-color="#FFF9EC"/><stop offset="1" stop-color="#FBF3E1"/></linearGradient>
<linearGradient id="oro" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F7DE9A"/><stop offset=".5" stop-color="#D9A94A"/><stop offset="1" stop-color="#F3D68A"/></linearGradient>
<linearGradient id="plata" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F5F8FA"/><stop offset=".35" stop-color="#B9C6CE"/><stop offset=".6" stop-color="#EDF3F6"/><stop offset="1" stop-color="#9FB0BA"/></linearGradient>
<radialGradient id="luz" cx=".5" cy=".4" r=".75"><stop offset="0" stop-color="#FFF3D0" stop-opacity=".30"/><stop offset=".7" stop-color="#FFF3D0" stop-opacity="0"/><stop offset="1" stop-color="#3a1c08" stop-opacity=".42"/></radialGradient>
<pattern id="pRayas" width="28" height="28" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="28" height="28" fill="#FFE3EA"/><rect width="14" height="28" fill="{ROSA}"/></pattern>
<pattern id="pCuadros" width="36" height="36" patternUnits="userSpaceOnUse"><rect width="36" height="36" fill="#F6EEFA"/><rect width="18" height="36" fill="{MORADO}" opacity=".45"/><rect width="36" height="18" fill="{MORADO}" opacity=".45"/></pattern>
<pattern id="pOlas" width="48" height="24" patternUnits="userSpaceOnUse"><rect width="48" height="24" fill="#BFE0F5"/>{"".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for y in (12,24,36) for x in ((0,48) if y!=24 else (24,-24,72)) for r,c in ((23,"#EAF6FD"),(19,"#7DBDE6"),(14,"#EAF6FD"),(9,"#7DBDE6")))}</pattern>
<pattern id="pTrebol" width="54" height="54" patternUnits="userSpaceOnUse"><rect width="54" height="54" fill="#DDF7E7"/><g fill="{VERDE}"><circle cx="13" cy="13" r="6"/><circle cx="40" cy="40" r="6"/></g><g fill="#fff"><circle cx="40" cy="13" r="4"/><circle cx="13" cy="40" r="4"/></g></pattern>
<pattern id="pEstrella" width="60" height="60" patternUnits="userSpaceOnUse"><rect width="60" height="60" fill="#F08A7E"/><path d="M15 4l3 8 9 .5-7 5.500 2.500 8.500-7.500-5-7.500 5 2.500-8.500-7-5.500 9-.5z" fill="#FFF1D6"/><path d="M45 34l3 8 9 .5-7 5.500 2.500 8.500-7.500-5-7.500 5 2.500-8.500-7-5.500 9-.5z" fill="#FFF1D6"/></pattern>
'''

def g(x, y, giro, z, cuerpo, extra=""):
    return f'<g transform="translate({x} {y}) rotate({giro}) scale({z})" {extra}>{cuerpo}</g>'

def pegatina(x, y, giro, z, silueta, dentro):
    """Dibujo troquelado: borde blanco grueso, sombra y el dibujo encima."""
    return g(x, y, giro, z, f'<g fill="#fff" stroke="#fff" stroke-width="13" stroke-linejoin="round" stroke-linecap="round">{silueta}</g>{dentro}', 'filter="url(#s1)"')

# --- los dibujos -------------------------------------------------------------
def trebol(x, y, giro, z, c="#3FB873"):
    hoja = '<path d="M0 0C-26-10-26-38-9-38C-3-38 0-33 0-30C0-33 3-38 9-38C26-38 26-10 0 0z"/>'
    f = "".join(f'<g transform="rotate({a})">{hoja}</g>' for a in (0, 90, 180, 270)) 
    t = f'<g transform="rotate(45)">{f}</g><path d="M0 0q6 26 18 40" fill="none" stroke="{{}}" stroke-width="6"/>'
    ven = "".join(f'<path d="M0 -6V-24" stroke="#A9EBC4" stroke-width="3" stroke-linecap="round" transform="rotate({a})"/>' for a in (45,135,225,315))
    return pegatina(x, y, giro, z, t.format("#fff"), f'<g fill="{c}">{t.format(c)}</g>{ven}')

def fresa(x, y, giro, z):
    s = '<path d="M0 40C-34 18-40-12-22-22C-12-28-4-22 0-18C4-22 12-28 22-22C40-12 34 18 0 40z"/>'
    h = '<path d="M0-18l-20-8 10-2-6-12 12 6 4-12 4 12 12-6-6 12 10 2z"/>'
    p = "".join(f'<ellipse cx="{a}" cy="{b}" rx="2" ry="3.2"/>' for a, b in ((-16,-6),(0,-4),(16,-6),(-9,9),(9,9),(0,23),(-20,6),(20,6)))
    return pegatina(x, y, giro, z, s + h, f'<g fill="#E8485A">{s}</g><path d="M-24-8q-2 18 10 32" stroke="#FF9AA2" stroke-width="5" fill="none" stroke-linecap="round"/><g fill="#FFE7A8">{p}</g><g fill="#4DB56A">{h}</g>')

def mariposa(x, y, giro, z):
    a = '<path d="M0-2C-8-34-46-40-46-14C-46 2-26 8-6 4C-28 8-34 34-18 36C-6 38 0 18 0 6"/><path d="M0-2C8-34 46-40 46-14C46 2 26 8 6 4C28 8 34 34 18 36C6 38 0 18 0 6"/>'
    d = '<g fill="#EBDCF3"><circle cx="-29" cy="-14" r="7"/><circle cx="29" cy="-14" r="7"/><circle cx="-17" cy="22" r="5"/><circle cx="17" cy="22" r="5"/></g><path d="M0-16V26" stroke="#5B3E70" stroke-width="6" stroke-linecap="round"/><path d="M0-16q-4-14-12-18M0-16q4-14 12-18" fill="none" stroke="#5B3E70" stroke-width="3" stroke-linecap="round"/>'
    return pegatina(x, y, giro, z, a, f'<g fill="#A877C2">{a}</g>{d}')

def casco(x, y, giro, z):
    """Casco de samurái de papel de aluminio."""
    cupula = '<path d="M-44 14C-46-26-24-44 0-44C24-44 46-26 44 14z"/>'
    nuca = '<path d="M-44 6L-74 40Q-60 46-46 44L-40 16zM44 6L74 40Q60 46 46 44L40 16z"/>'
    visera = '<path d="M-52 12Q0-8 52 12L46 26Q0 8-46 26z"/>'
    cuernos = '<path d="M0-8C-34-14-54-44-46-86C-40-56-22-36 0-34C22-36 40-56 46-86C54-44 34-14 0-8z"/>'
    return pegatina(x, y, giro, z, cupula+nuca+visera+cuernos,
        f'<g fill="url(#plata)" stroke="#8496A1" stroke-width="2.500">{nuca}{cupula}</g>'
        '<path d="M-52 20L-62 36M52 20L62 36" stroke="#5DADE2" stroke-width="5"/><path d="M-22-38Q-30-12-28 8M22-38Q30-12 28 8M0-44V0" stroke="#93A5B0" stroke-width="2.500" fill="none"/>'
        f'<g fill="#4B7FA6" stroke="#35607F" stroke-width="2">{visera}</g><g fill="url(#oro)" stroke="#B98A35" stroke-width="2.500">{cuernos}</g><circle cy="-20" r="8" fill="#EC7063" stroke="#fff" stroke-width="2"/>')

def luna(x, y, giro, z):
    s = '<path d="M14-40A42 42 0 1 0 34 26A34 34 0 1 1 14-40z"/>'
    return pegatina(x, y, giro, z, s, f'<g fill="#FFD66B">{s}</g><path d="M-16 4q5 6 11 1" stroke="#9A6B1E" stroke-width="3.500" fill="none" stroke-linecap="round"/><circle cx="-20" cy="14" r="5" fill="#FF9FB0" opacity=".8"/>')

def globo(x, y, giro, z, c):
    s = '<path d="M0 34C-34 14-36-40 0-42C36-40 34 14 0 34l7 9h-14z"/>'
    return g(x, y, giro, z, f'<path d="M0 42q14 26-4 50t4 54" fill="none" stroke="#8B7357" stroke-width="2.500"/><g fill="{c}" stroke="{c}" stroke-width="3" stroke-linejoin="round">{s}</g><path d="M-16-22q-6 12-3 24" stroke="#fff" stroke-width="6" opacity=".6" fill="none" stroke-linecap="round"/>', 'filter="url(#s1)"')

def flor(x, y, giro, z, c, centro="#FFF1B8"):
    p = "".join(f'<path d="M0 0C-20-14-17-36-6-40L0-34L6-40C17-36 20-14 0 0z" transform="rotate({72*i})"/>' for i in range(5))
    e = "".join(f'<path d="M0-6V-18" transform="rotate({72*i})" stroke="{centro}" stroke-width="3" stroke-linecap="round"/>' for i in range(5))
    return g(x, y, giro, z, f'<g fill="{c}" stroke="#fff" stroke-width="2">{p}</g>{e}<circle r="5" fill="{centro}"/>', 'filter="url(#s1)"')

def corazon(x, y, giro, z, c, extra=""):
    return g(x, y, giro, z, f'<path d="M0 26C-40-2-28-32-10-28C-3-26 0-20 0-16C0-20 3-26 10-28C28-32 40-2 0 26z" fill="{c}"/>', extra)

def estrella(x, y, giro, z, c, extra=""):
    p = " ".join(f"{(30 if i%2==0 else 13)*math.sin(math.pi*i/5):.1f},{-(30 if i%2==0 else 13)*math.cos(math.pi*i/5):.1f}" for i in range(10))
    return g(x, y, giro, z, f'<polygon points="{p}" fill="{c}" stroke="{c}" stroke-width="5" stroke-linejoin="round"/>', extra)

def estampa(cx, cy, giro, w, h, patron, borde="#fff"):
    """El papel de cada hermana debajo de su foto: ondas en el borde y pespunte."""
    r = 13; d = f"M{-w/2} {-h/2}"
    def lado(x0, y0, x1, y1):
        n = round(math.hypot(x1-x0, y1-y0)/(2*r)); o = ""
        for i in range(1, n+1): o += f"A{r} {r} 0 0 1 {x0+(x1-x0)*i/n:.1f} {y0+(y1-y0)*i/n:.1f}"
        return o
    d += lado(-w/2,-h/2,w/2,-h/2)+lado(w/2,-h/2,w/2,h/2)+lado(w/2,h/2,-w/2,h/2)+lado(-w/2,h/2,-w/2,-h/2)+"z"
    return g(cx, cy, giro, 1, f'<path d="{d}" fill="url(#{patron})"/><rect x="{-w/2+7}" y="{-h/2+7}" width="{w-14}" height="{h-14}" rx="6" fill="none" stroke="{borde}" stroke-width="3" stroke-dasharray="11 8"/>', 'filter="url(#s1)"')

def banderines(x0, y0, x1, y1, cae, n, z=1):
    pts = [(x0+(x1-x0)*t, y0+(y1-y0)*t+cae*4*t*(1-t)) for t in [i/n for i in range(n+1)]]
    o = f'<path d="M{x0} {y0}Q{(x0+x1)/2} {(y0+y1)/2+2*cae} {x1} {y1}" fill="none" stroke="#A88B66" stroke-width="3"/>'
    pat = ["url(#pRayas)", MORADO, "url(#pOlas)", VERDE, "url(#pEstrella)", ROSA, "url(#pCuadros)", AZUL, "url(#pTrebol)", ROJO]
    for i in range(n):
        (a,b),(c,d) = pts[i], pts[i+1]
        an = math.degrees(math.atan2(d-b, c-a)); m = math.hypot(c-a, d-b)
        o += g(a, b, round(an,1), 1, f'<path d="M4 0H{m-4:.1f}L{m/2:.1f} {38*z}z" fill="{pat[i%10]}" stroke="#fff" stroke-width="2"/>')
    return f'<g filter="url(#s1)">{o}</g>'

def pastel(x, y, z):
    """El pastel a ceras de Yotsuba: cinco velas, una de cada color."""
    velas = ""
    for i, c in enumerate(CINCO):
        vx = -64 + 32*i
        velas += f'<rect x="{vx-6}" y="-108" width="12" height="46" rx="3" fill="{c}"/><path d="M{vx-6}-92l12-7M{vx-6}-78l12-7" stroke="#fff" stroke-width="3"/><path d="M{vx}-136q13 16 0 26q-13-10 0-26z" fill="#FFC23D"/><path d="M{vx}-124q5 8 0 12q-5-4 0-12z" fill="#FF8A3D"/>'
    c = f'''{velas}<rect x="-92" y="-62" width="184" height="62" rx="12" fill="#FFF0F3"/><path d="M-92-42q15 26 31 4q15 26 31 4q15 26 30 0q15 26 31 0q15 24 31 0q14 22 30-6v-10q0-12-12-12h-160q-12 0-12 12z" fill="{ROSA}"/>
    <rect x="-118" y="0" width="236" height="64" rx="12" fill="#FFE2B0"/><path d="M-118 20q20 26 40 4q19 26 39 4q20 26 39 0q20 26 39 0q20 26 40 0q18 22 39-4v-12q0-12-12-12h-212q-12 0-12 12z" fill="#fff"/>
    <g fill="#E8485A"><circle cx="-80" cy="-66" r="0"/><circle cx="-84" cy="46" r="7"/><circle cx="-42" cy="50" r="7"/><circle cy="46" r="7"/><circle cx="42" cy="50" r="7"/><circle cx="84" cy="46" r="7"/></g>
    <path d="M-150 66q150 26 300 0" stroke="{VERDE}" stroke-width="9" fill="none" stroke-linecap="round"/>'''
    return g(x, y, -2, z, f'{c}<g fill="none" stroke="{TINTA}" stroke-width="4" stroke-linejoin="round" opacity=".75"><rect x="-92" y="-62" width="184" height="62" rx="12"/><rect x="-118" y="0" width="236" height="64" rx="12"/></g>', 'filter="url(#lapiz)"')

def sol(x, y, z):
    """El sol, verde: se le acabó el amarillo."""
    rayos = "".join(f'<path d="M0-50V-{74 if i%2 else 84}" transform="rotate({i*30})"/>' for i in range(12))
    return g(x, y, 0, z, f'<g fill="none" stroke="{VERDE}" stroke-width="9" stroke-linecap="round"><circle r="36"/>{rayos}<path d="M-26-8L8-30M-32 8L26-20M-24 22L32-6M-8 32L30 14" stroke-width="7"/></g>', 'filter="url(#cera)"')

def confeti(n, zona, evita=()):
    o = ""
    while n:
        x, y = R.uniform(zona[0], zona[2]), R.uniform(zona[1], zona[3])
        if any(a<x<c and b<y<d for a,b,c,d in evita): continue
        n -= 1; c = R.choice(CINCO+["#FFD66B"]); t = R.random()
        if t < .4: o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{R.uniform(3,6):.1f}" fill="{c}"/>'
        elif t < .7: o += g(round(x), round(y), R.randrange(360), 1, f'<rect width="15" height="6" rx="2" fill="{c}"/>')
        elif t < .85: o += estrella(round(x), round(y), R.randrange(72), .3, c)
        else: o += corazon(round(x), round(y), R.randrange(-30,30), .35, c)
    return f'<g opacity=".85">{o}</g>'

def mesa():
    t = '<rect width="1920" height="1080" fill="url(#mesa)"/>'
    t += "".join(f'<rect y="{y}" width="1920" height="3" fill="#7E4A22" opacity=".45"/><rect y="{y+3}" width="1920" height="2" fill="#F0C48C" opacity=".4"/>' for y in (212, 428, 644, 860))
    return t + '<rect width="1920" height="1080" filter="url(#grano)" opacity=".8"/>'

def esquina_oro(x, y, giro, z=1):
    return g(x, y, giro, z, '<path d="M0 0H120Q104 34 70 44Q50 50 44 70Q34 104 0 120z" fill="url(#oro)" stroke="#A67A2C" stroke-width="2"/><path d="M14 14H86Q74 26 58 32Q38 40 32 58Q26 74 14 86z" fill="none" stroke="#fff" stroke-width="2.500" opacity=".7"/><circle cx="24" cy="24" r="6" fill="#A67A2C"/>', 'filter="url(#s1)"')

# --- 1 · abierto ------------------------------------------------------------
# (centro, giro, zoom) de las fotos: los mismos de ALBUM_CUMPLE_FOTOS.
FOTOS = [(318,232,-3,.80,"pRayas"),(708,262,3,.80,"pOlas"),(350,592,2,.84,"pEstrella"),(1210,212,3,.73,"pCuadros"),(1610,222,-3,.73,"pTrebol")]

def libro():
    o = mesa()
    # tapa de tela verde, con su canto y su pespunte
    o += '<g filter="url(#s2)"><rect x="52" y="6" width="1816" height="1130" rx="26" fill="#3E8E63"/></g><rect x="52" y="6" width="1816" height="1130" rx="26" filter="url(#tela)" opacity=".7"/>'
    o += '<rect x="64" y="17" width="1792" height="1110" rx="18" fill="none" stroke="#BCE8CF" stroke-width="3" stroke-dasharray="13 9"/>'
    # el taco de hojas y las dos páginas, combadas hacia el lomo
    for k in range(5, 0, -1):
        c = "#D9C6A3" if k % 2 else "#F3E7CE"
        o += f'<path d="M960 {52-k}C880 {30-k} 640 {32-k} {90-k*4} {40-k}V1100H{1830+k*4}V{40-k}C1280 {32-k} 1040 {30-k} 960 {52-k}z" fill="{c}"/>'
    izq = 'M960 54C880 32 640 34 90 42V1100H960z'; der = 'M960 54C1040 32 1280 34 1830 42V1100H960z'
    o += f'<path d="{izq}" fill="url(#hojaI)"/><path d="{der}" fill="url(#hojaD)"/>'
    o += f'<clipPath id="hojas"><path d="{izq}"/><path d="{der}"/></clipPath><g clip-path="url(#hojas)">'
    o += '<rect width="1920" height="1080" filter="url(#papel)" opacity=".55"/>'
    # manchas de acuarela
    for x,y,rx,ry,c,a in ((330,250,270,170,ROSA,.30),(760,300,200,170,AZUL,.24),(300,640,240,170,ROJO,.17),(760,620,220,170,"#FFD66B",.33),(1200,250,250,170,MORADO,.28),(1640,280,230,170,VERDE,.26),(1395,600,340,190,"#FFE3A8",.45)):
        o += f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{a}" filter="url(#acuarela)"/>'
    o += "".join(f'<circle cx="{x}" cy="{y}" r="1.700" fill="#C9B48E" opacity=".6"/>' for x in range(114, 1830, 36) for y in range(70, 1080, 36) if abs(x-960) > 60)
    o += '</g>'
    # pespunte de cada página
    o += '<g fill="none" stroke="#D8B98A" stroke-width="2.500" stroke-dasharray="9 8"><path d="M112 66H905V1080M112 66V1080"/><path d="M1015 66H1808V1080M1015 66V1080"/></g>'
    o += banderines(98, 44, 930, 54, 13, 20, .8) + banderines(990, 54, 1822, 44, 13, 20, .8)
    zonas = [(x-215,y-160,x+215,y+160) for x,y,_,_,_ in FOTOS]+[(1130,380,1660,800),(570,430,900,790),(900,0,1020,1080)]
    o += confeti(95, (125,110,1795,1060), zonas)
    for x,y,gi,z,p in FOTOS:
        o += estampa(x, y+2, -gi*.8, 488*z+30, 348*z+30, p)
    # pegatinas y recuerdos de cada una, por fuera de su foto
    o += luna(140, 398, -14, .70)
    o += "".join(g(178+i*22, 402-i*9, -10, .5+.18*i, f'<path d="M0 0H26L0 32H26" fill="none" stroke="#C77F92" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>') for i in range(3))
    o += casco(864, 470, 9, .62)
    o += fresa(140, 752, -16, .80)+fresa(190, 778, 14, .56)
    o += mariposa(1056, 392, -16, .80)+mariposa(1086, 456, 14, .48)
    o += trebol(1766, 394, 12, .74)+trebol(1728, 450, -20, .46)
    o += pastel(738, 632, .84) + sol(876, 590, .46)
    o += "".join(corazon(x,y,r,.42,c,'filter="url(#cera)"') for x,y,r,c in ((585,560,-15,ROJO),(612,528,12,ROSA),(596,606,8,MORADO)))
    # flores prensadas en las esquinas de abajo, a los lados de la caja de texto
    for bx, s in ((190,1),(1730,-1)):
        o += f'<path d="M{bx-60*s} 1070Q{bx-30*s} 960 {bx+10*s} 880M{bx-40*s} 1000q{40*s}-10 {60*s}-50M{bx-52*s} 1040q{-30*s}-20 {-26*s}-60" stroke="#7FA878" stroke-width="5" fill="none" stroke-linecap="round"/>'
        for dx,dy,z,c in ((10,872,.95,ROSA),(26,950,.70,AZUL),(-70,972,.66,MORADO),(-24,1026,.80,ROJO),(40,1040,.60,VERDE)): o += flor(bx+dx*s, dy, dx*3, z, c)
    # el lomo y la cinta marcapáginas
    o += '<linearGradient id="lomo" x1="0" x2="1"><stop offset="0" stop-color="#5b3c1c" stop-opacity="0"/><stop offset=".5" stop-color="#4a2f14" stop-opacity=".55"/><stop offset="1" stop-color="#5b3c1c" stop-opacity="0"/></linearGradient><rect x="915" y="40" width="90" height="1060" fill="url(#lomo)"/>'
    o += '<path d="M950 6h22q8 300-2 520t6 400l-14-16-14 16q8-260 2-460t0-460z" fill="#2FA866" filter="url(#s1)"/><path d="M961 10q6 300-1 520t3 370" stroke="#8FE0B4" stroke-width="3" fill="none" opacity=".7"/>'
    return o + '<rect width="1920" height="1080" fill="url(#luz)"/>'

# --- 2 · cerrado ------------------------------------------------------------
def tapa():
    o = mesa()
    o += '<g filter="url(#s2)"><rect x="468" y="52" width="984" height="1120" rx="30" fill="#E9DABB"/><rect x="456" y="40" width="984" height="1120" rx="30" fill="#3E9A69"/></g>'
    o += '<rect x="456" y="40" width="984" height="1120" rx="30" filter="url(#tela)" opacity=".75"/><path d="M486 40H556V1160H486Q456 1160 456 1130V70Q456 40 486 40z" fill="#2C7650"/><path d="M556 40V1160" stroke="#1F5A3C" stroke-width="4"/>'
    o += '<rect x="578" y="64" width="838" height="1076" rx="18" fill="none" stroke="#C9F0DA" stroke-width="4" stroke-dasharray="16 11"/>'
    o += "".join(f'<rect x="468" y="{y}" width="76" height="16" rx="5" fill="url(#oro)"/>' for y in (120, 150, 700, 730))
    o += esquina_oro(1444, 36, 90, 1.1)
    # etiqueta del título (el texto lo pone Ren'Py en su centro: 998, 330)
    o += '<g transform="translate(998 330) rotate(-2)" filter="url(#s1)"><rect x="-330" y="-122" width="660" height="244" rx="22" fill="#FFF8E8"/><rect x="-314" y="-106" width="628" height="212" rx="14" fill="none" stroke="url(#oro)" stroke-width="6"/><rect x="-300" y="-92" width="600" height="184" rx="8" fill="none" stroke="#E9CF95" stroke-width="2.500" stroke-dasharray="8 7"/></g>'
    for i,(x,y) in enumerate(((690,226),(1306,220),(692,436),(1304,430))): o += flor(x, y, i*20, .8, [ROSA,AZUL,MORADO,ROJO][i])
    # el pastel a ceras, sobre una blonda
    o += '<g filter="url(#s1)">'+"".join(f'<circle cx="{998+168*math.cos(math.pi*i/14):.1f}" cy="{926+168*math.sin(math.pi*i/14):.1f}" r="21" fill="#fff"/>' for i in range(28))+'<circle cx="998" cy="926" r="168" fill="#fff"/></g>'
    o += "".join(f'<circle cx="{998+168*math.cos(math.pi*i/14):.1f}" cy="{926+168*math.sin(math.pi*i/14):.1f}" r="8" fill="#BFE6CF"/>' for i in range(28))+'<circle cx="998" cy="926" r="146" fill="#FFF6E2"/>'+pastel(998, 944, .98)
    # cinco globos y las pegatinas del tamaño de siempre: demasiadas
    for i,c in enumerate(CINCO): o += globo(790+104*i, 570-[0,34,50,34,0][i], [-14,-7,0,7,14][i], 1.0, c)
    o += luna(650,620,-10,.95)+casco(1336,640,10,.90)+fresa(662,770,-14,1.05)+mariposa(1342,790,12,1.0)+trebol(1360,512,10,.62)+trebol(640,500,-18,.62)
    for x,y,r,z,c in ((506,240,10,.7,"#FFD66B"),(508,400,-14,.6,ROSA),(504,560,20,.75,AZUL),(740,700,8,.6,"#FFD66B"),(1250,700,-12,.6,"#FFD66B"),(1180,130,14,.6,"#FFD66B"),(820,130,-10,.6,"#FFD66B")):
        o += pegatina(x,y,r,z,"",estrella(0,0,0,1.25,"#fff")+estrella(0,0,0,.95,c))
    for x,y,r,c in ((996,118,0,ROJO),(1400,360,12,MORADO),(618,350,-12,ROSA)): o += corazon(x,y,r,1.05,"#fff",'filter="url(#s1)"')+corazon(x,y,r,.8,c)
    # platos apartados y migas
    for x,y,c in ((160,220,AZUL),(1770,250,ROSA),(140,760,VERDE),(1790,770,MORADO)):
        o += f'<g filter="url(#s2)"><circle cx="{x}" cy="{y}" r="170" fill="#FFFDF7"/></g><circle cx="{x}" cy="{y}" r="152" fill="none" stroke="{c}" stroke-width="7" opacity=".75"/><circle cx="{x}" cy="{y}" r="108" fill="#F4EFE4"/><circle cx="{x}" cy="{y}" r="108" fill="none" stroke="#DDD3C0" stroke-width="3"/>'
        o += "".join(f'<circle cx="{x+R.uniform(-60,60):.0f}" cy="{y+R.uniform(-60,60):.0f}" r="{R.uniform(2,5):.1f}" fill="#C99A5B"/>' for _ in range(9))
    o += confeti(60, (20,20,1900,1060), ((440,20,1470,1080),))
    return o + '<rect width="1920" height="1080" fill="url(#luz)"/>'

# --- 3 · el sitio de la foto de hoy (centro 1395, 524; ventana 384x216) ------
def hueco():
    cx, cy, w, h = 1395, 524, 384, 216
    o = ""; W2, H2 = w+58, h+58
    puntos = [(cx-W2/2+i*W2/18, cy+s*H2/2) for i in range(19) for s in (-1,1)]+[(cx+s*W2/2, cy-H2/2+i*H2/11) for i in range(1,11) for s in (-1,1)]
    en = "".join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="16"/>' for a,b in puntos)
    o += f'<g filter="url(#s1)"><g fill="#fff">{en}<rect x="{cx-W2/2}" y="{cy-H2/2}" width="{W2}" height="{H2}"/></g></g>'
    o += "".join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="6" fill="#E7D3B0"/>' for a,b in puntos)
    o += f'<rect x="{cx-w/2-13}" y="{cy-h/2-13}" width="{w+26}" height="{h+26}" rx="8" fill="none" stroke="url(#oro)" stroke-width="5"/>'
    o += f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" fill="#EFE3CB"/><rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" fill="none" stroke="#CDB68C" stroke-width="3" stroke-dasharray="12 9"/>'
    for sx, sy, c in ((-1,-1,ROSA),(1,-1,AZUL),(-1,1,VERDE),(1,1,ROJO)):
        x, y = cx+sx*(w/2+5), cy+sy*(h/2+5)
        o += f'<path d="M{x} {y}h{-sx*76}L{x} {y-sy*76}z" fill="{c}" stroke="#fff" stroke-width="3" stroke-linejoin="round" filter="url(#s1)"/>'
    return o

def main():
    os.makedirs(SALIDA, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROMIUM") or None)
        pg = b.new_page(viewport={"width": W, "height": H})
        for nombre, f in (("album_cumple_libro.webp", libro), ("album_cumple_tapa.webp", tapa), ("album_cumple_hueco.png", hueco)):
            pg.set_content(f'<style>*{{margin:0}}body{{background:transparent}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{DEFS}</defs>{f()}</svg>')
            im = Image.open(io.BytesIO(pg.screenshot(omit_background=True)))
            ruta = os.path.join(SALIDA, nombre)
            if nombre.endswith("webp"): im.convert("RGB").save(ruta, quality=90, method=6)
            else: im.save(ruta, optimize=True)
            print(nombre, os.path.getsize(ruta)//1024, "KB")
        b.close()

if __name__ == "__main__":
    main()

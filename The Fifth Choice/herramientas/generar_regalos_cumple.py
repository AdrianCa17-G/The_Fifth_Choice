#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generar_regalos_cumple.py — Los cinco regalos del cumpleaños (Cap. 2, Mov. 5 y 6, U22).

Las piezas de la caja que se abre (lienzo 1000x800: x 460-1460, y 0-800 de la pantalla):
  regalo_dentro.png, regalo_frente.png, regalo_tapa.png, regalo_rayos.png (blanco: se tiñe)
  regalo_frente_<huella|aplastada|nabo>.png y regalo_tapa_aplastada.png, la de Yotsuba
y los objetos (520x520): regalo_<hermana>.png y regalo_itsuki_vacia.png.
Sin letras: «¡Vivan los novios!» lo escribe Ren'Py encima del frente.

Uso:  python generar_regalos_cumple.py <carpeta de salida>
Necesita generar_album_cumple.py en la misma carpeta (filtros), playwright y pillow.
"""
import io, math, os, random, sys
from PIL import Image
from playwright.sync_api import sync_playwright

SALIDA = sys.argv[1] if len(sys.argv) > 1 else "."
sys.argv = sys.argv[:1]
from generar_album_cumple import DEFS, g, flor, ROSA, MORADO, AZUL, VERDE, ROJO

R = random.Random(11)
D = DEFS + '''
<linearGradient id="fr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#E4E7EE"/></linearGradient>
<linearGradient id="ta" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FDFDFF"/><stop offset="1" stop-color="#EDEFF5"/></linearGradient>
<linearGradient id="de" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8C93A6"/><stop offset="1" stop-color="#C9CEDA"/></linearGradient>
<linearGradient id="cam" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E3E8F0"/><stop offset=".5" stop-color="#AEB7C6"/><stop offset="1" stop-color="#D6DCE6"/></linearGradient>
<linearGradient id="saten" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFD3DE"/><stop offset=".5" stop-color="#FFB2C4"/><stop offset="1" stop-color="#EE8FA8"/></linearGradient>
<radialGradient id="iris" cx=".5" cy=".65" r=".6"><stop offset="0" stop-color="#8FD0FF"/><stop offset=".6" stop-color="#3E86D6"/><stop offset="1" stop-color="#1F4C96"/></radialGradient>
<linearGradient id="gris" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C3CBD6"/><stop offset="1" stop-color="#8E99A9"/></linearGradient>
<linearGradient id="barro" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D98B62"/><stop offset="1" stop-color="#A95E3A"/></linearGradient>
<linearGradient id="bambu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EACB8B"/><stop offset="1" stop-color="#BE9450"/></linearGradient>
<linearGradient id="madera" x1="0" x2="1"><stop offset="0" stop-color="#8A5230"/><stop offset=".45" stop-color="#C98955"/><stop offset="1" stop-color="#7A4526"/></linearGradient>
<radialGradient id="vidrio" cx=".38" cy=".32" r=".8"><stop offset="0" stop-color="#F4FCFF" stop-opacity=".95"/><stop offset=".6" stop-color="#BFE4F7" stop-opacity=".75"/><stop offset="1" stop-color="#7DBDE6" stop-opacity=".8"/></radialGradient>
<linearGradient id="laca" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E5685E"/><stop offset="1" stop-color="#A9322F"/></linearGradient>
<linearGradient id="lacaD" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7E1F20"/><stop offset="1" stop-color="#B8443F"/></linearGradient>
<linearGradient id="lomoT" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#41618C"/><stop offset="1" stop-color="#22375A"/></linearGradient>
<radialGradient id="ray"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".55" stop-color="#fff" stop-opacity=".35"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
'''

def campana(x, y, giro, z):
    return g(x, y, giro, z, '<path d="M0-26C16-26 17-6 20 8L26 16H-26L-20 8C-17-6-16-26 0-26z" fill="url(#cam)" stroke="#929CAD" stroke-width="1.500"/><circle cy="20" r="5" fill="#929CAD"/><path d="M-9-14q-4 8-5 18" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M0-26C-6-40-22-38-20-30C-19-24-8-24 0-26C6-40 22-38 20-30C19-24 8-24 0-26z" fill="#C6CEDB" stroke="#929CAD" stroke-width="1.500"/>')

def campanas(x0, y0, x1, y1, paso, clip):
    o = ""; fila = 0; y = y0
    while y < y1:
        x = x0 + (paso/2 if fila % 2 else 0)
        while x < x1:
            o += campana(round(x), round(y), (-14, 12, -4, 16)[(fila+int(x/paso)) % 4], .72); x += paso
        y += paso*.62; fila += 1
    return f'<g clip-path="url(#{clip})" opacity=".85">{o}</g>'

def cinta(x, y, giro, w):
    """Cinta adhesiva mal pegada: «con más cinta que papel»."""
    d = f"M0 0" + "".join(f"L{(4 if i%2 else 0)} {i*6}" for i in range(1,6)) + f"L{w} 30" + "".join(f"L{w-(4 if i%2 else 0)} {30-i*6}" for i in range(1,6)) + "z"
    return g(x, y, giro, 1, f'<path d="{d}" fill="#F3E3B4" opacity=".72" stroke="#D9C58C" stroke-width="1"/><path d="M8 9H{w-10}" stroke="#fff" stroke-width="3" opacity=".6"/>')

SOMBRA = '<ellipse cx="500" cy="704" rx="300" ry="26" fill="#1c1020" opacity=".35" filter="url(#bl)"/>'
BL = '<filter id="bl" x="-30%" y="-100%" width="160%" height="300%"><feGaussianBlur stdDeviation="12"/></filter>'

def dentro():
    pap = "".join(f'<path d="M{x} 482L{x+22} {448-h}L{x+52} {456-h//2}L{x+84} {440-h//3}L{x+104} 482z" fill="{c}" opacity=".95"/>' for x,h,c in ((262,10,"#fff"),(340,26,"#F1F3F8"),(420,12,"#fff"),(505,28,"#F4F5FA"),(585,8,"#fff"),(636,20,"#EEF1F7")))
    return BL + SOMBRA + f'<path d="M268 432H732L760 480V660H240V480z" fill="url(#de)" stroke="#7D8496" stroke-width="2"/>{pap}'

def frente(var=""):
    forma = 'M240 478H760V688Q760 702 746 702H254Q240 702 240 688z'
    if var == "aplastada": forma = 'M240 478H664L706 512L760 540V688Q760 702 746 702H254Q240 702 240 688z'
    o = f'<clipPath id="cf"><path d="{forma}"/></clipPath><path d="{forma}" fill="url(#fr)"/>'
    o += campanas(262, 506, 760, 712, 92, "cf")
    o += f'<g clip-path="url(#cf)"><rect x="240" y="558" width="520" height="66" fill="#fff" opacity=".93"/><path d="M240 558H760M240 624H760" stroke="#C3CBD8" stroke-width="3"/><path d="M240 566H760M240 616H760" stroke="#D9DEE7" stroke-width="1.500"/><rect x="240" y="478" width="520" height="16" fill="#5b6278" opacity=".16"/></g>'
    o += cinta(232, 640, -8, 96) + cinta(690, 520, 78, 92) + cinta(420, 676, 4, 120) + cinta(270, 500, 32, 70)
    if var == "aplastada": o += '<path d="M664 478L706 512L760 540M690 498L716 548M724 520L728 566" stroke="#8E96A8" stroke-width="3" fill="none"/><path d="M664 478L706 512L760 540L716 548z" fill="#5b6278" opacity=".22"/>'
    if var == "huella":
        o += '<g fill="#6B5A4B" opacity=".55" transform="translate(610 596) rotate(24)" filter="url(#lapiz)"><path d="M-30-84C-6-100 34-92 38-52C42-18 26 0 18 6C-2 14-22 10-30-6C-42-30-46-70-30-84z"/><path d="M-22 24C-6 32 10 30 22 20C32 48 26 78 4 82C-18 82-28 54-22 24z"/></g><g stroke="#EFF1F6" stroke-width="7" opacity=".85" transform="translate(610 596) rotate(24)"><path d="M-36-66H34M-40-46H38M-38-26H34M-30-8H24M-22 42H24M-18 60H20"/></g>'
    if var == "nabo":
        o += "".join(f'<path d="M{x} {y}q14-14 0-30t0-30t0-30" stroke="#8CCF6A" stroke-width="8" fill="none" stroke-linecap="round" opacity=".8"/>' for x,y in ((206,560),(176,620),(800,540),(832,610)))
        o += g(690, 660, 14, .62, '<path d="M0 60C-52 34-54-20-18-28Q0-34 18-28C54-20 52 34 0 60Q2 76-4 88Q-8 74 0 60z" fill="#FFFDF8" stroke="#A9B79C" stroke-width="4"/><path d="M-47 0Q-40-24-18-28Q0-34 18-28Q40-24 47 0Q0 14-47 0z" fill="#D9A6DE"/><path d="M0-30Q-34-62-44-54Q-30-34 0-30Q-8-76 4-84Q14-64 0-30Q30-70 46-58Q38-36 0-30z" fill="#7FC75C" stroke="#4F9A3B" stroke-width="3"/>')
    return f'<path d="{forma}" fill="none" stroke="#9AA3B5" stroke-width="3"/>' + o

def tapa(var=""):
    labio = 'M222 402H778V476Q778 484 770 484H230Q222 484 222 476z'; cara = 'M258 360H742L778 402H222z'
    if var == "aplastada": labio = 'M222 402H690L730 440L778 462V476Q778 484 770 484H230Q222 484 222 476z'; cara = 'M258 360H700L716 384L778 402L730 440L690 402H222z'
    o = f'<clipPath id="cl"><path d="{labio}"/></clipPath><clipPath id="cc"><path d="{cara}"/></clipPath><path d="{cara}" fill="#fff"/><path d="{labio}" fill="url(#ta)"/>'
    o += campanas(250, 446, 778, 486, 92, "cl") + campanas(300, 384, 742, 404, 92, "cc")
    o += f'<g fill="none" stroke="#9AA3B5" stroke-width="3" stroke-linejoin="round"><path d="{cara}"/><path d="{labio}"/></g>'
    o += cinta(452, 372, 86, 118) + cinta(540, 380, 97, 112) + cinta(214, 430, -4, 88) + cinta(690, 424, 7, 100)
    return o

def rayos():
    n = 16; o = ""
    for i in range(n):
        a, b = 2*math.pi*i/n, 2*math.pi*(i+.5)/n
        o += f'<path d="M700 700L{700+690*math.cos(a):.0f} {700+690*math.sin(a):.0f}L{700+690*math.cos(b):.0f} {700+690*math.sin(b):.0f}z"/>'
    return f'<mask id="mr"><circle cx="700" cy="700" r="690" fill="url(#ray)"/></mask><g mask="url(#mr)" fill="#fff" opacity=".62">{o}</g><circle cx="700" cy="700" r="380" fill="url(#ray)" opacity=".7"/>'

# --- los objetos (520x520, centro 260,260), con su borde blanco de pegatina ---
def pieza(sil, dib): return f'<g filter="url(#s1)"><g fill="#fff" stroke="#fff" stroke-width="20" stroke-linejoin="round" stroke-linecap="round">{sil}</g></g>{dib}'

def antifaz():
    s = '<path d="M46 214C60 158 140 150 260 158C380 150 460 158 474 214C488 292 440 354 368 354C314 354 292 316 260 316C228 316 206 354 152 354C80 354 32 292 46 214z"/>'
    tira = '<path d="M50 230C6 190 24 108 260 104C496 108 514 190 470 230" fill="none" stroke="{}" stroke-width="{}" stroke-linecap="round"/>'
    def ojo(x, m):
        pes = "".join(f'<path d="M{x+math.sin(a)*66:.0f} {250-math.cos(a)*56:.0f}L{x+math.sin(a)*92:.0f} {250-math.cos(a)*82:.0f}"/>' for a in (-1.05,-.6,-.15,.3,.75,1.15))
        return f'<ellipse cx="{x}" cy="250" rx="68" ry="58" fill="#fff" stroke="#5B2E3C" stroke-width="6"/><circle cx="{x+m}" cy="252" r="43" fill="url(#iris)" stroke="#1A3E7A" stroke-width="3"/><circle cx="{x+m}" cy="254" r="20" fill="#14223F"/><circle cx="{x+m-15}" cy="236" r="12" fill="#fff"/><circle cx="{x+m+14}" cy="270" r="6" fill="#fff"/><g stroke="#5B2E3C" stroke-width="7" stroke-linecap="round">{pes}</g>'
    return pieza(s + tira.format("#fff", 34), tira.format("#E27F9B", 14) + f'<g fill="url(#saten)" stroke="#D5718C" stroke-width="4">{s}</g><path d="M62 216C76 174 150 166 260 172C370 166 444 174 458 216" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="10 8" opacity=".8"/>' + ojo(158, 5) + ojo(362, -5) + '<path d="M232 326q28-20 56 0" stroke="#D5718C" stroke-width="4" fill="none"/>')

def piedra():
    base = '<path d="M44 356L98 306H476L424 356V392Q424 400 416 400H52Q44 400 44 392z"/>'
    s = '<path d="M84 226L140 176H448L398 226V340H84z"/><path d="M398 226L448 176V288L398 340z"/>'
    gotas = "".join(f'<path d="M{x} {y}q{9*z} {14*z} 0 {20*z}q{-9*z} {-6*z} 0 {-20*z}z" fill="#8FD0F2" stroke="#fff" stroke-width="2"/>' for x,y,z in ((60,186,1.3),(470,140,1.1),(490,214,.9)))
    d = f'<path d="M44 356L98 306H476L424 356z" fill="#F2D79C"/><path d="M44 356H424V392Q424 400 416 400H52Q44 400 44 392z" fill="url(#bambu)"/><path d="M424 356L476 306V342L424 396z" fill="#A67E3E"/><path d="M60 372H408M80 386H390" stroke="#A67E3E" stroke-width="3" opacity=".6"/>'
    d += '<path d="M84 226L140 176H448L398 226z" fill="#DCE2EA"/><rect x="84" y="226" width="314" height="58" fill="url(#gris)"/><rect x="84" y="284" width="314" height="56" fill="url(#barro)"/><path d="M398 226L448 176V232L398 284z" fill="#7C8797"/><path d="M398 284L448 232V288L398 340z" fill="#8F4B2C"/><path d="M158 192H420M146 206H400" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".75"/><path d="M84 284H398L448 232" stroke="#5F6A7A" stroke-width="3" fill="none"/>'
    d += '<g fill="#fff" opacity=".45">' + "".join(f'<circle cx="{R.randrange(96,390)}" cy="{R.randrange(236,334)}" r="{R.uniform(1.2,2.8):.1f}"/>' for _ in range(46)) + '</g>'
    d += '<path d="M404 96l10 30 30 10-30 10-10 30-10-30-30-10 30-10z" fill="#FFF6CF" stroke="#F2C94C" stroke-width="3"/>'
    return pieza(base + s, d + gotas)

def lupa():
    s = '<circle cx="216" cy="206" r="156"/><path d="M318 308L350 276L470 396Q490 420 470 440Q446 460 424 440z"/>'
    est = '<g transform="rotate(-8 216 206)"><path d="M150 100V318" stroke="#7A4526" stroke-width="9" stroke-linecap="round"/><path d="M154 108H296V256H154z" fill="#C43D3D" stroke="#8E2525" stroke-width="4"/><g fill="#fff"><path d="M225 128l22 22-22 22-22-22z"/><path d="M225 192l22 22-22 22-22-22z"/><path d="M193 160l22 22-22 22-22-22z"/><path d="M257 160l22 22-22 22-22-22z"/></g></g>'
    d = f'<path d="M318 308L350 276L470 396Q490 420 470 440Q446 460 424 440z" fill="url(#madera)" stroke="#5E3219" stroke-width="4"/><path d="M352 306L452 408" stroke="#EDB98A" stroke-width="7" stroke-linecap="round" opacity=".7"/><path d="M306 296L340 264L366 290L332 324z" fill="url(#oro)" stroke="#A67A2C" stroke-width="4"/>'
    d += f'<clipPath id="lc"><circle cx="216" cy="206" r="130"/></clipPath><circle cx="216" cy="206" r="130" fill="#F7FBFF"/><g clip-path="url(#lc)">{est}</g><circle cx="216" cy="206" r="130" fill="url(#vidrio)" opacity=".42"/><circle cx="216" cy="206" r="142" fill="none" stroke="url(#oro)" stroke-width="26"/><circle cx="216" cy="206" r="155" fill="none" stroke="#A67A2C" stroke-width="3"/><circle cx="216" cy="206" r="129" fill="none" stroke="#A67A2C" stroke-width="3"/><path d="M116 190A104 104 0 0 1 190 106" stroke="#fff" stroke-width="15" fill="none" stroke-linecap="round" opacity=".9"/><circle cx="118" cy="224" r="8" fill="#fff" opacity=".9"/>'
    return pieza(s, d)

ESTR = "M0-30L9-10L31-8L14 7L19 29L0 17L-19 29L-14 7L-31-8L-9-10z"
def caja():
    s = '<path d="M60 236Q60 220 76 220H444Q460 220 460 236V372Q460 400 432 400H88Q60 400 60 372z"/><path d="M44 178Q44 146 76 146H444Q476 146 476 178V220Q476 236 460 236H60Q44 236 44 220z"/>'
    pal = '<g transform="rotate(-4 260 120)"><rect x="96" y="106" width="330" height="11" rx="5" fill="#F3E0B8" stroke="#C9A86A" stroke-width="2"/><rect x="90" y="122" width="336" height="11" rx="5" fill="#F3E0B8" stroke="#C9A86A" stroke-width="2"/></g>'
    d = pal + '<path d="M60 236Q60 220 76 220H444Q460 220 460 236V372Q460 400 432 400H88Q60 400 60 372z" fill="url(#laca)" stroke="#7E1F20" stroke-width="4"/><path d="M44 178Q44 146 76 146H444Q476 146 476 178V220Q476 236 460 236H60Q44 236 44 220z" fill="#D9544C" stroke="#7E1F20" stroke-width="4"/><path d="M66 168Q68 160 82 160H438" stroke="#FFB6AC" stroke-width="7" fill="none" stroke-linecap="round" opacity=".85"/><path d="M44 214H476" stroke="#F2C94C" stroke-width="5"/>'
    d += f'<path d="{ESTR}" transform="translate(260 318) scale(1.700)" fill="#FFD66B" stroke="#C9912B" stroke-width="2.500" stroke-linejoin="round"/>' + "".join(f'<path d="{ESTR}" transform="translate({x} {y}) rotate({r}) scale({z})" fill="#FFE7A8"/>' for x,y,r,z in ((130,300,-12,.7),(394,352,14,.75),(390,274,8,.45),(140,364,10,.45)))
    return pieza(s + '<path d="M90 100L426 78V130H90z"/>', d)

def caja_vacia():
    s = '<path d="M50 250L98 196H422L470 250V380Q470 404 446 404H74Q50 404 50 380z"/><path d="M98 196L118 66Q121 52 136 52H384Q399 52 402 66L422 196z"/>'
    d = '<path d="M98 196L118 66Q121 52 136 52H384Q399 52 402 66L422 196z" fill="#B8443F" stroke="#7E1F20" stroke-width="4"/><path d="M122 184L138 78H382L398 184z" fill="#8E2A2B"/>' + f'<path d="{ESTR}" transform="translate(260 132) scale(1.100)" fill="#FFD66B" opacity=".5"/>'
    d += '<path d="M50 250L98 196H422L470 250z" fill="url(#lacaD)" stroke="#7E1F20" stroke-width="4"/><path d="M82 246L114 208H406L438 246z" fill="#5E1618"/><path d="M262 208L268 246" stroke="#B8443F" stroke-width="8"/>'
    d += '<path d="M50 250H470V380Q470 404 446 404H74Q50 404 50 380z" fill="url(#laca)" stroke="#7E1F20" stroke-width="4"/><path d="M50 270H470" stroke="#F2C94C" stroke-width="5"/>' + f'<path d="{ESTR}" transform="translate(260 334) scale(1.450)" fill="#FFD66B" stroke="#C9912B" stroke-width="2.500"/>'
    return pieza(s, d)

def llavero():
    cuerpo = '<path d="M84 318C82 246 160 206 254 214C332 220 384 262 424 262C436 232 462 208 486 204C484 236 470 262 456 282C474 300 484 326 482 352C458 346 436 326 424 306C392 356 322 404 230 402C140 400 86 372 84 318z"/>'
    aleta = '<path d="M262 216C270 176 300 154 326 150C322 184 328 210 344 232z"/>'
    anilla = '<circle cx="222" cy="62" r="40"/><path d="M222 100V214" stroke-width="26"/>'
    d = '<circle cx="222" cy="62" r="38" fill="none" stroke="#8C98A8" stroke-width="13"/><circle cx="222" cy="62" r="38" fill="none" stroke="#E6EBF1" stroke-width="5"/>' + "".join(f'<ellipse cx="222" cy="{y}" rx="{9 if i%2 else 13}" ry="15" fill="none" stroke="#8C98A8" stroke-width="6"/>' for i, y in enumerate((112, 134, 156, 178, 200)))
    d += f'<g fill="url(#lomoT)" stroke="#16263F" stroke-width="4" stroke-linejoin="round">{aleta}{cuerpo}</g><clipPath id="lt">{cuerpo}</clipPath><g clip-path="url(#lt)"><path d="M70 326C130 344 250 350 330 326C360 316 380 300 402 300L400 420H70z" fill="#FBFDFF"/><path d="M96 340C120 366 150 380 176 386M130 346C150 368 176 382 204 390M170 350C190 370 214 384 240 392M214 350C230 368 250 380 274 386" stroke="#C3D0DF" stroke-width="5" fill="none"/>'
    d += '<g fill="#DCE9F7">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x,y,r in ((150,248,6),(182,236,5),(214,250,7),(246,236,5),(278,250,7),(310,248,5),(338,268,7),(200,274,5),(236,276,6),(270,282,5),(304,282,6),(372,284,5),(400,286,4),(446,262,5),(460,300,5))) + '</g></g>'
    d += '<path d="M268 338C288 330 320 336 336 356C310 372 280 366 262 352z" fill="#2C4469" stroke="#16263F" stroke-width="4"/><circle cx="142" cy="292" r="15" fill="#101A2C"/><circle cx="137" cy="286" r="5.500" fill="#fff"/><ellipse cx="172" cy="316" rx="15" ry="8" fill="#FF9FB0" opacity=".75"/><path d="M96 316q16 14 38 14" stroke="#16263F" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M118 264C146 238 190 228 232 230" stroke="#8FB0D9" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"/>'
    return pieza(cuerpo + aleta + anilla, d)

LISTA = [("regalo_dentro",1000,800,dentro),("regalo_frente",1000,800,frente),("regalo_tapa",1000,800,tapa),
    ("regalo_frente_huella",1000,800,lambda: frente("huella")),("regalo_frente_aplastada",1000,800,lambda: frente("aplastada")),("regalo_tapa_aplastada",1000,800,lambda: tapa("aplastada")),("regalo_frente_nabo",1000,800,lambda: frente("nabo")),
    ("regalo_rayos",1400,1400,rayos),("regalo_ichika",520,520,antifaz),("regalo_nino",520,520,piedra),("regalo_miku",520,520,lupa),("regalo_itsuki",520,520,caja),("regalo_itsuki_vacia",520,520,caja_vacia),("regalo_yotsuba",520,520,llavero)]

def main():
    os.makedirs(SALIDA, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROMIUM") or None)
        for n, w, h, f in LISTA:
            pg = b.new_page(viewport={"width": w, "height": h})
            pg.set_content(f'<style>*{{margin:0}}body{{background:transparent}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><defs>{D}</defs>{f()}</svg>')
            Image.open(io.BytesIO(pg.screenshot(omit_background=True))).save(os.path.join(SALIDA, n + ".png"), optimize=True); pg.close()
        b.close()

if __name__ == "__main__":
    main()

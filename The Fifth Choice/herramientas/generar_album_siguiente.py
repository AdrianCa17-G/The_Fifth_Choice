#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generar_album_siguiente.py — La página siguiente del álbum de los cumpleaños: la del 15 de abril (Cap. 2, Mov. 21).

Reutiliza el libro de generar_album_cumple.py sin las cinco fotos y añade la lista de regalos y el dibujo a ceras.
Saca album_cumple_siguiente.webp. Sin letras: las escribe Ren'Py. El hueco es album_cumple_hueco.png, en su sitio.

Uso:  python generar_album_siguiente.py <carpeta de salida>      (al lado de generar_album_cumple.py)
"""
import io, os, re, sys
from PIL import Image
from playwright.sync_api import sync_playwright
import generar_album_cumple as G

SALIDA = sys.argv[1] if len(sys.argv) > 1 else "."
GRIS = "#8E86A0"

def base():
    """El libro abierto, sin las estampas ni los recuerdos de cada hermana."""
    guarda = {k: getattr(G, k) for k in ("FOTOS", "luna", "casco", "fresa", "mariposa", "trebol", "pastel", "sol", "corazon")}
    nada = lambda *a: ""
    for k in guarda: setattr(G, k, nada)
    G.FOTOS = []
    G.corazon = lambda x, y, r, z, c, extra="": "" if extra else guarda["corazon"](x, y, r, z, c)
    zonas = G.confeti
    G.confeti = lambda n, zona, evita=(): zonas(70, zona, [(130, 90, 890, 1060), (1120, 180, 1680, 860), (900, 0, 1020, 1080)])
    o = G.libro()
    for k, v in guarda.items(): setattr(G, k, v)
    G.confeti = zonas
    return re.sub(r'<g transform="[^"]*" ><path d="M0 0H26L0 32H26"[^>]*/></g>', "", o)

def hoja():
    """La hoja de cuaderno de la lista de regalos, con cinco renglones y una flor por hermana."""
    dientes = "".join(f"L{x} {112 + (7 if i % 2 else -3)}" for i, x in enumerate(range(172, 866, 17)))
    o = f'<path d="M156 112{dientes}L866 812H156z" fill="#FFFDF6"/>'
    o += "".join(f'<path d="M156 {y}H866" stroke="#A9C8DE" stroke-width="2"/>' for y in range(228, 800, 46))
    o += '<path d="M214 112V812" stroke="#F0A0A0" stroke-width="2.5"/>'
    o = f'<g transform="rotate(0)" filter="url(#s1)">{o}</g>'
    for i, c in enumerate([G.ROSA, G.MORADO, G.AZUL, G.VERDE, G.ROJO]): o += G.flor(190, 300 + 92 * i, i * 20, .55, c)
    return o

def monigotes():
    """Los siete de la mano, a ceras. El del medio es él: solo un mechón, sin cara."""
    o = ""
    fila = [(G.ROSA, 1), (G.MORADO, 1), (G.AZUL, 1), (GRIS, 1.08), (G.VERDE, 1), (G.ROJO, 1), ("#E0A03C", .68)]
    x = 300
    for i, (c, z) in enumerate(fila):
        suelo = 1042
        alto = 150 * z
        cara = "" if c == GRIS else f'<path d="M-9 -4v1M9 -4v1M-9 8q9 9 18 0" stroke-width="5"/>'
        pelo = '<path d="M-6 -26l-8 -16M4 -26l8 -18"/>' if c == GRIS else ""
        o += f'<g transform="translate({x} {suelo - alto}) scale({z})" fill="none" stroke="{c}" stroke-width="8" stroke-linecap="round"><circle r="25"/>{cara}{pelo}<path d="M0 25V92M0 92l-17 52M0 92l17 52"/></g>'
        if i < len(fila) - 1:
            y1, y2 = suelo - alto + 48 * z, suelo - 150 * fila[i + 1][1] + 48 * fila[i + 1][1]
            o += f'<path d="M{x} {y1}L{x + 42} {(y1 + y2) / 2 + 18}L{x + 84} {y2}" stroke="{c}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        x += 84
    return f'<g filter="url(#cera)" opacity=".95">{o}</g>'

def huevo(x, y, giro, z):
    """El huevo frito que cenó solo el 15 de abril."""
    s = '<path d="M-44 6C-52-22-26-26-18-36C-4-50 20-42 30-30C50-26 54-4 44 10C42 32 18 30 6 38C-14 46-40 32-44 6z"/>'
    return G.pegatina(x, y, giro, z, s, f'<g fill="#FFFDF4" stroke="#E9DCC0" stroke-width="2">{s}</g><circle cx="2" cy="-2" r="17" fill="#FFB938"/><path d="M-6-10q5-6 11-4" stroke="#FFE3A0" stroke-width="4" fill="none" stroke-linecap="round"/>')

def lapiz(x, y, giro, z):
    s = '<path d="M-60-9H38L60 0L38 9H-60z"/>'
    return G.pegatina(x, y, giro, z, s, '<path d="M-60-9H-46V9H-60z" fill="#F28B9B"/><path d="M-46-9H-38V9H-46z" fill="#B9C6CE"/><path d="M-38-9H38V9H-38z" fill="#FFC94D"/><path d="M38-9L60 0L38 9z" fill="#F7DFB8"/><path d="M52-3.300L60 0L52 3.300z" fill="#4A3A2E"/>')

def pagina():
    o = base() + hoja() + monigotes()
    o += huevo(1112, 300, -12, .95) + lapiz(1690, 320, 38, .95)
    for x, y, r, c in ((1128, 430, -14, G.ROSA), (1672, 620, 16, G.AZUL), (1150, 700, 10, G.VERDE)): o += G.corazon(x, y, r, .5, c, 'filter="url(#cera)"')
    return o

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get("CHROMIUM") or None)
    pg = b.new_page(viewport={"width": G.W, "height": G.H})
    pg.set_content(f'<style>*{{margin:0}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{G.W}" height="{G.H}" viewBox="0 0 {G.W} {G.H}"><defs>{G.DEFS}</defs>{pagina()}</svg>')
    Image.open(io.BytesIO(pg.screenshot())).convert("RGB").save(os.path.join(SALIDA, "album_cumple_siguiente.webp"), quality=90, method=6)
    b.close()

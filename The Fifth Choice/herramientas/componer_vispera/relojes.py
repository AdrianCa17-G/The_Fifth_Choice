#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
relojes.py - Recortes del reloj de bg_sala a otras horas (images/bg/sala_reloj_*.webp).

Parte de game/images/bg/sala.webp: no necesita los renders. Borra las agujas de las 8:54 y
dibuja las nuevas con las mismas medidas que 1_sala.py. El recorte se pone en RECORTE
(lo usa 03_cap2_vispera.rpy).
Requisitos: pip install numpy pillow
Uso: python relojes.py
"""
import math, os
import numpy as np
from PIL import Image, ImageDraw

BG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "game", "images", "bg")
CX, CY, R, K = 939, 287, 40, 4
RECORTE = (CX - R, CY - R)
COLOR = (70, 48, 38, 255)


def agujas(d, h, m, extra=0, color=COLOR):
    for ang, largo, ancho in ((m * 6, 29, 2.6), ((h + m / 60) * 30, 19, 3.6)):
        a = math.radians(ang - 90)
        largo = largo + extra
        d.line([(R * K, R * K), ((R + largo * math.cos(a)) * K, (R + largo * math.sin(a)) * K)],
               fill=color, width=int((ancho + extra * 2) * K))
    r = 3 + extra
    d.ellipse([((R - r) * K,) * 2, ((R + r) * K,) * 2], fill=color)


cara = Image.open(os.path.join(BG, "sala.webp")).convert("RGB").crop((CX - R, CY - R, CX + R, CY + R))
mascara = Image.new("L", (2 * R * K, 2 * R * K), 0)
agujas(ImageDraw.Draw(mascara), 8, 54, 1.5, 255)
mascara = np.asarray(mascara.resize((2 * R, 2 * R), Image.LANCZOS)) > 10
# la cara es lisa: el hueco de las agujas se rellena con la media de sus vecinos
pix = np.asarray(cara).astype(float)
pix[mascara] = pix[~mascara].mean(axis=0)
for _ in range(600):
    media = sum(np.roll(pix, d, eje) for d in (1, -1) for eje in (0, 1)) / 4
    pix[mascara] = media[mascara]
limpia = Image.fromarray(pix.round().astype(np.uint8))

for h, m in ((6, 55), (9, 35), (9, 55)):
    capa = Image.new("RGBA", (2 * R * K, 2 * R * K), (0, 0, 0, 0))
    agujas(ImageDraw.Draw(capa), h, m)
    capa = capa.resize((2 * R, 2 * R), Image.LANCZOS)
    reloj = limpia.copy()
    reloj.paste(capa, (0, 0), capa)
    reloj.save(os.path.join(BG, "sala_reloj_%d%02d.webp" % (h, m)), lossless=True)

#!/usr/bin/env python3
"""
normalizar_estirado.py — normalizar_sprite.py + estirado/encogido SOLO VERTICAL del
cuerpo por debajo de una fila, en un único remuestreo desde el original
(decisión A03: la cabeza nunca se toca; el cuerpo se alinea con la `neutral`).

Usa las funciones de normalizar_sprite.py (mismo recorte de fondo, mismos huecos,
mismo escalado premultiplicado), así que con --factor 1 da exactamente lo mismo.

Uso (desde herramientas/):
  python normalizar_estirado.py entrada.png salida.png --eje X [--ojos x1,y1,x2,y2]
         [--ipd PX] [--extra-arriba N] --corte Y --factor F

  --corte Y   fila del lienzo FINAL (ya con --extra-arriba) a partir de la cual se
              estira; por encima, todo queda idéntico a normalizar_sprite.py.
  --factor F  <1 encoge el cuerpo, >1 lo estira.
"""
import argparse
import importlib.util
import os
import sys

import numpy as np
from PIL import Image

aqui = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("ns", os.path.join(aqui, "normalizar_sprite.py"))
ns = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ns)

p = argparse.ArgumentParser()
p.add_argument("entrada")
p.add_argument("salida")
p.add_argument("--ojos")
p.add_argument("--eje", type=float, required=True)
p.add_argument("--ipd", type=float, default=ns.TARGET_IPD)
p.add_argument("--extra-arriba", type=int, default=0)
p.add_argument("--corte", type=int, required=True)
p.add_argument("--factor", type=float, required=True)
p.add_argument("--sin-huecos", action="store_true")
a = p.parse_args()

img = Image.open(a.entrada).convert("RGBA")
arr0 = np.array(img)
if (arr0[..., 3] < 250).mean() > 0.05:
    rgba = arr0
else:
    rgb, alpha, labeled, border = ns.remove_background(img)
    if not a.sin_huecos:
        alpha = ns.remove_enclosed_holes(rgb, alpha, labeled, border)
    rgba = np.dstack([rgb, alpha])

if a.ojos:
    v = [float(t) for t in a.ojos.split(",")]
    p1, p2 = (v[0], v[1]), (v[2], v[3])
else:
    p1, p2 = ns.detect_eyes(rgba)
ipd_raw = float(np.hypot(p2[0] - p1[0], p2[1] - p1[1]))
s = a.ipd / ipd_raw
eye_y = (p1[1] + p2[1]) / 2.0

H = ns.CANVAS_H + a.extra_arriba
W = ns.CANVAS_W
eye_row = ns.EYE_ROW + a.extra_arriba
off_x = round(W / 2 - a.eje * s)
off_y = round(eye_row - eye_y * s)

h, w = rgba.shape[:2]
nw = max(1, round(w * s))
arriba = ns.resize_premultiplied(rgba, (nw, max(1, round(h * s))))
abajo = ns.resize_premultiplied(rgba, (nw, max(1, round(h * s * a.factor))))

y_src_cut = (a.corte - off_y) / s
y_corte_abajo = round(y_src_cut * s * a.factor)

lienzo = np.zeros((H, W, 4), dtype=np.uint8)

def pegar(src, dst_y0, src_y0, filas):
    sx0 = max(0, -off_x); dx0 = max(0, off_x)
    cw = min(src.shape[1] - sx0, W - dx0)
    for k in range(filas):
        sy = src_y0 + k; dy = dst_y0 + k
        if 0 <= sy < src.shape[0] and 0 <= dy < H:
            lienzo[dy, dx0:dx0 + cw] = src[sy, sx0:sx0 + cw]

pegar(arriba, max(0, off_y), max(0, -off_y), a.corte - max(0, off_y))
pegar(abajo, a.corte, y_corte_abajo, H - a.corte)

lienzo = ns.extend_bottom_if_cropped(lienzo)
Image.fromarray(lienzo, "RGBA").save(a.salida)
print(f"IPD {ipd_raw:.1f} -> escala {s:.3f}; cuerpo x{a.factor:.3f} desde y={a.corte}")
if lienzo[0, :, 3].max() > 0:
    print("AVISO: contenido en la fila 0. Sube --extra-arriba.", file=sys.stderr)

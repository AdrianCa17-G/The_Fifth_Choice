#!/usr/bin/env python3
"""
recortar_icono.py — Recorta un objeto sobre fondo verde liso a un icono 512×512
RGBA: alfa suave por exceso de verde, sin reflejo verde en el filo, solo el
objeto principal (con sus huecos transparentes), centrado y con el lado mayor a
480 px. Lo usan A13a y A26.

Uso: python recortar_icono.py entrada.png salida.png
"""
import sys

import numpy as np
from PIL import Image
from scipy import ndimage

from normalizar_extra import resize_premultiplied

LIENZO, LADO = 512, 480


def recortar(rgb):
    rgb = rgb.astype(np.float32)
    exceso = rgb[..., 1] - np.maximum(rgb[..., 0], rgb[..., 2])
    borde = np.concatenate([rgb[:4].reshape(-1, 3), rgb[-4:].reshape(-1, 3),
                            rgb[:, :4].reshape(-1, 3), rgb[:, -4:].reshape(-1, 3)])
    fondo = np.median(borde, axis=0)
    e_fondo = fondo[1] - max(fondo[0], fondo[2])
    if e_fondo < 40:
        sys.exit(f"El borde no es verde liso (exceso {e_fondo:.0f}).")
    alfa = np.clip((0.85 * e_fondo - exceso) / (0.70 * e_fondo), 0, 1)

    # solo el objeto principal, con su borde suave
    lab, n = ndimage.label(alfa > 0.5)
    mayor = 1 + np.argmax(ndimage.sum_labels(np.ones_like(alfa), lab, range(1, n + 1)))
    alfa[~ndimage.binary_dilation(lab == mayor, iterations=2)] = 0

    # quita el verde mezclado en el filo
    a = np.maximum(alfa, 0.05)[..., None]
    limpio = np.clip((rgb - (1 - a) * fondo) / a, 0, 255)
    filo = ndimage.binary_dilation(alfa < 0.98, iterations=3)
    limpio[..., 1] = np.where(filo, np.minimum(limpio[..., 1], np.maximum(limpio[..., 0], limpio[..., 2])),
                              limpio[..., 1])
    return np.dstack([limpio, alfa * 255]).astype(np.uint8)


def encajar(rgba):
    ys, xs = np.nonzero(rgba[..., 3] > 8)
    obj = rgba[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    h, w = obj.shape[:2]
    k = LADO / max(w, h)
    obj = resize_premultiplied(obj, (round(w * k), round(h * k)))
    lienzo = np.zeros((LIENZO, LIENZO, 4), np.uint8)
    h, w = obj.shape[:2]
    y, x = (LIENZO - h) // 2, (LIENZO - w) // 2
    lienzo[y:y + h, x:x + w] = obj
    return lienzo


if __name__ == "__main__":
    entrada, salida = sys.argv[1:3]
    icono = encajar(recortar(np.array(Image.open(entrada).convert("RGB"))))
    Image.fromarray(icono).save(salida)
    print(f"Guardado: {salida}")

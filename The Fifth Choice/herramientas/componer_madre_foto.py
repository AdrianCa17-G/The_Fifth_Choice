#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
componer_madre_foto.py - Compone cg_madre_foto a 1920x1080 con tres piezas:
  1. fondo de la sala de tatami (1280x720)
  2. Rena sola sobre gris liso (1280x720)
  3. las cinco ninas, ya editadas en ChatGPT (1672x941)

Requisitos: pip install opencv-python numpy
Uso: python componer_madre_foto.py fondo.png rena.png ninas.png salida.png
"""
import sys
import cv2
import numpy as np

W, H = 1920, 1080

# --- Posiciones, medidas en la maqueta (en pixeles de 1920x1080) -------------
NINAS_ANCHO = 1536          # ancho del render completo de las ninas
NINAS_X, NINAS_Y = 207, 207
RENA_ESCALA = 0.99
RENA_X, RENA_Y = 343, 45
# --- Color -------------------------------------------------------------------
SAT_FONDO = 0.56            # el fondo original mide 175 de saturacion media
TINTE = np.float32([0.965, 0.995, 1.02])   # BGR, calido de foto antigua


def mayor(m):
    n, l, st, _ = cv2.connectedComponentsWithStats(m)
    return np.where(l == 1 + st[1:, 4].argmax(), 255, 0).astype(np.uint8)


def tapar_huecos(m, prueba):
    n, l, st, _ = cv2.connectedComponentsWithStats(255 - m)
    for i in range(1, n):
        if prueba(st[i]):
            m[l == i] = 255
    return m


def mascara_ninas(im):
    h, w = im.shape[:2]
    k = w / 1280.0
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(int)
    HH, S, V = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    yy, xx = np.mgrid[:h, :w]
    rosa = ((HH > 165) | (HH < 8)) & (S > 70) & (V > 140) & (yy > 85 * k)
    blanco = (V > 195) & (S < 45) & (yy > 300 * k)
    # luz de la ventana en la pared, entre la 2.a y la 3.a y entre la 3.a y la 4.a
    hueco = (((xx > 520 * k) & (xx < 572 * k)) | ((xx > 738 * k) & (xx < 775 * k))) & (yy < 345 * k)
    mancha = hueco & (HH > 14) & (HH < 45)
    blanco &= ~mancha
    fondo = ((yy < 80 * k) | (yy > 712 * k) | (xx < 30 * k)
             | ((HH > 18) & (HH < 45) & (S > 60) & (V < 200))
             | mancha) & ~rosa
    m = np.full((h, w), cv2.GC_PR_BGD, np.uint8)
    m[rosa | blanco] = cv2.GC_FGD
    m[fondo] = cv2.GC_BGD
    cv2.grabCut(im, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 6,
                cv2.GC_INIT_WITH_MASK)
    m = mayor(((m == 1) | (m == 3)).astype(np.uint8) * 255)
    # ojos y brillos: huecos cerrados a la altura de las caras; motas sueltas
    m = tapar_huecos(m, lambda s: (s[1] > 120 * k and s[1] + s[3] < 330 * k
                                   and s[4] < 4000 * k * k) or s[4] < 60 * k * k)
    # el contorno negro queda fuera de grabCut: se recupera a mano
    # (solo trazos finos; los postes oscuros del cuarto son mas anchos)
    linea = (V < 118).astype(np.uint8) * 255
    linea &= ~cv2.dilate(cv2.morphologyEx(linea, cv2.MORPH_OPEN,
                                          np.ones((5, 5), np.uint8)),
                         np.ones((5, 5), np.uint8)) | cv2.erode(
                             cv2.dilate(m, np.ones((3, 3), np.uint8)),
                             np.ones((3, 3), np.uint8))
    for _ in range(3):
        m = m | (cv2.dilate(m, np.ones((3, 3), np.uint8)) & linea)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    m = tapar_huecos(m, lambda s: s[4] < 60 * k * k)
    # quita el dentado
    return (cv2.GaussianBlur(m, (0, 0), 1.2) > 120).astype(np.uint8) * 255


def recorte_ninas(im):
    """Borde suave, con el color de dentro llevado hacia fuera (sin halo)."""
    m = mascara_ninas(im)
    a = cv2.GaussianBlur(m, (0, 0), 0.9)
    dentro = cv2.erode(m, np.ones((3, 3), np.uint8))
    f = (dentro > 0).astype(np.float32)
    num = cv2.GaussianBlur(im.astype(np.float32) * f[..., None], (0, 0), 1.2)
    den = cv2.GaussianBlur(f, (0, 0), 1.2)[..., None]
    fuera = np.where(den > 1e-3, num / np.maximum(den, 1e-3), im)
    return np.where(m[..., None] > 0, im.astype(np.float32), fuera), a


def recorte_rena(im):
    """Fondo gris conocido: alfa por diferencia y color sin contaminar."""
    I = im.astype(np.float32)
    gris = np.median(im[:, :250].reshape(-1, 3), 0).astype(np.float32)
    d = np.abs(I - gris).max(2)
    m = mayor(cv2.morphologyEx(((d > 22) * 255).astype(np.uint8),
                               cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)))
    # la sombra de la camisa es casi del gris del fondo: se rellena el torso
    m = tapar_huecos(m, lambda s: s[4] < 40 or (s[0] > 470 and s[0] + s[2] < 830
                                                and s[1] > 320))
    centro = cv2.erode(m, np.ones((5, 5), np.uint8)) > 0
    zona = cv2.dilate(m, np.ones((3, 3), np.uint8)) > 0
    a = np.where(centro, 1.0, np.where(zona, np.clip((d - 10) / 55.0, 0, 1), 0.0))
    a = a.astype(np.float32)
    col = (I - (1 - a[..., None]) * gris) / np.maximum(a[..., None], 0.15)
    return np.clip(col, 0, 255), (a * 255).astype(np.uint8)


def colocar(col, a, s, x, y):
    interp = cv2.INTER_AREA if s < 1 else cv2.INTER_LANCZOS4
    col = cv2.resize(col, None, fx=s, fy=s, interpolation=interp)
    a = cv2.resize(a, None, fx=s, fy=s, interpolation=interp)
    M = np.float32([[1, 0, x], [0, 1, y]])
    C = cv2.warpAffine(col, M, (W, H), borderMode=cv2.BORDER_REPLICATE)
    A = cv2.warpAffine(a, M, (W, H)).astype(np.float32) / 255
    return C, A


def mover(a, dx, dy, sigma):
    b = cv2.warpAffine(a, np.float32([[1, 0, dx], [0, 1, dy]]), (W, H))
    return cv2.GaussianBlur(b, (0, 0), sigma)


def sobre(base, C, A):
    return C * A[..., None] + base * (1 - A[..., None])


def saturar(im, f):
    g = cv2.cvtColor(np.clip(im, 0, 255).astype(np.uint8),
                     cv2.COLOR_BGR2GRAY).astype(np.float32)[..., None]
    return g + (im - g) * f


def main(p_fondo, p_rena, p_ninas, salida):
    fondo, rena, ninas = [cv2.imread(p) for p in (p_fondo, p_rena, p_ninas)]
    b = cv2.resize(fondo, (W, H), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    b = saturar(b, SAT_FONDO)

    Cr, Ar = colocar(*recorte_rena(rena), RENA_ESCALA, RENA_X, RENA_Y)
    Cn, An = colocar(*recorte_ninas(ninas),
                     NINAS_ANCHO / ninas.shape[1], NINAS_X, NINAS_Y)

    # Sombras: la luz entra por la izquierda
    pared = np.zeros((H, W), np.float32); pared[:835] = 1
    pared = cv2.GaussianBlur(pared, (0, 0), 6)
    b *= 1 - 0.30 * (mover(np.maximum(Ar, An), 34, 12, 26) * pared)[..., None]
    suelo = 1 - pared
    b *= 1 - 0.55 * (mover(An, 22, 10, 9) * suelo)[..., None]
    b *= 1 - 0.30 * (mover(An, 60, 14, 28) * suelo)[..., None]

    # Rena: detras, algo menos de luz abajo, y la sombra de las ninas encima
    Cr = Cr * (1 - 0.34 * mover(An, 8, -6, 16)[..., None])
    b = sobre(b, Cr, Ar)

    # Ninas
    b = sobre(b, Cn, An)

    # Luz calida de la ventana sobre las figuras: mas a la izquierda
    fig = np.maximum(Ar, An)
    xx = np.linspace(1, 0, W, dtype=np.float32)[None, :, None]
    luz = 1 + fig[..., None] * (np.float32([-0.07, 0.00, 0.03]) * xx
                                + np.float32([-0.08, -0.07, -0.06]) * (1 - xx))
    b = b * luz * TINTE
    # Foto antigua: negros un poco levantados y blancos crema
    b = 10 + b * (246 - 10) / 255.0
    out = np.clip(b, 0, 255).astype(np.uint8)
    cv2.imwrite(salida, out)

    mx = out.max(2).astype(np.float32); mn = out.min(2).astype(np.float32)
    print("saturacion media:", round(float(((mx - mn) / np.maximum(mx, 1) * 255).mean()), 1))


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    main(*sys.argv[1:])

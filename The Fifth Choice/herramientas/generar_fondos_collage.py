#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generar_fondos_collage.py — Fondos del collage de pensamientos (beat casa).

Cada hermana tiene un muro de pétalos de su color (a la manera del arte de las
cinco con pétalos de colores) y, repartidos por encima, su motivo: destello
(Ichika), mariposa (Nino), ecualizador (Miku), trébol (Yotsuba) y estrella
(Itsuki). Los pétalos que caen en el juego los pone Ren'Py encima.

Uso (desde la carpeta herramientas/):  python generar_fondos_collage.py [album]
Salida: ../game/ui/collage_fondo_<hermana>.webp  (1920x1080)
Con «album», solo los de la víspera del Cap. 2 (U13), un mundo por hermana:
../game/ui/album/collage_<hermana>.webp
Requiere: generar_ui.py en la misma carpeta, y pillow.
"""
import math
import os
import random
import sys

from PIL import Image, ImageDraw, ImageFilter

from generar_ui import (
    SALIDA, COLORES_HERMANAS,
    motivo_destello, motivo_mariposa, motivo_ecualizador,
    motivo_trebol, motivo_estrella5,
)

ANCHO, ALTO = 1920, 1080

## --- Ajustes ---------------------------------------------------------------
N_PETALOS = 1000                    # más = muro más tupido
ALTOS_PETALO = [70, 95, 125, 160, 200]   # tamaños posibles (alto en px)
N_MOTIVOS = 26                      # motivos de la hermana repartidos
DISTANCIA_MOTIVOS = 200             # separación mínima entre motivos
ALFA_MOTIVO = 160                   # 0-255, opacidad del motivo (blanco)
OSCURECER = 0.10                    # velo negro general (0 = nada)
CALIDAD = 90                        # calidad WebP

HERMANAS = [
    ("ichika", motivo_destello),
    ("nino", motivo_mariposa),
    ("miku", motivo_ecualizador),
    ("yotsuba", motivo_trebol),
    ("itsuki", motivo_estrella5),
]


def mezclar(color, objetivo, t):
    """Mezcla dos colores RGB. t=0 devuelve color, t=1 devuelve objetivo."""
    r = []
    for i in range(3):
        r.append(int(color[i] + (objetivo[i] - color[i]) * t))
    return tuple(r)


def forma_petalo(alto, ss=4):
    """Pétalo de sakura con muesca, blanco sobre transparente, de `alto` px.
    Es la misma geometría de petalo() en generar_ui.py, pero dibujada al
    tamaño pedido para que no se vea borroso al ampliarla."""
    s = ss * alto / 76.0            # el original mide 76 px de alto (y 4 a 80)
    lado = int(160 * s)
    g = Image.new("RGBA", (lado, lado), (0, 0, 0, 0))
    d = ImageDraw.Draw(g)
    blanco = (255, 255, 255, 255)
    d.ellipse(((80 - 26) * s, (30 - 26) * s, (80 + 26) * s, (30 + 26) * s), fill=blanco)
    d.polygon([(80 * s, 80 * s), (56 * s, 36 * s), (104 * s, 36 * s)], fill=blanco)
    d.polygon([(70 * s, 0), (90 * s, 0), (80 * s, 17 * s)], fill=(0, 0, 0, 0))
    g = g.crop(g.getbbox())
    return g.resize((max(1, g.width // ss), max(1, g.height // ss)), Image.LANCZOS)


def sello_motivo(motivo, r, angulo, ss=4):
    """Un motivo blanco de radio r, girado `angulo` grados, sobre transparente."""
    lado = int(r * 3)
    g = Image.new("RGBA", (lado * ss, lado * ss), (0, 0, 0, 0))
    d = ImageDraw.Draw(g)
    motivo(d, lado * ss / 2.0, lado * ss / 2.0, r * ss, (255, 255, 255, 255))
    g = g.resize((lado, lado), Image.LANCZOS)
    return g.rotate(angulo, resample=Image.BICUBIC)


def pegar(lienzo, forma, rgb, x, y, alfa=255):
    """Pega `forma` (blanca con alfa) teñida de `rgb` en (x, y). Admite
    coordenadas negativas o fuera del lienzo."""
    mascara = forma.getchannel("A")
    if alfa < 255:
        mascara = mascara.point(lambda v: v * alfa // 255)
    solido = Image.new("RGB", forma.size, rgb)
    lienzo.paste(solido, (x, y), mascara)


def fondo(color, motivo, semilla):
    azar = random.Random(semilla)
    base = mezclar(color, (0, 0, 0), 0.45)
    lienzo = Image.new("RGB", (ANCHO, ALTO), base)

    ## Una forma por tamaño, y se gira una copia para cada pétalo.
    formas = {}
    for alto in ALTOS_PETALO:
        formas[alto] = forma_petalo(alto)

    ## Muro de pétalos: tonos claros y oscuros del mismo color.
    for i in range(N_PETALOS):
        alto = azar.choice(ALTOS_PETALO)
        if azar.random() < 0.6:
            tono = mezclar(color, (255, 255, 255), azar.uniform(0.0, 0.40))
        else:
            tono = mezclar(color, (0, 0, 0), azar.uniform(0.05, 0.30))
        giro = formas[alto].rotate(azar.uniform(0, 360), resample=Image.BICUBIC, expand=True)
        x = azar.randint(-giro.width // 2, ANCHO - giro.width // 2)
        y = azar.randint(-giro.height // 2, ALTO - giro.height // 2)
        pegar(lienzo, giro, tono, x, y)

    ## Velo oscuro: baja el brillo para que polaroids y sprite destaquen.
    if OSCURECER > 0:
        velo = Image.new("RGB", (ANCHO, ALTO), (0, 0, 0))
        lienzo = Image.blend(lienzo, velo, OSCURECER)

    ## Motivos de la hermana, repartidos sin amontonarse.
    puestos = []
    intentos = 0
    while len(puestos) < N_MOTIVOS and intentos < 4000:
        intentos += 1
        cx = azar.randint(40, ANCHO - 40)
        cy = azar.randint(40, ALTO - 40)
        lejos = True
        for (px, py) in puestos:
            if (px - cx) ** 2 + (py - cy) ** 2 < DISTANCIA_MOTIVOS ** 2:
                lejos = False
                break
        if not lejos:
            continue
        puestos.append((cx, cy))
        r = azar.randint(30, 52)
        sello = sello_motivo(motivo, r, azar.uniform(-25, 25))
        pegar(lienzo, sello, (255, 255, 255), cx - sello.width // 2, cy - sello.height // 2, ALFA_MOTIVO)

    ## Un toque de desenfoque para que no compita con los polaroids.
    return lienzo.filter(ImageFilter.GaussianBlur(1.2))


## ===========================================================================
## Cap. 2 · Las páginas de la víspera (U13). Se dibujan al doble y se reducen.
## ===========================================================================
Z = 2
CLARO, OSCURO, CREMA, ORO = (255, 255, 255), (0, 0, 0), (255, 250, 240), (255, 222, 140)


def capa(rgb=(0, 0, 0)):
    """Capa vacía. rgb = el color de la luz si se va a desenfocar (si no, sale un halo negro)."""
    g = Image.new("RGBA", (ANCHO * Z, ALTO * Z), rgb + (0,))
    return g, ImageDraw.Draw(g)


def caja(x0, y0, x1, y1):
    return (x0 * Z, y0 * Z, x1 * Z, y1 * Z)


def disco(x, y, r):
    return caja(x - r, y - r, x + r, y + r)


def pts(*xy):
    return [(x * Z, y * Z) for x, y in xy]


def esparcir(img, motivo, azar, n, rmin, rmax, rgb, alfa, distancia):
    """n motivos repartidos sin amontonarse."""
    puestos = []
    for _ in range(4000):
        if len(puestos) == n:
            break
        x, y = azar.randint(20, ANCHO - 20), azar.randint(20, ALTO - 20)
        if any((px - x) ** 2 + (py - y) ** 2 < distancia ** 2 for px, py in puestos):
            continue
        puestos.append((x, y))
        m = sello_motivo(motivo, azar.randint(rmin, rmax) * Z, azar.uniform(-25, 25), 2)
        pegar(img, m, rgb, x * Z - m.width // 2, y * Z - m.height // 2, alfa)


def pagina_ichika(c, azar):
    """El escenario: telón, bombillas y el foco sobre ella."""
    img = Image.new("RGB", (ANCHO * Z, ALTO * Z), mezclar(c, OSCURO, 0.10))
    g, d = capa()
    for k in range(0, 36, 2):                                   # rayos desde el foco
        a, b = math.pi * k / 36, math.pi * (k + 1) / 36
        d.polygon(pts((960, -60), (960 + 2400 * math.cos(a), -60 + 2400 * math.sin(a)),
                      (960 + 2400 * math.cos(b), -60 + 2400 * math.sin(b))), fill=mezclar(c, CLARO, 0.35) + (255,))
    img.paste(g, (0, 0), g)
    g, d = capa(CREMA)
    d.polygon(pts((900, -20), (1020, -20), (1420, 1000), (500, 1000)), fill=CREMA + (120,))
    d.ellipse(caja(500, 900, 1420, 1075), fill=CREMA + (150,))
    g = g.filter(ImageFilter.GaussianBlur(14 * Z))
    img.paste(g, (0, 0), g)
    esparcir(img, motivo_destello, azar, 34, 14, 40, CLARO, 220, 190)
    g, d = capa()
    telon = mezclar(c, (120, 20, 50), 0.62)
    for lado in (0, 1):                                         # telón a los lados
        for k in range(4):
            x = k * 34 if not lado else ANCHO - (k + 1) * 34
            d.polygon(pts((x, 0), (x + 34, 0), (x + 34, ALTO), (x, ALTO)),
                      fill=mezclar(telon, CLARO if k % 2 else OSCURO, 0.12) + (255,))
    for k in range(13):                                         # bambalina
        x = k * 160 - 80
        d.pieslice(caja(x, -80, x + 160, 74), 0, 180, fill=mezclar(telon, OSCURO, 0.10 * (k % 2)) + (255,))
        d.arc(caja(x, -80, x + 160, 74), 0, 180, fill=ORO + (255,), width=5 * Z)
        d.ellipse(disco(x, 6, 11), fill=ORO + (255,))
    img.paste(g, (0, 0), g)
    return img


def pagina_nino(c, azar):
    """El mantel de su cocina: cuadros vichy, puntilla y mariposas."""
    img = Image.new("RGB", (ANCHO * Z, ALTO * Z), mezclar(c, CLARO, 0.72))
    lado = 60
    for vertical in (0, 1):
        g, d = capa()
        for k in range(0, ANCHO // lado + 1, 2):
            zona = (k * lado, 0, (k + 1) * lado, ALTO) if vertical else (0, k * lado, ANCHO, (k + 1) * lado)
            d.rectangle(caja(*zona), fill=mezclar(c, (120, 60, 150), 0.25) + (125,))
        img.paste(g, (0, 0), g)
    esparcir(img, motivo_mariposa, azar, 26, 24, 50, CLARO, 235, 210)
    g, d = capa()                                               # puntilla
    for borde in ((0, 1), (ALTO, -1)):
        y, s = borde
        d.rectangle(caja(0, min(y, y + s * 26), ANCHO, max(y, y + s * 26)), fill=CREMA + (255,))
        for k in range(ANCHO // 48 + 1):
            x = k * 48 + 24
            d.ellipse(disco(x, y + s * 26, 25), fill=CREMA + (255,))
            d.ellipse(disco(x, y + s * 32, 8), fill=mezclar(c, OSCURO, 0.12) + (255,))
            d.ellipse(disco(x - 24, y + s * 12, 4), fill=mezclar(c, OSCURO, 0.12) + (255,))
    img.paste(g, (0, 0), g)
    return img


def pagina_miku(c, azar):
    """Las olas de un biombo antiguo y, abajo, su música."""
    img = Image.new("RGB", (ANCHO * Z, ALTO * Z), mezclar(c, OSCURO, 0.25))
    d = ImageDraw.Draw(img)
    r = 80
    for fila in range(ALTO * 2 // r + 3):                       # seigaiha
        for k in range(-1, ANCHO // (2 * r) + 2):
            x = k * 2 * r + (r if fila % 2 else 0)
            y = fila * r // 2
            for j, t in enumerate((0.55, 0.0, 0.35, 0.0, 0.18)):
                tono = mezclar(c, CLARO, t) if t else mezclar(c, OSCURO, 0.22)
                d.ellipse(disco(x, y + r // 2, r - j * 16), fill=tono)
    img = Image.blend(img, Image.new("RGB", img.size, mezclar(c, OSCURO, 0.15)), 0.25)
    g, d = capa()
    for y, x0, x1 in ((95, -60, 700), (150, 180, 1050), (715, 980, 2000), (768, 560, 1560)):   # nubes de oro
        d.rounded_rectangle(caja(x0, y - 26, x1, y + 26), radius=26 * Z, fill=ORO + (255,))
    for k in range(ANCHO // 40 + 1):                            # ecualizador
        alto = 60 + 150 * abs(math.sin(k * 0.55) * math.cos(k * 0.21)) + azar.randint(0, 40)
        d.rounded_rectangle(caja(k * 40 + 6, ALTO - alto, k * 40 + 34, ALTO + 40), radius=14 * Z,
                            fill=mezclar(c, CLARO, 0.75) + (235,))
    img.paste(g, (0, 0), g)
    return img


def pagina_yotsuba(c, azar):
    """El parque: la rueda, banderines, colinas y confeti."""
    img = Image.new("RGB", (ANCHO * Z, ALTO * Z), mezclar(c, CLARO, 0.45))
    g, d = capa()
    blanco = CLARO + (215,)
    cx, cy, r = 940, 560, 430                                   # rueda de la fortuna
    d.line(pts((cx, cy), (cx - 230, ALTO)), fill=blanco, width=16 * Z)
    d.line(pts((cx, cy), (cx + 230, ALTO)), fill=blanco, width=16 * Z)
    for radio, grosor in ((r, 14), (r - 44, 7)):
        d.ellipse(disco(cx, cy, radio), outline=blanco, width=grosor * Z)
    for k in range(12):
        a = math.pi * k / 6
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        d.line(pts((cx, cy), (x, y)), fill=blanco, width=6 * Z)
        d.rounded_rectangle(caja(x - 36, y - 10, x + 36, y + 52), radius=16 * Z,
                            fill=((255, 214, 90) if k % 2 else mezclar(c, OSCURO, 0.18)) + (255,))
    img.paste(g, (0, 0), g)
    colores = [(255, 214, 90), (255, 150, 90), CLARO, mezclar(c, OSCURO, 0.25)]
    g, d = capa()
    for _ in range(150):                                        # confeti
        x, y, a = azar.randint(0, ANCHO), azar.randint(0, ALTO), azar.uniform(0, math.pi)
        dx, dy = 13 * math.cos(a), 13 * math.sin(a)
        d.line(pts((x - dx, y - dy), (x + dx, y + dy)), fill=azar.choice(colores) + (235,), width=9 * Z)
    d.ellipse(caja(-300, 900, 1100, 1500), fill=mezclar(c, OSCURO, 0.12) + (255,))
    d.ellipse(caja(800, 930, 2300, 1500), fill=mezclar(c, OSCURO, 0.24) + (255,))
    ## banderines: dos guirnaldas que cuelgan
    for x0, x1 in ((-40, 960), (960, 1960)):
        for k in range(10):
            u = (k + 0.5) / 10.0
            x, y = x0 + (x1 - x0) * u, 90 * 4 * u * (1 - u)
            d.polygon(pts((x - 40, y), (x + 40, y), (x, y + 78)), fill=colores[k % 4] + (255,))
    img.paste(g, (0, 0), g)
    esparcir(img, motivo_trebol, azar, 22, 18, 40, CLARO, 230, 230)
    return img


def pagina_itsuki(c, azar):
    """Los puestos de noche: toldo a rayas, farolillos y estrellas."""
    img = Image.new("RGB", (ANCHO * Z, ALTO * Z))
    d = ImageDraw.Draw(img)
    noche, brasa = mezclar(c, (40, 8, 30), 0.72), mezclar(c, (255, 170, 80), 0.35)
    for y in range(ALTO * Z):
        d.line((0, y, ANCHO * Z, y), fill=mezclar(noche, brasa, (y / float(ALTO * Z)) ** 1.5))
    esparcir(img, motivo_estrella5, azar, 40, 9, 26, ORO, 235, 160)
    luz, e = capa((255, 190, 90))
    g, d = capa()
    faroles = [(x, 250 + (70 if k % 2 else 0)) for k, x in enumerate(range(60, ANCHO, 230))]
    faroles += [(x, 730 + (50 if k % 2 else 0)) for k, x in enumerate(range(175, ANCHO, 230))]
    for x, y in faroles:
        e.ellipse(disco(x, y, 105), fill=(255, 190, 90, 110))
        d.line(pts((x, y - 170), (x, y - 50)), fill=(60, 15, 20, 255), width=4 * Z)
        d.ellipse(caja(x - 46, y - 56, x + 46, y + 56), fill=mezclar(c, (255, 120, 60), 0.35) + (255,))
        d.ellipse(caja(x - 26, y - 56, x + 26, y + 56), fill=(255, 205, 120, 255))
        for t in (-30, 0, 30):
            d.line(pts((x - 42, y + t), (x + 42, y + t)), fill=mezclar(c, OSCURO, 0.25) + (170,), width=3 * Z)
        for t in (-58, 58):
            d.rounded_rectangle(caja(x - 24, y + t - 8, x + 24, y + t + 8), radius=4 * Z, fill=(60, 15, 20, 255))
    luz = luz.filter(ImageFilter.GaussianBlur(26 * Z))
    img.paste(luz, (0, 0), luz)
    img.paste(g, (0, 0), g)
    g, d = capa()
    for k in range(ANCHO // 96 + 1):                            # el toldo del puesto
        tono = (CREMA if k % 2 else mezclar(c, OSCURO, 0.08)) + (255,)
        d.rectangle(caja(k * 96, 0, (k + 1) * 96, 60), fill=tono)
        d.pieslice(caja(k * 96, 16, (k + 1) * 96, 104), 0, 180, fill=tono)
    img.paste(g, (0, 0), g)
    return img


PAGINAS = [pagina_ichika, pagina_nino, pagina_miku, pagina_yotsuba, pagina_itsuki]


def album():
    for k, (nombre, _) in enumerate(HERMANAS):
        img = PAGINAS[k](COLORES_HERMANAS[k], random.Random(500 + k)).resize((ANCHO, ALTO), Image.LANCZOS)
        ruta = os.path.join(SALIDA, "album", "collage_" + nombre + ".webp")
        img.save(ruta, "WEBP", quality=CALIDAD, method=6)
        print("Guardado:", ruta, round(os.path.getsize(ruta) / 1024), "KB")


if __name__ == "__main__":
    if sys.argv[1:] == ["album"]:
        album()
        sys.exit()
    os.makedirs(SALIDA, exist_ok=True)
    for k in range(len(HERMANAS)):
        nombre, motivo = HERMANAS[k]
        img = fondo(COLORES_HERMANAS[k], motivo, 100 + k)
        ruta = os.path.join(SALIDA, "collage_fondo_" + nombre + ".webp")
        img.save(ruta, "WEBP", quality=CALIDAD, method=6)
        print("Guardado:", ruta, round(os.path.getsize(ruta) / 1024), "KB")

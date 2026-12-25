#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generar_ui.py — Genera los PNG de la interfaz en game/ui/.
Uso (desde la carpeta herramientas/):  python generar_ui.py [cap1|album|mapa]
  cap1   el estilo duro del Cap. 1, en game/ui/
  album  el «Álbum de primavera» del Cap. 2, en game/ui/album/ (incluye mapa)
  mapa   solo las piezas del mapa del hub del Cap. 2 (U04a), en game/ui/album/
  (sin argumento, los dos)
Requiere: pip install pillow
"""
import os
import sys
import math
import random
from PIL import Image, ImageDraw, ImageChops, ImageOps, ImageFilter

from PIL import ImageFont

RUTA_FUENTE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "game", "fonts", "MPLUSRounded1c-Bold.ttf")
HUD_W, HUD_H = 520, 64
MENU_W, MENU_H = 440, 68

SALIDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "game", "ui")
SS = 4  # supersampling: se dibuja 4 veces más grande y se reduce (bordes suaves)

# Estos dos números tienen que coincidir con screens.rpy
CAJA_W, CAJA_H = 1340, 240

# --- Ajustes de la decoración ---
ALFA_BORDE = 100                       # franjas de los bordes (0-255)
ALFA_RELLENO = 34                      # patrón tenue de fondo (0 lo apaga)
X_ARRIBA_INI = 380                     # la fila de arriba empieza después de la placa
TARJETA_ALTOS = [208, 256, 304, 352]   # tiene que coincidir con 07_ui.rpy
MJ_COLUMNA = (400, 380, 360)           # columna de los minijuegos: ancho, borde arriba, borde abajo (MJ_AREA_X = 440 en 10_minijuegos.rpy)
# Columna del álbum (M02): mismo ancho que MJ_COLUMNA. La polaroid enmarca a la chibi
# general (MJ_CHIBI_X/Y = 180, 1090 en 10_mj_chibi.rpy: ocupa x 49–311, y 588–1074).
MJ_ALBUM_CANTO = 382                   # x del canto de la página; con la sombra llega a ~395
MJ_ALBUM_POLAROID = (34, 600, 312, 464)  # x, y, ancho, alto de la polaroid antes de girarla
MJ_ALBUM_GIRO = 2.0                    # grados de la polaroid (PIL: + = antihorario)
MJ_ALBUM_PEGA = (190, 606)             # centro de la washi que se pega al ganar: MJTR_PEGA_XY en 10_mj_transicion.rpy

os.makedirs(SALIDA, exist_ok=True)


def guardar(img, nombre):
    ruta = os.path.join(SALIDA, nombre)
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    img.save(ruta)
    print("Guardado:", ruta)


def mascara_redondeada(ancho, alto, radio):
    grande = Image.new("L", (ancho * SS, alto * SS), 0)
    d = ImageDraw.Draw(grande)
    d.rounded_rectangle((0, 0, ancho * SS - 1, alto * SS - 1),
                        radius=radio * SS, fill=255)
    return grande.resize((ancho, alto), Image.LANCZOS)


def borde_redondeado(ancho, alto, radio, color, grosor):
    grande = Image.new("RGBA", (ancho * SS, alto * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(grande)
    d.rounded_rectangle((0, 0, ancho * SS - 1, alto * SS - 1),
                        radius=radio * SS, outline=color, width=grosor * SS)
    return grande.resize((ancho, alto), Image.LANCZOS)


def degradado(ancho, alto, arriba, abajo):
    """Degradado vertical RGBA de color 'arriba' a color 'abajo'."""
    img = Image.new("RGBA", (ancho, alto))
    px = img.load()
    for y in range(alto):
        t = y / float(alto - 1)
        color = []
        for k in range(4):
            color.append(int(arriba[k] + (abajo[k] - arriba[k]) * t))
        color = tuple(color)
        for x in range(ancho):
            px[x, y] = color
    return img


def panel(ancho, alto, radio, arriba, abajo, color_borde=None, grosor=2):
    """Rectángulo redondeado con degradado, translúcido, con borde opcional."""
    img = degradado(ancho, alto, arriba, abajo)
    alfa = ImageChops.multiply(img.getchannel("A"),
                               mascara_redondeada(ancho, alto, radio))
    img.putalpha(alfa)
    if color_borde is not None:
        img = Image.alpha_composite(
            img, borde_redondeado(ancho, alto, radio, color_borde, grosor))
    return img


def petalo():
    """Un pétalo de sakura (con muesca) apuntando hacia arriba, en un lienzo
    de 160x160. El CENTRO del lienzo es el centro de la flor: así Ren'Py puede
    rotarlo 72 grados cinco veces y las cinco copias encajan."""
    g = Image.new("RGBA", (160 * SS, 160 * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(g)
    blanco = (255, 255, 255, 255)
    # cabeza redonda del pétalo
    d.ellipse(((80 - 26) * SS, (30 - 26) * SS, (80 + 26) * SS, (30 + 26) * SS),
              fill=blanco)
    # base en punta, hacia el centro de la flor
    d.polygon([(80 * SS, 80 * SS), (56 * SS, 36 * SS), (104 * SS, 36 * SS)],
              fill=blanco)
    # muesca de sakura en la punta
    d.polygon([(70 * SS, 0), (90 * SS, 0), (80 * SS, 17 * SS)],
              fill=(0, 0, 0, 0))
    return g.resize((160, 160), Image.LANCZOS)


def flor(petalo_img, tam):
    base = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    for i in range(5):
        giro = petalo_img.rotate(-72 * i, resample=Image.BICUBIC)
        base = Image.alpha_composite(base, giro)
    return base.resize((tam, tam), Image.LANCZOS)


def libreta():
    """Hoja de libreta: crema, margen rojo y tres agujeros de argolla."""
    img = panel(CAJA_W, CAJA_H, 40, (246, 238, 220, 242), (234, 223, 196, 242),
                (120, 90, 60, 110), 2)

    # margen rojo
    g = Image.new("RGBA", (CAJA_W * SS, CAJA_H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(g)
    d.rectangle((118 * SS, 24 * SS, 121 * SS, (CAJA_H - 24) * SS),
                fill=(205, 85, 85, 210))
    g = g.resize((CAJA_W, CAJA_H), Image.LANCZOS)
    img = Image.alpha_composite(img, g)

    # agujeros: se borran del alfa para que se vea la escena detrás
    agujeros = Image.new("L", (CAJA_W * SS, CAJA_H * SS), 255)
    da = ImageDraw.Draw(agujeros)
    for y in (60, 120, 180):
        da.ellipse(((58 - 13) * SS, (y - 13) * SS, (58 + 13) * SS, (y + 13) * SS),
                   fill=0)
    agujeros = agujeros.resize((CAJA_W, CAJA_H), Image.LANCZOS)
    img.putalpha(ImageChops.multiply(img.getchannel("A"), agujeros))
    return img


BLANCO_SUAVE = (255, 255, 255, 95)


def girar(puntos, ang):
    c = math.cos(ang)
    s = math.sin(ang)
    resultado = []
    for (x, y) in puntos:
        resultado.append((x * c - y * s, x * s + y * c))
    return resultado


def mover(puntos, cx, cy):
    resultado = []
    for (x, y) in puntos:
        resultado.append((cx + x, cy + y))
    return resultado


def motivo_estrella(d, cx, cy, r, color, puntas, interior):
    pts = []
    for k in range(puntas * 2):
        radio = r
        if k % 2 == 1:
            radio = r * interior
        ang = -math.pi / 2 + k * math.pi / puntas
        pts.append((cx + radio * math.cos(ang), cy + radio * math.sin(ang)))
    d.polygon(pts, fill=color)


def motivo_estrella5(d, cx, cy, r, color):
    motivo_estrella(d, cx, cy, r, color, 5, 0.45)


def motivo_destello(d, cx, cy, r, color):
    motivo_estrella(d, cx, cy, r, color, 4, 0.22)


def motivo_mariposa(d, cx, cy, r, color):
    for lado in (-1, 1):
        x0 = cx + lado * 0.55 * r
        y0 = cy - 0.25 * r
        d.ellipse((x0 - 0.55 * r, y0 - 0.5 * r, x0 + 0.55 * r, y0 + 0.5 * r), fill=color)
        x1 = cx + lado * 0.4 * r
        y1 = cy + 0.4 * r
        d.ellipse((x1 - 0.35 * r, y1 - 0.32 * r, x1 + 0.35 * r, y1 + 0.32 * r), fill=color)
    # el cuerpo: un hueco fino que separa las dos alas
    d.line((cx, cy - 0.6 * r, cx, cy + 0.7 * r), fill=(255, 255, 255, 0),
           width=max(2, int(r * 0.12)))


def motivo_trebol(d, cx, cy, r, color):
    hoja = []
    for k in range(40):
        t = 2 * math.pi * k / 40
        x = 16 * math.sin(t) ** 3
        y = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
        hoja.append((x * r / 30.0, (y - 17) * r / 30.0))
    for k in range(4):
        d.polygon(mover(girar(hoja, k * math.pi / 2), cx, cy), fill=color)
    d.line((cx, cy, cx + 0.35 * r, cy + 1.2 * r), fill=color, width=max(2, int(r * 0.12)))


def motivo_ecualizador(d, cx, cy, r, color):
    alturas = [0.5, 0.9, 0.65, 1.0, 0.55]
    ancho = 0.24 * r
    hueco = 0.12 * r
    total = 5 * ancho + 4 * hueco
    x = cx - total / 2
    for h in alturas:
        alto = 1.6 * r * h
        d.rounded_rectangle((x, cy - alto / 2, x + ancho, cy + alto / 2),
                            radius=int(ancho / 2), fill=color)
        x = x + ancho + hueco

def dibujar_fila(d, motivo, azar, x_ini, x_fin, y, paso, rmin, rmax, alfa):
    x = x_ini
    while x < x_fin:
        cx = x + azar.randint(-10, 10)
        cy = y + azar.randint(-4, 4)
        r = azar.randint(rmin, rmax)
        motivo(d, cx * SS, cy * SS, r * SS, (255, 255, 255, alfa))
        x = x + paso


def dibujar_columna(d, motivo, azar, x, y_ini, y_fin, paso, rmin, rmax, alfa):
    y = y_ini
    while y < y_fin:
        cx = x + azar.randint(-3, 3)
        cy = y + azar.randint(-6, 6)
        r = azar.randint(rmin, rmax)
        motivo(d, cx * SS, cy * SS, r * SS, (255, 255, 255, alfa))
        y = y + paso


def dibujar_relleno(d, motivo, azar, x0, y0, x1, y1, paso_x, paso_y, alfa):
    """Cuadrícula escalonada de motivos pequeños y muy tenues."""
    fila = 0
    y = y0
    while y <= y1:
        x = x0
        if fila % 2 == 1:
            x = x0 + paso_x // 2
        while x <= x1:
            r = azar.randint(8, 12)
            cx = x + azar.randint(-6, 6)
            cy = y + azar.randint(-5, 5)
            motivo(d, cx * SS, cy * SS, r * SS, (255, 255, 255, alfa))
            x = x + paso_x
        y = y + paso_y
        fila = fila + 1


def recortar_redondeado(g, ancho, alto, radio):
    img = g.resize((ancho, alto), Image.LANCZOS)
    alfa = ImageChops.multiply(img.getchannel("A"),
                               mascara_redondeada(ancho, alto, radio))
    img.putalpha(alfa)
    return img


def decoracion_caja(motivo, semilla):
    """Decoración de la caja de diálogo: relleno tenue + franjas en los bordes."""
    azar = random.Random(semilla)
    g = Image.new("RGBA", (CAJA_W * SS, CAJA_H * SS), (255, 255, 255, 0))
    d = ImageDraw.Draw(g)

    if ALFA_RELLENO > 0:
        dibujar_relleno(d, motivo, azar, 100, 58, 1120, 200, 96, 52, ALFA_RELLENO)

    dibujar_fila(d, motivo, azar, X_ARRIBA_INI, CAJA_W - 30, 24, 150, 13, 20, ALFA_BORDE)
    dibujar_fila(d, motivo, azar, 90, CAJA_W - 30, CAJA_H - 24, 150, 13, 20, ALFA_BORDE)
    dibujar_columna(d, motivo, azar, 34, 74, CAJA_H - 40, 38, 11, 15, ALFA_BORDE)
    return recortar_redondeado(g, CAJA_W, CAJA_H, 40)


def decoracion_tarjeta(motivo, semilla, alto):
    azar = random.Random(semilla)
    g = Image.new("RGBA", (520 * SS, alto * SS), (255, 255, 255, 0))
    d = ImageDraw.Draw(g)

    if ALFA_RELLENO > 0:
        dibujar_relleno(d, motivo, azar, 50, 62, 470, alto - 62, 80, 50, ALFA_RELLENO)

    dibujar_fila(d, motivo, azar, 56, 500, 24, 110, 11, 16, ALFA_BORDE)
    dibujar_fila(d, motivo, azar, 56, 500, alto - 24, 110, 11, 16, ALFA_BORDE)
    return recortar_redondeado(g, 520, alto, 36)


def boletin_papel():
    """Papel crema plano del boletín (Evento 6). Sin tinte: es papel.
    Se usa como Frame de 9 cortes (12 px) en 12_e6_pantallas.rpy."""
    lado = 64
    img = Image.new("RGBA", (lado, lado), (246, 238, 220, 255))
    img.putalpha(mascara_redondeada(lado, lado, 10))
    return Image.alpha_composite(
        img, borde_redondeado(lado, lado, 10, (205, 192, 168, 255), 1))


def tarjeta_base(alto):
    """Panel NEUTRO (gris). Ren'Py lo tiñe con el tono oscuro de cada hermana."""
    return panel(520, alto, 36, (255, 255, 255, 238), (150, 150, 150, 238),
                 (255, 255, 255, 50), 2)


def marco(alto):
    """Solo el borde, blanco: Ren'Py lo tiñe con el color de la hermana."""
    return borde_redondeado(520, alto, 36, (255, 255, 255, 255), 4)


def halo(alto):
    """Resplandor que sube desde abajo (cálido o frío según la opción)."""
    img = Image.new("RGBA", (520, alto), (255, 255, 255, 0))
    px = img.load()
    for y in range(alto):
        t = y / float(alto - 1)
        a = int(255 * (max(0.0, (t - 0.45) / 0.55) ** 2))
        for x in range(520):
            px[x, y] = (255, 255, 255, a)
    alfa = ImageChops.multiply(img.getchannel("A"), mascara_redondeada(520, alto, 36))
    img.putalpha(alfa)
    return img


# --- Iconos del menú rápido ---------------------------------------------------
ICONO = 68
BLANCO = (255, 255, 255, 255)


def E(x, y):
    return (x * SS, y * SS)


def ER(x0, y0, x1, y1):
    return (x0 * SS, y0 * SS, x1 * SS, y1 * SS)


def nuevo_glifo():
    g = Image.new("RGBA", (ICONO * SS, ICONO * SS), (0, 0, 0, 0))
    return g, ImageDraw.Draw(g)


def fin_glifo(g):
    return g.resize((ICONO, ICONO), Image.LANCZOS)


def icono_base():
    return panel(ICONO, ICONO, 20, (255, 255, 255, 255), (228, 228, 238, 255))


def icono_borde():
    return borde_redondeado(ICONO, ICONO, 20, (255, 255, 255, 255), 3)


def glifo_atras():
    g, d = nuevo_glifo()
    d.polygon([E(14, 34), E(36, 15), E(36, 53)], fill=BLANCO)
    d.rounded_rectangle(ER(31, 28, 54, 40), radius=4 * SS, fill=BLANCO)
    return fin_glifo(g)


def glifo_historial():
    g, d = nuevo_glifo()
    for y in (21, 34, 47):
        d.ellipse(ER(13, y - 3, 19, y + 3), fill=BLANCO)
        d.rounded_rectangle(ER(24, y - 3, 55, y + 3), radius=3 * SS, fill=BLANCO)
    return fin_glifo(g)


def glifo_auto():
    g, d = nuevo_glifo()
    d.polygon([E(22, 16), E(54, 34), E(22, 52)], fill=BLANCO)
    return fin_glifo(g)


def glifo_saltar():
    g, d = nuevo_glifo()
    d.polygon([E(12, 18), E(31, 34), E(12, 50)], fill=BLANCO)
    d.polygon([E(31, 18), E(50, 34), E(31, 50)], fill=BLANCO)
    d.rounded_rectangle(ER(52, 18, 57, 50), radius=2 * SS, fill=BLANCO)
    return fin_glifo(g)


def glifo_guardar():
    g, d = nuevo_glifo()
    d.rounded_rectangle(ER(30, 13, 38, 33), radius=2 * SS, fill=BLANCO)
    d.polygon([E(19, 31), E(49, 31), E(34, 46)], fill=BLANCO)
    d.rounded_rectangle(ER(15, 50, 53, 56), radius=3 * SS, fill=BLANCO)
    return fin_glifo(g)


def glifo_ocultar():
    """Un ojo tachado: quitar la interfaz (U18)."""
    g, d = nuevo_glifo()
    # Almendra: dos arcos de circunferencia que se cortan en los extremos
    n = 24
    ancho, alto = 44.0, 30.0
    r = ((ancho / 2) ** 2 + (alto / 2) ** 2) / alto
    arriba, abajo = [], []
    for i in range(n + 1):
        x = -ancho / 2 + ancho * i / n
        y = math.sqrt(r * r - x * x) - (r - alto / 2)
        arriba.append(E(34 + x, 34 - y))
        abajo.append(E(34 + x, 34 + y))
    contorno = arriba + abajo[::-1]
    d.line(contorno + contorno[:2], fill=BLANCO, width=int(4.5 * SS), joint="curve")
    d.ellipse(ER(26, 26, 42, 42), fill=BLANCO)
    # Raya con su hueco transparente alrededor, para que se lea sobre el ojo
    d.line([E(17, 52), E(51, 16)], fill=(0, 0, 0, 0), width=int(9.5 * SS))
    d.line([E(17, 52), E(51, 16)], fill=BLANCO, width=int(4.5 * SS))
    for x, y in ((17, 52), (51, 16)):
        d.ellipse(ER(x - 2.25, y - 2.25, x + 2.25, y + 2.25), fill=BLANCO)
    return fin_glifo(g)


def glifo_menu():
    base = Image.new("RGBA", (ICONO, ICONO), (0, 0, 0, 0))
    f = flor(petalo(), 46)
    base.paste(f, ((ICONO - 46) // 2, (ICONO - 46) // 2), f)
    return base


# --- Banderas del selector de idioma (U17) -----------------------------------
# Todas a 3:2 y con la misma esquina redondeada; se dibujan aquí, sin archivos de fuera.
BANDERA_W, BANDERA_H = 180, 120


def bandera(clave):
    s = 6                                  # supersampling
    w, h = BANDERA_W * s, BANDERA_H * s
    g = Image.new("RGB", (w, h), (255, 255, 255))
    d = ImageDraw.Draw(g)

    if clave in ("fr", "it"):
        colores = {"fr": ("#0055A4", "#FFFFFF", "#EF4135"), "it": ("#008C45", "#F4F5F0", "#CD212A")}[clave]
        for i in range(3):
            d.rectangle((w * i // 3, 0, w * (i + 1) // 3, h), fill=colores[i])
    elif clave == "ru":
        for i, c in enumerate(("#FFFFFF", "#0039A6", "#D52B1E")):
            d.rectangle((0, h * i // 3, w, h * (i + 1) // 3), fill=c)
    elif clave == "es":
        d.rectangle((0, 0, w, h), fill="#AA151B")
        d.rectangle((0, h // 4, w, h * 3 // 4), fill="#F1BF00")
    elif clave == "ja":
        r = h * 0.3
        d.ellipse((w / 2 - r, h / 2 - r, w / 2 + r, h / 2 + r), fill="#BC002D")
    elif clave == "tr":
        d.rectangle((0, 0, w, h), fill="#E30A17")

        def disco(cx, radio, color):
            d.ellipse((cx * h - radio * h, h / 2 - radio * h, cx * h + radio * h, h / 2 + radio * h), fill=color)
        disco(0.5, 0.25, "#FFFFFF")
        disco(0.5625, 0.2, "#E30A17")
        puntos = []
        for k in range(10):
            radio = 0.125 * h
            if k % 2:
                radio = radio * 0.382
            ang = math.pi + k * math.pi / 5
            puntos.append((0.8208 * h + radio * math.cos(ang), h / 2 + radio * math.sin(ang)))
        d.polygon(puntos, fill="#FFFFFF")
    elif clave == "en":
        azul, rojo, blanco = "#012169", "#C8102E", "#FFFFFF"
        cx, cy = w / 2, h / 2
        d.rectangle((0, 0, w, h), fill=azul)
        # Las aspas se alargan fuera del lienzo para que la punta no quede cortada
        for a, b in (((-w * 0.5, -h * 0.5), (w * 1.5, h * 1.5)), ((w * 1.5, -h * 0.5), (-w * 0.5, h * 1.5))):
            d.line((a, b), fill=blanco, width=int(h * 6 / 30))
        rojas = Image.new("L", (w, h), 0)
        dr = ImageDraw.Draw(rojas)
        for a, b in (((-w * 0.5, -h * 0.5), (w * 1.5, h * 1.5)), ((w * 1.5, -h * 0.5), (-w * 0.5, h * 1.5))):
            dr.line((a, b), fill=255, width=int(h * 4 / 30))
        lados = Image.new("L", (w, h), 0)  # el aspa roja va descentrada, en molinete
        dl = ImageDraw.Draw(lados)
        for tri in (((cx, cy), (w, cy), (w, h)), ((cx, cy), (cx, h), (0, h)),
                    ((cx, cy), (0, cy), (0, 0)), ((cx, cy), (cx, 0), (w, 0))):
            dl.polygon(tri, fill=255)
        g.paste(Image.new("RGB", (w, h), rojo), (0, 0), ImageChops.multiply(rojas, lados))
        for grosor, color in ((10, blanco), (6, rojo)):
            t = h * grosor / 60
            d.rectangle((cx - t, 0, cx + t, h), fill=color)
            d.rectangle((0, cy - t, w, cy + t), fill=color)

    img = g.resize((BANDERA_W, BANDERA_H), Image.LANCZOS).convert("RGBA")
    img.putalpha(mascara_redondeada(BANDERA_W, BANDERA_H, 14))
    # Filo oscuro muy suave: sin él, las blancas se pierden sobre el papel del álbum
    img.alpha_composite(borde_redondeado(BANDERA_W, BANDERA_H, 14, (30, 18, 42, 70), 3))
    return img


# --- Decoración de pantalla (HUD) --------------------------------------------
def raya_esquina(i, derecha):
    """Una raya diagonal que corta la esquina inferior (lienzo de 260x260)."""
    lado = 260
    inicios = [34, 76, 114, 148, 178]
    grosores = [18, 15, 12, 9, 7]
    d = inicios[i]
    t = grosores[i]
    g = Image.new("RGBA", (lado * SS, lado * SS), (0, 0, 0, 0))
    dr = ImageDraw.Draw(g)
    dr.polygon([E(0, lado - d), E(d, lado), E(d + t, lado), E(0, lado - d - t)],
               fill=BLANCO)
    img = g.resize((lado, lado), Image.LANCZOS)
    if derecha:
        img = ImageOps.mirror(img)
    return img


def hud_sombra():
    """Sombra suave arriba: da fondo a los iconos y a la cinta."""
    img = Image.new("RGBA", (1920, 170), (0, 0, 0, 0))
    px = img.load()
    for y in range(170):
        a = int(150 * (1 - y / 169.0) ** 2)
        for x in range(1920):
            px[x, y] = (0, 0, 0, a)
    return img


def hud_cinta():
    """Cinta en paralelogramo para el nombre del lugar (Ren'Py la tiñe)."""
    g = Image.new("RGBA", (HUD_W * SS, HUD_H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(g)
    d.polygon([E(0, HUD_H), E(26, 0), E(HUD_W, 0), E(HUD_W - 26, HUD_H)], fill=BLANCO)
    return g.resize((HUD_W, HUD_H), Image.LANCZOS)


def motivo_sakura(d, cx, cy, r, color):
    for k in range(5):
        ang = k * 2 * math.pi / 5 - math.pi / 2
        px = cx + 0.55 * r * math.cos(ang)
        py = cy + 0.55 * r * math.sin(ang)
        d.ellipse((px - 0.5 * r, py - 0.5 * r, px + 0.5 * r, py + 0.5 * r), fill=color)


def hud_cinta_deco(motivo, semilla):
    """Motivos tenues para la parte derecha de la cinta (se alinea a la derecha)."""
    ancho = 360
    azar = random.Random(semilla)
    g = Image.new("RGBA", (ancho * SS, HUD_H * SS), (255, 255, 255, 0))
    d = ImageDraw.Draw(g)
    dibujar_relleno(d, motivo, azar, 50, 16, ancho - 40, 50, 44, 34, 60)
    img = g.resize((ancho, HUD_H), Image.LANCZOS)

    m = Image.new("L", (ancho * SS, HUD_H * SS), 0)
    ImageDraw.Draw(m).polygon([E(0, 0), E(ancho, 0), E(ancho - 26, HUD_H), E(0, HUD_H)], fill=255)
    m = m.resize((ancho, HUD_H), Image.LANCZOS)

    img.putalpha(ImageChops.multiply(img.getchannel("A"), m))
    return img


def hud_icono(motivo):
    """El motivo de la hermana, como icono para la cinta."""
    g = Image.new("RGBA", (40 * SS, 40 * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(g)
    motivo(d, 20 * SS, 20 * SS, 15 * SS, BLANCO)
    return g.resize((40, 40), Image.LANCZOS)


# --- Mapa del hub -----------------------------------------------------------
HUB_SELLO = 128   # lado del sello; tiene que coincidir con HUB_SELLO en hub_mapa.rpy


def hub_sello(motivo):
    """[NUEVO] Sello de hermana visitada: doble aro y su motivo, en blanco.
    Ren'Py lo tiñe con el color de la hermana (y lo gira con las bandas)."""
    t = HUB_SELLO * SS
    g = Image.new("RGBA", (t, t), (0, 0, 0, 0))
    d = ImageDraw.Draw(g)
    d.ellipse((4 * SS, 4 * SS, t - 4 * SS, t - 4 * SS), outline=BLANCO, width=5 * SS)
    d.ellipse((14 * SS, 14 * SS, t - 14 * SS, t - 14 * SS), outline=BLANCO, width=2 * SS)
    motivo(d, t / 2, t / 2, 0.22 * t, BLANCO)
    return g.resize((HUB_SELLO, HUB_SELLO), Image.LANCZOS)


def hub_sello_fondo():
    """[NUEVO] Disco lleno del tamaño del sello: Ren'Py lo tiñe oscuro por detrás."""
    t = HUB_SELLO * SS
    g = Image.new("RGBA", (t, t), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse((2 * SS, 2 * SS, t - 2 * SS, t - 2 * SS), fill=BLANCO)
    return g.resize((HUB_SELLO, HUB_SELLO), Image.LANCZOS)


def hub_motivo(motivo):
    """[NUEVO] Motivo suelto de 96 px para la animación de hub completado
    (el icono del HUD, de 40 px, se ve borroso ampliado). Blanco, se tiñe."""
    g = Image.new("RGBA", (96 * SS, 96 * SS), (0, 0, 0, 0))
    motivo(ImageDraw.Draw(g), 48 * SS, 48 * SS, 36 * SS, BLANCO)
    return g.resize((96, 96), Image.LANCZOS)


def hub_barra():
    """[NUEVO] Barra redondeada del ecualizador de Miku (hub completado)."""
    g = Image.new("RGBA", (22 * SS, 150 * SS), (0, 0, 0, 0))
    ImageDraw.Draw(g).rounded_rectangle((0, 0, 22 * SS - 1, 150 * SS - 1), radius=11 * SS, fill=BLANCO)
    return g.resize((22, 150), Image.LANCZOS)


def hub_aro():
    """[NUEVO] Aro fino del tamaño del sello: la marca del golpe al estamparse."""
    t = HUB_SELLO * SS
    g = Image.new("RGBA", (t, t), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse((4 * SS, 4 * SS, t - 4 * SS, t - 4 * SS), outline=BLANCO, width=3 * SS)
    return g.resize((HUB_SELLO, HUB_SELLO), Image.LANCZOS)


def mj_foco():
    """[NUEVO] Óvalo de luz suave (420x640): el foco de escenario de Ichika en
    la entrada y la salida de su minijuego (10_mj_transicion.rpy). Blanco, se tiñe."""
    W, H, M = 420, 640, 70
    a = Image.new("L", (W, H), 0)
    ImageDraw.Draw(a).ellipse((M, M, W - M, H - M), fill=255)
    a = a.filter(ImageFilter.GaussianBlur(M / 2))
    g = Image.new("RGBA", (W, H), BLANCO)
    g.putalpha(a)
    return g


# --- Menú principal ---------------------------------------------------------
def menu_cinta():
    g = Image.new("RGBA", (MENU_W * SS, MENU_H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(g)
    d.polygon([E(0, MENU_H), E(22, 0), E(MENU_W, 0), E(MENU_W - 22, MENU_H)], fill=BLANCO)
    return g.resize((MENU_W, MENU_H), Image.LANCZOS)


def menu_cinta_borde():
    g = Image.new("RGBA", (MENU_W * SS, MENU_H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(g)
    pts = [E(0, MENU_H - 1), E(22, 1), E(MENU_W - 1, 1), E(MENU_W - 23, MENU_H - 1), E(0, MENU_H - 1)]
    d.line(pts, fill=BLANCO, width=3 * SS, joint="curve")
    return g.resize((MENU_W, MENU_H), Image.LANCZOS)


def glifo_texto(caracter):
    g, d = nuevo_glifo()
    fuente = ImageFont.truetype(RUTA_FUENTE, 46 * SS)
    d.text((ICONO * SS / 2, ICONO * SS / 2), caracter, font=fuente, fill=BLANCO, anchor="mm")
    return fin_glifo(g)


def glifo_salir():
    g, d = nuevo_glifo()
    d.arc(ER(16, 18, 52, 54), start=-50, end=230, fill=BLANCO, width=6 * SS)
    d.rounded_rectangle(ER(31, 12, 37, 34), radius=3 * SS, fill=BLANCO)
    return fin_glifo(g)


COLORES_HERMANAS = [(255, 183, 197), (195, 155, 211), (93, 173, 226), (88, 214, 141), (236, 112, 99)]


def opcion_neutra():
    """Píldora NEUTRA: Ren'Py la tiñe con el tono oscuro de la hermana."""
    return panel(400, 100, 28, (255, 255, 255, 238), (150, 150, 150, 238),
                 (255, 255, 255, 50), 2)


def opcion_marco():
    return borde_redondeado(400, 100, 28, (255, 255, 255, 255), 3)


def menu_panel(ancho=860, sup=780, inf=650, relleno=True, colores=None):
    """Panel izquierdo del menú principal: borde inclinado y 5 bandas de color.
    sup/inf: x del borde derecho arriba y abajo. relleno=False dibuja solo las
    bandas (blancas, para teñirlas en Ren'Py). colores: una banda por color."""
    alto = 1080
    if colores is None:
        colores = COLORES_HERMANAS

    # bandas finas siguiendo el borde, una por color
    b = Image.new("RGBA", (ancho * SS, alto * SS), (0, 0, 0, 0))
    db = ImageDraw.Draw(b)
    for k in range(len(colores)):
        o = 6 + k * 12
        c = colores[k] + (235,)
        db.polygon([E(sup + o, 0), E(sup + o + 7, 0), E(inf + o + 7, alto), E(inf + o, alto)], fill=c)
    b = b.resize((ancho, alto), Image.LANCZOS)
    if not relleno:
        return b

    capa = degradado(ancho, alto, (52, 34, 78, 238), (24, 14, 36, 246))

    # sakuras tenues (los "lunares" del panel)
    g = Image.new("RGBA", (ancho * SS, alto * SS), (255, 255, 255, 0))
    d = ImageDraw.Draw(g)
    fila = 0
    y = 60
    while y < alto:
        x = 60
        if fila % 2 == 1:
            x = 130
        while x < sup:
            motivo_sakura(d, x * SS, y * SS, 20 * SS, (255, 255, 255, 14))
            x = x + 140
        y = y + 100
        fila = fila + 1
    patron = g.resize((ancho, alto), Image.LANCZOS)
    capa = Image.alpha_composite(capa, patron)

    # recorte con el borde derecho inclinado
    m = Image.new("L", (ancho * SS, alto * SS), 0)
    ImageDraw.Draw(m).polygon([E(0, 0), E(sup, 0), E(inf, alto), E(0, alto)], fill=255)
    m = m.resize((ancho, alto), Image.LANCZOS)
    capa.putalpha(ImageChops.multiply(capa.getchannel("A"), m))

    return Image.alpha_composite(capa, b)

def colorear(img, rgb, alfa=230):
    """Pinta de un color sólido una imagen blanca, conservando su forma."""
    solido = Image.new("RGBA", img.size, rgb + (255,))
    res = Image.new("RGBA", img.size, (0, 0, 0, 0))
    res.paste(solido, (0, 0), img.getchannel("A"))
    res.putalpha(res.getchannel("A").point(lambda v: int(v * alfa / 255)))
    return res


def petalo_caida(rgb, giro):
    p = petalo()
    p = p.crop(p.getbbox())
    p = p.rotate(giro, expand=True, resample=Image.BICUBIC)
    p = p.resize((max(1, int(p.width * 38.0 / p.height)), 38), Image.LANCZOS)
    return colorear(p, rgb)


def flor_caida(rgb):
    return colorear(flor(petalo(), 44), rgb)


def gal_marco():
    return borde_redondeado(322, 181, 6, (255, 255, 255, 255), 4)


def gal_bloqueo():
    return panel(322, 181, 6, (46, 30, 70, 235), (24, 14, 36, 235), (255, 255, 255, 40), 2)


def decoracion_final(motivo, semilla):
    """Decoración de las cartas de Finales (320x490)."""
    azar = random.Random(semilla)
    ancho, alto = 320, 490
    g = Image.new("RGBA", (ancho * SS, alto * SS), (255, 255, 255, 0))
    d = ImageDraw.Draw(g)
    # relleno tenue SOLO arriba: nada detrás del texto
    if ALFA_RELLENO > 0:
        dibujar_relleno(d, motivo, azar, 50, 62, ancho - 50, 280, 70, 56, ALFA_RELLENO + 10)
    # filas de esquina a esquina
    dibujar_fila(d, motivo, azar, 28, ancho - 10, 26, 66, 11, 15, ALFA_BORDE)
    dibujar_fila(d, motivo, azar, 28, ancho - 10, alto - 26, 66, 11, 15, ALFA_BORDE)
    # columnas en los dos costados (las esquinas que estaban vacías)
    dibujar_columna(d, motivo, azar, 24, 70, 300, 52, 10, 14, ALFA_BORDE)
    dibujar_columna(d, motivo, azar, ancho - 24, 70, 300, 52, 10, 14, ALFA_BORDE)
    return recortar_redondeado(g, ancho, alto, 36)


def final_velo():
    """Velo oscuro suave bajo el texto de la carta, para que se lea."""
    ancho, alto = 320, 490
    img = Image.new("RGBA", (ancho, alto), (0, 0, 0, 0))
    px = img.load()
    for y in range(alto):
        a = 0
        if y > 280:
            a = int(175 * ((y - 280) / float(alto - 280)))
        for x in range(ancho):
            px[x, y] = (8, 4, 14, a)
    alfa = ImageChops.multiply(img.getchannel("A"), mascara_redondeada(ancho, alto, 36))
    img.putalpha(alfa)
    return img


# (nombre, motivo, semilla), en el orden de COLORES_HERMANAS
HERMANAS = [
    ("ichika", motivo_destello, 1),
    ("nino", motivo_mariposa, 2),
    ("miku", motivo_ecualizador, 3),
    ("yotsuba", motivo_trebol, 4),
    ("itsuki", motivo_estrella5, 5),
]


def estilo_cap1():
    """Estilo duro del Cap. 1 (y de todo lo que se rejuega de él). No cambiar:
    sigue viéndose así al rejugar el Cap. 1 desde Extras."""
    # Caja de diálogo: BLANCA con borde gris. Ren'Py la tiñe por personaje.
    guardar(panel(CAJA_W, CAJA_H, 40, (255, 255, 255, 228), (238, 238, 244, 228),
                  (140, 140, 150, 255), 3), "caja.png")

    # Caja del narrador: más transparente y casi sin borde
    guardar(panel(CAJA_W, CAJA_H, 40, (40, 28, 60, 175), (22, 14, 32, 175),
                  (255, 255, 255, 30), 2), "caja_narrador.png")

    guardar(libreta(), "libreta.png")

    # Placa de nombre: BLANCA, Ren'Py la tiñe con el color de cada personaje
    guardar(panel(300, 72, 36, (255, 255, 255, 255), (232, 226, 240, 255)),
            "placa.png")

    p = petalo()
    guardar(p, "petalo.png")
    guardar(flor(p, 56), "flor.png")

    # Botones de decisión ligeras
    guardar(panel(400, 100, 28, (52, 34, 78, 220), (27, 16, 38, 220),
                  (255, 255, 255, 60), 2), "opcion.png")
    guardar(panel(400, 100, 28, (70, 44, 104, 240), (40, 24, 60, 240),
                  (255, 183, 197, 255), 3), "opcion_hover.png")

    # Decoración por hermana: caja de diálogo y tarjetas (una por altura)
    for nombre, motivo, semilla in HERMANAS:
        guardar(decoracion_final(motivo, semilla), "deco_final_" + nombre + ".png")
        guardar(decoracion_caja(motivo, semilla), "deco_" + nombre + ".png")
        for alto in TARJETA_ALTOS:
            guardar(decoracion_tarjeta(motivo, semilla, alto),
                    "deco_tarjeta_" + nombre + "_" + str(alto) + ".png")

    # Tarjetas de decisión con peso: una versión por altura
    for alto in TARJETA_ALTOS:
        guardar(tarjeta_base(alto), "tarjeta_" + str(alto) + ".png")
        guardar(marco(alto), "tarjeta_marco_" + str(alto) + ".png")
        guardar(halo(alto), "halo_" + str(alto) + ".png")

    # Papel del boletín del Evento 6
    guardar(boletin_papel(), "boletin_papel.png")

    # Iconos del menú rápido
    guardar(icono_base(), "ico_base.png")
    guardar(icono_borde(), "ico_borde.png")
    guardar(glifo_atras(), "ico_atras.png")
    guardar(glifo_historial(), "ico_historial.png")
    guardar(glifo_auto(), "ico_auto.png")
    guardar(glifo_saltar(), "ico_saltar.png")
    guardar(glifo_guardar(), "ico_guardar.png")
    guardar(glifo_menu(), "ico_menu.png")
    guardar(glifo_ocultar(), "ico_ocultar.png")

    # Banderas del selector de idioma
    for clave in ("es", "en", "fr", "it", "ja", "ru", "tr"):
        guardar(bandera(clave), "bandera_" + clave + ".png")
    
    # Decoración de pantalla
    for i in range(5):
        guardar(raya_esquina(i, False), "hud_raya_" + str(i) + ".png")
        guardar(raya_esquina(i, True), "hud_rayad_" + str(i) + ".png")
    guardar(hud_sombra(), "hud_sombra.png")
    guardar(hud_cinta(), "hud_cinta.png")

    # Cinta del lugar: icono y decoración por hermana (y "flor" para el resto)
    MOTIVOS_HUD = HERMANAS + [("flor", motivo_sakura, 6)]
    for nombre, motivo, semilla in MOTIVOS_HUD:
        guardar(hud_cinta_deco(motivo, semilla), "hud_cinta_deco_" + nombre + ".png")
        guardar(hud_icono(motivo), "hud_icono_" + nombre + ".png")

    # Mapa del hub: sello de hermana visitada [NUEVO]
    guardar(hub_sello_fondo(), "hub_sello_fondo.png")
    for nombre, motivo, semilla in HERMANAS:
        guardar(hub_sello(motivo), "hub_sello_" + nombre + ".png")

    # Hub completado: motivo suelto, barra del ecualizador y aro del golpe [NUEVO]
    for nombre, motivo, semilla in HERMANAS:
        guardar(hub_motivo(motivo), "hub_motivo_" + nombre + ".png")
    guardar(hub_barra(), "hub_barra.png")
    guardar(hub_aro(), "hub_aro.png")

    # Entrada y salida de los minijuegos: foco de Ichika [NUEVO]
    guardar(mj_foco(), "mj_foco.png")

    # Menú principal
    guardar(menu_cinta(), "menu_cinta.png")
    guardar(menu_cinta_borde(), "menu_cinta_borde.png")
    guardar(glifo_texto("i"), "ico_info.png")
    guardar(glifo_texto("?"), "ico_ayuda.png")
    guardar(glifo_salir(), "ico_salir.png")

    guardar(opcion_neutra(), "opcion_neutra.png")
    guardar(opcion_marco(), "opcion_marco.png")

    guardar(menu_panel(), "menu_panel.png")
    guardar(menu_panel(*MJ_COLUMNA, True, []), "mj_columna.png")
    guardar(menu_panel(*MJ_COLUMNA, False, [(255, 255, 255)]), "mj_columna_banda.png")

    NOMBRES_H = ["ichika", "nino", "miku", "yotsuba", "itsuki"]
    for k in range(5):
        guardar(petalo_caida(COLORES_HERMANAS[k], 30 + k * 25), "caida_" + NOMBRES_H[k] + "_petalo.png")
        guardar(flor_caida(COLORES_HERMANAS[k]), "caida_" + NOMBRES_H[k] + "_flor.png")
    guardar(gal_marco(), "gal_marco.png")
    guardar(gal_bloqueo(), "gal_bloqueo.png")

    guardar(final_velo(), "final_velo.png")


# --- «Álbum de primavera» (Cap. 2) -------------------------------------------
# El Cap. 2 es el álbum que se va llenando hasta la foto de Isanari del 5 de mayo:
# papel claro y cálido, cosas pegadas a mano, nada de cortes secos ni diagonales.
PAPEL_LADO = 256                  # tesela; en Ren'Py: Tile("ui/album/papel.png")
PAPEL_COLOR = (247, 240, 228)     # crema cálido, un punto más claro que el boletín
WASHI_W, WASHI_H = 240, 64        # una sola tira: Ren'Py la gira y la escala


def mezclar(rgb, otro, t):
    resultado = []
    for k in range(3):
        resultado.append(int(rgb[k] + (otro[k] - rgb[k]) * t))
    return tuple(resultado)


def teselar(capa, lado):
    """Desenfoca sobre un mosaico 3x3 y recorta el centro: los bordes empalman."""
    mosaico = Image.new(capa.mode, (lado * 3, lado * 3))
    for i in range(3):
        for j in range(3):
            mosaico.paste(capa, (i * lado, j * lado))
    mosaico = mosaico.filter(ImageFilter.GaussianBlur(0.9))
    return mosaico.crop((lado, lado, 2 * lado, 2 * lado))


def album_papel():
    """Página del álbum: crema cálido, grano fino y unas fibras sueltas muy
    tenues, como papel de álbum hecho a mano. Teselable, sin ruido pesado."""
    lado = PAPEL_LADO
    azar = random.Random(21)
    valores = []
    for i in range(lado * lado):
        valores.append(128 + azar.randint(-6, 6))
    grano = Image.new("L", (lado, lado))
    grano.putdata(valores)

    # fibras: trazos cortos y curvos, unos claros y otros oscuros; cada uno se
    # dibuja también desplazado un lado entero para que crucen el borde sin corte
    d = ImageDraw.Draw(grano)
    for k in range(44):
        x = azar.uniform(0, lado)
        y = azar.uniform(0, lado)
        ang = azar.uniform(0, math.pi)
        largo = azar.uniform(8, 24)
        curva = azar.uniform(-0.6, 0.6)
        tono = 128 + 7
        if k % 3 == 0:
            tono = 128 - 6
        pts = []
        for p in range(6):
            t = p / 5.0
            a = ang + curva * t
            pts.append((x + math.cos(a) * largo * t, y + math.sin(a) * largo * t))
        for dx in (-lado, 0, lado):
            for dy in (-lado, 0, lado):
                d.line(mover(pts, dx, dy), fill=tono, width=1)
    grano = teselar(grano, lado)

    canales = []
    for base in PAPEL_COLOR:
        canales.append(grano.point(lambda v, b=base: max(0, min(255, b + v - 128))))
    return Image.merge("RGB", canales)


def album_washi(motivo, rgb, semilla):
    """Tira de cinta washi de una hermana: su color, translúcida, con los dos
    extremos rasgados a mano y su motivo alternado con la sakura de cinco
    pétalos, en un tono más claro (como cinta impresa)."""
    azar = random.Random(100 + semilla)
    ancho = WASHI_W
    alto = WASHI_H
    alfa = washi_alfa(ancho, alto, azar)

    # patrón: motivo, sakura, motivo... en una fila centrada
    # la sakura es la flor del juego (pétalos con muesca), a 22 px: a menos se
    # empasta en un teléfono pequeño, donde la pantalla se ve a ~0,6
    patron = Image.new("RGBA", (ancho * SS, alto * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(patron)
    claro = mezclar(rgb, (255, 255, 255), 0.5)
    sakura = colorear(flor(petalo(), 22 * SS), claro, 255)
    x = 22
    k = 0
    while x < ancho - 14:
        cy = alto / 2.0 + azar.uniform(-2, 2)
        if k % 2 == 0:
            motivo(d, x * SS, cy * SS, 10 * SS, claro + (255,))
        else:
            patron.alpha_composite(sakura, (int((x - 11) * SS), int((cy - 11) * SS)))
        x = x + 30
        k = k + 1
    patron = patron.resize((ancho, alto), Image.LANCZOS)

    img = Image.alpha_composite(Image.new("RGBA", (ancho, alto), rgb + (255,)), patron)
    img.putalpha(alfa)
    return img


def washi_alfa(ancho, alto, azar):
    """Alfa de una tira de washi: bordes largos rectos, extremos rasgados y la
    fibra (opacidad entre ~80 % y ~90 %). La comparten la washi y la cinta del
    título de los minijuegos."""
    # forma: bordes largos rectos (la cinta viene cortada), extremos rasgados
    izq = []
    der = []
    for y in range(0, alto + 1, 4):
        hondo = 7
        if azar.random() < 0.25:
            hondo = 11
        izq.append(E(azar.randint(0, hondo), y))
        der.append(E(ancho - azar.randint(0, hondo), y))
    der.reverse()
    forma = Image.new("L", (ancho * SS, alto * SS), 0)
    ImageDraw.Draw(forma).polygon(izq + der, fill=255)
    forma = forma.resize((ancho, alto), Image.LANCZOS)

    # fibra del washi: la opacidad varía un poco (entre ~80 % y ~90 %)
    valores = []
    for i in range(ancho * alto):
        valores.append(azar.randint(204, 232))
    fibra = Image.new("L", (ancho, alto))
    fibra.putdata(valores)
    fibra = fibra.filter(ImageFilter.GaussianBlur(1.2))
    return ImageChops.multiply(forma, fibra)


# Cortinillas del álbum (U02, 13b_cortinillas_album.rpy): solo el obturador lleva
# PNG (la página es una rotación 3D de la escena). Las dos piezas van a media
# resolución: Ren'Py las escala a 1920x1080 al usarlas.
OBT_W, OBT_H = 960, 540
OBT_LAMINAS = 6                   # hexágono: seis láminas, como un diafragma real
OBT_GIRO = 0.55                   # radianes que giran las láminas del borde al centro
OBT_FONDO = (43, 35, 32)          # interior de la cámara: marrón cálido casi negro


def obt_radio(x, y):
    """Radio «hexagonal» de un punto respecto al centro, con las láminas
    giradas según la distancia (el diafragma se cierra girando)."""
    dx = x - OBT_W / 2.0
    dy = y - OBT_H / 2.0
    r = math.hypot(dx, dy)
    sector = 2 * math.pi / OBT_LAMINAS
    giro = OBT_GIRO * r / math.hypot(OBT_W / 2.0, OBT_H / 2.0)
    a = (math.atan2(dy, dx) - giro) % sector - sector / 2.0
    return r * math.cos(a)


def album_obturador_mascara():
    """Máscara del ImageDissolve del obturador: blanco en el borde, negro en el
    centro. Al cerrar se va primero lo blanco (el diafragma se cierra hacia el
    centro); al abrir, con reverse, lo negro (se abre desde el centro)."""
    maximo = 0.0
    for x, y in ((0, 0), (OBT_W, 0), (0, OBT_H), (OBT_W, OBT_H)):
        maximo = max(maximo, obt_radio(x, y))
    valores = []
    for y in range(OBT_H):
        for x in range(OBT_W):
            valores.append(int(min(255, 255 * obt_radio(x + 0.5, y + 0.5) / maximo)))
    img = Image.new("L", (OBT_W, OBT_H))
    img.putdata(valores)
    return img


def album_obturador_laminas():
    """El obturador cerrado: fondo oscuro cálido con las seis juntas de las
    láminas en espiral (siguen el mismo giro que la máscara)."""
    img = Image.new("RGB", (OBT_W * SS, OBT_H * SS), OBT_FONDO)
    d = ImageDraw.Draw(img)
    junta = mezclar(OBT_FONDO, (255, 240, 225), 0.10)
    cx = OBT_W * SS / 2.0
    cy = OBT_H * SS / 2.0
    rmax = math.hypot(cx, cy)
    sector = 2 * math.pi / OBT_LAMINAS
    for k in range(OBT_LAMINAS):
        pts = []
        for p in range(41):
            r = rmax * p / 40.0
            # la junta de dos láminas cae en el vértice del hexágono
            a = k * sector + OBT_GIRO * r / rmax
            pts.append((cx + math.cos(a) * r, cy + math.sin(a) * r))
        d.line(pts, fill=junta, width=3 * SS)
    return img.resize((OBT_W, OBT_H), Image.LANCZOS)


# Decisiones del álbum (U03, choice_peso en 07_ui.rpy). La polaroid es un Frame
# de nueve cortes: un solo PNG vale para todos los altos de TARJETA_ALTOS.
# POLAROID_BORDE y POLAROID_PIE tienen que coincidir con 07_ui.rpy.
POLAROID_BORDE = 20               # marco blanco arriba y a los lados
POLAROID_PIE = 56                 # lo que la polaroid crece por abajo (pie = 20 + 56)
POLAROID_BLANCO = (250, 247, 240)  # blanco roto, un punto más claro que el papel
VISOR_W, VISOR_H = 1000, 320       # el mismo tamaño que el rótulo «Hora de decidir»


def album_polaroid():
    """Marco de la polaroid (sin tinte): blanco roto, esquinas apenas redondas y la
    ventana de la foto transparente, con una línea fina un poco más oscura en su
    borde (el canto de la emulsión). Frame(l=t=r=POLAROID_BORDE, b=BORDE+PIE)."""
    b = POLAROID_BORDE
    ancho = 2 * b + 40
    alto = b + 40 + b + POLAROID_PIE
    img = Image.new("RGBA", (ancho * SS, alto * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, ancho * SS - 1, alto * SS - 1), radius=4 * SS, fill=POLAROID_BLANCO + (255,))
    ventana = (b * SS, b * SS, (ancho - b) * SS - 1, (b + 40) * SS - 1)
    d.rectangle(ventana, fill=(0, 0, 0, 0))
    d.rectangle(ventana, outline=mezclar(POLAROID_BLANCO, (120, 104, 90), 0.35) + (255,), width=SS)
    return img.resize((ancho, alto), Image.LANCZOS)


def album_polaroid_foto():
    """La foto de la polaroid: gris claro con luz arriba a la izquierda y viñeta
    suave. Ren'Py la tiñe con el tono oscuro de la hermana (TARJETA_TONO) y la
    escala al hueco; el texto claro de tarjeta_texto va encima."""
    ancho, alto = 240, 160
    img = Image.new("L", (ancho, alto))
    valores = []
    for y in range(alto):
        for x in range(ancho):
            luz = 1.0 - 0.5 * (x / float(ancho) + y / float(alto))
            dx = (x - ancho / 2.0) / (ancho / 2.0)
            dy = (y - alto / 2.0) / (alto / 2.0)
            vineta = max(0.0, (dx * dx + dy * dy) / 2.0 - 0.15)
            valores.append(int(max(0, min(255, 170 + 85 * luz - 60 * vineta))))
    img.putdata(valores)
    return Image.merge("RGBA", (img, img, img, Image.new("L", (ancho, alto), 255)))


def album_visor():
    """Visor de cámara para «Hora de decidir»: cuatro esquinas en L y cuatro
    marcas cortas en el centro de cada lado, blancas con las puntas redondas
    (Ren'Py lo tiñe del color de la hermana y lo cierra con zoom)."""
    img = Image.new("RGBA", (VISOR_W * SS, VISOR_H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    g = 6 * SS
    m = 8 * SS
    brazo = 70 * SS
    w = VISOR_W * SS
    h = VISOR_H * SS

    def trazo(x0, y0, x1, y1):
        d.line([(x0, y0), (x1, y1)], fill=BLANCO, width=g)
        for x, y in ((x0, y0), (x1, y1)):
            d.ellipse((x - g / 2, y - g / 2, x + g / 2, y + g / 2), fill=BLANCO)

    for sx in (0, 1):
        for sy in (0, 1):
            x = m + sx * (w - 2 * m)
            y = m + sy * (h - 2 * m)
            dx = brazo * (1 - 2 * sx)
            dy = brazo * (1 - 2 * sy)
            trazo(x, y, x + dx, y)
            trazo(x, y, x, y + dy)
    marca = 22 * SS
    trazo(w / 2, m, w / 2, m + marca)
    trazo(w / 2, h - m, w / 2, h - m - marca)
    trazo(m, h / 2, m + marca, h / 2)
    trazo(w - m, h / 2, w - m - marca, h / 2)
    return img.resize((VISOR_W, VISOR_H), Image.LANCZOS)


def album_caja_mascara():
    """Forma de la caja «DECISIÓN» del álbum (U03): la de caja.png (CAJA_W x CAJA_H,
    radio 40) pero opaca, para recortar el papel sin que se transparente."""
    img = Image.new("RGBA", (CAJA_W, CAJA_H), BLANCO)
    img.putalpha(mascara_redondeada(CAJA_W, CAJA_H, 40))
    return img


# Marco de los minijuegos del álbum (M02, mj_marco y mj_transicion_album). La columna
# mide lo mismo que la del Cap. 1 (MJ_COLUMNA): lo que un minijuego dibuja a la
# derecha de x 440 no se mueve. Medidas arriba del script (MJ_ALBUM_*).
def album_mj_columna():
    """Página del álbum de la columna (neutra): papel en x 0–MJ_ALBUM_CANTO, el
    canto con una onda lenta de ±1,5 px (papel cortado a mano, nada de diagonales)
    y una sombra suave sobre el área de juego. Lo de cada hermana va aparte."""
    ancho = MJ_COLUMNA[0]
    alto = 1080
    papel = album_papel()
    capa = Image.new("RGB", (ancho, alto))
    for x in range(0, ancho, PAPEL_LADO):
        for y in range(0, alto, PAPEL_LADO):
            capa.paste(papel, (x, y))
    capa = capa.convert("RGBA")

    azar = random.Random(31)
    fase1 = azar.uniform(0, 2 * math.pi)
    fase2 = azar.uniform(0, 2 * math.pi)
    pts = [E(0, 0)]
    for y in range(0, alto + 1, 6):
        dx = 1.0 * math.sin(y / 97.0 + fase1) + 0.5 * math.sin(y / 23.0 + fase2)
        pts.append(E(MJ_ALBUM_CANTO + dx, y))
    pts.append(E(0, alto))
    forma = Image.new("L", (ancho * SS, alto * SS), 0)
    ImageDraw.Draw(forma).polygon(pts, fill=255)
    forma = forma.resize((ancho, alto), Image.LANCZOS)
    capa.putalpha(forma)

    sombra = Image.new("RGBA", (ancho, alto), (20, 12, 8, 255))
    hueco = ImageChops.offset(forma, 5, 0).filter(ImageFilter.GaussianBlur(5))
    sombra.putalpha(hueco.point(lambda v: v * 110 // 255))
    return Image.alpha_composite(sombra, capa)


def mj_colocar(pieza):
    """Gira una pieza del tamaño de la polaroid (MJ_ALBUM_GIRO) y la deja en su
    sitio de la columna. Así la polaroid y su destello casan al píxel."""
    x0, y0, pw, ph = MJ_ALBUM_POLAROID
    girada = pieza.rotate(MJ_ALBUM_GIRO, resample=Image.BICUBIC, expand=True)
    capa = Image.new("RGBA", (MJ_COLUMNA[0], 1080), (0, 0, 0, 0))
    capa.alpha_composite(girada, (int(x0 + pw / 2.0 - girada.width / 2.0), int(y0 + ph / 2.0 - girada.height / 2.0)))
    return capa


def mj_ventana():
    """Hueco de la foto en la polaroid de la columna: (x, y, ancho, alto)."""
    b = POLAROID_BORDE
    return (b, b, MJ_ALBUM_POLAROID[2] - 2 * b, MJ_ALBUM_POLAROID[3] - 2 * b - POLAROID_PIE)


def forma_motivo(motivo, r):
    """Alfa de un motivo de radio r, con margen para el troquel."""
    lado = int(r * 2.8)
    g = Image.new("RGBA", (lado * SS, lado * SS), (0, 0, 0, 0))
    motivo(ImageDraw.Draw(g), lado * SS / 2.0, lado * SS / 2.0, r * SS, BLANCO)
    return g.resize((lado, lado), Image.LANCZOS).getchannel("A")


def forma_sakura(r):
    """Alfa de la sakura del juego de radio r, con margen para el troquel."""
    lado = int(r * 2.8)
    g = Image.new("L", (lado, lado), 0)
    g.paste(flor(petalo(), 2 * r).getchannel("A"), (lado // 2 - r, lado // 2 - r))
    return g


def pegatina(forma, rgb, giro):
    """Pegatina troquelada: la forma (alfa) de su color con un borde blanco de
    5 px y una sombra leve, girada."""
    lado = forma.width
    troquel = forma.filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.GaussianBlur(0.7))
    img = Image.new("RGBA", (lado, lado), (40, 26, 18, 0))
    img.putalpha(ImageChops.offset(troquel, 1, 2).filter(ImageFilter.GaussianBlur(2)).point(lambda v: v * 70 // 255))
    blanco = Image.new("RGBA", (lado, lado), POLAROID_BLANCO + (255,))
    blanco.putalpha(troquel)
    img = Image.alpha_composite(img, blanco)
    color = Image.new("RGBA", (lado, lado), rgb + (255,))
    color.putalpha(forma)
    img = Image.alpha_composite(img, color)
    return img.rotate(giro, resample=Image.BICUBIC, expand=True)


def album_mj_polaroid(motivo, rgb, semilla):
    """Lo de cada hermana en la columna del álbum: su polaroid (marco blanco roto,
    foto clara de su color para que la chibi destaque), dos tiras de su washi en
    las esquinas de arriba y dos pegatinas troqueladas en el pie (su motivo y la
    sakura). La chibi va encima en Ren'Py, con los pies sobre el pie."""
    x0, y0, pw, ph = MJ_ALBUM_POLAROID
    vx, vy, vw, vh = mj_ventana()

    pol = Image.new("RGBA", (pw * SS, ph * SS), (0, 0, 0, 0))
    ImageDraw.Draw(pol).rounded_rectangle((0, 0, pw * SS - 1, ph * SS - 1), radius=4 * SS,
                                          fill=POLAROID_BLANCO + (255,))
    pol = pol.resize((pw, ph), Image.LANCZOS)
    gris = album_polaroid_foto().convert("RGB").resize((vw, vh), Image.LANCZOS)
    foto = ImageChops.multiply(gris, Image.new("RGB", (vw, vh), mezclar(rgb, (255, 255, 255), 0.45)))
    pol.paste(foto, (vx, vy))
    ImageDraw.Draw(pol).rectangle((vx, vy, vx + vw - 1, vy + vh - 1),
                                  outline=mezclar(POLAROID_BLANCO, (120, 104, 90), 0.35) + (255,))

    sombra = Image.new("RGBA", (pw + 24, ph + 24), (30, 20, 12, 0))
    caida = Image.new("L", (pw + 24, ph + 24), 0)
    caida.paste(pol.getchannel("A"), (12 + 3, 12 + 6))
    sombra.putalpha(caida.filter(ImageFilter.GaussianBlur(6)).point(lambda v: v * 80 // 255))
    sombra.alpha_composite(pol, (12, 12))
    img = mj_colocar(sombra)

    tira = album_washi(motivo, rgb, semilla)
    tira = tira.resize((int(WASHI_W * 0.62), int(WASHI_H * 0.62)), Image.LANCZOS)
    for cx, cy, giro in ((x0 + 22, y0 + 10, 36), (x0 + pw - 28, y0 + 8, -34)):
        t = tira.rotate(giro, resample=Image.BICUBIC, expand=True)
        img.alpha_composite(t, (int(cx - t.width / 2), int(cy - t.height / 2)))

    for forma, cx, cy, giro in ((forma_motivo(motivo, 24), x0 + pw - 40, y0 + ph - 44, -12),
                                (forma_sakura(17), x0 + 34, y0 + ph - 40, 10)):
        p = pegatina(forma, rgb, giro)
        img.alpha_composite(p, (int(cx - p.width / 2), int(cy - p.height / 2)))
    return img


def album_mj_destello():
    """El flash de la foto al ganar: el hueco de la polaroid en blanco, girado y
    colocado igual que la polaroid (mj_colocar)."""
    x0, y0, pw, ph = MJ_ALBUM_POLAROID
    vx, vy, vw, vh = mj_ventana()
    pieza = Image.new("RGBA", (pw + 24, ph + 24), (0, 0, 0, 0))
    ImageDraw.Draw(pieza).rectangle((12 + vx, 12 + vy, 12 + vx + vw - 1, 12 + vy + vh - 1), fill=BLANCO)
    return mj_colocar(pieza)


def album_mj_cinta():
    """Cinta del título de los minijuegos en el álbum: una tira de washi lisa y
    blanca (Ren'Py la tiñe y la estira con Frame(40, 0, 40, 0))."""
    img = Image.new("RGBA", (HUD_W, HUD_H), BLANCO)
    img.putalpha(washi_alfa(HUD_W, HUD_H, random.Random(140)))
    return img


# Mapa del hub del Cap. 2 «Flor de rutas» (U04a, hub_corcho.rpy): un corcho con el
# plano de la ciudad, la casa en el centro y cinco rutas hacia las polaroids.
# MAPA_POL, MAPA_BORDE, MAPA_VENTANA y MAPA_RUTA tienen que coincidir con hub_corcho.rpy.
MAPA_POL = (360, 600)             # polaroid del mapa: marco + foto vertical + pie
MAPA_BORDE = 18                   # marco arriba y a los lados; pie = 600 - 18 - 480 = 102
MAPA_VENTANA = (324, 480)         # la foto (27:40), de la cabeza a los muslos
MAPA_HUECO = (115, 192)           # = la polaroid del mapa a 0,32
MAPA_RUTA = (900, 14)             # tira de la ruta: Ren'Py la recorta al largo y la gira
MAPA_PLANO = (1680, 980)          # el plano, centrado en la pantalla
CORCHO_COLOR = (188, 142, 96)
TINTA = (62, 46, 36)              # = MJ_TINTA_PAPEL (#3E2E24)


def mapa_corcho():
    """Tesela de corcho: base cálida con gránulos claros y oscuros."""
    lado = 256
    azar = random.Random(31)
    img = Image.new("RGB", (lado, lado), CORCHO_COLOR)
    d = ImageDraw.Draw(img)
    for k in range(1400):
        x = azar.uniform(0, lado)
        y = azar.uniform(0, lado)
        r = azar.uniform(0.6, 2.6)
        t = azar.uniform(0.08, 0.30)
        color = mezclar(CORCHO_COLOR, (236, 204, 156), t)
        if k % 2 == 0:
            color = mezclar(CORCHO_COLOR, (96, 60, 34), t)
        for dx in (-lado, 0, lado):
            for dy in (-lado, 0, lado):
                d.ellipse((x + dx - r, y + dy - r, x + dx + r, y + dy + r), fill=color)
    return teselar(img, lado)


def trazo(d, puntos, color, ancho, azar, temblor=1.5):
    """Línea a mano: cada punto se mueve un poco al azar."""
    pts = []
    for x, y in puntos:
        pts.append((x + azar.uniform(-temblor, temblor), y + azar.uniform(-temblor, temblor)))
    d.line(pts, fill=color, width=ancho, joint="curve")


def mapa_plano():
    """Plano de la ciudad en acuarela clara sobre papel crema, con sombra sobre el
    corcho. Tenue a propósito: las polaroids son lo que se mira."""
    w, h = MAPA_PLANO
    m = 28                         # margen para la sombra
    s = 2                          # supersampling ligero: es un PNG grande
    azar = random.Random(47)
    W, H = (w + 2 * m) * s, (h + 2 * m) * s

    papel = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    hoja = Image.new("L", (W, H), 0)
    ImageDraw.Draw(hoja).rounded_rectangle((m * s, m * s, (m + w) * s, (m + h) * s), radius=6 * s, fill=255)

    sombra = hoja.filter(ImageFilter.GaussianBlur(14 * s)).point(lambda v: int(v * 0.45))
    papel = Image.composite(Image.new("RGBA", (W, H), (40, 24, 12, 255)), papel, sombra)
    sombra_img = Image.new("RGBA", (W, H), (40, 24, 12, 0))
    sombra_img.putalpha(ImageChops.offset(sombra, 0, 8 * s))

    base = Image.new("RGBA", (W, H), PAPEL_COLOR + (255,))
    dibujo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(dibujo)

    def P(x, y):
        return ((m + x) * s, (m + y) * s)

    # manchas de acuarela: parque abajo a la izquierda, plaza arriba a la derecha
    for cx, cy, rx, ry, color in ((330, 760, 260, 170, (178, 214, 160)),
                                  (1380, 240, 170, 120, (200, 222, 176)),
                                  (840, 120, 140, 80, (226, 206, 178)),
                                  (1320, 800, 190, 120, (214, 200, 190))):
        for k in range(6):
            dx = azar.uniform(-30, 30)
            dy = azar.uniform(-20, 20)
            x0, y0 = P(cx - rx + dx, cy - ry + dy)
            x1, y1 = P(cx + rx + dx, cy + ry + dy)
            d.ellipse((x0, y0, x1, y1), fill=color + (40,))

    # el río: una curva ancha de lado a lado
    rio = []
    for k in range(41):
        t = k / 40.0
        rio.append(P(-20 + t * (w + 40), 560 + 120 * math.sin(t * 3.2 + 0.6)))
    d.line(rio, fill=(170, 206, 222, 150), width=58 * s, joint="curve")
    d.line(rio, fill=(150, 192, 214, 120), width=30 * s, joint="curve")

    # calles: dos avenidas, una cuadrícula torcida y callejas
    calle = (214, 196, 172, 255)
    for k in range(9):
        x = 120 + k * 180 + azar.uniform(-30, 30)
        trazo(d, [P(x, 0), P(x + azar.uniform(-60, 60), h / 2.0), P(x + azar.uniform(-60, 60), h)], calle, 5 * s, azar, 6 * s)
    for k in range(6):
        y = 90 + k * 165 + azar.uniform(-25, 25)
        trazo(d, [P(0, y), P(w / 2.0, y + azar.uniform(-50, 50)), P(w, y + azar.uniform(-40, 40))], calle, 5 * s, azar, 6 * s)
    avenida = (204, 184, 158, 255)
    trazo(d, [P(0, 300), P(600, 420), P(1100, 380), P(w, 470)], avenida, 13 * s, azar, 3 * s)
    trazo(d, [P(620, 0), P(700, 400), P(760, 700), P(820, h)], avenida, 13 * s, azar, 3 * s)
    # puentes sobre el río
    for x in (700, 1180):
        x0, y0 = P(x - 10, 520)
        x1, y1 = P(x + 10, 720)
        d.rectangle((x0, y0, x1, y1), fill=(222, 206, 182, 255))

    # manzanas: bloques pequeños de tinta muy tenue
    for k in range(70):
        x = azar.uniform(40, w - 80)
        y = azar.uniform(40, h - 60)
        bw = azar.uniform(18, 46)
        bh = azar.uniform(14, 34)
        x0, y0 = P(x, y)
        x1, y1 = P(x + bw, y + bh)
        d.rectangle((x0, y0, x1, y1), outline=TINTA + (44,), width=2 * s)

    dibujo = dibujo.filter(ImageFilter.GaussianBlur(1.2 * s))
    base = Image.alpha_composite(base, dibujo)
    base.putalpha(hoja)

    img = Image.alpha_composite(sombra_img, base)
    return img.resize((w + 2 * m, h + 2 * m), Image.LANCZOS)


def mapa_casa():
    """El departamento en el centro del plano: una casita a mano, en tinta."""
    ancho, alto = 110, 100
    azar = random.Random(53)
    img = Image.new("RGBA", (ancho * SS, alto * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    papel = POLAROID_BLANCO + (235,)
    d.ellipse((6 * SS, 8 * SS, 104 * SS, 98 * SS), fill=papel)
    tinta = TINTA + (255,)
    g = 4 * SS
    trazo(d, [(30 * SS, 52 * SS), (55 * SS, 28 * SS), (80 * SS, 52 * SS)], tinta, g, azar, SS)
    trazo(d, [(36 * SS, 48 * SS), (36 * SS, 80 * SS), (74 * SS, 80 * SS), (74 * SS, 48 * SS)], tinta, g, azar, SS)
    trazo(d, [(50 * SS, 80 * SS), (50 * SS, 64 * SS), (60 * SS, 64 * SS), (60 * SS, 80 * SS)], tinta, 3 * SS, azar, SS)
    return img.resize((ancho, alto), Image.LANCZOS)


def mapa_ruta(punteada):
    """Tira horizontal blanca (se tiñe): la ruta punteada de un plan libre o la
    ruta en tinta (con el grosor temblando un poco) de la que tiene el foco."""
    ancho, alto = MAPA_RUTA
    img = Image.new("RGBA", (ancho * SS, alto * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cy = alto * SS / 2.0
    blanco = (255, 255, 255, 255)
    if punteada:
        x = 4
        while x < ancho:
            d.rounded_rectangle((x * SS, cy - 2.5 * SS, min(ancho, x + 16) * SS, cy + 2.5 * SS), radius=2 * SS, fill=blanco)
            x = x + 28
    else:
        azar = random.Random(61)
        x = 0
        while x < ancho:
            g = azar.uniform(2.6, 3.6)
            d.ellipse((x * SS - g * SS, cy - g * SS, x * SS + g * SS, cy + g * SS), fill=blanco)
            x = x + 1
    return img.resize((ancho, alto), Image.LANCZOS)


def mapa_chincheta():
    """Chincheta vista desde arriba: cabeza con volumen en grises (se tiñe del
    color de la hermana) y su sombra en el corcho."""
    lado = 44
    img = Image.new("RGBA", (lado * SS, lado * SS), (0, 0, 0, 0))
    sombra = Image.new("L", (lado * SS, lado * SS), 0)
    ImageDraw.Draw(sombra).ellipse((14 * SS, 16 * SS, 40 * SS, 42 * SS), fill=120)
    sombra = sombra.filter(ImageFilter.GaussianBlur(3 * SS))
    img.paste((20, 12, 6, 255), (0, 0), sombra)
    d = ImageDraw.Draw(img)
    for k in range(14, 0, -1):
        v = int(150 + 105 * (1 - k / 14.0))
        off = (14 - k) * 0.35
        d.ellipse(((22 - k + off - 2) * SS, (20 - k + off - 2) * SS, (22 + k + off - 2) * SS, (20 + k + off - 2) * SS), fill=(v, v, v, 255))
    d.ellipse((13 * SS, 11 * SS, 19 * SS, 17 * SS), fill=(255, 255, 255, 230))
    return img.resize((lado, lado), Image.LANCZOS)


def mapa_polaroid():
    """Polaroid del mapa, a su medida (MAPA_POL): blanco roto, ventana cuadrada
    transparente con el canto de la emulsión y pie ancho para el plan."""
    ancho, alto = MAPA_POL
    b = MAPA_BORDE
    vw, vh = MAPA_VENTANA
    img = Image.new("RGBA", (ancho * SS, alto * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, ancho * SS - 1, alto * SS - 1), radius=4 * SS, fill=POLAROID_BLANCO + (255,))
    ventana = (b * SS, b * SS, (b + vw) * SS - 1, (b + vh) * SS - 1)
    d.rectangle(ventana, fill=(0, 0, 0, 0))
    d.rectangle(ventana, outline=mezclar(POLAROID_BLANCO, (120, 104, 90), 0.35) + (255,), width=SS)
    return img.resize((ancho, alto), Image.LANCZOS)


def mapa_sombra():
    """Sombra suave de la polaroid sobre el corcho (40 px de margen)."""
    ancho, alto = MAPA_POL[0] + 80, MAPA_POL[1] + 80
    alfa = Image.new("L", (ancho, alto), 0)
    ImageDraw.Draw(alfa).rectangle((40, 40, ancho - 40, alto - 40), fill=150)
    alfa = alfa.filter(ImageFilter.GaussianBlur(12))
    img = Image.new("RGBA", (ancho, alto), (30, 18, 8, 255))
    img.putalpha(alfa)
    return img


def mapa_hueco():
    """Hueco de una tarde: marco punteado blanco (se tiñe de tinta), del tamaño de
    la polaroid del mapa a 0,32 (MAPA_HUECO)."""
    ancho, alto = MAPA_HUECO
    img = Image.new("RGBA", (ancho * SS, alto * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((2 * SS, 2 * SS, (ancho - 2) * SS, (alto - 2) * SS), radius=6 * SS, fill=(255, 255, 255, 40))
    lados = [((6, 3), (ancho - 6, 3)), ((ancho - 3, 6), (ancho - 3, alto - 6)),
             ((ancho - 6, alto - 3), (6, alto - 3)), ((3, alto - 6), (3, 6))]
    for (x0, y0), (x1, y1) in lados:
        largo = math.hypot(x1 - x0, y1 - y0)
        t = 0.0
        while t < largo:
            t1 = min(largo, t + 9)
            a = (x0 + (x1 - x0) * t / largo, y0 + (y1 - y0) * t / largo)
            b = (x0 + (x1 - x0) * t1 / largo, y0 + (y1 - y0) * t1 / largo)
            d.line((a[0] * SS, a[1] * SS, b[0] * SS, b[1] * SS), fill=(255, 255, 255, 255), width=3 * SS)
            t = t + 15
    return img.resize((ancho, alto), Image.LANCZOS)


def mapa_sello():
    """Sello de tinta de una tarde ya jugada: doble aro con la tinta irregular
    (blanco, se tiñe según la rama). El texto «TARDE n» lo pone Ren'Py."""
    lado = 132
    azar = random.Random(71)
    forma = Image.new("L", (lado * SS, lado * SS), 0)
    d = ImageDraw.Draw(forma)
    c = lado * SS / 2.0
    for r, g in ((60, 6), (50, 2)):
        d.ellipse((c - r * SS, c - r * SS, c + r * SS, c + r * SS), outline=255, width=g * SS)
    forma = forma.resize((lado, lado), Image.LANCZOS)
    valores = []
    for i in range(lado * lado):
        valores.append(azar.randint(150, 255))
    grano = Image.new("L", (lado, lado))
    grano.putdata(valores)
    grano = grano.filter(ImageFilter.GaussianBlur(0.8))
    img = Image.new("RGBA", (lado, lado), (255, 255, 255, 255))
    img.putalpha(ImageChops.multiply(forma, grano))
    return img


def estilo_mapa():
    """Solo las piezas del mapa del hub del Cap. 2 (U04a), en game/ui/album/."""
    guardar(mapa_corcho(), "album/mapa_corcho.png")
    guardar(mapa_plano(), "album/mapa_plano.png")
    guardar(mapa_casa(), "album/mapa_casa.png")
    guardar(mapa_ruta(True), "album/mapa_ruta.png")
    guardar(mapa_ruta(False), "album/mapa_ruta_tinta.png")
    guardar(mapa_chincheta(), "album/mapa_chincheta.png")
    guardar(mapa_polaroid(), "album/mapa_polaroid.png")
    guardar(mapa_sombra(), "album/mapa_sombra.png")
    guardar(mapa_hueco(), "album/mapa_hueco.png")
    guardar(mapa_sello(), "album/mapa_sello.png")


# Calendario de hojas (U05, screen calendario_hoja en 13b_cortinillas_album.rpy). Es
# el de Yotsuba, que lleva la cuenta: la cabecera va en su verde. CAL_* están copiados
# en el .rpy: cambia los dos sitios.
CAL_HOJA = (420, 470)
CAL_TAPA = (460, 100)
CAL_SOMBRA = 40                   # margen de la sombra de la base


def papel_liso(ancho, alto):
    """Papel del álbum a medida (la tesela repetida)."""
    papel = album_papel()
    capa = Image.new("RGB", (ancho, alto))
    for x in range(0, ancho, PAPEL_LADO):
        for y in range(0, alto, PAPEL_LADO):
            capa.paste(papel, (x, y))
    return capa.convert("RGBA")


def album_cal_hoja():
    """Una hoja: papel con el borde de arriba rasgado (se ve al arrancarla; pegada,
    lo tapa la cabecera) y un canto fino para separarla de la de debajo."""
    ancho, alto = CAL_HOJA
    azar = random.Random(55)
    pts = [E(0, alto)]
    for x in range(0, ancho + 1, 7):
        pts.append(E(x, azar.randint(2, 15)))
    pts.append(E(ancho, alto))
    forma = Image.new("L", (ancho * SS, alto * SS), 0)
    ImageDraw.Draw(forma).polygon(pts, fill=255)
    forma = forma.resize((ancho, alto), Image.LANCZOS)
    img = papel_liso(ancho, alto)
    canto = mezclar(PAPEL_COLOR, (120, 96, 74), 0.45) + (255,)
    ImageDraw.Draw(img).line((0, 0, 0, alto - 1, ancho - 1, alto - 1, ancho - 1, 0), fill=canto, width=2)
    img.putalpha(forma)
    return img


def album_cal_base():
    """El cartón de detrás, con su sombra: asoma 20 px a los lados y abajo."""
    ancho, alto = CAL_TAPA[0], CAL_HOJA[1] + 90
    m = CAL_SOMBRA
    alfa = Image.new("L", (ancho + 2 * m, alto + 2 * m), 0)
    ImageDraw.Draw(alfa).rounded_rectangle((m, m + 8, m + ancho, m + alto + 8), radius=12, fill=170)
    img = Image.new("RGBA", alfa.size, (20, 12, 8, 255))
    img.putalpha(alfa.filter(ImageFilter.GaussianBlur(12)))
    carton = Image.new("RGBA", (ancho, alto), mezclar(PAPEL_COLOR, (120, 92, 66), 0.55) + (255,))
    carton.putalpha(mascara_redondeada(ancho, alto, 12))
    img.alpha_composite(carton, (m, m))
    return img


def album_cal_tapa():
    """La cabecera: tira del verde de Yotsuba con las dos grapas que sujetan las hojas."""
    ancho, alto = CAL_TAPA
    img = Image.new("RGBA", (ancho, alto), mezclar(COLORES_HERMANAS[3], (40, 70, 50), 0.30) + (255,))
    d = ImageDraw.Draw(img)
    d.rectangle((0, alto - 5, ancho, alto), fill=mezclar(COLORES_HERMANAS[3], (20, 40, 30), 0.55) + (255,))
    for x in (70, ancho - 70):
        d.rounded_rectangle((x - 22, 12, x + 22, 20), radius=4, fill=(226, 222, 214, 255))
    img.putalpha(mascara_redondeada(ancho, alto + 12, 12).crop((0, 0, ancho, alto)))
    return img


# Menú principal del Cap. 2 (U05, 06b_menu_cap2.rpy): el álbum abierto. Es UN solo PNG
# de pantalla completa que va DELANTE de las cinco: la ventana de la foto es
# transparente y su marco tapa el corte de los sprites. MENU2_* están copiados en el
# .rpy (MENU2_VENTANA, MENU2_FILA_Y, MENU2_FILA_H): cambia los dos sitios.
MENU2_LOMO = 740                         # x del pliegue entre las dos páginas
MENU2_FOTO = (1335, 500, 1090, 890)      # centro x, centro y, ancho y alto de la polaroid
MENU2_MARCO = (32, 124)                  # borde y pie
MENU2_GIRO = 1.2                         # grados (antihorario)
MENU2_FILA_Y, MENU2_FILA_H, MENU2_FILAS = 476, 86, 6


def album_menu2():
    """Las dos páginas, el pliegue, los renglones de la lista y la polaroid grande
    pegada con una washi de cada hermana."""
    img = papel_liso(1920, 1080)

    # pliegue: la página se hunde hacia el lomo
    sombra = Image.new("L", (1920, 1), 0)
    for x in range(1920):
        lejos = abs(x - MENU2_LOMO)
        sombra.putpixel((x, 0), int(95 * math.exp(-lejos / 38.0)))
    oscuro = Image.new("RGBA", (1920, 1080), (70, 48, 34, 255))
    oscuro.putalpha(sombra.resize((1920, 1080)))
    img = Image.alpha_composite(img, oscuro)

    # renglones a lápiz, uno por opción
    azar = random.Random(77)
    d = ImageDraw.Draw(img)
    for k in range(MENU2_FILAS):
        y = MENU2_FILA_Y + MENU2_FILA_H * (k + 1) - 10
        pts = []
        for x in range(92, 662, 10):
            pts.append((x, y + azar.uniform(-0.8, 0.8)))
        d.line(pts, fill=mezclar(PAPEL_COLOR, (96, 74, 58), 0.38) + (255,), width=2)

    # polaroid girada: sombra, marco y hueco
    cx, cy, ancho, alto = MENU2_FOTO
    borde, pie = MENU2_MARCO
    marco = Image.new("L", (ancho * 2, alto * 2), 255)
    hueco = Image.new("L", (ancho * 2, alto * 2), 0)
    ImageDraw.Draw(hueco).rectangle((borde * 2, borde * 2, (ancho - borde) * 2, (alto - pie) * 2), fill=255)

    def girada(mascara):
        g = mascara.rotate(MENU2_GIRO, resample=Image.BICUBIC, expand=True)
        g = g.resize((g.width // 2, g.height // 2), Image.LANCZOS)
        capa = Image.new("L", (1920, 1080), 0)
        capa.paste(g, (cx - g.width // 2, cy - g.height // 2))
        return capa

    marco = girada(marco)
    hueco = girada(hueco)
    negro = Image.new("RGBA", (1920, 1080), (40, 24, 14, 255))
    negro.putalpha(ImageChops.offset(marco, 4, 10).filter(ImageFilter.GaussianBlur(14)).point(lambda v: v * 130 // 255))
    img = Image.alpha_composite(img, negro)
    blanco = Image.new("RGBA", (1920, 1080), POLAROID_BLANCO + (255,))
    blanco.putalpha(marco)
    img = Image.alpha_composite(img, blanco)
    canto = ImageChops.subtract(hueco.filter(ImageFilter.MaxFilter(5)), hueco)
    linea = Image.new("RGBA", (1920, 1080), (120, 104, 90, 255))
    linea.putalpha(canto.point(lambda v: v * 90 // 255))
    img = Image.alpha_composite(img, linea)
    img.putalpha(ImageChops.invert(hueco))

    # una washi de cada hermana sujeta el borde de arriba
    for k in range(5):
        nombre, motivo, semilla = HERMANAS[k]
        tira = album_washi(motivo, COLORES_HERMANAS[k], semilla).resize((150, 40), Image.LANCZOS)
        tira = tira.rotate([38, -5, 3, -4, -36][k], resample=Image.BICUBIC, expand=True)
        x = cx + [-520, -262, 0, 262, 522][k]
        y = cy - alto // 2 + [14, 6, 0, -6, 2][k]
        capa = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
        capa.paste(tira, (x - tira.width // 2, max(0, y - tira.height // 2)))
        img = Image.alpha_composite(img, capa)
    return img


def estilo_album():
    """«Álbum de primavera» del Cap. 2, en game/ui/album/. Las recetas nuevas
    (U02, U03...) se añaden aquí con guardar(..., "album/<nombre>.png")."""
    guardar(album_polaroid(), "album/polaroid.png")
    guardar(album_polaroid_foto(), "album/polaroid_foto.png")
    guardar(album_visor(), "album/visor.png")
    guardar(album_caja_mascara(), "album/caja_mascara.png")
    guardar(album_papel(), "album/papel.png")
    for k in range(5):
        nombre, motivo, semilla = HERMANAS[k]
        guardar(album_washi(motivo, COLORES_HERMANAS[k], semilla), "album/washi_" + nombre + ".png")
    guardar(album_obturador_mascara(), "album/obturador_mascara.png")
    guardar(album_obturador_laminas(), "album/obturador_laminas.png")
    guardar(album_cal_hoja(), "album/cal_hoja.png")
    guardar(album_cal_base(), "album/cal_base.png")
    guardar(album_cal_tapa(), "album/cal_tapa.png")
    guardar(album_menu2(), "album/menu2_pagina.png")
    guardar(album_mj_columna(), "album/mj_columna.png")
    guardar(album_mj_destello(), "album/mj_destello.png")
    guardar(album_mj_cinta(), "album/mj_cinta.png")
    for k in range(5):
        nombre, motivo, semilla = HERMANAS[k]
        guardar(album_mj_polaroid(motivo, COLORES_HERMANAS[k], semilla), "album/mj_polaroid_" + nombre + ".png")
    estilo_mapa()


ESTILOS = {"cap1": estilo_cap1, "album": estilo_album, "mapa": estilo_mapa}


if __name__ == "__main__":
    pedidos = sys.argv[1:]
    if not pedidos:
        pedidos = ["cap1", "album"]
    for pedido in pedidos:
        if pedido not in ESTILOS:
            sys.exit("Estilo desconocido: " + pedido + " (cap1, album o mapa)")
        ESTILOS[pedido]()
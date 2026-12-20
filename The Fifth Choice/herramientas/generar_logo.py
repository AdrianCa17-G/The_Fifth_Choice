#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generar_logo.py — Arma el logo del menú con tus propios sprites.
Uso (desde herramientas/):
  python generar_logo.py        logo del Cap. 1  →  ../game/images/Logo_Menu_v2.png
  python generar_logo.py cap2   logo del Cap. 2  →  ../game/images/Logo_Menu_cap2.png
El del Cap. 2 (U05) lleva la misma composición con los sprites de calle (c2_neutral),
los detalles del álbum (esquinas de foto y una tira de washi bajo el título) y los
textos pequeños en azul, porque va sobre papel. Si cambian los sprites (A23), basta
con cambiar SPRITES["cap2"] y volver a ejecutarlo.
"""
import os
import sys
import math
import random
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

JUEGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "game")
SALIDAS = {"cap1": "Logo_Menu_v2.png", "cap2": "Logo_Menu_cap2.png"}
SPRITES = {"cap1": "{h}_sprites/{h}_neutral.png", "cap2": "{h}_sprites/cap2/{h}_c2_neutral.png"}
FUENTE_TITULO = os.path.join(JUEGO, "fonts", "ShipporiMinchoB1-SemiBold.ttf")
FUENTE_JP = os.path.join(JUEGO, "fonts", "NotoSansJP-Regular.ttf")
FUENTE_SUB = os.path.join(JUEGO, "fonts", "MPLUSRounded1c-Bold.ttf")

HERMANAS = ["ichika", "nino", "miku", "yotsuba", "itsuki"]
COLORES = [(255, 183, 197), (195, 155, 211), (93, 173, 226), (88, 214, 141), (236, 112, 99)]
AZUL = (27, 22, 80)
ROSA = (255, 150, 190)
BLANCO = (255, 255, 255)
ANCHO, ALTO = 1400, 1000


def silueta(hermana, color, estilo):
    ruta = os.path.join(JUEGO, "images", "sprites", SPRITES[estilo].format(h=hermana))
    entero = Image.open(ruta).convert("RGBA")
    # Filas añadidas sobre el lienzo 760×930 (lazo, ahoge), como sprite_busto en 07_ui.rpy
    extra = max(0, entero.height - 930)
    sprite = entero.crop((100, 0, 660, 430 + extra))
    w, h = sprite.size
    desvanecer = Image.new("L", (w, h), 255)
    px = desvanecer.load()
    for y in range(300 + extra, h):
        v = int(255 * (1 - (y - 300 - extra) / float(h - 300 - extra)))
        for x in range(w):
            px[x, y] = v
    alfa = ImageChops.multiply(sprite.getchannel("A"), desvanecer)
    forma = Image.new("RGBA", (w, h), color + (255,))
    forma.putalpha(alfa)
    borde = Image.new("RGBA", (w, h), BLANCO + (255,))
    borde.putalpha(alfa.filter(ImageFilter.MaxFilter(9)))
    return Image.alpha_composite(borde, forma), extra


def flor_pequena(d, cx, cy, r, color):
    for k in range(5):
        ang = k * 2 * math.pi / 5 - math.pi / 2
        px = cx + 0.55 * r * math.cos(ang)
        py = cy + 0.55 * r * math.sin(ang)
        d.ellipse((px - 0.5 * r, py - 0.5 * r, px + 0.5 * r, py + 0.5 * r), fill=color + (255,))


def capa_vacia():
    return Image.new("RGBA", (ANCHO, ALTO), (0, 0, 0, 0))


def esquina(d, x, y, sx, sy, lado=70):
    """Esquina de álbum (cantonera): un triángulo de papel que sujeta la foto."""
    d.polygon([(x, y), (x + sx * lado, y), (x, y + sy * lado)], fill=(214, 190, 160, 255))
    d.line([(x + sx * lado, y), (x, y + sy * lado)], fill=(176, 148, 118, 255), width=4)


def componer(estilo="cap1"):
    cap2 = estilo == "cap2"
    color_sub = BLANCO
    if cap2:
        color_sub = AZUL
    lienzo = capa_vacia()

    # "5" grande y pálido detrás
    c5 = capa_vacia()
    f5 = ImageFont.truetype(FUENTE_TITULO, 560)
    ImageDraw.Draw(c5).text((ANCHO // 2, 330), "5", font=f5, fill=ROSA + (150,), anchor="mm")
    lienzo = Image.alpha_composite(lienzo, c5)

    # aro rosa detrás de las siluetas
    aro = capa_vacia()
    ImageDraw.Draw(aro).arc((300, 40, 1100, 840), start=180, end=360, fill=ROSA + (200,), width=8)
    lienzo = Image.alpha_composite(lienzo, aro.filter(ImageFilter.GaussianBlur(0.8)))

    # las cinco siluetas (la del centro se dibuja al final, por delante)
    ancho_s = 330
    paso = 215
    x0 = (ANCHO - (ancho_s + paso * 4)) // 2
    for idx in [0, 4, 1, 3, 2]:
        s, extra = silueta(HERMANAS[idx], COLORES[idx], estilo)
        s = s.resize((ancho_s, int(s.height * ancho_s / s.width)), Image.LANCZOS)
        sube = round(extra * ancho_s / 560)  # 560 = ancho del recorte
        lienzo.alpha_composite(s, (x0 + idx * paso, 170 - sube))

    if cap2:
        # la foto de las cinco, sujeta al álbum por cuatro cantoneras
        cant = capa_vacia()
        dc = ImageDraw.Draw(cant)
        esquina(dc, 150, 36, 1, 1)
        esquina(dc, ANCHO - 150, 36, -1, 1)
        lienzo = Image.alpha_composite(lienzo, cant)
        # tira de washi bajo el título, detrás de las letras
        washi = Image.new("RGBA", (1180, 120), ROSA + (170,))
        dw = ImageDraw.Draw(washi)
        for x in range(-60, 1180, 34):
            dw.line((x, 120, x + 60, 0), fill=BLANCO + (90,), width=8)
        washi = washi.rotate(1.5, resample=Image.BICUBIC, expand=True)
        capa_w = capa_vacia()
        capa_w.paste(washi, (ANCHO // 2 + 30 - washi.width // 2, 716 - washi.height // 2))
        lienzo = Image.alpha_composite(lienzo, capa_w)

    # título con resplandor rosa
    titulo = "Fifth Choice"
    f_t = ImageFont.truetype(FUENTE_TITULO, 175)
    glow = capa_vacia()
    ImageDraw.Draw(glow).text((ANCHO // 2 + 30, 650), titulo, font=f_t, fill=ROSA + (255,),
                              anchor="mm", stroke_width=22, stroke_fill=ROSA + (255,))
    brillo = glow.filter(ImageFilter.GaussianBlur(12))
    if cap2:
        # sobre papel se vería el borde gris del desenfoque: color plano + alfa
        brillo = Image.new("RGBA", (ANCHO, ALTO), (255, 226, 236, 255))
        brillo.putalpha(glow.getchannel("A").filter(ImageFilter.GaussianBlur(7)))
    lienzo = Image.alpha_composite(lienzo, brillo)

    texto = capa_vacia()
    dt = ImageDraw.Draw(texto)
    dt.text((ANCHO // 2 + 30, 650), titulo, font=f_t, fill=AZUL + (255,),
            anchor="mm", stroke_width=10, stroke_fill=BLANCO + (255,))
    f_the = ImageFont.truetype(FUENTE_TITULO, 100)
    dt.text((ANCHO // 2 - 560, 550), "The", font=f_the, fill=AZUL + (255,),
            anchor="ls", stroke_width=7, stroke_fill=BLANCO + (255,))
    lienzo = Image.alpha_composite(lienzo, texto)

    # trazo curvo y cinco flores, una por hermana
    detalle = capa_vacia()
    dd = ImageDraw.Draw(detalle)
    dd.arc((250, 640, 1150, 920), start=25, end=155, fill=ROSA + (255,), width=10)
    for k in range(5):
        flor_pequena(dd, ANCHO // 2 + (k - 2) * 78, 842, 26, COLORES[k])
    lienzo = Image.alpha_composite(lienzo, detalle)

    # subtítulos
    sub = capa_vacia()
    ds = ImageDraw.Draw(sub)
    ds.text((ANCHO // 2, 944), "五等分の花嫁", font=ImageFont.truetype(FUENTE_JP, 40),
            fill=color_sub + (255,), anchor="mm")
    ds.text((ANCHO // 2, 991 - 8 * cap2), "QUINTESSENTIAL QUINTUPLETS FAN GAME",
            font=ImageFont.truetype(FUENTE_SUB, 26), fill=color_sub + (255,), anchor="mm")
    lienzo = Image.alpha_composite(lienzo, sub)

    # pétalos sueltos
    azar = random.Random(7)
    pet = capa_vacia()
    dp = ImageDraw.Draw(pet)
    for _ in range(16):
        x = azar.randint(180, ANCHO - 180)
        y = azar.randint(60, 860)
        r = azar.randint(7, 14)
        dp.ellipse((x - r, y - r // 2, x + r, y + r // 2), fill=ROSA + (190,))
    return Image.alpha_composite(pet, lienzo)


if __name__ == "__main__":
    estilo = "cap1"
    if len(sys.argv) > 1:
        estilo = sys.argv[1]
    if estilo not in SALIDAS:
        sys.exit("Estilo desconocido: " + estilo + " (cap1 o cap2)")
    salida = os.path.join(JUEGO, "images", SALIDAS[estilo])
    logo = componer(estilo)
    logo = logo.crop(logo.getbbox())
    logo.thumbnail((1280, 1280), Image.LANCZOS)
    logo.save(salida)
    print("Guardado:", salida, logo.size)
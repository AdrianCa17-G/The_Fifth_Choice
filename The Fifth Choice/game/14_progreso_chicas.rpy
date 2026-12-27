################################################################################
##  14_progreso_chicas.rpy — Barra de progreso de las chicas (cierre de capítulo)
##
##  Muestra la afinidad de cada hermana como % = puntos × 10. SOLO LEE puntos_*:
##  aquí nunca se suma ni se escribe un punto.
##
##  USO:   call progreso_chicas            (tras call cortinilla_cap1_fin)
##  Con ui_estilo "album" (Cap. 2, U06) sale la variante «páginas del álbum»
##  (progreso_album), con techo del 60 % y la leyenda. El Cap. 1 no cambia.
##  PRUEBA: consola (Shift+O) → jump progreso_chicas_prueba
##          consola (Shift+O) → jump progreso_album_prueba
################################################################################

## Mejor % alcanzado con cada hermana en cualquier partida (U07: tarjetas de
## Finales). Solo sube; se escribe en progreso_chicas, al cerrar el capítulo.
default persistent.prog_mejor = {}

init python:

    ## Umbral → imagen. Para estrenar un umbral basta con crear el PNG: si falta,
    ## prog_imagen usa el del umbral inferior. 10 % no tiene imagen: es la
    ## silueta con contorno (tratamiento, no archivo). Hasta 30 la foto es del
    ## Cap. 1; 40 y 60 son los sprites de calle del Cap. 2.
    PROG_IMAGEN = {
        "ichika": {
            0: "images/sprites/ichika_sprites/ichika_neutral.png",
            30: "images/sprites/ichika_sprites/ichika_sonriendo.png",
            40: "images/sprites/ichika_sprites/cap2/ichika_c2_sonriendo.png",
            60: "images/sprites/ichika_sprites/cap2/ichika_c2_radiante.png",
            90: "images/sprites/ichika_sprites/ichika_boda.png",
            100: "images/sprites/ichika_sprites/ichika_boda_ramo.png",
        },
        "nino": {
            0: "images/sprites/nino_sprites/nino_neutral.png",
            30: "images/sprites/nino_sprites/nino_pillada.png",
            40: "images/sprites/nino_sprites/cap2/nino_c2_sonriendo.png",
            60: "images/sprites/nino_sprites/cap2/nino_c2_radiante.png",
            90: "images/sprites/nino_sprites/nino_boda.png",
            100: "images/sprites/nino_sprites/nino_boda_ramo.png",
        },
        "miku": {
            0: "images/sprites/miku_sprites/miku_neutral.png",
            30: "images/sprites/miku_sprites/miku_animada.png",
            40: "images/sprites/miku_sprites/cap2/miku_c2_sonriendo.png",
            60: "images/sprites/miku_sprites/cap2/miku_c2_radiante.png",
            90: "images/sprites/miku_sprites/miku_boda.png",
            100: "images/sprites/miku_sprites/miku_boda_ramo.png",
        },
        "yotsuba": {
            0: "images/sprites/yotsuba_sprites/yotsuba_neutral.png",
            30: "images/sprites/yotsuba_sprites/yotsuba_sonriendo.png",
            40: "images/sprites/yotsuba_sprites/cap2/yotsuba_c2_sonriendo.png",
            60: "images/sprites/yotsuba_sprites/cap2/yotsuba_c2_radiante.png",
            90: "images/sprites/yotsuba_sprites/yotsuba_boda.png",
            100: "images/sprites/yotsuba_sprites/yotsuba_boda_ramo.png",
        },
        "itsuki": {
            0: "images/sprites/itsuki_sprites/itsuki_neutral.png",
            30: "images/sprites/itsuki_sprites/itsuki_sonriendo.png",
            40: "images/sprites/itsuki_sprites/cap2/itsuki_c2_sonriendo.png",
            60: "images/sprites/itsuki_sprites/cap2/itsuki_c2_radiante.png",
            90: "images/sprites/itsuki_sprites/itsuki_boda.png",
            100: "images/sprites/itsuki_sprites/itsuki_boda_ramo.png",
        },
    }

    ## Flores-marca sobre la barra (sin texto: no adelantan qué hay en cada una).
    PROG_MARCAS = [30, 60, 90, 100]

    ## Tiempos (s). PROG_PASO = segundos por cada 1 % de llenado.
    PROG_ENTRA   = 0.6
    PROG_ESCALON = 0.15
    PROG_LLENADO = 1.8
    PROG_PASO    = 0.025
    PROG_RESPIRO_CALIDA = 1.4
    PROG_RESPIRO_TIBIA  = 0.8
    PROG_TOTAL_MIN = 2.4

    ## Stings de hub completado: el golpe NO está al principio del .ogg, sino en
    ## su «sello» (HUBC_RITMOS[rama]["sello"]: 1,20 s cálida, 0,70 s tibia). Se
    ## lanzan antes para que el golpe caiga en el cruce del umbral.
    ## Duración de cada .ogg: copiada de Pista(...) en j_completado
    ## (herramientas/generar_cortinillas.py). Si cambia allí, cambia aquí.
    PROG_STING_DUR = {"calida": 3.2, "tibia": 1.9}
    ## El siguiente sting puede entrar este tanto antes de que acabe el anterior,
    ## que se funde en ese tiempo en vez de cortarse.
    PROG_STING_SOLAPE = 0.6

    def prog_sonar(jingle):
        """Como cort_sonar, pero fundiendo el sting que siga sonando."""
        ruta = "audio/sfx/cort_" + jingle + ".ogg"
        if renpy.loadable(ruta):
            renpy.music.play(ruta, channel="cortinilla", loop=False, fadeout=PROG_STING_SOLAPE, relative_volume=CORT_VOLUMEN)

    def prog_valores():
        """Porcentaje de cada hermana, leído de puntos_* (sin escribirlos)."""
        valores = {}
        for h in PETALO_ORDEN:
            pct = getattr(store, "puntos_" + h) * 10
            pct = max(0, min(100, pct))
            valores[h] = pct
        return valores

    def prog_tratamiento(pct):
        if pct >= 30:
            return "retrato"
        if pct >= 10:
            return "contorno"
        return "silueta"

    def prog_imagen(h, pct):
        """Imagen del umbral más alto alcanzado cuyo archivo exista."""
        tabla = PROG_IMAGEN[h]
        for umbral in sorted(tabla.keys(), reverse=True):
            if umbral <= pct and renpy.loadable(tabla[umbral]):
                return tabla[umbral]
        return tabla[0]

    def prog_linea(valores):
        """Línea de tiempo de la animación, calculada una vez al abrir."""
        linea = {}
        t = PROG_LLENADO
        ## Primer segundo en que el canal cortinilla queda libre (menos el fundido).
        libre = 0.0
        for i, h in enumerate(PETALO_ORDEN):
            pct = valores[h]
            d = dict(entra=PROG_ENTRA + i * PROG_ESCALON, inicio=None, dur=0.0,
                     sting_t=None, jingle=None, cambios=[])
            if pct > 0:
                if pct >= 30:
                    rama = "calida"
                    cruce = PROG_PASO * 30
                    d["jingle"] = "completado_" + h
                    respiro = PROG_RESPIRO_CALIDA
                else:
                    rama = "tibia"
                    cruce = PROG_PASO * 10
                    d["jingle"] = "completado_" + h + "_tibia"
                    respiro = PROG_RESPIRO_TIBIA
                golpe = HUBC_RITMOS[rama]["sello"]
                ## La barra espera si el sting anterior aún no ha terminado.
                t = max(t, libre + golpe - cruce)
                d["inicio"] = t
                d["dur"] = PROG_PASO * pct
                d["sting_t"] = t + cruce - golpe
                libre = d["sting_t"] + PROG_STING_DUR[rama] - PROG_STING_SOLAPE
                anterior = prog_imagen(h, 0)
                ## Un cambio por umbral con imagen propia (30, 40, 60…), no por flor.
                for u in sorted(PROG_IMAGEN[h]):
                    if u <= pct:
                        ruta = prog_imagen(h, u)
                        if ruta != anterior:
                            d["cambios"].append((t + PROG_PASO * u, ruta))
                            anterior = ruta
                t = t + d["dur"] + respiro
            linea[h] = d
        linea["total"] = max(t, PROG_TOTAL_MIN)
        return linea

    ## --- Cap. 2 (U06) y tarjetas de Finales (U07) ---------------------------
    ## Techo del Cap. 2: dos cálidas. El 90 y el 100 se ven en la barra, apagados.
    PROG_TECHO_CAP2 = 60

    def prog_techo(valores, techo=PROG_TECHO_CAP2):
        recortados = {}
        for h in valores:
            recortados[h] = min(valores[h], techo)
        return recortados

    def prog_velo(pct):
        """Velo de la tarjeta de Finales: baja solo con cada punto; 0 al 100 %."""
        return 0.85 * (1.0 - pct / 100.0)

    def prog_subir_mejor(mejor, valores):
        """El máximo por hermana: rejugar peor no lo baja."""
        nuevo = dict(mejor or {})
        for h in valores:
            nuevo[h] = max(nuevo.get(h, 0), valores[h])
        return nuevo

    def prog_mejor_calc(h, mejor, cap1_estado, ultimo, completa):
        """Mejor % de una hermana. Las partidas que terminaron el Cap. 1 antes de
        prog_mejor (v1.1 incluida) cuentan por cap1_estado o prog_ultimo."""
        if completa:
            return 100
        pct = 0
        if mejor:
            pct = mejor.get(h, 0)
        if cap1_estado:
            pct = max(pct, cap1_estado.get("puntos_" + h, 0) * 10)
        if ultimo:
            pct = max(pct, ultimo.get(h, 0))
        ## Por puntos no se pasa de 90: el 100 es solo el final conseguido.
        return max(0, min(90, pct))

    def prog_mejor_pct(h):
        return prog_mejor_calc(h, persistent.prog_mejor, persistent.cap1_estado, persistent.prog_ultimo,
                               getattr(persistent, "ruta_" + h + "_completa", False))

    def prog_guardar_mejor(valores):
        """Al cerrar un capítulo (ya no se vuelve atrás). Nunca dentro de un Replay."""
        if store._in_replay:
            return
        persistent.prog_mejor = prog_subir_mejor(persistent.prog_mejor, valores)

    ## --- Geometría (1920×1080) ------------------------------------------------
    PROG_TARJ_W    = 300
    PROG_TARJ_H    = 500
    PROG_TARJ_SEP  = 40
    PROG_TARJ_X0   = (1920 - 5 * PROG_TARJ_W - 4 * PROG_TARJ_SEP) // 2
    PROG_TARJ_Y    = 360
    PROG_RETRATO_H = 300
    PROG_NOMBRE_Y  = PROG_RETRATO_H + 12
    PROG_BARRA_W   = 260
    PROG_BARRA_X   = (PROG_TARJ_W - PROG_BARRA_W) // 2
    PROG_BARRA_Y   = 392
    PROG_PCT_Y     = 418
    PROG_APAGADO   = "#4A3D5C"
    PROG_GRIS      = "#6E6878"
    ## Centro vertical de las dos líneas diagonales (en x = 960).
    PROG_LINEA_ARRIBA = 250
    PROG_LINEA_ABAJO  = 960

    ## --- Álbum (Cap. 2, U06): misma rejilla de tarjetas (PROG_TARJ_*) -------
    ## Cada tarjeta es una polaroid (foto + POLAROID_BORDE/PIE de 07_ui.rpy) con
    ## su washi encima, y debajo la barra: una cinta de washi sobre una guía a lápiz.
    PROG_ALB_FOTO_W  = PROG_TARJ_W - 2 * POLAROID_BORDE           # 260
    PROG_ALB_FOTO_H  = 284
    PROG_ALB_POL_H   = PROG_ALB_FOTO_H + 2 * POLAROID_BORDE + POLAROID_PIE   # 380
    PROG_ALB_NOMBRE_Y = POLAROID_BORDE + PROG_ALB_FOTO_H + (POLAROID_BORDE + POLAROID_PIE) // 2
    PROG_ALB_BARRA_W = 260
    PROG_ALB_BARRA_H = 32
    PROG_ALB_BARRA_X = (PROG_TARJ_W - PROG_ALB_BARRA_W) // 2
    PROG_ALB_BARRA_Y = 404
    PROG_ALB_PCT_Y   = 470
    PROG_ALB_GIRO    = [-1.6, 1.2, -1.1, 1.8, -1.3]
    PROG_ALB_CINTA   = [4, -5, 3, -4, 5]
    PROG_ALB_GRIS     = "#8C8478"     # foto sin revelar (0 %)
    PROG_ALB_APAGADO  = "#B5A898"     # flor-marca a lápiz
    PROG_ALB_TINTA    = "#3E2E24"     # = CORCHO_TINTA / MENU2_TINTA

    ## --- Piezas -----------------------------------------------------------
    def prog_busto(ruta, zoom=PROG_TARJ_W / 580.0):
        """Busto del sprite (mismo recorte que final_sprite), al ancho de la tarjeta.
        Va alineado abajo (prog_capa): el adorno extra sube y la caja lo recorta."""
        return Transform(sprite_busto(ruta)[0], zoom=zoom)

    def prog_silueta(ruta, zoom=PROG_TARJ_W / 580.0):
        return Transform(prog_busto(ruta, zoom), matrixcolor=BrightnessMatrix(-1.0))

    def prog_contorno(ruta, color, zoom=PROG_TARJ_W / 580.0):
        """Ocho copias del busto casi blancas teñidas de su color, desplazadas 4 px:
        el brillo que asoma detrás de la silueta negra. Casi blanco porque su color
        puro no se lee sobre su propio fondo lavado."""
        brillo = ui_mezclar(color, "#FFFFFF", 0.75)
        lleno = Transform(prog_busto(ruta, zoom), matrixcolor=TintMatrix(brillo) * BrightnessMatrix(1.0))
        capas = []
        for dx, dy in [(-4, -4), (0, -4), (4, -4), (-4, 0), (4, 0), (-4, 4), (0, 4), (4, 4)]:
            capas.append(Transform(lleno, xoffset=dx, yoffset=dy))
        return Fixed(*capas, fit_first=True)

    def prog_capa(d, w=PROG_TARJ_W, h=PROG_RETRATO_H):
        """Una capa del retrato: abajo y centrada, recortada a la caja del retrato."""
        caja = Fixed(Transform(d, xalign=0.5, yalign=1.0), xysize=(w, h))
        return Crop((0, 0, w, h), caja)

    def prog_fondo(color, gris):
        """Fondo de la tarjeta: retrato lavado en su color + franja de datos oscura."""
        ## Apagada: gris ciruela medio. Las de 0 % no deben ser lo más brillante.
        if gris:
            color = PROG_GRIS
            claro = PROG_GRIS
        else:
            claro = ui_mezclar(color, "#FFFFFF", 0.35)
        oscuro = ui_mezclar(color, CORT_FONDO, 0.70)
        return Fixed(
            Transform(Solid(claro), xysize=(PROG_TARJ_W, PROG_RETRATO_H)),
            Transform(Solid(oscuro), xysize=(PROG_TARJ_W, PROG_TARJ_H - PROG_RETRATO_H), ypos=PROG_RETRATO_H),
            xysize=(PROG_TARJ_W, PROG_TARJ_H))

    def prog_flor(color):
        return Transform("ui/flor.png", zoom=0.34, matrixcolor=TintMatrix(color))

    def prog_pct_texto(n):
        return Text(str(n) + " %", substitute=False, font=gui.name_text_font, size=56,
                    color="#FFF8FC", outlines=[(4, "#1B1026", 0, 0)])

    def prog_cuenta(st, at, inicio, dur, pct, texto=None):
        """% en vivo para DynamicDisplayable: 0 hasta `inicio`, luego sube a pct.
        texto: función n → Text (por defecto la del Cap. 1)."""
        if texto is None:
            texto = prog_pct_texto
        if st <= inicio:
            return texto(0), 0.05
        if st >= inicio + dur:
            return texto(pct), None
        return texto(int(pct * (st - inicio) / dur)), 1.0 / 30

    ## --- Piezas del álbum (U06) ---------------------------------------------
    def prog_pct_tinta(n, tinta):
        return Text(str(n) + " %", substitute=False, font=gui.libreta_font, size=52, color=tinta)

    def prog_album_piezas(valores):
        """Todo lo caro, una vez por apertura (default en progreso_album)."""
        L = prog_linea(valores)
        z = PROG_ALB_FOTO_W / 580.0
        w = PROG_ALB_FOTO_W
        hh = PROG_ALB_FOTO_H
        piezas = {"L": L, "papel": Tile("ui/album/papel.png", size=(1920, 1080)),
                  "marco": Frame("ui/album/polaroid.png", POLAROID_BORDE, POLAROID_BORDE,
                                 POLAROID_BORDE, POLAROID_BORDE + POLAROID_PIE),
                  "destello": Transform(Solid("#FFFFFF"), xysize=(w, hh)),
                  "flor_apagada": prog_flor(PROG_ALB_APAGADO)}
        for h in PETALO_ORDEN:
            color = PETALO_COLOR[h]
            neutral = prog_imagen(h, 0)
            ## La washi de la barra: un Frame que conserva los extremos rasgados, a su
            ## alto natural (64) y reducido después, para no deformar su motivo.
            washi = Fixed(Frame("ui/album/washi_" + h + ".png", 28, 0, 28, 0, tile=True),
                          xysize=(PROG_ALB_BARRA_W * 64 // PROG_ALB_BARRA_H, 64))
            piezas[h] = {
                "gris": Transform("ui/album/polaroid_foto.png", xysize=(w, hh), matrixcolor=TintMatrix(PROG_ALB_GRIS)),
                "foto": Transform("ui/album/polaroid_foto.png", xysize=(w, hh),
                                  matrixcolor=TintMatrix(ui_mezclar(color, "#FFFFFF", 0.35))),
                "silueta": prog_capa(prog_silueta(neutral, z), w, hh),
                "contorno": prog_capa(prog_contorno(neutral, color, z), w, hh),
                "retrato": prog_capa(prog_busto(prog_imagen(h, valores[h]), z), w, hh),
                "cambios": [prog_capa(prog_busto(c[1], z), w, hh) for c in L[h]["cambios"]],
                "washi": Transform(washi, zoom=PROG_ALB_BARRA_H / 64.0),
                "flor": prog_flor(TARJETA_TONO[h]),
                ## Compartidas (prog_pagina no ve las variables de progreso_album).
                "marco": piezas["marco"],
                "destello": piezas["destello"],
                "flor_apagada": piezas["flor_apagada"],
            }
        return piezas

    def prog_autocomprobar():
        """Asserts de la lógica pura. La llama progreso_chicas_prueba."""
        assert prog_tratamiento(0) == "silueta"
        assert prog_tratamiento(9) == "silueta"
        assert prog_tratamiento(10) == "contorno"
        assert prog_tratamiento(20) == "contorno"
        assert prog_tratamiento(30) == "retrato"
        assert prog_tratamiento(70) == "retrato"

        assert prog_imagen("nino", 30).endswith("nino_pillada.png")
        assert prog_imagen("ichika", 10).endswith("ichika_neutral.png")
        ## Hasta 30, Cap. 1; 40-50, c2_sonriendo; 60, c2_radiante. Sin los de
        ## boda, el 90 y el 100 caen al radiante.
        for h in PETALO_ORDEN:
            assert prog_imagen(h, 30).find("/cap2/") < 0, h
            assert prog_imagen(h, 40).endswith(h + "_c2_sonriendo.png"), h
            assert prog_imagen(h, 50).endswith(h + "_c2_sonriendo.png"), h
            assert prog_imagen(h, 60).endswith(h + "_c2_radiante.png"), h
            assert prog_imagen(h, 100).endswith(h + "_c2_radiante.png"), h

        L = prog_linea({"ichika": 30, "nino": 0, "miku": 10, "yotsuba": 30, "itsuki": 0})
        assert L["nino"]["inicio"] is None
        assert abs(L["ichika"]["inicio"] - 1.8) < 1e-6
        assert L["miku"]["jingle"] == "completado_miku_tibia"
        assert L["ichika"]["jingle"] == "completado_ichika"
        ## El golpe del sting (su «sello», a 1,20 s cálida / 0,70 s tibia dentro
        ## del .ogg) cae justo cuando la barra cruza el umbral.
        assert abs(L["ichika"]["sting_t"] + 1.20 - (L["ichika"]["inicio"] + 0.75)) < 1e-6
        assert abs(L["miku"]["sting_t"] + 0.70 - (L["miku"]["inicio"] + 0.25)) < 1e-6
        ## Un sting no entra hasta que el anterior casi acabó (solo el fundido de 0,6 s).
        assert L["miku"]["sting_t"] >= L["ichika"]["sting_t"] + 3.2 - 0.6 - 1e-6
        assert L["yotsuba"]["sting_t"] >= L["miku"]["sting_t"] + 1.9 - 0.6 - 1e-6
        assert abs(L["miku"]["inicio"] - 4.4) < 1e-6
        assert abs(L["yotsuba"]["inicio"] - 5.7) < 1e-6
        assert abs(L["total"] - 7.85) < 1e-6

        ceros = {"ichika": 0, "nino": 0, "miku": 0, "yotsuba": 0, "itsuki": 0}
        assert prog_linea(ceros)["total"] == 2.4

        cien = dict(ceros)
        cien["ichika"] = 100
        ## 30 (Cap. 1), 40 (c2_sonriendo) y 60 (c2_radiante); 90/100 no existen.
        assert len(prog_linea(cien)["ichika"]["cambios"]) == 3

        ## --- Cap. 2 (U06) -------------------------------------------------------
        assert prog_techo({"miku": 90, "nino": 60, "itsuki": 10}) == {"miku": 60, "nino": 60, "itsuki": 10}
        L2 = prog_linea(prog_techo({"ichika": 60, "nino": 40, "miku": 10, "yotsuba": 0, "itsuki": 30}))
        assert [c[1].endswith("_c2_radiante.png") for c in L2["ichika"]["cambios"]] == [False, False, True]
        assert L2["nino"]["cambios"][-1][1].endswith("nino_c2_sonriendo.png")
        assert len(L2["itsuki"]["cambios"]) == 1
        assert abs(L2["ichika"]["dur"] - 1.5) < 1e-6

        ## --- Finales (U07) ------------------------------------------------------
        assert abs(prog_velo(30) - 0.595) < 1e-6
        assert abs(prog_velo(60) - 0.34) < 1e-6
        assert prog_velo(100) == 0.0
        assert prog_subir_mejor({"miku": 60}, {"miku": 30, "nino": 10}) == {"miku": 60, "nino": 10}
        assert prog_subir_mejor(None, {"miku": 30}) == {"miku": 30}
        assert prog_mejor_calc("miku", None, None, None, False) == 0
        assert prog_mejor_calc("miku", None, {"puntos_miku": 3}, None, False) == 30
        assert prog_mejor_calc("miku", {"miku": 10}, {"puntos_miku": 3}, {"miku": 10}, False) == 30
        assert prog_mejor_calc("miku", {"miku": 60}, {"puntos_miku": 1}, {"miku": 10}, False) == 60
        assert prog_mejor_calc("miku", None, None, {"miku": 20}, False) == 20
        assert prog_mejor_calc("miku", {"miku": 120}, None, None, False) == 90
        assert prog_mejor_calc("miku", None, None, None, True) == 100

        return True


################################################################################
##  MOVIMIENTOS (todos acaban en alfa 1 / xzoom 1 / zoom 1 o en alfa 0:
##  el último fotograma es el estado estático)
################################################################################

## Sin animación: lo usa el estado estático en lugar de cort_sube y compañía.
transform prog_fijo:
    alpha 1.0

## Texto inclinado como la cortinilla, ya en su sitio (estático de cort_texto).
transform prog_texto_fijo(x, y, xa=0.0):
    subpixel True
    transform_anchor True
    rotate_pad False
    rotate CORT_ANG
    xpos x ypos y xanchor xa yanchor 0.5

transform prog_llena(espera=0.0, dur=0.5):
    xzoom 0.0
    pause espera
    linear dur xzoom 1.0

transform prog_desvanece(espera=0.0, dur=0.4):
    alpha 1.0
    pause espera
    linear dur alpha 0.0

## Imagen intermedia (60/90 si existen): entra y la releva la siguiente.
transform prog_entra_sale(espera=0.0, sale=1.0):
    alpha 0.0
    pause espera
    linear 0.4 alpha 1.0
    pause (max(0.0, sale - espera - 0.4))
    linear 0.4 alpha 0.0

## Contorno que se enciende al cruzar el 10 %.
transform prog_pulso(espera=0.0):
    alpha 0.0
    pause espera
    linear 0.15 alpha 1.0
    linear 0.20 alpha 0.5
    linear 0.30 alpha 1.0

## Igual, y se apaga cuando se revela el retrato (cruce del 30 %).
transform prog_pulso_sale(espera=0.0, sale=1.0):
    alpha 0.0
    pause espera
    linear 0.15 alpha 1.0
    linear 0.20 alpha 0.5
    linear 0.30 alpha 1.0
    pause (max(0.0, sale - espera - 0.65))
    linear 0.4 alpha 0.0

transform prog_destello(espera=0.0):
    alpha 0.0
    pause espera
    linear 0.12 alpha 0.75
    linear 0.25 alpha 0.0

## --- Álbum (U06) ---

## La polaroid se posa desde arriba (como polaroid_entrada, con su propia espera).
transform prog_posa(espera=0.0):
    alpha 0.0 yoffset -40
    pause espera
    easeout 0.30 alpha 1.0 yoffset 0

## La cinta de washi se desenrolla hasta `ancho` (estático: prog_recorte).
transform prog_desenrolla(espera, dur, ancho, alto):
    alpha 0.0
    crop (0, 0, 1, alto)
    pause espera
    alpha 1.0
    linear dur crop (0, 0, ancho, alto)

transform prog_recorte(ancho, alto):
    crop (0, 0, ancho, alto)

transform prog_washi(xy, grados):
    pos xy anchor (0.5, 0.5)
    zoom 0.62 rotate grados
    rotate_pad False


################################################################################
##  PANTALLAS
################################################################################

## Una tarjeta. d = su entrada de prog_linea (solo se usa con anim=True).
screen prog_tarjeta(h, pct, d, anim):

    $ color = PETALO_COLOR[h]
    $ neutral = prog_imagen(h, 0)
    $ trat = prog_tratamiento(pct)
    $ lleno = int(PROG_BARRA_W * pct / 100.0)
    $ animada = anim and pct > 0

    ## --- Fondo y retrato -----------------------------------------------------
    if pct == 0:
        add prog_fondo(color, True)
        add prog_capa(prog_silueta(neutral))

    elif not animada:
        add prog_fondo(color, False)
        if trat == "retrato":
            add prog_capa(prog_busto(prog_imagen(h, pct)))
        else:
            add prog_capa(prog_contorno(neutral, color))
            add prog_capa(prog_silueta(neutral))

    else:
        $ t10 = d["inicio"] + PROG_PASO * 10
        add prog_fondo(color, True)
        add prog_fondo(color, False) at cort_aparece(t10, 0.3)

        if len(d["cambios"]) > 0:
            $ t30 = d["cambios"][0][0]
            add prog_capa(prog_contorno(neutral, color)) at prog_pulso_sale(t10, t30)
            add prog_capa(prog_silueta(neutral)) at prog_desvanece(t30)
            for k, cambio in enumerate(d["cambios"]):
                if k + 1 < len(d["cambios"]):
                    add prog_capa(prog_busto(cambio[1])) at prog_entra_sale(cambio[0], d["cambios"][k + 1][0])
                else:
                    add prog_capa(prog_busto(cambio[1])) at cort_aparece(cambio[0], 0.4)
                add Transform(Solid("#FFFFFF"), xysize=(PROG_TARJ_W, PROG_RETRATO_H)) at prog_destello(cambio[0])
        else:
            add prog_capa(prog_contorno(neutral, color)) at prog_pulso(t10)
            add prog_capa(prog_silueta(neutral))

    ## --- Nombre ----------------------------------------------------------------
    text h.capitalize():
        xalign 0.5
        ypos PROG_NOMBRE_Y
        font gui.name_text_font
        size 44
        color "#FFF8FC"
        outlines [(3, "#1B1026", 0, 0)]

    ## --- Barra -----------------------------------------------------------------
    fixed:
        xpos PROG_BARRA_X
        ypos PROG_BARRA_Y
        xysize (PROG_BARRA_W, 12)
        if animada:
            add Solid("#FFFFFF2A")
            add Solid(color, xsize=lleno, ysize=12) at prog_llena(d["inicio"], d["dur"])
        else:
            use barra_progreso(pct, 100, color, PROG_BARRA_W)

    ## Flores-marca: apagadas siempre debajo; la de color brota al alcanzarla.
    for m in PROG_MARCAS:
        $ fx = PROG_BARRA_X + int(PROG_BARRA_W * m / 100.0)
        add prog_flor(PROG_APAGADO):
            xpos fx
            ypos PROG_BARRA_Y + 6
            anchor (0.5, 0.5)
        if m <= pct:
            if animada:
                add prog_flor(color):
                    at cort_brota(d["inicio"] + PROG_PASO * m)
                    xpos fx
                    ypos PROG_BARRA_Y + 6
                    anchor (0.5, 0.5)
            else:
                add prog_flor(color):
                    xpos fx
                    ypos PROG_BARRA_Y + 6
                    anchor (0.5, 0.5)

    ## --- Porcentaje ------------------------------------------------------------
    if animada:
        add DynamicDisplayable(prog_cuenta, d["inicio"], d["dur"], pct):
            xalign 0.5
            ypos PROG_PCT_Y
    else:
        add prog_pct_texto(pct):
            xalign 0.5
            ypos PROG_PCT_Y

    ## --- Sting -----------------------------------------------------------------
    ## _update_screens=False: sonar no debe reiniciar la interacción.
    if animada:
        timer d["sting_t"] action Function(prog_sonar, d["jingle"], _update_screens=False)


## SIN `modal` (GUIA_UI §5): un modal se traga la pausa y el juego se cuelga.
screen progreso_chicas(valores, anim=True):

    zorder 80

    default L = prog_linea(valores)

    $ linea_color = ui_mezclar(CORT_ROSA, "#FFFFFF", 0.5)

    if anim:
        $ tr_linea_a = cort_entra(0.0, 420, 0.8)
        $ tr_linea_b = cort_entra(0.1, -420, 0.8)
        $ tr_rotulo = cort_texto(120, 118, 0.3, -80)
        $ tr_titulo = cort_texto(120, 196, 0.5, -90)
        $ tr_aviso = cort_aparece(L["total"], 0.4)
    else:
        $ tr_linea_a = prog_fijo
        $ tr_linea_b = prog_fijo
        $ tr_rotulo = prog_texto_fijo(120, 118)
        $ tr_titulo = prog_texto_fijo(120, 196)
        $ tr_aviso = prog_fijo

    add Solid(CORT_FONDO)

    add cort_rect(5, PROG_LINEA_ARRIBA, linea_color) at tr_linea_a
    add cort_rect(5, PROG_LINEA_ABAJO, linea_color) at tr_linea_b

    text _("CAPÍTULO 01"):
        at tr_rotulo
        font HUB_FUENTE
        size 40
        kerning 8
        color "#FFFFFF"
        outlines [(4, "#1B1026CC", 0, 0)]

    text _("Cinco nombres"):
        at tr_titulo
        font gui.name_text_font
        size 84
        kerning 2
        color "#FFF8FC"
        outlines [(7, "#1B1026", 0, 0), (2, ui_mezclar(CORT_ROSA, "#FFFFFF", 0.2), 0, 0)]

    for i, h in enumerate(PETALO_ORDEN):
        if anim:
            $ tr_tarjeta = cort_sube(L[h]["entra"])
        else:
            $ tr_tarjeta = prog_fijo
        fixed:
            at tr_tarjeta
            xpos PROG_TARJ_X0 + i * (PROG_TARJ_W + PROG_TARJ_SEP)
            ypos PROG_TARJ_Y
            xysize (PROG_TARJ_W, PROG_TARJ_H)
            use prog_tarjeta(h, valores[h], L[h], anim)

    text _("CLIC PARA CONTINUAR"):
        at tr_aviso
        xpos 1840
        xanchor 1.0
        ypos 1010
        yanchor 0.5
        font HUD_FUENTE
        size 30
        kerning 4
        color "#E8DFF5"


## --- Variante álbum (Cap. 2, U06): «páginas del álbum» -----------------------
## Misma lógica que prog_tarjeta (prog_linea, tratamientos, stings); cambia el
## vestido. p = piezas de esta hermana (prog_album_piezas), k = su posición.
screen prog_pagina(h, pct, d, anim, p, k):

    $ tinta = TARJETA_TONO[h]
    $ trat = prog_tratamiento(pct)
    $ lleno = int(PROG_ALB_BARRA_W * pct / 100.0)
    $ animada = anim and pct > 0

    ## --- Polaroid: foto, marco, nombre y washi ------------------------------
    ## El fixed de fuera fija la caja: polaroid_giro centra (align 0.5) en su padre.
    fixed:
        xysize (PROG_TARJ_W, PROG_ALB_POL_H)
        fixed:
            xysize (PROG_TARJ_W, PROG_ALB_POL_H)
            at polaroid_giro(PROG_ALB_GIRO[k])

            fixed:
                pos (POLAROID_BORDE, POLAROID_BORDE)
                xysize (PROG_ALB_FOTO_W, PROG_ALB_FOTO_H)

                if pct == 0:
                    add p["gris"]
                    add p["silueta"]

                elif not animada:
                    add p["foto"]
                    if trat == "retrato":
                        add p["retrato"]
                    else:
                        add p["contorno"]
                        add p["silueta"]

                else:
                    $ t10 = d["inicio"] + PROG_PASO * 10
                    add p["gris"]
                    add p["foto"] at cort_aparece(t10, 0.3)

                    if len(d["cambios"]) > 0:
                        $ t30 = d["cambios"][0][0]
                        add p["contorno"] at prog_pulso_sale(t10, t30)
                        add p["silueta"] at prog_desvanece(t30)
                        for j, cambio in enumerate(d["cambios"]):
                            if j + 1 < len(d["cambios"]):
                                add p["cambios"][j] at prog_entra_sale(cambio[0], d["cambios"][j + 1][0])
                            else:
                                add p["cambios"][j] at cort_aparece(cambio[0], 0.4)
                            add p["destello"] at prog_destello(cambio[0])
                    else:
                        add p["contorno"] at prog_pulso(t10)
                        add p["silueta"]

            add p["marco"]

            text h.capitalize():
                xalign 0.5
                ypos PROG_ALB_NOMBRE_Y
                yanchor 0.5
                font gui.libreta_font
                size 40
                color tinta

            add ("ui/album/washi_" + h + ".png") at prog_washi((PROG_TARJ_W // 2, 2), PROG_ALB_CINTA[k])

    ## --- Barra: guía a lápiz hasta el 100 y la washi que se desenrolla ------
    fixed:
        xpos PROG_ALB_BARRA_X
        ypos PROG_ALB_BARRA_Y
        xysize (PROG_ALB_BARRA_W, PROG_ALB_BARRA_H)
        add Solid(PROG_ALB_TINTA + "1A")
        if animada:
            add p["washi"] at prog_desenrolla(d["inicio"], d["dur"], lleno, PROG_ALB_BARRA_H)
        elif lleno > 0:
            add p["washi"] at prog_recorte(lleno, PROG_ALB_BARRA_H)

    ## Flores-marca sin texto: a lápiz siempre; la de su tinta brota al alcanzarla.
    ## Con el techo del Cap. 2 (60 %) las de 90 y 100 se quedan a lápiz.
    for m in PROG_MARCAS:
        $ fx = PROG_ALB_BARRA_X + int(PROG_ALB_BARRA_W * m / 100.0)
        add p["flor_apagada"]:
            xpos fx
            ypos PROG_ALB_BARRA_Y + PROG_ALB_BARRA_H // 2
            anchor (0.5, 0.5)
        if m <= pct:
            if animada:
                add p["flor"]:
                    at cort_brota(d["inicio"] + PROG_PASO * m)
                    xpos fx
                    ypos PROG_ALB_BARRA_Y + PROG_ALB_BARRA_H // 2
                    anchor (0.5, 0.5)
            else:
                add p["flor"]:
                    xpos fx
                    ypos PROG_ALB_BARRA_Y + PROG_ALB_BARRA_H // 2
                    anchor (0.5, 0.5)

    ## --- Porcentaje, en cifras y en su tinta -------------------------------
    if animada:
        add DynamicDisplayable(prog_cuenta, d["inicio"], d["dur"], pct, renpy.partial(prog_pct_tinta, tinta=tinta)):
            xalign 0.5
            ypos PROG_ALB_PCT_Y
            yanchor 0.5
    else:
        add prog_pct_tinta(pct, tinta):
            xalign 0.5
            ypos PROG_ALB_PCT_Y
            yanchor 0.5

    ## --- Sting (los del Cap. 1, sin audio nuevo) ---------------------------
    if animada:
        timer d["sting_t"] action Function(prog_sonar, d["jingle"], _update_screens=False)


## SIN `modal` (GUIA_UI §5). Mismo tag que la del Cap. 1: `hide screen
## progreso_chicas` también la quita.
screen progreso_album(valores, anim=True):

    tag progreso_chicas
    zorder 80

    default piezas = prog_album_piezas(valores)

    $ L = piezas["L"]

    if anim:
        $ tr_rotulo = cort_entra(0.3, -80, 0.6)
        $ tr_titulo = cort_entra(0.45, -90, 0.7)
        $ tr_aviso = cort_aparece(L["total"], 0.4)
    else:
        $ tr_rotulo = prog_fijo
        $ tr_titulo = prog_fijo
        $ tr_aviso = prog_fijo

    add piezas["papel"]

    text _("CAPÍTULO 02"):
        at tr_rotulo
        xpos 120
        ypos 118
        yanchor 0.5
        font HUD_FUENTE
        size 40
        kerning 8
        color PROG_ALB_TINTA

    text _("La lista de invitados"):
        at tr_titulo
        xpos 116
        ypos 200
        yanchor 0.5
        font gui.libreta_font
        size 84
        color PROG_ALB_TINTA

    for i, h in enumerate(PETALO_ORDEN):
        if anim:
            $ tr_tarjeta = prog_posa(L[h]["entra"])
        else:
            $ tr_tarjeta = prog_fijo
        fixed:
            at tr_tarjeta
            xpos PROG_TARJ_X0 + i * (PROG_TARJ_W + PROG_TARJ_SEP)
            ypos PROG_TARJ_Y
            xysize (PROG_TARJ_W, PROG_TARJ_H)
            use prog_pagina(h, valores[h], L[h], anim, piezas[h], i)

    ## Leyenda: una línea, sin hablar de puntos; la cifra en números.
    text _("Para llegar a su final, ella necesita el 90 %"):
        at tr_aviso
        xalign 0.5
        ypos 950
        yanchor 0.5
        font gui.libreta_font
        size 38
        color PROG_ALB_TINTA

    text _("CLIC PARA CONTINUAR"):
        at tr_aviso
        xpos 1840
        xanchor 1.0
        ypos 1020
        yanchor 0.5
        font HUD_FUENTE
        size 28
        kerning 4
        color ui_mezclar(PROG_ALB_TINTA, "#F7F0E4", 0.35)


################################################################################
##  ETIQUETAS
################################################################################

default prog_qm_previo = True

## valores: None = leer puntos_* (partida). Un dict {hermana: %} = prueba.
label progreso_chicas(valores=None):

    if valores is None:
        $ valores = prog_valores()
        ## Tarjetas de Finales (U07): el mejor % por hermana, solo sube.
        $ prog_guardar_mejor(valores)
        ## Extras → Animaciones la repite con los valores de la última vez
        ## (las pruebas y el propio teatro pasan `valores` y no la pisan).
        ## Es la del Cap. 1: la barra del álbum no la pisa.
        if ui_estilo != "album":
            $ persistent.prog_ultimo = dict(valores)
            $ anim_marcar("cierre")

    if ui_estilo == "album":
        call progreso_album_ver(prog_techo(valores)) from _call_progreso_album_ver
        return

    $ prog_qm_previo = quick_menu
    $ quick_menu = False
    window hide

    ## «Transiciones» apagado en Opciones = sin animación: estado final directo.
    if preferences.transitions == 0:
        show screen progreso_chicas(valores, False)
        with Dissolve(0.4)
    else:
        show screen progreso_chicas(valores, True)
        with Dissolve(0.4)
        ## Blindado: el clic que cerró la tarjeta de fin no se la lleva.
        $ renpy.pause(0.5, hard=True)
        ## Un clic aquí salta al estado final.
        $ renpy.pause(max(0.1, prog_linea(valores)["total"] + 0.4 - 0.9))
        show screen progreso_chicas(valores, False)

    ## Clic para continuar.
    $ renpy.pause()

    stop cortinilla fadeout 0.6
    hide screen progreso_chicas
    with Dissolve(0.8)

    $ quick_menu = prog_qm_previo
    window auto

    return


## Cap. 2 (U06): la entra la página del álbum (blindada mientras gira, como
## «Cita completada»); un clic salta al estado final y otro continúa.
default prog_dismiss_previo = True

label progreso_album_ver(valores):

    $ prog_qm_previo = quick_menu
    $ quick_menu = False
    window hide

    if preferences.transitions == 0:
        show screen progreso_album(valores, False)
        with Dissolve(0.4)
    else:
        show screen progreso_album(valores, True)
        $ prog_dismiss_previo = _dismiss_pause
        $ _dismiss_pause = False
        with pagina
        $ _dismiss_pause = prog_dismiss_previo
        ## Un clic aquí salta al estado final.
        $ renpy.pause(max(0.1, prog_linea(valores)["total"] + 0.4 - PAGINA_TOTAL))
        show screen progreso_album(valores, False)

    ## Clic para continuar.
    $ renpy.pause()

    stop cortinilla fadeout 0.6
    hide screen progreso_album
    with Dissolve(0.8)

    $ quick_menu = prog_qm_previo
    window auto

    return


## PRUEBA — consola (Shift+O): jump progreso_album_prueba
## Estilo álbum con valores forzados: no lee ni escribe puntos_* ni persistent.
label progreso_album_prueba:

    $ prog_prueba_estilo = ui_estilo
    $ ui_estilo = "album"
    stop music fadeout 0.5
    stop ambiente
    scene bg_negro

    $ prog_autocomprobar()

    ## 1 · Todo en 0 (siluetas)
    call progreso_chicas({"ichika": 0, "nino": 0, "miku": 0, "yotsuba": 0, "itsuki": 0}) from _call_progreso_album_1
    ## 2 · Todo en 10 (contornos)
    call progreso_chicas({"ichika": 10, "nino": 10, "miku": 10, "yotsuba": 10, "itsuki": 10}) from _call_progreso_album_2
    ## 3 · Todo en 30 (retrato del Cap. 1)
    call progreso_chicas({"ichika": 30, "nino": 30, "miku": 30, "yotsuba": 30, "itsuki": 30}) from _call_progreso_album_3
    ## 4 · Todo en 60 (c2_radiante, el máximo del Cap. 2)
    call progreso_chicas({"ichika": 60, "nino": 60, "miku": 60, "yotsuba": 60, "itsuki": 60}) from _call_progreso_album_4
    ## 5 · Mezcla: 60, 40, 10, 0, 30
    call progreso_chicas({"ichika": 60, "nino": 40, "miku": 10, "yotsuba": 0, "itsuki": 30}) from _call_progreso_album_5
    ## 6 · Techo: 90 y 100 se quedan en 60
    call progreso_chicas({"ichika": 90, "nino": 100, "miku": 50, "yotsuba": 20, "itsuki": 60}) from _call_progreso_album_6

    $ ui_estilo = prog_prueba_estilo
    return


## PRUEBA — consola (Shift+O): jump progreso_chicas_prueba
## Valores forzados: no lee ni escribe puntos_*.
label progreso_chicas_prueba:

    stop music fadeout 0.5
    stop ambiente
    scene bg_negro

    $ prog_autocomprobar()

    ## 1 · Todo en 0
    call progreso_chicas({"ichika": 0, "nino": 0, "miku": 0, "yotsuba": 0, "itsuki": 0}) from _call_progreso_chicas_2
    ## 2 · Tres cálidas
    call progreso_chicas({"ichika": 30, "nino": 0, "miku": 30, "yotsuba": 30, "itsuki": 0}) from _call_progreso_chicas_3
    ## 3 · Dos cálidas + una tibia
    call progreso_chicas({"ichika": 30, "nino": 30, "miku": 10, "yotsuba": 0, "itsuki": 0}) from _call_progreso_chicas_4
    ## 4 · Una de cada tipo (cálida, tibia, fría, no visitadas)
    call progreso_chicas({"ichika": 30, "nino": 10, "miku": 0, "yotsuba": 0, "itsuki": 0}) from _call_progreso_chicas_5
    ## 5 · Umbrales futuros: comprueba el respaldo de imágenes
    call progreso_chicas({"ichika": 60, "nino": 90, "miku": 100, "yotsuba": 30, "itsuki": 10}) from _call_progreso_chicas_6

    return

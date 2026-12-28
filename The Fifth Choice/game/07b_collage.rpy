################################################################################
##  07b_collage.rpy — Collage de pensamientos (beat casa)
##
##  Cuando mc piensa en una hermana que SÍ visitó, se enseña un collage:
##  fondo de pétalos de su color y su motivo → su sprite → los 4 CG, uno a uno.
##  Mientras dura se ocultan la cinta del beat, el menú rápido y las franjas
##  de los bordes (todo cuelga de `quick_menu`); solo quedan collage y caja.
##  Al terminar se vuelve a la libreta y la interfaz regresa.
##
##  Si la hermana NO fue visitada no pasa nada: solo la caja de pensamiento.
##
##  Fondos: herramientas/generar_fondos_collage.py → game/ui/collage_fondo_*.webp
##  Uso desde el guion (dos líneas por hermana, ver CAP1_beat_casa):
##      call collage_abrir("ichika")
##      ...pensamientos...
##      call collage_cerrar
################################################################################


################################################################################
##  DATOS — aquí se ajusta todo
################################################################################

## Los 4 CG de cada hermana, en este orden de aparición. Las posiciones son
## las de COLLAGE_POS: arriba-izq, abajo-izq, arriba-der, abajo-der.
define COLLAGE_CG = {
    "ichika":  ["cg_ichika_puerta", "cg_ichika_ensayo", "cg_ichika_desarmada", "cg_ichika_mascara"],
    "nino":    ["cg_nino_pasillo", "cg_nino_centro_comercial", "cg_nino_receta", "cg_nino_grieta_cocina"],
    "miku":    ["cg_miku_sofa", "cg_miku_biblioteca", "cg_miku_estudio", "cg_miku_sorpresa"],
    "yotsuba": ["cg_yotsuba_corriendo", "cg_yotsuba_pista", "cg_yotsuba_rotulador", "cg_yotsuba_cronometro"],
    "itsuki":  ["cg_itsuki_discusion", "cg_itsuki_sentada", "cg_itsuki_azotea_cuaderno", "cg_itsuki_contraida"],
}

## (x, y, ángulo) del CENTRO de cada polaroid, en píxeles de 1920x1080.
## Ángulo positivo = gira a la derecha. Sube las dos filas de abajo si la
## caja de texto te tapa demasiado (por ejemplo y = 660 en vez de 708).
define COLLAGE_POS = [
    (400, 220, 5),
    (400, 640, -5),
    (1539, 220, -5),
    (1539, 640, 5),
]

## Tiempos (segundos)
define COLLAGE_PAUSA_FOTO = 0.55     # entre un CG y el siguiente
define collage_t_fondo = Dissolve(0.9)
define collage_t_sprite = Dissolve(0.7)

default collage_activo = False


################################################################################
##  TRANSFORMS
################################################################################

## El sprite va centrado, apoyado abajo, un poco ampliado.
transform collage_sprite_pos:
    xanchor 0.5
    yanchor 1.0
    xpos 0.5
    ypos 1.0
    zoom 1.15

## Cada polaroid "cae" sobre el fondo: aparece, se achica y se endereza.
## Anclada por el centro para que el giro no la desplace.
transform collage_polaroid_in(cx, cy, ang):
    xanchor 0.5
    yanchor 0.5
    xpos cx
    ypos cy
    rotate (ang - 7)
    alpha 0.0
    zoom 1.18
    ease 0.55 alpha 1.0 zoom 1.0 rotate ang


################################################################################
##  FUNCIONES
################################################################################

## Va en init 10 para que existan PETALO_ORDEN y los define de 07_ui.rpy.
init 10 python:

    ## Un fondo por hermana: muro de pétalos (PNG) + pétalos cayendo encima.
    for _h in PETALO_ORDEN:
        renpy.image("collage_fondo_" + _h, Fixed(
            "ui/collage_fondo_" + _h + ".webp",
            SnowBlossom("ui/caida_" + _h + "_petalo.png", count=5, border=50,
                        yspeed=(60, 130), xspeed=(20, 60)),
            SnowBlossom("ui/caida_" + _h + "_flor.png", count=2, border=50,
                        yspeed=(50, 110), xspeed=(20, 50)),
        ))

    def collage_visitada(hermana):
        """True si esa hermana tuvo su evento de hub (sin importar la rama)."""
        return bool(getattr(store, hermana + "_visitada_cap1", False))

    def collage_polaroid(nombre_cg):
        """Foto con marco blanco, sin posición: la pone el transform."""
        foto = Transform(nombre_cg, xysize=(520, 293), fit="cover")
        return Fixed(
            Solid("#FFF8FC", xsize=548, ysize=321),
            Transform(foto, xpos=14, ypos=14),
            xysize=(548, 321))

    def collage_poner_fotos(hermana):
        """Enseña los CG uno a uno. Cada uno tiene su propia etiqueta para que
        `scene` los borre todos de golpe al cerrar."""
        fotos = COLLAGE_CG[hermana]
        for n in range(len(fotos)):
            x, y, ang = COLLAGE_POS[n]
            etiqueta = "collage_foto_" + str(n)
            renpy.show(etiqueta,
                       what=collage_polaroid(fotos[n]),
                       at_list=[collage_polaroid_in(x, y, ang)],
                       tag=etiqueta)
            renpy.pause(COLLAGE_PAUSA_FOTO)


################################################################################
##  LABELS
################################################################################

## Abre el collage de una hermana. Si no fue visitada, no hace nada.
label collage_abrir(hermana):

    if not collage_visitada(hermana):
        return

    $ collage_activo = True

    ## Sin cinta del beat, sin menú rápido, sin franjas.
    $ quick_menu = False

    ## 1 · El fondo.
    scene expression ("collage_fondo_" + hermana)
    with collage_t_fondo

    ## 2 · El sprite.
    show expression (hermana + " neutral") as collage_sprite at collage_sprite_pos
    with collage_t_sprite

    ## 3 · Los 4 CG, uno tras otro.
    $ collage_poner_fotos(hermana)

    return


## Cierra el collage y vuelve a la libreta. Si no había collage, no hace nada.
label collage_cerrar:

    if not collage_activo:
        return

    $ collage_activo = False

    ## `scene` borra fondo, sprite y polaroids de una vez.
    scene cg_libreta
    with fade

    $ quick_menu = True

    return


################################################################################
##  LOS COLLAGES DE LA VÍSPERA (U13) — una página del álbum por hermana
##
##  Cada una tiene su mundo (ui/album/collage_<h>.webp, `generar_fondos_collage.py album`):
##  escenario, mantel, biombo, parque y puestos. Encima, ella recortada como una pegatina,
##  su nota a mano y sus fotos, pegadas una a una con washi de su color. Solo se abre si
##  tuvo cita en el Cap. 2: sin cita, abrir, foto y cerrar no hacen nada y quedan sus líneas.
##
##  Uso (en los vispera_collage_<h> de 03_cap2_vispera.rpy):
##      call collage_album_abrir("nino")
##      $ collage_album_foto(1)              # delante de la línea con la que entra
##      ...pensamientos...
##      call collage_album_cerrar            # página de vuelta a la sala
##
##  Prueba: consola (Shift+O) → jump collage_album_prueba
################################################################################

## Las fotos en orden (CAP2_DEFINICION §3): acuario, beat, cita y, solo en la cálida, la 5.ª.
## Nino e Itsuki no tienen beat: tres de la cita. Si cambia el orden, mirar cort2_mural.
define COLLAGE_ALBUM_CG = {
    "ichika":  ["cg_ichika_acuario", "cg_ichika_cuadro", "cg_ichika_escena", "cg_ichika_esperando", "cg_ichika_salon_vacio"],
    "nino":    ["cg_nino_acuario", "cg_nino_regateo", "cg_nino_mancha", "cg_nino_toldo", "cg_nino_cuello"],
    "miku":    ["cg_miku_acuario", "cg_miku_tenedor", "cg_miku_armadura", "cg_miku_mirada", "cg_miku_banco"],
    "yotsuba": ["cg_yotsuba_acuario", "cg_yotsuba_lista", "cg_yotsuba_montana_rusa", "cg_yotsuba_enviar", "cg_yotsuba_rueda"],
    "itsuki":  ["cg_itsuki_acuario", "cg_itsuki_puestos", "cg_itsuki_tachado", "cg_itsuki_taburete", "cg_itsuki_pincho"],
}

## La nota a mano de la página; es también su título en la Galería.
define COLLAGE_ALBUM_NOTA = {
    "ichika":  _("Dormir hasta el mediodía"),
    "nino":    _("Un cuchillo que corte"),
    "miku":    _("Quién inventó la lupa"),
    "yotsuba": _("Se cuentan solos"),
    "itsuki":  _("Todo menos una línea"),
}

## La composición de cada página, por encima de la caja de texto (y 804).
##   sprite = (x del centro, y de arriba) de la pegatina; de la cintura para abajo va tras la caja.
##            Yotsuba e Itsuki van pegadas al borde de la pantalla donde su imagen está cortada.
##   nota = (centro, giro).  fotos = (centro, giro, zoom), en orden; la última es la cálida.
define COLLAGE_ALBUM_PAGINA = {
    "ichika":  dict(sprite=(960, 118), nota=((960, 112), -1.5), fotos=[
        ((375, 235), -4, 0.92), ((1545, 235), 4, 0.92), ((385, 580), 3, 0.92), ((1535, 580), -3, 0.92), ((960, 672), -2, 0.76)]),
    "nino":    dict(sprite=(1610, 56), nota=((245, 190), -4), fotos=[
        ((700, 205), 3, 0.90), ((1160, 215), -3, 0.90), ((250, 560), 2, 0.90), ((710, 580), -3, 0.90), ((1175, 590), 4, 0.96)]),
    "miku":    dict(sprite=(310, 56), nota=((790, 590), -3), fotos=[
        ((765, 220), -2, 0.90), ((1220, 215), 2, 0.90), ((1675, 220), -3, 0.90), ((1235, 580), 2, 0.90), ((1665, 585), -3, 0.96)]),
    "yotsuba": dict(sprite=(300, 56), nota=((1200, 170), -3), fotos=[
        ((740, 225), -5, 0.90), ((1670, 225), 5, 0.90), ((735, 590), 4, 0.90), ((1200, 560), -4, 0.90), ((1665, 590), 3, 0.96)]),
    "itsuki":  dict(sprite=(1625, 56), nota=((240, 230), -4), fotos=[
        ((685, 230), 3, 0.90), ((1140, 235), -3, 0.90), ((250, 585), -3, 0.90), ((700, 580), 2, 0.90), ((1150, 580), -2, 0.96)]),
}
define COLLAGE_ALBUM_VENTANA = (448, 252)   # el hueco de la foto (16:9)

default collage_album = None                # la hermana de la página abierta


## Después de los `image` de los CG (init 500), que hacen falta para saber su archivo.
init 600 python:

    def collage_album_imagen(h, cg):
        """El CG al tamaño del hueco; si su archivo no existe, una provisional."""
        w, alto = COLLAGE_ALBUM_VENTANA
        archivo = renpy.get_registered_image(cg).filename
        if renpy.loadable(archivo, directory="images"):
            return Transform(cg, xysize=(w, alto), fit="cover")
        ## shortcut: foto de su color con su motivo; se mira al arrancar, así que se
        ## quita sola al abrir el juego con el archivo del CG ya en su sitio.
        return Fixed(
            Transform("ui/album/polaroid_foto.png", xysize=(w, alto), matrixcolor=TintMatrix(hub_claro(PETALO_COLOR[h], 0.35))),
            Transform("ui/hub_motivo_" + h + ".png", align=(0.5, 0.5), zoom=1.2, alpha=0.8),
            xysize=(w, alto))

    def collage_album_pegatina(h):
        """Ella, recortada con un borde blanco: la imagen del mapa del corcho (A21)."""
        x, y = COLLAGE_ALBUM_PAGINA[h]["sprite"]
        ruta = corcho_plan(h)["imagen"]
        z = 620.0 / renpy.image_size(ruta)[0]
        capas = []
        for k in range(12):
            a = math.pi * k / 6
            capas.append(Transform(ruta, zoom=z, matrixcolor=BrightnessMatrix(1.0), offset=(int(round(8 * math.cos(a))), int(round(8 * math.sin(a))))))
        capas.append(Transform(ruta, zoom=z))
        return Transform(Fixed(*capas, fit_first=True), xpos=x, xanchor=0.5, ypos=y)

    def collage_album_base(h):
        """La página sin fotos y quieta (miniatura de la Galería)."""
        xy, giro = COLLAGE_ALBUM_PAGINA[h]["nota"]
        nota = Fixed(
            Transform(Tile("ui/album/papel.png", size=(460, 132)), pos=(5, 7), matrixcolor=TintMatrix("#000000"), alpha=0.25),
            Tile("ui/album/papel.png", size=(460, 132)),
            Text(COLLAGE_ALBUM_NOTA[h], font=gui.libreta_font, size=42, color=CORCHO_TINTA,
                 text_align=0.5, xmaximum=436, align=(0.5, 0.5)),
            xysize=(460, 132))
        capas = ["ui/album/collage_" + h + ".webp", collage_album_pegatina(h)]
        ## En la de Ichika la nota es el rótulo del escenario: delante de ella.
        capas.append(At(nota, corcho_colocar(xy, giro, 1.0, 1.0)))
        return Fixed(*capas, xysize=(1920, 1080))

    ## Con nombre: así una partida guarda el nombre y no la foto provisional.
    for _h in PETALO_ORDEN:
        for _cg in COLLAGE_ALBUM_CG[_h]:
            renpy.image("album_foto_" + _cg, collage_album_imagen(_h, _cg))
        renpy.image("collage_album_" + _h, Fixed(
            collage_album_base(_h),
            SnowBlossom("ui/caida_" + _h + "_petalo.png", count=6, border=50, yspeed=(50, 110), xspeed=(20, 60)),
            SnowBlossom("ui/caida_" + _h + "_flor.png", count=3, border=50, yspeed=(40, 90), xspeed=(20, 50)),
            xysize=(1920, 1080)))

    def collage_album_capas(h, n):
        """(ancho, alto, capas) de la foto n (1-5) con su marco y su sombra, sin washi.
        La usa también la cortinilla del fin del capítulo (13b_cortinillas_album.rpy)."""
        w, alto = COLLAGE_ALBUM_VENTANA
        pw = w + 2 * POLAROID_BORDE
        ph = alto + 2 * POLAROID_BORDE + POLAROID_PIE
        marco = Frame("ui/album/polaroid.png", POLAROID_BORDE, POLAROID_BORDE, POLAROID_BORDE, POLAROID_BORDE + POLAROID_PIE)
        return pw, ph, [
            Transform(marco, xysize=(pw, ph), pos=(5, 8), matrixcolor=TintMatrix("#000000"), alpha=0.18),
            Transform("album_foto_" + COLLAGE_ALBUM_CG[h][n - 1], pos=(POLAROID_BORDE, POLAROID_BORDE)),
            Transform(marco, xysize=(pw, ph)),
        ]

    def collage_album_polaroid(h, n, espera=None):
        """La foto n (1-5) en su sitio de la página. espera = segundos hasta que cae y
        se le aprieta la washi (los movimientos de «Cita completada»); None = ya pegada."""
        pw, ph, capas = collage_album_capas(h, n)
        ## La de la cálida, con dos tiras, como en «Cita completada».
        tiras = [((pw // 2, -7), -4 if n % 2 else 4)]
        if n == 5:
            tiras = [((34, 20), -38), ((pw - 34, 20), 38)]
        for k, (xy, giro) in enumerate(tiras):
            t = corcho_colocar(xy, giro, CITAC_WASHI, 1.0)
            if espera is not None:
                t = citac_pega(xy, giro, espera + 0.30 + 0.18 * k)
            capas.append(At("ui/album/washi_" + h + ".png", t))
        xy, giro, z = COLLAGE_ALBUM_PAGINA[h]["fotos"][n - 1]
        foto = Fixed(At(Fixed(*capas, xysize=(pw, ph)), corcho_colocar(xy, giro, z, 1.0)), xysize=(1920, 1080))
        if espera is None:
            return foto
        return At(foto, citac_cae(espera))

    def collage_album_foto(n):
        """Pega la foto n de la página abierta. Sin página (sin cita), nada."""
        if not collage_album:
            return
        etiqueta = "collage_foto_" + str(n)
        renpy.show(etiqueta, what=collage_album_polaroid(collage_album, n, 0 if citac_animar() else None), tag=etiqueta)

    def collage_album_fotos(h, espera=None):
        """Sus fotos juntas, para la Galería. La 5.ª, solo si ya vio ese CG."""
        fotos = 5 if renpy.seen_image(COLLAGE_ALBUM_CG[h][4]) else 4
        capas = []
        for n in range(fotos):
            capas.append(collage_album_polaroid(h, n + 1, None if espera is None else espera + n * COLLAGE_PAUSA_FOTO))
        return Fixed(*capas, xysize=(1920, 1080))


## Abre la página de una hermana. Si no tuvo cita, no hace nada.
label collage_album_abrir(hermana):

    if not getattr(store, hermana + "_visitada_cap2"):
        return

    $ collage_album = hermana
    $ quick_menu = False

    scene expression ("collage_album_" + hermana)
    with pagina

    return


## La página vuelve a la sala. El Mov. repone a Raiha.
label collage_album_cerrar:

    if not collage_album:
        return

    $ collage_album = None

    scene bg_sala
    with pagina

    $ quick_menu = True

    return


## PRUEBA — consola (Shift+O), en una partida de prueba: jump collage_album_prueba
## Cambia <h>_visitada_cap2; no toca puntos ni ramas.
label collage_album_prueba:
    $ ui_estilo = "album"
    scene bg_sala
    with dissolve
    $ prueba_h = renpy.display_menu([("Ichika", "ichika"), ("Nino", "nino"), ("Miku", "miku"), ("Yotsuba", "yotsuba"), ("Itsuki", "itsuki"), ("Salir", "")])
    if not prueba_h:
        return
    $ prueba_n = renpy.display_menu([("Con cita, cálida: 5 fotos", 5), ("Con cita, tibia o fría: 4 fotos", 4), ("Sin cita: no se abre", 0)])
    $ setattr(store, prueba_h + "_visitada_cap2", prueba_n > 0)
    call collage_album_abrir(prueba_h) from _call_collage_album_abrir_prueba
    $ prueba_k = 1
    while prueba_k <= (prueba_n or 4):
        $ collage_album_foto(prueba_k)
        $ renpy.say(mc_pensamiento, "Foto %d · %s" % (prueba_k, COLLAGE_ALBUM_CG[prueba_h][prueba_k - 1]))
        $ prueba_k += 1
    call collage_album_cerrar from _call_collage_album_cerrar_prueba
    jump collage_album_prueba

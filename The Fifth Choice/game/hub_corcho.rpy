################################################################################
##  hub_corcho.rpy — Mapa del hub del Cap. 2: «Flor de rutas» (U04a)
##
##  Un corcho con el plano de la ciudad. Las cinco polaroids, grandes y en el
##  orden del Cap. 1, ocupan el ancho de la pantalla; abajo, el departamento, del
##  que salen cinco rutas punteadas en abanico hasta el pie de cada una. Con el
##  foco en una polaroid, se endereza y sube, su ruta se dibuja en tinta de su
##  color y las otras cuatro se apagan: aceptar un plan es decirles que no a las
##  demás. Bajo la casa, los tres huecos de las tardes: la polaroid de cada cita
##  ya hecha está en el suyo, en sepia y con el sello de tinta de su tarde (tono
##  según la rama, hub_tono).
##
##  Solo con ui_estilo "album" (cap2_hub elige la pantalla): el Cap. 1 y el mapa
##  de bandas (hub_mapa.rpy) no se tocan. Sin «Cita completada» (U04b).
##  PNG: ui/album/mapa_*.png, de generar_ui.py mapa. MAPA_POL, MAPA_BORDE,
##  MAPA_VENTANA y MAPA_RUTA están copiados allí: cambia los dos sitios.
##  Prueba: consola (Shift+O) → jump mapa_corcho_prueba
################################################################################

define CORCHO_POL = (360, 600)          # MAPA_POL
define CORCHO_BORDE = 18                # MAPA_BORDE
define CORCHO_VENTANA = (324, 480)      # MAPA_VENTANA
define CORCHO_RUTA_H = 14               # MAPA_RUTA[1]
define CORCHO_CASA = (960, 760)         # centro de la casa y origen de las rutas
define CORCHO_HUECO_X = [825, 960, 1095]
define CORCHO_HUECO_Y = 950             # centro de los tres huecos
define CORCHO_MINI = 0.32               # polaroid en su hueco (115 × 192 = MAPA_HUECO)
define CORCHO_TINTA = "#3E2E24"         # = MJ_TINTA_PAPEL
define CORCHO_VELO = 0.32               # cuánto se apagan las polaroids sin foco

image mapa_corcho_fondo = Fixed(
    Tile("ui/album/mapa_corcho.png", size=(1920, 1080)),
    Transform("ui/album/mapa_plano.png", align=(0.5, 0.5)),
    Transform("ui/album/mapa_casa.png", pos=(960, 760), anchor=(0.5, 0.5)),
    xysize=(1920, 1080))


## Los cinco planes, en PETALO_ORDEN (de izquierda a derecha, como las bandas del
## Cap. 1). pos = centro de la polaroid; giro en grados.
##   imagen = la foto del mapa, exclusiva (PixAI, [NUEVO], GUIA_ARTE §11): PNG
##            transparente de 810×1200 (27:40), de la cabeza a los muslos, con la
##            ropa de calle.
##   fondo  = el fondo de su cita (1920×1080), recortado al centro en vertical.
##   sustituto = sprite c2_ que se usa mientras no exista la imagen.
init 2 python:
    import math

    CORCHO_PLANES = [
        dict(hermana="ichika", nombre=_("Ichika"), pos=(200, 340), giro=-1.6,
             linea=_("Esta tarde tengo un papel libre. Es tuyo."), lugar=_("Salón de actos"),
             imagen="images/hubs/cap2/ichika_hub.png",
             fondo="images/bg/cap2_citas/salon_actos.webp",
             sustituto="sprites/ichika_sprites/cap2/ichika_c2_guino.png"),
        dict(hermana="nino", nombre=_("Nino"), pos=(580, 412), giro=1.4,
             linea=_("Hoy cocino yo. Tú cargas las bolsas."), lugar=_("Calle comercial"),
             imagen="images/hubs/cap2/nino_hub.png",
             fondo="images/bg/cap2_citas/calle_comercial.webp",
             sustituto="sprites/nino_sprites/cap2/nino_c2_arreglandose.png"),
        dict(hermana="miku", nombre=_("Miku"), pos=(960, 340), giro=-1.1,
             linea=_("Me sobra una entrada."), lugar=_("Museo de historia"),
             imagen="images/hubs/cap2/miku_hub.png",
             fondo="images/bg/cap2_citas/museo_sengoku.webp",
             sustituto="sprites/miku_sprites/cap2/miku_c2_escondida.png"),
        dict(hermana="yotsuba", nombre=_("Yotsuba"), pos=(1340, 412), giro=1.8,
             linea=_("¡Tengo dos entradas! ¿Vienes?"), lugar=_("Parque de diversiones"),
             imagen="images/hubs/cap2/yotsuba_hub.png",
             fondo="images/bg/cap2_citas/parque_diversiones.webp",
             sustituto="sprites/yotsuba_sprites/cap2/yotsuba_c2_saludando.png"),
        dict(hermana="itsuki", nombre=_("Itsuki"), pos=(1720, 340), giro=-1.4,
             linea=_("Cuatro bocados. Te los debo."), lugar=_("Calle de puestos"),
             imagen="images/hubs/cap2/itsuki_hub.png",
             fondo="images/bg/cap2_citas/calle_puestos.webp",
             sustituto="sprites/itsuki_sprites/cap2/itsuki_c2_orgullosa.png"),
    ]

    def corcho_plan(hermana):
        for p in CORCHO_PLANES:
            if p["hermana"] == hermana:
                return p
        return CORCHO_PLANES[0]

    def corcho_foto(p, sepia=False):
        """La foto de la polaroid: el fondo de su cita y, delante, su imagen del mapa."""
        vw, vh = CORCHO_VENTANA
        h = p["hermana"]
        capas = []
        if renpy.loadable(p["fondo"]):
            ## del fondo, el centro con la proporción de la ventana (729 × 1080)
            capas.append(Transform(p["fondo"], crop=(596, 0, 729, 1080), zoom=vh / 1080.0))
        else:
            capas.append(Transform("ui/album/polaroid_foto.png", xysize=(vw, vh),
                                   matrixcolor=TintMatrix(hub_claro(PETALO_COLOR[h], 0.35))))
        if renpy.loadable(p["imagen"]):
            ancho = renpy.image_size(p["imagen"])[0]
            capas.append(Transform(p["imagen"], zoom=vw / float(ancho)))
        else:
            ## shortcut: sin la imagen de PixAI, el sprite c2_ recortado de la cabeza a los
            ## muslos; se quita solo cuando exista images/hubs/cap2/<h>_hub.png.
            capas.append(Transform(p["sustituto"], crop=(90, 0, 580, 860), zoom=vw / 580.0))
        foto = Fixed(*capas, xysize=(vw, vh))
        if sepia:
            return Transform(foto, matrixcolor=SepiaMatrix())
        return foto

    def corcho_fotos():
        """{hermana: (foto, foto en sepia)}. Una vez por apertura (default)."""
        fotos = {}
        for p in CORCHO_PLANES:
            fotos[p["hermana"]] = (corcho_foto(p), corcho_foto(p, True))
        return fotos

    def corcho_ruta(p):
        """(largo, grados, punto medio) de la ruta de la casa al pie de su
        polaroid. Entra un poco bajo el pie: la polaroid tapa el final."""
        r = CORCHO_POL[1] / 2.0 - 30
        a = math.radians(p["giro"])
        x = p["pos"][0] - r * math.sin(a)
        y = p["pos"][1] + r * math.cos(a)
        dx = x - CORCHO_CASA[0]
        dy = y - CORCHO_CASA[1]
        medio = (int(CORCHO_CASA[0] + dx / 2.0), int(CORCHO_CASA[1] + dy / 2.0))
        return (int(math.hypot(dx, dy)), math.degrees(math.atan2(dy, dx)), medio)

    def corcho_chincheta_xy(p):
        """Centro de la chincheta (arriba en el centro de la polaroid, ya girada)."""
        r = CORCHO_POL[1] / 2.0 - 14
        a = math.radians(p["giro"])
        return (int(p["pos"][0] + r * math.sin(a)), int(p["pos"][1] - r * math.cos(a)))


################################################################################
##  Pantalla
################################################################################

## Misma forma de llamada que mapa_hub: devuelve la hermana elegida.
screen mapa_corcho(hub_actual=1):
    tag menu
    modal True

    ## Las fotos se montan UNA vez por apertura, no en cada hover.
    default fotos = corcho_fotos()

    $ visitadas = hub_lista(2)
    $ foco = GetTooltip("mapa_corcho")

    ## En táctil no hay hover: el foco es la polaroid tocada una vez.
    on "show" action SetVariable("hub_toque", None)
    if renpy.variant("touch") and hub_toque is not None:
        $ foco = hub_toque

    add "mapa_corcho_fondo"

    ## --- Rutas: punteadas las libres, en tinta la del foco y las ya hechas -----
    for p in CORCHO_PLANES:
        $ h = p["hermana"]
        $ largo, ang, medio = corcho_ruta(p)
        if h in visitadas:
            add "ui/album/mapa_ruta_tinta.png" at corcho_ruta_fija(largo, ang, medio, hub_tono(h, hub_rama(h, 2)), 0.9)
        else:
            add "ui/album/mapa_ruta.png" at corcho_ruta_fija(largo, ang, medio, CORCHO_TINTA, 0.45)
            if foco == h:
                add "ui/album/mapa_ruta_tinta.png" at corcho_ruta_dibuja(largo, ang, medio, PETALO_COLOR[h])

    ## La casa, encima de las rutas (ya está en el fondo; esta tapa el arranque).
    add "ui/album/mapa_casa.png" pos CORCHO_CASA anchor (0.5, 0.5)

    ## --- Los tres huecos de las tardes -------------------------------------------
    text _("TARDE [hub_actual] DE 3"):
        font HUD_FUENTE
        size 18 kerning 4 color CORCHO_TINTA
        xcenter CORCHO_CASA[0] ycenter 834

    for k in range(3):
        if k < len(visitadas):
            use corcho_hueco_lleno(k, corcho_plan(visitadas[k]), fotos[visitadas[k]][1])
        else:
            use corcho_hueco_vacio(k, k == len(visitadas))

    ## --- Las polaroids: un botón por plan libre; de las hechas queda la chincheta -
    for i, p in enumerate(CORCHO_PLANES):
        if p["hermana"] in visitadas:
            use corcho_sitio_vacio(p)
        else:
            fixed:
                xysize (1920, 1080)
                at corcho_entra(i)
                use corcho_polaroid(p, fotos[p["hermana"]][0], foco)

    if renpy.variant("touch") and hub_toque is not None:
        text _("Vuelve a tocar para confirmar"):
            font gui.libreta_font
            size 24 color CORCHO_TINTA
            xcenter CORCHO_HUECO_X[2] + 300 ycenter CORCHO_HUECO_Y


## Una polaroid elegible. El velo de foco va encima y fuera del botón: envolver el
## botón en un transform que cambia con el foco puede quitarle el foco (GUIA_UI §4).
screen corcho_polaroid(p, foto, foco):
    $ h = p["hermana"]
    $ pie = __(p["nombre"]) + " · " + __(p["lugar"])

    ## Táctil: el primer toque solo selecciona; el segundo elige.
    $ accion = [Function(renpy.fix_rollback), Return(h)]
    if renpy.variant("touch") and hub_toque != h:
        $ accion = SetVariable("hub_toque", h)

    ## Rollback fijo (ya se eligió esta tarde): solo la polaroid elegida responde.
    $ fija = renpy.in_fixed_rollback() and renpy.roll_forward_info() != h

    button:
        sensitive (not fija)
        selected (hub_toque == h)
        hover_sound audio.sfx_hhover
        activate_sound audio.sfx_hclick
        xysize CORCHO_POL
        padding (0, 0)
        background None
        tooltip h
        action accion
        at corcho_pol(p["pos"], p["giro"])

        add "ui/album/mapa_sombra.png" pos (-34, -28)
        add foto pos (CORCHO_BORDE, CORCHO_BORDE)
        add "ui/album/mapa_polaroid.png"

        ## El pie: el plan a mano, y su nombre y el lugar en su tono.
        vbox:
            xpos CORCHO_BORDE ypos (CORCHO_BORDE + CORCHO_VENTANA[1] + 8)
            xsize CORCHO_VENTANA[0]
            spacing 6
            text p["linea"]:
                font gui.libreta_font
                size 23 color CORCHO_TINTA
                line_spacing -2
                xalign 0.5 text_align 0.5
            text pie:
                substitute False
                font HUD_FUENTE
                size 14 kerning 1 color TARJETA_TONO[h]
                layout "nobreak"
                xalign 0.5 text_align 0.5

        add "ui/album/mapa_chincheta.png" matrixcolor TintMatrix(PETALO_COLOR[h]) xcenter (CORCHO_POL[0] // 2) ycenter 14

    if foco is not None and foco != h:
        add Solid("#1B1026", xysize=CORCHO_POL) at corcho_velo(p["pos"], p["giro"])


## Donde estaba la polaroid de una cita ya hecha: la marca más clara en el corcho y
## la chincheta, sola.
screen corcho_sitio_vacio(p):
    $ cx, cy = corcho_chincheta_xy(p)
    add Solid("#FFF3E0", xysize=CORCHO_POL) at corcho_colocar(p["pos"], p["giro"], 1.0, 0.10)
    add "ui/album/mapa_chincheta.png" matrixcolor TintMatrix(PETALO_COLOR[p["hermana"]]):
        xcenter cx ycenter cy


## Hueco k con la polaroid de esa tarde: en sepia, con el sello de tinta «TARDE n»
## teñido según la rama de la cita (hub_tono: color, pálido o gris).
screen corcho_hueco_lleno(k, p, foto):
    $ h = p["hermana"]
    $ tono = hub_tono(h, hub_rama(h, 2))
    $ x = CORCHO_HUECO_X[k]
    $ n = k + 1

    fixed:
        xysize CORCHO_POL
        at corcho_colocar((x, CORCHO_HUECO_Y), p["giro"] * 1.5, CORCHO_MINI, 1.0)
        add "ui/album/mapa_sombra.png" pos (-34, -28)
        add foto pos (CORCHO_BORDE, CORCHO_BORDE)
        add "ui/album/mapa_polaroid.png"

    fixed:
        xysize (132, 132)
        at corcho_colocar((x + 44, CORCHO_HUECO_Y + 58), -14, 0.85, 1.0)
        add "ui/album/mapa_sello.png" matrixcolor TintMatrix(tono) alpha 0.9
        vbox:
            align (0.5, 0.5)
            text _("TARDE"):
                font HUD_FUENTE
                size 18 kerning 2 color tono
                xalign 0.5
            text str(n):
                font HUD_FUENTE
                size 34 color tono
                xalign 0.5


## Hueco vacío: el de esta tarde, marcado; los que faltan, apagados.
screen corcho_hueco_vacio(k, actual):
    $ alfa = 0.40
    if actual:
        $ alfa = 0.95
    add "ui/album/mapa_hueco.png" matrixcolor TintMatrix(CORCHO_TINTA):
        at corcho_colocar((CORCHO_HUECO_X[k], CORCHO_HUECO_Y), 0, 1.0, alfa)
    text str(k + 1):
        font gui.libreta_font
        size 40 color CORCHO_TINTA
        at corcho_colocar((CORCHO_HUECO_X[k], CORCHO_HUECO_Y), 0, 1.0, alfa)


################################################################################
##  Movimientos
################################################################################

## La polaroid: torcida en el corcho; con el foco (ratón, teclado o primer toque
## en táctil, que la deja `selected`) se endereza y sube.
transform corcho_pol(xy, giro):
    pos xy anchor (0.5, 0.5)
    rotate giro zoom 1.0 yoffset 0
    on idle:
        ease 0.18 rotate giro zoom 1.0 yoffset 0
    on hover, selected_idle, selected_hover:
        ease 0.18 rotate 0 zoom 1.05 yoffset -10
    on insensitive:
        rotate giro zoom 1.0 yoffset 0

## Colocar una pieza quieta por su centro (huecos, sello, sitio vacío).
transform corcho_colocar(xy, giro, z, alfa):
    pos xy anchor (0.5, 0.5)
    rotate giro zoom z alpha alfa

transform corcho_velo(xy, giro):
    pos xy anchor (0.5, 0.5)
    rotate giro
    alpha 0.0
    linear 0.15 alpha CORCHO_VELO

## Llegada: se clavan una a una (la página ya giró con `with pagina`).
transform corcho_entra(i):
    alpha 0.0 yoffset -36
    pause (0.10 + 0.08 * i)
    easein 0.26 alpha 1.0 yoffset 0

## La ruta: la tira se recorta a su largo y gira sobre su centro, puesto en el
## punto medio entre la casa y la polaroid (girar sobre un extremo con
## transform_anchor no la dejaba en la casa en los ángulos grandes).
transform corcho_ruta_fija(largo, ang, medio, color, alfa):
    crop (0, 0, largo, CORCHO_RUTA_H)
    pos medio anchor (0.5, 0.5)
    rotate ang
    matrixcolor TintMatrix(color)
    alpha alfa

## La ruta del foco se dibuja desde la casa: el centro va de la casa al punto
## medio mientras el recorte crece hasta el largo, con el mismo ritmo.
transform corcho_ruta_dibuja(largo, ang, medio, color):
    crop (0, 0, 2, CORCHO_RUTA_H)
    pos CORCHO_CASA anchor (0.5, 0.5)
    rotate ang
    matrixcolor TintMatrix(color)
    easeout 0.35 crop (0, 0, largo, CORCHO_RUTA_H) pos medio


################################################################################
##  PRUEBA — consola (Shift+O): jump mapa_corcho_prueba
##  Elige cuántas tardes van jugadas y con qué ramas; enseña el mapa y dice qué
##  se eligió. No toca puntos. Menús con renpy.display_menu: no generan líneas
##  que traducir.
################################################################################

label mapa_corcho_prueba:
    $ ui_estilo = "album"
    $ prueba_c = renpy.display_menu([
        ("Tarde 1 (nada visitado)", 1),
        ("Tarde 2: Yotsuba cálida", 2),
        ("Tarde 3: Yotsuba cálida + Itsuki fría", 3),
        ("Tarde 3: Ichika tibia + Miku cálida", 4),
    ])
    $ hub_visitadas_cap2 = []
    $ yotsuba_rama_cap2 = None
    $ itsuki_rama_cap2 = None
    $ ichika_rama_cap2 = None
    $ miku_rama_cap2 = None
    if prueba_c == 2:
        $ hub_visitadas_cap2 = ["yotsuba"]
        $ yotsuba_rama_cap2 = "calida"
    elif prueba_c == 3:
        $ hub_visitadas_cap2 = ["yotsuba", "itsuki"]
        $ yotsuba_rama_cap2 = "calida"
        $ itsuki_rama_cap2 = "fria"
    elif prueba_c == 4:
        $ hub_visitadas_cap2 = ["ichika", "miku"]
        $ ichika_rama_cap2 = "tibia"
        $ miku_rama_cap2 = "calida"
    $ prueba_n = min(prueba_c, 3)
    scene mapa_corcho_fondo
    with pagina
    $ quick_menu = False
    call screen mapa_corcho(prueba_n)
    $ quick_menu = True
    $ renpy.say(narrador, "Elegida: %s (tarde %d)." % (_return, prueba_n))
    return

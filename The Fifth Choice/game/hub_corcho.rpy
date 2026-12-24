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
##  Abajo, el chibi de cada plan libre (U04c): neutral; con el foco, esfuerzo; al elegirla
##  salta, feliz, y el mapa se cierra. Las otras solo se ponen tristes en la tarde 3.
##
##  Solo con ui_estilo "album" (cap2_hub elige la pantalla): el Cap. 1 y el mapa
##  de bandas (hub_mapa.rpy) no se tocan. Al final, «Cita completada» (U04b).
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
define CORCHO_SALTO = 0.7               # del clic al cierre del mapa: un salto de mj_chibi_salto
define CORCHO_TOQUES = 3                # toques seguidos a un chibi para que reaccione

## Easter egg: Raiha se asoma en uno de cada cinco mapas y le habla a quien juega. Saluda
## con la primera línea; cada toque saca la siguiente. Sin su PNG (A13a), no sale nunca.
define CORCHO_RAIHA_AZAR = 0.2
define CORCHO_RAIHA = (1525, 1036, 0.40)    # como `chibi` de CORCHO_PLANES
define CORCHO_RAIHA_LINEAS = [
    _("¡Hola! Sí, a ti te hablo."),
    _("Yo no salgo en el mapa. ¡Shhh!"),
    _("¿Ya cenaste? ¡No me mientas!"),
    _("¡Esa espalda, bien recta!"),
    _("¿A quién elegir? ¡Eso es cosa tuya!"),
    _("Cuida a mi hermanito, ¿sí?"),
]

image mapa_corcho_fondo = Fixed(
    Tile("ui/album/mapa_corcho.png", size=(1920, 1080)),
    Transform("ui/album/mapa_plano.png", align=(0.5, 0.5)),
    Transform("ui/album/mapa_casa.png", pos=(960, 760), anchor=(0.5, 0.5)),
    xysize=(1920, 1080))


## Los cinco planes, en PETALO_ORDEN (de izquierda a derecha, como las bandas del
## Cap. 1). pos = centro de la polaroid; giro en grados.
##   imagen = la foto del mapa, exclusiva (PixAI, [NUEVO], GUIA_ARTE §11): PNG
##            transparente de 720 px de ancho (27:40 solo cuenta el ancho), de la cabeza a la cintura, con la
##            ropa de calle.
##   subir  = filas de la imagen que se suben para que la coronilla de las cinco quede a la
##            misma altura (~fila 22). Lo que sobresale por encima de la ventana (lazo,
##            antenas, ahoge) se dibuja DELANTE del marco: corcho_pop.
##   fondo  = el fondo de su cita (1920×1080), recortado al centro en vertical.
##   sustituto = sprite c2_ que se usa mientras no exista la imagen.
##   chibi  = (x del centro, y del borde inferior del PNG, zoom).
init 2 python:
    import math
    import random

    CORCHO_PLANES = [
        dict(hermana="ichika", nombre=_("Ichika"), pos=(200, 340), giro=-1.6, chibi=(180, 1002, 0.56),
             linea=_("Esta tarde tengo un papel libre. Es tuyo."), lugar=_("Salón de actos"),
             imagen="images/hubs/cap2/ichika_hub.png",
             fondo="images/bg/cap2_citas/salon_actos.webp",
             sustituto="sprites/ichika_sprites/cap2/ichika_c2_guino.png"),
        dict(hermana="nino", nombre=_("Nino"), pos=(580, 412), giro=1.4, chibi=(425, 1036, 0.56),
             linea=_("Hoy cocino yo. Tú cargas las bolsas."), lugar=_("Calle comercial"),
             imagen="images/hubs/cap2/nino_hub.png", subir=16,
             fondo="images/bg/cap2_citas/calle_comercial.webp",
             sustituto="sprites/nino_sprites/cap2/nino_c2_arreglandose.png"),
        dict(hermana="miku", nombre=_("Miku"), pos=(960, 340), giro=-1.1, chibi=(668, 1002, 0.56),
             linea=_("Me sobra una entrada."), lugar=_("Museo de historia"),
             imagen="images/hubs/cap2/miku_hub.png",
             fondo="images/bg/cap2_citas/museo_sengoku.webp",
             sustituto="sprites/miku_sprites/cap2/miku_c2_escondida.png"),
        dict(hermana="yotsuba", nombre=_("Yotsuba"), pos=(1340, 412), giro=1.8, chibi=(1310, 1036, 0.56),
             linea=_("¡Tengo dos entradas! ¿Vienes?"), lugar=_("Parque de diversiones"),
             imagen="images/hubs/cap2/yotsuba_hub.png", subir=205,
             fondo="images/bg/cap2_citas/parque_diversiones.webp",
             sustituto="sprites/yotsuba_sprites/cap2/yotsuba_c2_saludando.png"),
        dict(hermana="itsuki", nombre=_("Itsuki"), pos=(1720, 340), giro=-1.4, chibi=(1750, 1002, 0.56),
             linea=_("Cuatro bocados. Te los debo."), lugar=_("Calle de puestos"),
             imagen="images/hubs/cap2/itsuki_hub.png", subir=93,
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
            z = vw / float(ancho)
            capas.append(Transform(p["imagen"], zoom=z, yoffset=-int(round(p.get("subir", 0) * z))))
        else:
            ## shortcut: sin la imagen de PixAI, el sprite c2_ recortado de la cabeza a los
            ## muslos; se quita solo cuando exista images/hubs/cap2/<h>_hub.png.
            capas.append(Transform(p["sustituto"], crop=(90, 0, 580, 860), zoom=vw / 580.0))
        foto = Fixed(*capas, xysize=(vw, vh))
        if sepia:
            return Transform(foto, matrixcolor=SepiaMatrix())
        return foto

    _corcho_pops = {}

    def corcho_pop(p, sepia=False):
        """Lo que la foto sube por encima de la ventana (lazo, antenas, ahoge), para ponerlo
        DELANTE del marco, en el mismo sitio que la foto. Null si no sube nada.
        (+8 filas: solapa con la ventana para que no se vea la costura.)"""
        k = (p["hermana"], sepia)
        if k not in _corcho_pops:
            pop = Null()
            subir = p.get("subir", 0)
            if subir and renpy.loadable(p["imagen"]):
                ancho = renpy.image_size(p["imagen"])[0]
                z = CORCHO_VENTANA[0] / float(ancho)
                pop = Transform(p["imagen"], crop=(0, 0, ancho, subir + 8), zoom=z,
                                yoffset=-int(round(subir * z)))
                if sepia:
                    pop = Transform(pop, matrixcolor=SepiaMatrix())
            _corcho_pops[k] = pop
        return _corcho_pops[k]

    def corcho_fotos():
        """{hermana: (foto, foto en sepia)}. Una vez por apertura (default)."""
        fotos = {}
        for p in CORCHO_PLANES:
            fotos[p["hermana"]] = (corcho_foto(p), corcho_foto(p, True))
        return fotos

    def corcho_animar():
        """¿Salta el chibi al elegir? No saltando, ni con Transiciones apagado, ni al
        releer una tarde ya elegida (rollback fijo). Al cargar en el mapa, sí."""
        if renpy.is_skipping() or renpy.in_fixed_rollback():
            return False
        return preferences.transitions != 0

    def corcho_chibi(hermana, expresion, zoom):
        """El chibi de calle (images/chibis/cap2/) si ella ya lo tiene; si le falta esa
        expresión, su neutral de calle; si no tiene ninguno, el del Cap. 1."""
        for e in (expresion, "neutral"):
            ruta = MJ_CHIBI_RUTA + "cap2/" + hermana + "_" + e + ".png"
            if renpy.loadable(ruta):
                return Transform(ruta, zoom=zoom)
        return mj_chibi(hermana, expresion, zoom)

    def corcho_raiha_sale():
        """¿Se asoma Raiha en este mapa? Con el random de Python: el de renpy.random
        queda apuntado en el rollback, y esto es solo un adorno de la pantalla."""
        return (renpy.loadable(MJ_CHIBI_RUTA + "raiha_neutral.png")
                and random.random() < CORCHO_RAIHA_AZAR)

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

    default elegida = None          # la hermana elegida, mientras su chibi salta
    default toques = (None, 0)      # easter egg: (hermana, toques seguidos a su chibi)
    default raiha = corcho_raiha_sale()
    default raiha_linea = 0

    $ visitadas = hub_lista(2)
    $ foco = GetTooltip("mapa_corcho")

    ## En táctil no hay hover: el foco es la polaroid tocada una vez.
    on "show" action SetVariable("hub_toque", None)
    if renpy.variant("touch") and hub_toque is not None:
        $ foco = hub_toque

    if elegida is not None:
        $ foco = elegida
        timer CORCHO_SALTO action [Function(renpy.fix_rollback), Return(elegida)]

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
                use corcho_polaroid(p, fotos[p["hermana"]][0], foco, elegida)
                use corcho_chibi_vista(p, hub_actual, foco, elegida, toques)

    if raiha:
        use corcho_raiha(raiha_linea, elegida)

    ## A la derecha de la casa: ahí no tapa a ningún chibi.
    if renpy.variant("touch") and hub_toque is not None and elegida is None:
        text _("Vuelve a tocar para confirmar"):
            font gui.libreta_font
            size 24 color CORCHO_TINTA
            xmaximum 220 text_align 0.5
            xcenter 1140 ycenter 792


## Una polaroid elegible. El velo de foco va encima y fuera del botón: envolver el
## botón en un transform que cambia con el foco puede quitarle el foco (GUIA_UI §4).
screen corcho_polaroid(p, foto, foco, elegida):
    $ h = p["hermana"]

    ## Táctil: el primer toque solo selecciona; el segundo elige.
    $ accion = [Function(renpy.fix_rollback), Return(h)]
    if elegida is not None:
        $ accion = NullAction()
    elif corcho_animar():
        $ accion = SetScreenVariable("elegida", h)
    if renpy.variant("touch") and hub_toque != h:
        $ accion = SetVariable("hub_toque", h)

    ## Rollback fijo (ya se eligió esta tarde): solo la polaroid elegida responde.
    $ fija = renpy.in_fixed_rollback() and renpy.roll_forward_info() != h

    button:
        sensitive (not fija and elegida in (None, h))
        selected (h in (hub_toque, elegida))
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
        add corcho_pop(p) pos (CORCHO_BORDE, CORCHO_BORDE)

        use corcho_pie(p)

        add "ui/album/mapa_chincheta.png" matrixcolor TintMatrix(PETALO_COLOR[h]) xcenter (CORCHO_POL[0] // 2) ycenter 14

    if foco is not None and foco != h:
        add Solid("#1B1026", xysize=CORCHO_POL) at corcho_velo(p["pos"], p["giro"])


## El chibi de un plan libre. Tocarlo no elige nada: a los CORCHO_TOQUES seguidos da
## un salto. Es un botón aparte, solo para ratón y táctil (el teclado va por los planes).
screen corcho_chibi_vista(p, hub_actual, foco, elegida, toques):
    $ h = p["hermana"]
    $ cx, cy, z = p["chibi"]
    $ reacciona = elegida is None and toques == (h, CORCHO_TOQUES)

    $ expresion = "neutral"
    if h == elegida:
        $ expresion = "feliz"
    elif elegida is not None:
        ## Solo en la última tarde se acaban las oportunidades.
        if hub_actual == 3:
            $ expresion = "triste"
    elif reacciona:
        $ expresion = "animo"
    elif h == foco:
        $ expresion = "esfuerzo"

    $ toque = NullAction()
    if reacciona:
        timer CORCHO_SALTO action SetScreenVariable("toques", (None, 0))
    elif toques[0] == h:
        $ toque = SetScreenVariable("toques", (h, toques[1] + 1))
    else:
        $ toque = SetScreenVariable("toques", (h, 1))

    button:
        pos (cx, cy) anchor (0.5, 1.0)
        padding (0, 0)
        background None
        keyboard_focus False
        sensitive (elegida is None)
        action toque
        if h == elegida or (reacciona and corcho_animar()):
            add corcho_chibi(h, expresion, z) at mj_chibi_salto
        else:
            add corcho_chibi(h, expresion, z)


## Raiha y su nota de papel. Tocarla solo pasa a la línea siguiente.
screen corcho_raiha(linea, elegida):
    $ cx, cy, z = CORCHO_RAIHA
    $ img = mj_chibi("raiha", "neutral", z)

    button:
        pos (cx, cy) anchor (0.5, 1.0)
        padding (0, 0)
        background None
        keyboard_focus False
        sensitive (elegida is None)
        action SetScreenVariable("raiha_linea", linea + 1)
        add img

    ## La nota: papel del álbum con el borde de su color y un pico hacia ella.
    $ punta = cy - int(480 * z)
    add Transform(Solid(EXTRA_COLOR["raiha"], xysize=(22, 22)), rotate=45) xpos cx ypos (punta - 16) anchor (0.5, 0.5)
    frame:
        pos (cx, punta - 14) anchor (0.5, 1.0)
        padding (3, 3)
        background Solid(EXTRA_COLOR["raiha"])
        frame:
            padding (18, 10)
            background Tile("ui/album/papel.png")
            text CORCHO_RAIHA_LINEAS[linea % len(CORCHO_RAIHA_LINEAS)]:
                font gui.libreta_font
                size 25 color CORCHO_TINTA
                line_spacing -2
                xmaximum 270 text_align 0.5


## El pie de la polaroid: el plan a mano, y su nombre y el lugar en su tono.
screen corcho_pie(p):
    $ pie = __(p["nombre"]) + " · " + __(p["lugar"])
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
            size 14 kerning 1 color TARJETA_TONO[p["hermana"]]
            layout "nobreak"
            xalign 0.5 text_align 0.5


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
        add corcho_pop(p, True) pos (CORCHO_BORDE, CORCHO_BORDE)

    fixed:
        xysize (132, 132)
        at corcho_colocar((x + 44, CORCHO_HUECO_Y + 58), -14, 0.85, 1.0)
        use corcho_sello(n, tono)


## El sello de tinta «TARDE n» (dentro de un fixed de 132×132).
screen corcho_sello(n, tono):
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


################################################################################
##  CITA COMPLETADA (U04b) — «la foto se pega en el álbum»
##
##  Al volver de la cita la página gira y deja ver la del álbum: tres sitios, uno
##  por tarde, con las fotos de las tardes anteriores ya pegadas. La de esta cita
##  cae en el suyo, la washi de su color se aprieta encima y se estampa el sello.
##
##  Uso (solo en cap2_hub, DESPUÉS de apuntar la cita en hub_visitadas_cap2):
##      call cita_completada from _call_cita_completada
##  No recibe nada ni guarda nada: la última de hub_visitadas_cap2 es la foto nueva.
##
##  Por rama: el sello lleva el tono de hub_tono (color, pálido o gris) y la cálida
##  va pegada con dos washi; las otras, con una.
##  Sonido: pagina.mp3 (la pone `with pagina`) y visor.mp3 al apretar la washi.
##  Con el modo saltar, «Transiciones» apagado, al cargar o al rehacer con la rueda no
##  sale. Si vuelves atrás y avanzas con clics se repite, como «Hora de decidir».
##  Prueba: consola (Shift+O) → jump cita_completada_prueba
################################################################################

## Segundo en que entra cada pieza, desde que la página empieza a girar
## (PAGINA_TOTAL = 0,72). total = cuánto dura antes del fundido a negro de 0,4 s.
define CITAC_RITMOS = {
    "calida": dict(foto=0.80, washi=1.15, sello=1.60, total=2.4),
    "tibia":  dict(foto=0.80, washi=1.12, sello=1.40, total=2.0),
    "fria":   dict(foto=0.75, washi=1.05, sello=1.22, total=1.6),
}
define CITAC_X = [420, 960, 1500]       # centro de los tres sitios de la página
define CITAC_Y = 440
define CITAC_SELLO_Y = 880              # el sello, sobre el papel, bajo su foto
define CITAC_WASHI = 0.85
## Las tiras sobre la polaroid: (centro, grados).
define CITAC_TIRAS = {
    "calida": [((34, 20), -38), ((326, 20), 38)],
    "tibia":  [((180, 4), -4)],
    "fria":   [((180, 4), -4)],
}

init 2 python:
    def citac_rama(hermana):
        """Rama de su cita; sin rama (cap2_cita_pendiente, pruebas) = cálida."""
        rama = hub_rama(hermana, 2)
        if rama in CITAC_RITMOS:
            return rama
        return "calida"

    def citac_animar():
        """Las mismas reglas que decision_animar (07_ui.rpy)."""
        if renpy.in_rollback() or renpy.is_skipping():
            return False
        return preferences.transitions != 0


screen cita_completada():
    zorder 95

    default fotos = corcho_fotos()

    $ visitadas = hub_lista(2)
    $ ultima = len(visitadas) - 1
    $ r = CITAC_RITMOS[citac_rama(visitadas[ultima])]

    add Tile("ui/album/papel.png", size=(1920, 1080))

    for k in range(3):
        ## El sitio: marca suave en el papel con su número; la foto lo tapa.
        add Solid(CORCHO_TINTA, xysize=CORCHO_POL) at corcho_colocar((CITAC_X[k], CITAC_Y), 0, 1.0, 0.07)
        text str(k + 1):
            font gui.libreta_font
            size 130 color CORCHO_TINTA
            at corcho_colocar((CITAC_X[k], CITAC_Y), 0, 1.0, 0.25)

        if k < ultima:
            use citac_foto(k, visitadas[k], fotos[visitadas[k]][0], None)
        elif k == ultima:
            use citac_foto(k, visitadas[k], fotos[visitadas[k]][0], r)

    timer r["washi"] action Play("audio", "audio/sfx/visor.mp3", relative_volume=0.8)


## La foto de la tarde k, con sus washi y su sello. r = ritmos de la que se pega
## ahora; None = una tarde anterior, quieta.
screen citac_foto(k, h, foto, r):
    $ p = corcho_plan(h)
    $ rama = citac_rama(h)
    $ t_foto = mjtr_quieto
    $ t_sello = corcho_colocar((CITAC_X[k], CITAC_SELLO_Y), -14, 1.2, 1.0)
    if r is not None:
        $ t_foto = citac_cae(r["foto"])
        $ t_sello = citac_estampa((CITAC_X[k], CITAC_SELLO_Y), r["sello"])

    fixed:
        xysize (1920, 1080)
        at t_foto
        fixed:
            xysize CORCHO_POL
            at corcho_colocar((CITAC_X[k], CITAC_Y), p["giro"], 1.0, 1.0)
            add "ui/album/mapa_sombra.png" pos (-34, -28)
            add foto pos (CORCHO_BORDE, CORCHO_BORDE)
            add "ui/album/mapa_polaroid.png"
            add corcho_pop(p) pos (CORCHO_BORDE, CORCHO_BORDE)
            use corcho_pie(p)
            for i, (xy, giro) in enumerate(CITAC_TIRAS[rama]):
                $ t_tira = corcho_colocar(xy, giro, CITAC_WASHI, 1.0)
                if r is not None:
                    $ t_tira = citac_pega(xy, giro, r["washi"] + 0.18 * i)
                add ("ui/album/washi_" + h + ".png") at t_tira

    fixed:
        xysize (132, 132)
        at t_sello
        use corcho_sello(k + 1, hub_tono(h, rama))


## La foto cae en su sitio.
transform citac_cae(espera):
    alpha 0.0 yoffset -60
    pause espera
    easein 0.26 alpha 1.0 yoffset 0

## La washi llega un poco grande y se aprieta (como mjtr_pega).
transform citac_pega(xy, giro, espera):
    pos xy anchor (0.5, 0.5)
    rotate giro zoom 1.07 alpha 0.0
    pause espera
    parallel:
        linear 0.06 alpha 1.0
    parallel:
        easeout 0.15 zoom CITAC_WASHI

## El sello baja y se queda.
transform citac_estampa(xy, espera):
    pos xy anchor (0.5, 0.5)
    rotate -14 zoom 1.8 alpha 0.0
    pause espera
    parallel:
        linear 0.08 alpha 1.0
    parallel:
        easein 0.16 zoom 1.2


default citac_qm_previo = True
default citac_dismiss_previo = True

label cita_completada:

    if ui_estilo != "album" or not hub_visitadas_cap2:
        return

    ## Sin animación acaba igual: en negro.
    if not citac_animar():
        scene bg_negro
        return

    $ citac_qm_previo = quick_menu
    $ quick_menu = False
    window hide

    ## Blindada mientras gira la página, como la entrada de un minijuego
    ## (mj_transicion): el clic de la última línea no se la lleva. Después, un clic corta.
    show screen cita_completada
    $ citac_dismiss_previo = _dismiss_pause
    $ _dismiss_pause = False
    with pagina
    $ _dismiss_pause = citac_dismiss_previo
    $ renpy.pause(CITAC_RITMOS[citac_rama(hub_visitadas_cap2[-1])]["total"] - PAGINA_TOTAL)

    scene bg_negro
    hide screen cita_completada
    with Dissolve(0.4)

    $ quick_menu = citac_qm_previo
    window auto

    return


## PRUEBA — consola (Shift+O), en una partida de prueba: jump cita_completada_prueba
## Pide hermana, tarde y rama; las tardes anteriores las llenan otras hermanas.
## Cambia hub_visitadas_cap2 y las ramas del Cap. 2; no toca puntos.
label cita_completada_prueba:
    $ ui_estilo = "album"
    $ prueba_h = renpy.display_menu([("Ichika", "ichika"), ("Nino", "nino"), ("Miku", "miku"), ("Yotsuba", "yotsuba"), ("Itsuki", "itsuki")])
    $ prueba_n = renpy.display_menu([("Tarde 1", 1), ("Tarde 2", 2), ("Tarde 3", 3)])
    $ prueba_r = renpy.display_menu([("Cálida", "calida"), ("Tibia", "tibia"), ("Fría", "fria")])
    $ hub_visitadas_cap2 = [h for h in PETALO_ORDEN if h != prueba_h][:prueba_n - 1] + [prueba_h]
    $ setattr(store, hub_visitadas_cap2[0] + "_rama_cap2", "calida")
    if prueba_n == 3:
        $ setattr(store, hub_visitadas_cap2[1] + "_rama_cap2", "tibia")
    $ setattr(store, prueba_h + "_rama_cap2", prueba_r)
    scene bg_azotea_tarde
    with dissolve
    call cita_completada from _call_cita_completada_prueba
    $ renpy.say(narrador, "Fin: %s, tarde %d, %s." % (prueba_h, prueba_n, prueba_r))
    return

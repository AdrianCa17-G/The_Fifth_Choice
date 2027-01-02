################################################################################
##  06b_menu_cap2.rpy — Menú principal del Capítulo 2 (U05)
##
##  EL ÁLBUM ABIERTO. A la izquierda, «la lista de invitados»: cada opción es un
##  renglón escrito a mano, con el motivo de su hermana de viñeta; al señalarlo se le
##  pega una washi de su color. A la derecha, la foto de las cinco, que se revela al
##  abrir el juego; la hermana del renglón señalado conserva el color y las otras se
##  apagan. No comparte nada con el menú del Cap. 1 (06_main_menu.rpy).
##
##  CUÁNDO SALE: menu_es_cap2(), al terminar la apertura del Cap. 2: enseña la ropa de
##  calle, que se estrena en el acuario. Hasta entonces sigue el del Cap. 1, con la cinta
##  «Capítulo 2» si ya se puede empezar (menu_cap2_listo).
##
##  CAPAS, de atrás a delante: fondo de la foto → las cinco → menu2_pagina.png, un
##  solo PNG de pantalla completa con la ventana transparente. El marco tapa el corte
##  de los sprites c2_ (PROVISIONALES). Sin partículas.
##  EASTER EGGS: tocar a una hermana en la foto la hace saltar y cambia la frase
##  (MENU2_FRASES) durante MENU2_ECO segundos; tocarlas en orden de nacimiento
##  (PETALO_ORDEN) dispara la cámara y sale MENU2_SECRETO.
##
##  PNG: `python generar_ui.py album` (MENU2_* copiados allí) y
##       `python generar_logo.py cap2`.
##
##  [NUEVO] A23: cinco sprites de CUERPO COMPLETO con la ropa de calle; obligatorios
##  para publicar (los c2_ van cortados bajo la rodilla). Al llegar:
##  rutas en MENU2_SPR, MENU2_CORONILLA y MENU2_PIES = 815 (los pies, dentro de la foto).
##  [NUEVO] Fondo con cerezos: ruta en MENU2_FONDO.
################################################################################

define audio.menu_cap2 = "<loop 71.54>audio/bgm/cap2/main_theme_2.ogg"

define MENU2_FILA_Y = 476                # = generar_ui.py
define MENU2_FILA_H = 86                 # = generar_ui.py
define MENU2_TINTA = "#3E2E24"
define MENU2_FONDO = "images/bg/cap2_citas/parque_diversiones.webp"

define MENU2_ECO = 5.0
define MENU2_FRASES = {
    "ichika":  _("¿Tú? Mi público favorito."),
    "nino":    _("El tutor. ...Por ahora."),
    "miku":    _("...Alguien que escucha."),
    "yotsuba": _("¡¡El mejor del equipo!!"),
    "itsuki":  _("Mi tutor. Aunque coma poco."),
}
define MENU2_SECRETO = _("En esta foto falta alguien: tú.")

image menu2_fondo = Transform(MENU2_FONDO, zoom=0.75)
image menu2_logo = Transform("images/Logo_Menu_cap2.png", zoom=0.42)

init python:

    def menu_cap2_listo():
        """¿Se puede empezar el Cap. 2 desde el menú?"""
        return CAP2_DISPONIBLE and bool(persistent.cap1_estado)

    def menu_es_cap2():
        return menu_cap2_listo() and renpy.seen_label("cap2_interconexion_1")

    MENU2_SPR = {
        "ichika":  "images/sprites/ichika_sprites/cap2/ichika_c2_neutral.png",
        "nino":    "images/sprites/nino_sprites/cap2/nino_c2_neutral.png",
        "miku":    "images/sprites/miku_sprites/cap2/miku_c2_neutral.png",
        "yotsuba": "images/sprites/yotsuba_sprites/cap2/yotsuba_c2_neutral.png",
        "itsuki":  "images/sprites/itsuki_sprites/cap2/itsuki_c2_neutral.png",
    }
    ## Fila del PNG donde empieza el pelo, sin el lazo, las antenas ni el ahoge.
    MENU2_CORONILLA = {"ichika": 56, "nino": 46, "miku": 47, "yotsuba": 112, "itsuki": 88}
    MENU2_X = {"ichika": 935, "nino": 1133, "miku": 1340, "yotsuba": 1520, "itsuki": 1722}
    MENU2_ALTO = 640                     # de la coronilla al borde de abajo del PNG
    MENU2_PIES = 862                     # y de ese borde: detrás del marco de la foto

    _menu2_spr = {}

    def menu2_sprite(hermana):
        """Sprite escalado; se crea una vez (como menu_sprite)."""
        if hermana not in _menu2_spr:
            ruta = MENU2_SPR[hermana]
            alto = renpy.image_size(ruta)[1] - MENU2_CORONILLA[hermana]
            _menu2_spr[hermana] = Transform(ruta, zoom=MENU2_ALTO / float(alto))
        return _menu2_spr[hermana]

    _menu2_estado = {"revelada": False}

    def menu2_por_revelar():
        return not _menu2_estado["revelada"] and preferences.transitions != 0

    def menu2_revelada():
        _menu2_estado["revelada"] = True

    ## La música del menú se elige ANTES de que el motor la ponga (_start toca
    ## config.main_menu_music y luego llama a before_main_menu, que llegaría tarde).
    ## start_callbacks corre al abrir el juego y en cada vuelta al menú, así que
    ## también vale para quien termina el Cap. 1 en la misma sesión. Los submenús no
    ## pasan por aquí: no la reinician.
    def menu_elegir_musica():
        if menu_es_cap2():
            config.main_menu_music = audio.menu_cap2
        else:
            config.main_menu_music = _menu_musica_cap1

    config.start_callbacks.append(menu_elegir_musica)

init 999 python:
    _menu_musica_cap1 = config.main_menu_music      # la de options.rpy


screen menu_cap2():

    default revelar = menu2_por_revelar()
    on "show" action Function(menu2_revelada)

    ## Easter eggs: la tocada, cuántos toques van y cuántas seguidas en orden.
    default tocada = ""
    default toques = 0
    default orden = 0

    $ quien = GetTooltip()
    $ secreto = (orden == len(PETALO_ORDEN))
    $ animar = (preferences.transitions != 0)
    $ foco = tocada
    if quien in MENU2_SPR and not secreto:
        $ foco = quien

    ## --- LA FOTO ---
    add "menu2_fondo" pos (700, 60)
    for h in ["ichika", "itsuki", "nino", "yotsuba", "miku"]:
        $ color = 1.0
        $ subida = 0
        if foco == h:
            $ subida = -12
        elif foco in MENU2_SPR and not secreto:
            $ color = 0.25
        $ gesto = menu2_luz(color, subida)
        if animar and secreto:
            $ gesto = menu2_brinco(toques, 0.1 * PETALO_ORDEN.index(h), 0)
        elif animar and tocada == h and foco == h:
            $ gesto = menu2_brinco(toques, 0.0, -12)
        add menu2_sprite(h) at gesto xpos MENU2_X[h] xanchor 0.5 ypos MENU2_PIES yanchor 1.0
    if revelar:
        add Solid("#EDE4D3") pos (780, 60) xysize (1110, 800) at menu2_revela
    if secreto and animar:
        add Solid("#FFFFFF") pos (780, 60) xysize (1110, 800) at menu2_destello

    ## --- EL ÁLBUM, con la ventana de la foto transparente ---
    add "ui/album/menu2_pagina.png"

    $ frase = _("¿Qué eres tú para ellas?")
    if secreto:
        $ frase = MENU2_SECRETO
    elif tocada:
        $ frase = MENU2_FRASES[tocada]
    text __(frase):
        pos (1345, 886) anchor (0.5, 0.5)
        font gui.libreta_font
        size 50
        color MENU2_TINTA
        at menu2_torcido

    ## --- TOCAR LA FOTO ---
    for h in PETALO_ORDEN:
        $ seguidas = 0
        if orden < len(PETALO_ORDEN) and h == PETALO_ORDEN[orden]:
            $ seguidas = orden + 1
        elif h == PETALO_ORDEN[0]:
            $ seguidas = 1
        $ sonido = audio.sfx_hover
        if seguidas == len(PETALO_ORDEN):
            $ sonido = audio.sfx_camara
        button:
            pos (MENU2_X[h], 170) xanchor 0.5
            xysize (180, 640)
            padding (0, 0)
            background None
            activate_sound sonido
            action [SetLocalVariable("tocada", h), SetLocalVariable("orden", seguidas), SetLocalVariable("toques", toques + 1)]
            tooltip h
            alt h.capitalize()

    ## Al rato vuelve a la frase de siempre. Dos ramas: cada toque estrena reloj (un
    ## solo timer seguiría contando desde el primero).
    if tocada and toques % 2:
        timer MENU2_ECO action [SetLocalVariable("tocada", ""), SetLocalVariable("orden", 0)]
    elif tocada:
        timer MENU2_ECO action [SetLocalVariable("tocada", ""), SetLocalVariable("orden", 0)]

    add "menu2_logo" xpos 380 xanchor 0.5 ypos 34

    ## --- LA LISTA ---
    use menu2_renglon(0, _("Empezar el Capítulo 2"), Start("cap2_desde_menu"), "")
    use menu2_renglon(1, _("Capítulo 1"), Start(), "ichika")
    ## U11: con alguna partida, «Continuar» (18_puntos_control.rpy).
    if menu_continuar_visible():
        use menu2_renglon(2, _("Continuar"), Show("continuar_elegir"), "nino")
    else:
        use menu2_renglon(2, _("Cargar"), ShowMenu("load"), "nino")
    use menu2_renglon(3, _("Galería"), ShowMenu("galeria"), "miku")
    use menu2_renglon(4, _("Finales"), ShowMenu("finales"), "yotsuba")
    use menu2_renglon(5, _("Opciones"), ShowMenu("preferences"), "itsuki")

    ## --- UTILIDADES, al pie de la página ---
    hbox:
        pos (92, 1000)
        spacing 14
        ## U17: la bandera del idioma en uso abre el selector (09b_idioma_y_guia.rpy).
        button:
            xysize (68, 68)
            padding (0, 0)
            background idioma_icono(True)
            hover_background idioma_icono(False)
            hover_sound audio.sfx_hover
            activate_sound audio.sfx_click
            action Show("idioma_elegir", dissolve, album=True)
            tooltip _("Idioma")
        use menu2_pegatina("info", ShowMenu("about"), _("Acerca de"))
        use menu2_pegatina("ayuda", ShowMenu("help"), _("Guía"))
        ## iOS no permite botón de salir (norma de Apple).
        if not renpy.variant("ios"):
            use menu2_pegatina("salir", Quit(confirm=True), _("Salir"))

        if quien and quien not in MENU2_SPR:
            text quien font gui.libreta_font size 28 color MENU2_TINTA yalign 0.5

    text "v[config.version]" xalign 0.985 yalign 0.985 size 18 color "#3E2E2488"


## Un renglón. Sin hermana ("") es neutro y lleva la washi siempre puesta: es la
## opción principal.
screen menu2_renglon(n, texto, accion, hermana):

    $ color = "#D9D2E6"
    $ clave = "flor"
    if hermana in PETALO_COLOR:
        $ color = PETALO_COLOR[hermana]
        $ clave = hermana
    $ cinta = Transform(Frame("ui/album/mj_cinta.png", 40, 0, 40, 0), matrixcolor=TintMatrix(color))
    $ fondo = Null()
    if hermana == "":
        $ fondo = cinta

    button:
        pos (92, MENU2_FILA_Y + n * MENU2_FILA_H + 4)
        xysize (566, 70)
        padding (0, 0)
        background fondo
        hover_background cinta
        hover_sound audio.sfx_hover
        activate_sound audio.sfx_click
        action accion
        tooltip hermana
        at menu2_escribe

        add ("ui/hud_icono_" + clave + ".png") matrixcolor TintMatrix(ui_mezclar(color, "#000000", 0.35)) xpos 24 yalign 0.5
        text texto:
            xpos 86 yalign 0.5
            font gui.libreta_font
            size 40
            color MENU2_TINTA
            layout "nobreak"


screen menu2_pegatina(nombre, accion, rotulo):
    button:
        xysize (68, 68)
        padding (0, 0)
        background ui_icono(nombre, True)
        hover_background ui_icono(nombre, False)
        hover_sound audio.sfx_hover
        activate_sound audio.sfx_click
        action accion
        tooltip rotulo


## El renglón señalado se adelanta un poco, como si el dedo lo empujara.
transform menu2_escribe:
    on idle:
        ease 0.15 xoffset 0
    on hover:
        ease 0.15 xoffset 10

transform menu2_luz(color, subida):
    matrixcolor SaturationMatrix(1.0)
    ease 0.18 matrixcolor SaturationMatrix(color) yoffset subida

## Saltito al tocarla. `toque` no se usa: al cambiar, el salto empieza otra vez.
transform menu2_brinco(toque, espera, fin):
    matrixcolor SaturationMatrix(1.0)
    pause espera
    easeout 0.13 yoffset -44
    easein 0.15 yoffset 0
    easeout 0.09 yoffset -16
    easein 0.10 yoffset fin

transform menu2_destello:
    alpha 0.9
    ease 0.6 alpha 0.0

## La foto sale del blanco, como una polaroid.
transform menu2_revela:
    alpha 1.0
    pause 0.4
    ease 2.0 alpha 0.0

transform menu2_torcido:
    rotate -1.2


################################################################################
##  «CONTINÚA AL CAPÍTULO 2» — sobre el menú del Cap. 1
##
##  Para quien terminó el Cap. 1 en la v1.1, que no guardaba persistent.cap1_estado:
##  con la foto de aquella versión (cap1_desde_v11, 17_continuidad.rpy) sigue sin
##  cargar ni rejugar nada. Si la foto falta o no sirve, le ofrece rejugar.
##  PRUEBA: CAP2_DISPONIBLE = True; consola: persistent.cap1_estado = None; volver al
##  menú (hace falta haber terminado el Cap. 1).
################################################################################

screen cap2_aviso():

    modal True
    zorder 150

    default sirve = cap1_desde_v11() is not None
    $ cerrar = [Function(cap2_aviso_cerrar), Hide("cap2_aviso", dissolve)]

    $ cuerpo = _("Para que el Capítulo 2 recuerde tus decisiones, termina el Capítulo 1 una vez más. Lo que ya leíste se puede saltar.")
    $ rotulo = _("Jugar el Capítulo 1")
    $ seguir = [Function(cap2_aviso_cerrar), Start()]
    if sirve:
        $ cuerpo = _("Tus decisiones siguen aquí. ¿Continuamos?")
        $ rotulo = _("Seguir al Capítulo 2")
        $ seguir = Start("cap2_desde_v11")

    add Solid("#1B1026B0") at cort_aparece(0.0, 0.3)

    fixed:
        xysize (1000, 860)
        align (0.5, 0.5)
        at cort_aparece(0.0, 0.3)

        add Frame("ui/album/polaroid.png", POLAROID_BORDE, POLAROID_BORDE, POLAROID_BORDE, POLAROID_BORDE + POLAROID_PIE)
        add Tile("ui/album/papel.png") pos (20, 20) xysize (960, 820)
        for i, h in enumerate(PETALO_ORDEN):
            add ("ui/album/washi_" + h + ".png") zoom 0.7 anchor (0.5, 0.5) pos (140 + 180 * i, 10)

        add "menu2_logo" xalign 0.5 ypos 40

        text _("¡Ya completaste el Capítulo 1!"):
            xalign 0.5 ypos 446
            font gui.libreta_font size 56 color MENU2_TINTA

        text __(cuerpo):
            xalign 0.5 ypos 526 xsize 860
            text_align 0.5
            font gui.libreta_font size 34 color MENU2_TINTA

        button:
            xalign 0.5 ypos 680
            xysize (560, 90)
            background Transform(Frame("ui/album/mj_cinta.png", 40, 0, 40, 0), matrixcolor=TintMatrix("#FFB7C5"))
            hover_background Transform(Frame("ui/album/mj_cinta.png", 40, 0, 40, 0), matrixcolor=TintMatrix("#FF9FBE"))
            hover_sound audio.sfx_hover
            activate_sound audio.sfx_click
            action seguir
            text __(rotulo) align (0.5, 0.5) font gui.libreta_font size 44 color MENU2_TINTA

        button:
            xalign 0.5 ypos 776
            xysize (300, 64)
            background None
            hover_sound audio.sfx_hover
            activate_sound audio.sfx_click
            action cerrar
            text _("Ahora no"):
                align (0.5, 0.5)
                font gui.libreta_font size 32
                color "#3E2E24AA"
                hover_color MENU2_TINTA

    key "game_menu" action cerrar

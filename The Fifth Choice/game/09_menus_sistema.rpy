################################################################################
## 09_menus_sistema.rpy — Menús de sistema al estilo de las quintillizas
## Sustituye (por prioridad de carga) a las pantallas de screens.rpy:
## game_menu, file_slots (Guardar/Cargar), preferences, history, about, confirm.
################################################################################

## Nombre del capítulo que se muestra en cada hueco de guardado.
## Se cambia desde el guion:  $ save_name = "Capítulo 1"
default save_name = ""

## (texto, pantalla, motivo de la hermana, solo dentro de la partida)
define NAV_SISTEMA = [
    (_("Historial"), "history", "nino", True),
    (_("Guardar"), "save", "itsuki", True),
    (_("Cargar"), "load", "yotsuba", False),
    (_("Opciones"), "preferences", "miku", False),
    (_("Acerca de"), "about", "ichika", False),
    (_("Guía"), "help", "isanari", False),
]

define EXTRA_COLOR = {
    "isanari": "#A9925C",
    "raiha": "#F5B7B1",
    "blanco": "#FFFFFF",
}

## Idiomas del selector de Opciones: (nombre en su propio idioma, carpeta en game/tl/).
## None = el español del guion. Para añadir uno (p. ej. ("Русский", "russian")):
## generar game/tl/<carpeta>/ con Generate Translations y sumar su fila aquí.
## Una fila sin carpeta en tl/ no se muestra. Si a una fuente le faltan letras del
## idioma, se cambia en su bloque «translate <carpeta> python» (abajo).
## «Русский», «日本語» y «Türkçe» llevan su fuente: el botón usa Shippori, que no tiene
## cirílico, y en ruso o en turco se cambia por Noto Serif, que no tiene japonés.
## La bandera de cada uno: IDIOMA_BANDERA (09b_idioma_y_guia.rpy).
define IDIOMAS = [
    ("Español", None),
    ("English", "english"),
    ("Français", "french"),
    ("Italiano", "italian"),
    ("{font=fonts/NotoSansJP-Regular.ttf}日本語{/font}", "japanese"),
    ("{font=fonts/NotoSerif-SemiBold.ttf}Русский{/font}", "russian"),
    ("{font=fonts/NotoSerif-SemiBold.ttf}Türkçe{/font}", "turkish"),
]
## Idiomas a medias: solo en modo desarrollador (desde el SDK), nunca en una build.
## Cada uno se quita de aquí al publicarlo (tareas R5, FR5, I4 y T4 del plan). El japonés
## aún no tiene carpeta en tl/: su bandera sale apagada.
define IDIOMAS_EN_PRUEBA = {"russian", "french", "italian", "turkish", "japanese"}

## Fuentes por idioma. Se cambian por archivo con config.font_replacement_map: así
## alcanza también a las rutas guardadas en constantes (HUD_FUENTE, HUB_FUENTE) y en
## los Character. Al cambiar de idioma Ren'Py vacía la caché de fuentes pero no
## config, por eso cada idioma rehace el mapa (los que usan las del juego, con {}).
init python:
    def fuentes_idioma(cambios):
        mapa = config.font_replacement_map
        mapa.clear()
        for vieja, nueva in cambios.items():
            for negrita in (False, True):
                for cursiva in (False, True):
                    mapa[(vieja, negrita, cursiva)] = (nueva, negrita, cursiva)

translate None python:
    fuentes_idioma({})

translate english python:
    fuentes_idioma({})

## Las fuentes del juego tienen todo el francés salvo el espacio fino U+202F (la guía
## del traductor pide U+00A0) y la «Ÿ» en Shippori.
translate french python:
    fuentes_idioma({})

## Las fuentes del juego tienen todas las letras italianas y « » ’ (fontTools, I1).
translate italian python:
    fuentes_idioma({})

## Shippori Mincho y Klee One no tienen ğ Ğ ş Ş İ. Noto Serif SemiBold (mismo peso,
## 600) y M PLUS Rounded tienen las 12 letras turcas y también el cirílico.
translate turkish python:
    fuentes_idioma({
        "fonts/ShipporiMinchoB1-SemiBold.ttf": "fonts/NotoSerif-SemiBold.ttf",
        "fonts/KleeOne-SemiBold.ttf": "fonts/MPLUSRounded1c-Medium.ttf",
    })

## En ruso, Shippori no tiene cirílico y Klee One lo dibuja a ancho completo («Я  у ч у с ь»):
## los pensamientos se iban a 3-5 líneas (R4). M PLUS Rounded lo tiene proporcional.
translate russian python:
    fuentes_idioma({
        "fonts/ShipporiMinchoB1-SemiBold.ttf": "fonts/NotoSerif-SemiBold.ttf",
        "fonts/KleeOne-SemiBold.ttf": "fonts/MPLUSRounded1c-Medium.ttf",
    })

## Valores por defecto de los ajustes.
define AJUSTE_MUSICA = 0.7
define AJUSTE_EFECTOS = 1.0
define AJUSTE_TEXTO = 40
define AJUSTE_AUTOAVANCE = 15

init python:

    def idiomas_disponibles():
        """Filas de IDIOMAS cuya carpeta tl/ existe (el español siempre); las de
        IDIOMAS_EN_PRUEBA, solo en modo desarrollador."""
        conocidos = renpy.known_languages()
        return [i for i in IDIOMAS if i[1] is None or (i[1] in conocidos and
                (config.developer or i[1] not in IDIOMAS_EN_PRUEBA))]

    def idiomas_autocomprobar():
        """Consola: $ idiomas_autocomprobar()"""
        lista = idiomas_disponibles()
        assert lista[0] == ("Español", None), lista
        assert ("English", "english") in lista, "falta game/tl/english/"
        assert all(i in IDIOMAS for i in lista)
        renpy.notify("Idiomas: " + ", ".join(i[0] for i in lista))
        return True

    def hist_estilo(h):
        """Estilo de una línea del historial, tomado de los show_ del personaje."""
        args = {}
        try:
            args = h.show_args
        except Exception:
            args = {}
        if args is None:
            args = {}
        tipo = args.get("tipo", "narrador")
        placa = args.get("placa", "#C9C3D6")
        tinta = args.get("tinta", "#2B1B3F")
        return (tipo, placa, tinta)


## --- Estilos ----------------------------------------------------------------

style vscrollbar:
    xsize 12
    base_bar Solid("#FFFFFF1F")
    thumb Solid("#D9D2E6")
    unscrollable "hide"

style etiqueta_opcion is default:
    font gui.name_text_font
    size 24
    kerning 4
    color "#ffffff"

style hist_placa is default:
    ysize 36
    xminimum 140
    padding (28, 0, 34, 0)

style help_label_text:
    color "#D9D2E6"
    size 26

style help_text:
    color "#EDE7F6"
    size 24


## --- Cinta genérica (interruptores, confirmaciones…) -------------------------
## Se enciende sola cuando su acción está activa (selected).
## Estados: normal · hover · pulsado · deshabilitado (activo=False).
## Ren'Py no tiene estado «pulsado» (Button solo emite hover/idle/insensitive):
## al hacer clic se rellena de su color 0,14 s.

screen cinta_boton(texto, accion, clave, ancho=420, alto=58, tam=26, activo=True):

    default pulsado = False

    $ color = "#E8E0F2"
    if clave in PETALO_COLOR:
        $ color = PETALO_COLOR[clave]
    $ oscuro = ui_mezclar(color, "#000000", 0.72)
    $ claro = ui_mezclar(color, "#FFFFFF", 0.35)

    $ fondo_lleno = Fixed(
        Transform("ui/menu_cinta.png", xysize=(ancho, alto), fit="fill", matrixcolor=TintMatrix(color)),
        Transform("ui/menu_cinta_borde.png", xysize=(ancho, alto), fit="fill", matrixcolor=TintMatrix("#FFFFFF")))
    $ fondo = Fixed(
        Transform("ui/menu_cinta.png", xysize=(ancho, alto), fit="fill", matrixcolor=TintMatrix("#1B1026"), alpha=0.80),
        Transform("ui/menu_cinta_borde.png", xysize=(ancho, alto), fit="fill", matrixcolor=TintMatrix(color)))
    $ fondo_hover = Fixed(
        Transform("ui/menu_cinta.png", xysize=(ancho, alto), fit="fill", matrixcolor=TintMatrix(claro)),
        Transform("ui/menu_cinta_borde.png", xysize=(ancho, alto), fit="fill", matrixcolor=TintMatrix("#FFFFFF")))
    $ color_texto = "#F2EDF5"
    if pulsado:
        $ fondo = fondo_lleno
        $ fondo_hover = fondo_lleno
        $ color_texto = oscuro

    button:
        xysize (ancho, alto)
        action [SetLocalVariable("pulsado", True), accion]
        selected renpy.is_selected(accion)
        sensitive (activo and renpy.is_sensitive(accion))
        hover_sound audio.sfx_hover
        activate_sound audio.sfx_click

        background fondo
        hover_background fondo_hover
        selected_background fondo_lleno
        insensitive_background Fixed(
            Transform("ui/menu_cinta.png", xysize=(ancho, alto), fit="fill", matrixcolor=TintMatrix("#2A2236"), alpha=0.80),
            Transform("ui/menu_cinta_borde.png", xysize=(ancho, alto), fit="fill", matrixcolor=TintMatrix("#6E6680")))

        text texto:
            xalign 0.5
            yalign 0.5
            font gui.name_text_font
            size tam
            kerning 2
            color color_texto
            hover_color oscuro
            selected_color oscuro
            insensitive_color "#8F8AA0"

        ## Dentro del botón: así cinta_boton aporta un solo hijo (vale en grid).
        if pulsado:
            timer 0.14 action SetLocalVariable("pulsado", False)


## --- Barra de volumen / velocidad ----------------------------------------------

screen control_barra(etiqueta, valor, hermana):

    $ color = PETALO_COLOR[hermana]

    vbox:
        spacing 12

        text etiqueta font gui.name_text_font size 26 kerning 3 color color

        bar:
            value valor
            xsize 480
            ysize 24
            left_bar Solid(color)
            right_bar Solid("#FFFFFF26")
            thumb Transform(Solid("#FFFFFF"), xysize=(24, 24))
            thumb_offset 12


## --- MARCO COMÚN ---------------------------------------------------------------

## Una cinta de la columna izquierda. clave: hermana (color + motivo) o
## EXTRA_COLOR (color, sin icono).
screen nav_cinta(nombre, pantalla, clave, activa):

    $ col = "#E8E0F2"
    $ ico = clave
    if clave in PETALO_COLOR:
        $ col = PETALO_COLOR[clave]
    elif clave in EXTRA_COLOR:
        $ col = EXTRA_COLOR[clave]
        $ ico = None
    $ osc = ui_mezclar(col, "#000000", 0.72)
    $ x_texto = 112
    if ico is None:
        $ x_texto = 74

    button:
        xysize (440, 68)
        action ShowMenu(pantalla)
        selected activa
        hover_sound audio.sfx_hover
        activate_sound audio.sfx_click
        background ui_cinta_menu(col, ico, False)
        hover_background ui_cinta_menu(col, ico, True)
        selected_background ui_cinta_menu(col, ico, True)
        at boton_slide

        text nombre:
            xpos x_texto
            yalign 0.5
            font gui.name_text_font
            size 30
            kerning 2
            color "#F2EDF5"
            hover_color osc
            selected_color osc


screen game_menu(title, scroll=None, yinitial=0.0, spacing=0):

    add "main_menu_bg" fit "cover"
    add Solid("#120A1CD2")
    add "ui/menu_panel.png"

    $ titulo_mayus = ui_mayus(__(title))
    text titulo_mayus xpos 70 ypos 48 font gui.name_text_font size 60 kerning 8 color "#FFF8FC" outlines [(5, "#1B1026CC", 0, 0)] substitute False

        ## --- Cintas de navegación ---
    vbox:
        xpos 70
        ypos 175
        spacing 24

        for nombre, pantalla, clave, solo_juego in NAV_SISTEMA:

            $ mostrar = True
            if solo_juego and main_menu:
                $ mostrar = False

            if mostrar:

                use nav_cinta(nombre, pantalla, clave, title == nombre)

        ## --- EXTRAS: solo en el menú principal, nunca durante una partida ---
        if main_menu:

            null height 6

            fixed:
                xysize (440, 34)
                text _("EXTRAS") style "etiqueta_opcion" color EXTRA_COLOR["raiha"] yalign 0.5
                add Solid(EXTRA_COLOR["raiha"], xsize=300, ysize=2) xpos 140 yalign 0.5 alpha 0.6

            for nombre, pantalla in EXTRAS_NAV:
                use nav_cinta(nombre, pantalla, "raiha", title == nombre)

        if not main_menu:

            $ col_r = EXTRA_COLOR["raiha"]
            $ osc_r = ui_mezclar(col_r, "#000000", 0.72)

            button:
                xysize (440, 68)
                action MainMenu()
                hover_sound audio.sfx_hover
                activate_sound audio.sfx_click
                background ui_cinta_menu(col_r, None, False)
                hover_background ui_cinta_menu(col_r, None, True)
                at boton_slide

                text _("Menú principal"):
                    xpos 74
                    yalign 0.5
                    font gui.name_text_font
                    size 30
                    kerning 2
                    color "#F2EDF5"
                    hover_color osc_r

    ## --- Contenido de cada menú ---
    fixed:
        xpos 862
        ypos 56
        xsize 1022
        ysize 960

        if scroll == "viewport":

            viewport:
                yinitial yinitial
                scrollbars "vertical"
                mousewheel True
                draggable True
                pagekeys True
                side_yfill True

                vbox:
                    spacing spacing

                    transclude

        else:

            transclude

    use cinta_volver


## --- GUARDAR Y CARGAR ----------------------------------------------------------

screen punto_pagina(texto, accion, n):

    $ color = PETALO_COLOR[PETALO_ORDEN[n % 5]]

    button:
        xysize (46, 46)
        action accion
        hover_sound audio.sfx_hover
        background Transform("ui/flor.png", matrixcolor=TintMatrix(color), alpha=0.40, zoom=0.82)
        hover_background Transform("ui/flor.png", matrixcolor=TintMatrix(color), alpha=0.85, zoom=0.82)
        selected_background Transform("ui/flor.png", matrixcolor=TintMatrix(color), alpha=1.0, zoom=0.82)

        text texto xalign 0.5 yalign 0.5 size 17 color "#FFFFFF" hover_color "#2B1B3F" selected_color "#2B1B3F"


screen slot_tarjeta(slot):

    $ color = PETALO_COLOR[PETALO_ORDEN[(slot - 1) % 5]]
    $ cargable = FileLoadable(slot)

    vbox:
        spacing 8

        fixed:
            xysize (322, 181)

            button:
                xysize (322, 181)
                background None
                action FileAction(slot)
                hover_sound audio.sfx_hover
                activate_sound audio.sfx_click
                at tarjeta_hover

                if cargable:
                    add Transform(FileScreenshot(slot), xysize=(322, 181), fit="fill")
                else:
                    add "ui/gal_bloqueo.png"
                    add "ui/flor.png" matrixcolor TintMatrix("#FFFFFF") alpha 0.22 zoom 1.5 align (0.5, 0.5)

                add "ui/gal_marco.png" matrixcolor TintMatrix(color)

                key "save_delete" action FileDelete(slot)

            if cargable:
                textbutton "×":
                    xalign 1.0
                    yalign 0.0
                    xoffset -8
                    action FileDelete(slot)
                    text_size 36
                    text_idle_color "#FFFFFFAA"
                    text_hover_color "#FFFFFF"

        fixed:
            xysize (322, 26)
            text FileTime(slot, format="{#file_time}%d/%m/%Y  ·  %H:%M", empty=_("Vacío")) xalign 0.0 yalign 0.5 size 19 color "#CFC6E0"
            text FileSaveName(slot) xalign 1.0 yalign 0.5 size 19 color color


screen file_slots(title):

    use game_menu(title):

        $ pagina = str(FileCurrentPage())
        $ encabezado = __("PÁGINA") + " " + pagina
        if pagina == "auto":
            $ encabezado = __("GUARDADO AUTOMÁTICO")
        elif pagina == "quick":
            $ encabezado = __("GUARDADO RÁPIDO")

        fixed:
            xysize (1022, 960)

            text encabezado xpos 0 ypos 0 font gui.name_text_font size 30 kerning 4 color "#D9D2E6" substitute False

            vbox:
                ypos 92
                spacing 36

                for fila in range(3):
                    hbox:
                        spacing 20

                        for col_n in range(3):
                            $ slot = fila * 3 + col_n + 1
                            use slot_tarjeta(slot)

            hbox:
                xalign 0.5
                ypos 834
                spacing 12

                textbutton "<":
                    action FilePagePrevious()
                    yalign 0.5
                    text_size 34
                    text_idle_color "#BDB3D1"
                    text_hover_color "#D9D2E6"
                    text_insensitive_color "#FFFFFF33"

                key "save_page_prev" action FilePagePrevious()

                if config.has_autosave:
                    use punto_pagina(_("{#auto_page}A"), FilePage("auto"), 0)

                if config.has_quicksave:
                    use punto_pagina(_("{#quick_page}R"), FilePage("quick"), 1)

                for p in range(1, 10):
                    use punto_pagina(str(p), FilePage(p), p + 1)

                textbutton ">":
                    action FilePageNext()
                    yalign 0.5
                    text_size 34
                    text_idle_color "#BDB3D1"
                    text_hover_color "#D9D2E6"
                    text_insensitive_color "#FFFFFF33"

                key "save_page_next" action FilePageNext()

            if config.has_sync:
                if CurrentScreenName() == "save":
                    textbutton _("Subir Sync"):
                        xalign 0.5
                        ypos 912
                        action UploadSync()
                        text_idle_color "#BDB3D1"
                        text_hover_color "#D9D2E6"
                else:
                    textbutton _("Descargar Sync"):
                        xalign 0.5
                        ypos 912
                        action DownloadSync()
                        text_idle_color "#BDB3D1"
                        text_hover_color "#D9D2E6"


## --- OPCIONES ------------------------------------------------------------------

screen preferences():

    tag menu

    use game_menu(_("Opciones")):

        hbox:
            ypos 70
            spacing 70

            vbox:
                spacing 18
                xsize 440

                if renpy.variant("pc") or renpy.variant("web"):
                    text _("PANTALLA") style "etiqueta_opcion"
                    use cinta_boton(_("Ventana"), Preference("display", "window"), "ichika")
                    use cinta_boton(_("Pantalla completa"), Preference("display", "fullscreen"), "ichika")
                    null height 34

                text _("SALTAR") style "etiqueta_opcion"
                use cinta_boton(_("Texto no visto"), Preference("skip", "toggle"), "nino")
                use cinta_boton(_("Tras elecciones"), Preference("after choices", "toggle"), "nino")
                use cinta_boton(_("Transiciones"), InvertSelected(Preference("transitions", "toggle")), "nino")
                null height 34

                text _("SONIDO") style "etiqueta_opcion"
                hbox:
                    spacing 10
                    use cinta_boton(_("Silenciar todo"), Preference("all mute", "toggle"), "itsuki", 215, 58, 22)
                    
                    button:
                        xysize (215, 58)
                        action [Preference("music volume", AJUSTE_MUSICA), Preference("sound volume", AJUSTE_EFECTOS), Preference("text speed", AJUSTE_TEXTO), Preference("auto-forward time", AJUSTE_AUTOAVANCE), Preference("all mute", "disable"), Notify(_("Valores restablecidos"))]
                        hover_sound audio.sfx_hover
                        activate_sound audio.sfx_click

                        background Fixed(
                            Transform("ui/menu_cinta.png", xysize=(215, 58), fit="fill", matrixcolor=TintMatrix("#1B1026"), alpha=0.80),
                            Transform("ui/menu_cinta_borde.png", xysize=(215, 58), fit="fill", matrixcolor=TintMatrix("#FFFFFF")))

                        hover_background Fixed(
                            Transform("ui/menu_cinta.png", xysize=(215, 58), fit="fill", matrixcolor=TintMatrix("#E8E0F2")),
                            Transform("ui/menu_cinta_borde.png", xysize=(215, 58), fit="fill", matrixcolor=TintMatrix("#FFFFFF")))

                        text _("Restablecer"):
                            xalign 0.5
                            yalign 0.5
                            font gui.name_text_font
                            size 22
                            kerning 2
                            color "#F2EDF5"
                            hover_color "#2B1B3F"
                            
            vbox:
                spacing 74
                xsize 480

                use control_barra(_("MÚSICA"), Preference("music volume"), "miku")
                use control_barra(_("EFECTOS DE SONIDO"), Preference("sound volume"), "yotsuba")
                use control_barra(_("VELOCIDAD DEL TEXTO"), Preference("text speed"), "ichika")
                use control_barra(_("AUTOAVANCE"), Preference("auto-forward time"), "nino")

                ## Idioma: una sola cinta neutra con la bandera; abre el selector (09b, U17).
                $ idioma_en_uso = idioma_actual()
                vbox:
                    spacing 18
                    text _("IDIOMA") style "etiqueta_opcion"
                    fixed:
                        xysize (480, 58)
                        use cinta_boton(idioma_en_uso[0], Show("idioma_elegir", dissolve), "", 480, 58, 26)
                        add idioma_bandera(idioma_en_uso[1]) zoom 0.29 xpos 44 yalign 0.5


## --- HISTORIAL -----------------------------------------------------------------

screen history():

    tag menu

    predict False

    use game_menu(_("Historial"), scroll="viewport", yinitial=1.0, spacing=24):

        for h in _history_list:

            $ estilo = hist_estilo(h)
            $ tipo_h = estilo[0]
            $ placa_h = estilo[1]
            $ tinta_h = estilo[2]
            $ texto_h = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)

            $ fuente_h = gui.text_font
            $ tam_h = 28
            $ color_h = "#EDE7F6"
            if tipo_h == "pensamiento":
                $ fuente_h = gui.libreta_font
                $ tam_h = 30
                $ color_h = "#CBBDE6"
            elif tipo_h == "narrador":
                $ color_h = "#BDB3D1"

            vbox:
                spacing 8

                if h.who:
                    window:
                        style "hist_placa"
                        background Transform(Frame("ui/placa.png", 40, 0, 40, 0), matrixcolor=TintMatrix(placa_h))
                        text h.who font gui.name_text_font size 22 kerning 2 color tinta_h yalign 0.5 substitute False

                text texto_h font fuente_h size tam_h color color_h xsize 940 substitute False

        if not _history_list:
            text _("El historial está vacío.") size 28 color "#BDB3D1"


## --- ACERCA DE -----------------------------------------------------------------

screen about():

    tag menu

    use game_menu(_("Acerca de"), scroll="viewport", spacing=22):

        add "main_menu_logo" xalign 0.5

        text _("Versión [config.version!t]") xalign 0.5 size 22 color "#CFC6E0"

        ## Texto de créditos: fuente única en 16_creditos.rpy.
        use creditos_parrafos(CREDITOS_AVISO, 960, 24)
        use creditos_parrafos(CREDITOS_GRATIS, 960, 22, "#CFC6E0")
        null height 30
        use creditos_cuerpo(True, 960)
        null height 30

        text _("Hecho con {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only].\n\n[renpy.license!t]") xsize 960 size 20 color "#BDB3D1"


## --- CONFIRMACIONES (salir, sobrescribir, volver al menú…) ---------------------

screen confirm(message, yes_action, no_action):

    modal True
    zorder 200

    add Solid("#0B0712CC")

    fixed:
        xalign 0.5
        yalign 0.5
        xysize (1000, 380)

        add Transform(Frame("ui/opcion_neutra.png", 40, 40, 40, 40), matrixcolor=TintMatrix("#2B1B3F"))
        add Transform(Frame("ui/opcion_marco.png", 40, 40, 40, 40), matrixcolor=TintMatrix("#D9D2E6"))

        text _(message):
            xalign 0.5
            ypos 80
            xsize 860
            text_align 0.5
            font gui.name_text_font
            size 36
            color "#FFF8FC"

        hbox:
            xalign 0.5
            ypos 250
            spacing 40

            use cinta_boton(_("Sí"), yes_action, "itsuki", 360, 64, 30)
            use cinta_boton(_("No"), no_action, "miku", 360, 64, 30)

    key "game_menu" action no_action
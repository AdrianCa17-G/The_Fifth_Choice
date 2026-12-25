################################################################################
##  09b_idioma_y_guia.rpy — Selector de idioma, guía de botones y ocultar interfaz
##
##  U17 · IDIOMA. Un botón con la bandera del idioma actual (los dos menús principales)
##  y uno en Opciones abren idioma_elegir: una bandera por idioma; al pulsarla se cambia
##  y la ventana se cierra. La lista vive en IDIOMAS (09_menus_sistema.rpy).
##    · Los de IDIOMAS_EN_PRUEBA solo salen desde el SDK, con «SDK» debajo; en una
##      build no se ven. Si además no tienen carpeta en tl/, salen apagados.
##    · Para publicar uno: quitarlo de IDIOMAS_EN_PRUEBA y quitar su
##      build.classify("game/tl/<idioma>/**", None) de options.rpy.
##    · La primera vez que se abre el juego, idioma_primera lo pregunta antes del aviso de
##      fangame (label splashscreen, 16_creditos.rpy). Quien ya lo abrió no la ve.
##      Para verla: consola → $ persistent.aviso_visto = False
##      y $ persistent.idioma_preguntado = False; cerrar y abrir el juego.
##    · Banderas: ui/bandera_<clave>.png (generar_ui.py, función bandera).
##
##  U18 · OCULTAR. El ojo del menú rápido llama a HideInterface(), lo mismo que la tecla H
##  o el clic de la rueda: quita botones, texto y cintas hasta el toque siguiente. Las
##  primeras OCULTAR_PISTAS veces sale un aviso breve de cómo volver.
##
##  U19 · GUÍA. Sustituye a «Ayuda» (screens.rpy) y sale también en el celular: qué hace
##  cada icono, cada opción del menú y cómo guardar. En PC añade teclado, ratón y mando.
##  La pantalla se sigue llamando `help`: es la que busca Ren'Py.
##  La primera vez que se juega, una cinta bajo los iconos avisa de que existe.
##
##  PRUEBA — consola: $ guia_autocomprobar()
################################################################################

define IDIOMA_BANDERA = {
    None: "es",
    "english": "en",
    "french": "fr",
    "italian": "it",
    "japanese": "ja",
    "russian": "ru",
    "turkish": "tr",
}

define OCULTAR_PISTAS = 2
define GUIA_AVISO_DURA = 9.0

default persistent.ocultar_veces = 0
default persistent.guia_vista = False
default persistent.idioma_preguntado = False

## (icono de ui/ico_*.png, nombre, para qué sirve). El orden es el del menú rápido.
define GUIA_BOTONES = [
    ("atras", _("Atrás"), _("Vuelve a la línea anterior para releerla. Las decisiones que ya tomaste no cambian.")),
    ("historial", _("Historial"), _("Muestra lo último que se dijo, para leerlo con calma.")),
    ("auto", _("Auto"), _("El texto avanza solo. Púlsalo otra vez para apagarlo.")),
    ("saltar", _("Saltar"), _("Pasa rápido el texto que ya leíste. Se detiene en cada decisión.")),
    ("guardar", _("Guardar"), _("Guarda la partida cuando quieras. Elige un hueco y listo.")),
    ("ocultar", _("Ocultar"), _("Quita el texto y los botones para ver la imagen completa. Pulsa la pantalla para que vuelvan.")),
    ("menu", _("Menú"), _("Abre el menú: guardar, cargar, opciones y esta guía.")),
]

## (hermana, None = Raiha o "idioma"; nombre; para qué sirve)
define GUIA_MENUS = [
    ("nino", _("Continuar"), _("Sigue tu partida más reciente o te deja elegir otra.")),
    ("miku", _("Galería"), _("Las ilustraciones que ya viste, ordenadas por hermana.")),
    ("yotsuba", _("Finales"), _("Los finales que ya conseguiste. Puedes volver a verlos.")),
    ("itsuki", _("Opciones"), _("Volumen, velocidad del texto, pantalla e idioma.")),
    (None, _("Extras"), _("Repite los minijuegos, las animaciones y partes de la historia. Está en la columna de Opciones, desde el menú principal.")),
    ("idioma", _("Idioma"), _("La bandera cambia el idioma del juego. También está en Opciones.")),
]

define GUIA_GUARDAR = [
    (_("El juego guarda solo"), _("Al terminar cada parte importante verás el aviso «Punto de control guardado». No tienes que hacer nada.")),
    (_("Guardar cuando quieras"), _("Pulsa el icono de guardar y elige un hueco. Si ya tenía una partida, se reemplaza.")),
    (_("Seguir jugando otro día"), _("En el menú principal, pulsa «Continuar».")),
    (_("Volver a una partida anterior"), _("Abre el menú y elige «Cargar». Los puntos de control están en la página «A».")),
    (_("Borrar una partida"), _("Pulsa la × que tiene en la esquina.")),
]

init python:

    def idiomas_en_ventana():
        """Filas (nombre, carpeta, se_puede_elegir, en_prueba) de idioma_elegir. En una
        build, solo los terminados; desde el SDK, todos los de IDIOMAS."""
        listos = [i[1] for i in idiomas_disponibles()]
        filas = []
        for nombre, carpeta in IDIOMAS:
            if carpeta in listos or config.developer:
                filas.append((nombre, carpeta, carpeta in listos, carpeta in IDIOMAS_EN_PRUEBA))
        return filas

    def idioma_por_preguntar():
        """True solo la primera vez que se abre el juego y si hay algo que elegir."""
        if persistent.aviso_visto or persistent.idioma_preguntado:
            return False
        return len(idiomas_disponibles()) > 1

    def idioma_actual():
        """Fila de IDIOMAS del idioma en uso (el español si no está en la lista)."""
        for i in IDIOMAS:
            if i[1] == _preferences.language:
                return i
        return IDIOMAS[0]

    def idioma_bandera(carpeta):
        return "ui/bandera_" + IDIOMA_BANDERA[carpeta] + ".png"

    def idioma_icono(activo):
        """Icono de 68 × 68 como los demás (ui_icono), con la bandera en uso dentro."""
        color = "#FFFFFF"
        oscuro = "#2B1B3F"
        if activo:
            fondo = Transform("ui/ico_base.png", matrixcolor=TintMatrix(color))
        else:
            fondo = Transform("ui/ico_base.png", matrixcolor=TintMatrix(oscuro), alpha=0.82)
        borde = Transform("ui/ico_borde.png", matrixcolor=TintMatrix(color))
        dibujo = Transform(idioma_bandera(idioma_actual()[1]), zoom=0.255, align=(0.5, 0.5))
        return Fixed(fondo, borde, dibujo, xysize=(68, 68))

    def ocultar_pista_toca():
        """True las primeras veces que se oculta la interfaz; lleva la cuenta."""
        veces = persistent.ocultar_veces or 0
        if veces >= OCULTAR_PISTAS:
            return False
        persistent.ocultar_veces = veces + 1
        return True

    def guia_autocomprobar():
        """Consola: $ guia_autocomprobar()"""
        for nombre, carpeta in IDIOMAS:
            assert carpeta in IDIOMA_BANDERA, carpeta
            assert renpy.loadable(idioma_bandera(carpeta)), carpeta
        for icono, nombre, texto in GUIA_BOTONES:
            assert icono in ICONO_COLOR, icono
            assert renpy.loadable("ui/ico_" + icono + ".png"), icono
        publicos = [i for i in idiomas_en_ventana() if i[2] and not i[3]]
        assert ("Español", None, True, False) in publicos
        assert ("English", "english", True, False) in publicos
        renpy.notify("Guía e idiomas: bien")
        return True


################################################################################
##  U17 · IDIOMA
################################################################################

## Ventana del selector. album=True: papel y washi, sobre el menú del Cap. 2.
screen idioma_elegir(album=False):

    modal True
    zorder 150

    $ cerrar = Hide("idioma_elegir", dissolve)
    $ filas = idiomas_en_ventana()
    $ por_fila = min(4, len(filas))
    $ renglones = (len(filas) + por_fila - 1) // por_fila
    $ ancho = 280 * por_fila + 160
    if ancho < 820:
        $ ancho = 820
    $ alto = 250 * renglones + 290

    if album:
        add Solid("#1B1026B0") at cort_aparece(0.0, 0.3)
    else:
        add Solid("#0B0712CC")

    ## Fuera de la ventana, un toque la cierra.
    button:
        xysize (1920, 1080)
        background None
        action cerrar
        keyboard_focus False

    fixed:
        xysize (ancho, alto)
        align (0.5, 0.5)
        at cort_aparece(0.0, 0.2)

        ## Sin esto, un toque en el fondo de la ventana contaría como «fuera».
        button:
            xysize (ancho, alto)
            background None
            action NullAction()
            keyboard_focus False

        if album:
            add Frame("ui/album/polaroid.png", POLAROID_BORDE, POLAROID_BORDE, POLAROID_BORDE, POLAROID_BORDE + POLAROID_PIE)
            add Tile("ui/album/papel.png") pos (20, 20) xysize (ancho - 40, alto - 40)
            add "ui/album/washi_miku.png" zoom 0.7 anchor (0.5, 0.5) pos (150, 14) rotate -6
            add "ui/album/washi_yotsuba.png" zoom 0.7 anchor (0.5, 0.5) pos (ancho - 150, 14) rotate 5
            text _("Idioma") xalign 0.5 ypos 56 font gui.libreta_font size 56 color MENU2_TINTA
        else:
            add Transform(Frame("ui/opcion_neutra.png", 40, 40, 40, 40), matrixcolor=TintMatrix("#2B1B3F"))
            add Transform(Frame("ui/opcion_marco.png", 40, 40, 40, 40), matrixcolor=TintMatrix("#D9D2E6"))
            text _("IDIOMA") xalign 0.5 ypos 56 font gui.name_text_font size 44 kerning 6 color "#FFF8FC"

        fixed:
            xysize (ancho, 250 * renglones)
            ypos 150
            use idioma_banderas(filas, por_fila, renglones, album, Hide("idioma_elegir"), True)

        button:
            xalign 0.5
            ypos (alto - 116)
            xysize (300, 64)
            background None
            hover_sound audio.sfx_hover
            activate_sound audio.sfx_click
            action cerrar
            if album:
                text _("Cerrar"):
                    align (0.5, 0.5) font gui.libreta_font size 34
                    color "#3E2E24AA" hover_color MENU2_TINTA
            else:
                text _("Cerrar"):
                    align (0.5, 0.5) font gui.name_text_font size 28 kerning 2
                    color "#BDB3D1" hover_color "#FFFFFF"

    key "game_menu" action cerrar


## La primera vez que se abre el juego. Sin _(): aún no se sabe qué idioma lee, así que el
## título va en los dos que tienen el juego completo. Solo se sale eligiendo.
screen idioma_primera():

    $ filas = idiomas_en_ventana()
    $ por_fila = min(4, len(filas))
    $ renglones = (len(filas) + por_fila - 1) // por_fila

    add Solid(CORT_FONDO)
    use cred_flor_agua

    vbox:
        align (0.5, 0.46)
        spacing 44
        at cort_aparece(0.1, 0.5)

        vbox:
            xalign 0.5
            spacing 8
            text "Elige tu idioma" xalign 0.5 font gui.name_text_font size 48 kerning 4 color "#FFF8FC"
            text "Choose your language" xalign 0.5 font gui.name_text_font size 34 kerning 3 color "#CFC6E0"

        fixed:
            xalign 0.5
            xysize (1200, 250 * renglones)
            use idioma_banderas(filas, por_fila, renglones, False, Return(), False)

        vbox:
            xalign 0.5
            spacing 4
            text "Puedes cambiarlo cuando quieras en el menú principal." xalign 0.5 size 24 color "#BDB3D1"
            text "You can change it anytime from the main menu." xalign 0.5 size 24 color "#BDB3D1"

    ## Escape o el botón atrás de Android: sin menú detrás de esta pantalla.
    key "game_menu" action NullAction()


screen idioma_banderas(filas, por_fila, renglones, album, despues, marcar):
    vbox:
        xalign 0.5
        spacing 20

        for r in range(renglones):
            hbox:
                xalign 0.5
                spacing 20
                for nombre, carpeta, listo, prueba in filas[r * por_fila:(r + 1) * por_fila]:
                    use idioma_tarjeta(nombre, carpeta, listo, prueba, album, despues, marcar)


## Una bandera con el nombre del idioma en su propio idioma. Al pulsarla, el juego cambia en
## el acto y se ejecuta `despues` (cerrar). marcar=True: la del idioma en uso lleva marco.
screen idioma_tarjeta(nombre, carpeta, listo, prueba, album, despues, marcar):

    $ actual = (marcar and carpeta == idioma_actual()[1])
    $ color_marco = "#FFFFFF"
    $ color_texto = "#F2EDF5"
    $ fuente = gui.name_text_font
    if album:
        $ color_marco = "#E58AA6"
        $ color_texto = MENU2_TINTA
        $ fuente = gui.libreta_font
    $ velo = Transform(Frame("ui/opcion_marco.png", 40, 40, 40, 40), matrixcolor=TintMatrix(color_marco), alpha=0.45)
    $ marco = Transform(Frame("ui/opcion_marco.png", 40, 40, 40, 40), matrixcolor=TintMatrix(color_marco))
    $ alfa = 1.0
    if not listo:
        $ alfa = 0.35

    button:
        xysize (260, 230)
        padding (0, 0)
        background None
        hover_background velo
        selected_background marco
        selected_hover_background marco
        selected actual
        sensitive listo
        hover_sound audio.sfx_hover
        activate_sound audio.sfx_click
        action [Language(carpeta), despues]
        alt nombre

        add idioma_bandera(carpeta) xalign 0.5 ypos 26 alpha alfa
        text nombre:
            xalign 0.5
            ypos 158
            font fuente
            size 32
            color color_texto
        if prueba:
            text "SDK" xalign 0.5 ypos 198 size 16 kerning 3 color color_texto


################################################################################
##  U18 · OCULTAR LA INTERFAZ
################################################################################

## Ren'Py llama a este label antes de ocultar, también con H y con la rueda. Devolver
## False deja que siga como siempre.
label hide_windows:
    if ocultar_pista_toca():
        show screen ocultar_pista
    return False


screen ocultar_pista():
    zorder 100
    frame:
        align (0.5, 0.94)
        padding (44, 16, 44, 18)
        background Transform(Frame("ui/opcion_neutra.png", 40, 40, 40, 40), matrixcolor=TintMatrix("#2B1B3F"), alpha=0.85)
        at ocultar_pista_anim
        text _("Pulsa la pantalla para que todo vuelva") font gui.name_text_font size 30 color "#FFF8FC"


transform ocultar_pista_anim:
    alpha 0.0
    ease 0.25 alpha 1.0
    pause 2.0
    ease 0.5 alpha 0.0


################################################################################
##  U19 · GUÍA
################################################################################

## Cinta bajo el menú rápido, solo la primera vez que se juega (la llama quick_menu).
screen guia_aviso():

    button:
        xalign 1.0
        xoffset -36
        ypos int(20 + 68 * gui.quick_zoom + 18)
        padding (34, 12, 34, 14)
        background Transform(Frame("ui/opcion_neutra.png", 40, 40, 40, 40), matrixcolor=TintMatrix("#2B1B3F"), alpha=0.92)
        hover_background Transform(Frame("ui/opcion_neutra.png", 40, 40, 40, 40), matrixcolor=TintMatrix("#4A3568"))
        hover_sound audio.sfx_hover
        activate_sound audio.sfx_click
        action [SetField(persistent, "guia_vista", True), ShowMenu("help")]
        text _("¿Para qué sirve cada botón? Mira la guía") font gui.name_text_font size int(24 * gui.quick_zoom) color "#FFF8FC"

    timer GUIA_AVISO_DURA action SetField(persistent, "guia_vista", True)


screen help():

    tag menu

    default hoja = "botones"
    default device = "keyboard"

    on "show" action SetField(persistent, "guia_vista", True)

    use game_menu(_("Guía")):

        hbox:
            ypos 4
            spacing 10
            use guia_pestana(_("Botones"), "botones", "ichika", hoja)
            use guia_pestana(_("Menús"), "menus", "nino", hoja)
            use guia_pestana(_("Guardar"), "guardar", "yotsuba", hoja)
            if renpy.variant("pc"):
                use guia_pestana(_("Controles"), "controles", "miku", hoja)

        fixed:
            ypos 96
            xysize (1000, 860)

            if hoja == "botones":
                vbox:
                    spacing 22
                    for icono, nombre, texto in GUIA_BOTONES:
                        use guia_fila(ui_icono(icono, False), ICONO_COLOR[icono], nombre, texto)

            elif hoja == "menus":
                vbox:
                    spacing 26
                    for clave, nombre, texto in GUIA_MENUS:
                        if clave == "idioma":
                            use guia_fila(idioma_icono(False), "#FFFFFF", nombre, texto)
                        elif clave is None:
                            use guia_fila(guia_motivo("flor", EXTRA_COLOR["raiha"]), EXTRA_COLOR["raiha"], nombre, texto)
                        else:
                            use guia_fila(guia_motivo(clave, PETALO_COLOR[clave]), PETALO_COLOR[clave], nombre, texto)

            elif hoja == "guardar":
                vbox:
                    spacing 34
                    for n, fila in enumerate(GUIA_GUARDAR):
                        $ color = PETALO_COLOR[PETALO_ORDEN[n]]
                        use guia_fila(guia_motivo("flor", color), color, fila[0], fila[1])

            else:
                vbox:
                    spacing 20
                    style_prefix "help"
                    hbox:
                        spacing 10
                        use cinta_boton(_("Teclado"), SetScreenVariable("device", "keyboard"), "", 215, 52, 22)
                        use cinta_boton(_("Ratón"), SetScreenVariable("device", "mouse"), "", 215, 52, 22)
                        if GamepadExists():
                            use cinta_boton(_("Mando"), SetScreenVariable("device", "gamepad"), "", 215, 52, 22)
                    vbox:
                        spacing 21
                        if device == "keyboard":
                            use keyboard_help
                        elif device == "mouse":
                            use mouse_help
                        else:
                            use gamepad_help


screen guia_pestana(texto, clave, hermana, hoja):

    ## `selected` propio: cinta_boton lo saca de la acción, y aquí la variable es de help.
    use cinta_boton(texto, SetScreenVariable("hoja", clave), hermana, 235, 60, 24)


## Una fila: icono, nombre en su color y para qué sirve.
screen guia_fila(icono, color, nombre, texto):
    hbox:
        spacing 30
        add icono yalign 0.5
        vbox:
            yalign 0.5
            spacing 2
            text nombre font gui.name_text_font size 30 kerning 2 color color
            text texto size 25 color "#EDE7F6" xsize 880


init python:
    def guia_motivo(clave, color):
        """El motivo de una hermana (o la flor) dentro del cuadro de los iconos."""
        return Fixed(
            Transform("ui/ico_base.png", matrixcolor=TintMatrix("#2B1B3F"), alpha=0.82),
            Transform("ui/ico_borde.png", matrixcolor=TintMatrix(color)),
            Transform("ui/hud_icono_" + clave + ".png", matrixcolor=TintMatrix(color), align=(0.5, 0.5)),
            xysize=(68, 68))

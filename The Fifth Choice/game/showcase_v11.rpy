################################################################################
##  SHOWCASE · MINIACTUALIZACIÓN v1.1 (inglés + arreglos)  ·  unos 37 s
##  Solo para grabar pantalla. La voz y la música se añaden en la edición.
##
##  CÓMO LANZARLO (en una partida de prueba, NO en tu partida buena):
##      1. Comenzar partida nueva y, en el primer diálogo, Shift+O (consola).
##      2. Escribir:   jump showcase_v11
##
##  EL RATÓN SE MUEVE SOLO. Tú solo grabas y no tocas el ratón.
##  Inicia y detén la grabación con el atajo de teclado (no con el ratón),
##  para que el juego conserve el foco. En OBS activa «Capturar cursor».
##
##  QUÉ HACE, EN ORDEN
##      1. Opciones: el puntero va al selector de idioma y pasa de ES a EN.
##      2. CG de Miku del prólogo con su línea ya en inglés.
##      3. Mapa del hub: el puntero recorre las cinco bandas y elige Itsuki.
##      4. Aula + tarjetas de decisión: el puntero las recorre y elige una.
##      5. Sprites nuevos de Yotsuba e Isanari.
##      6. Entrada animada del minijuego de Itsuki.
##      7. Devuelve el juego al español y vuelve al MENÚ PRINCIPAL.
##         Sigue grabando 4 s más: ese es el plano del logo nuevo, y en la
##         edición lo mueves al principio del video.
##
##  ANTES DE GRABAR, PRUEBA ESTO UNA VEZ (cada uno con jump desde la consola):
##      jump showcase_v11_prueba_raton        el puntero va al centro y a las
##                                            cuatro esquinas
##      jump showcase_v11_calibrar_opciones   Opciones con las coordenadas del
##                                            ratón a la vista (para el selector)
##      jump showcase_v11_calibrar_cartas     las tarjetas con coordenadas
##
##  SI ALGO NO CUADRA:
##      El puntero no llega a las esquinas ......  $ sc11_raton_fisico = True
##      El clic automático no responde ..........  $ sc11_raton_clic = False
##      (y haces tú el clic en el mapa y en la tarjeta)
##
##  TIEMPOS: si algo llega antes o después de lo que debe, cambia SOLO los
##  valores de los bloques «define SC11_...» de aquí abajo.
##
##  NOTA: este archivo es solo de grabación. Bórralo o déjalo fuera antes de
##  compilar una versión para jugadores. Usa el prefijo sc11_ para no chocar
##  con showcase_encuesta.rpy ni con ningún otro showcase que ya tengas.
################################################################################


################################################################################
##  AJUSTES
################################################################################

image bg_sc11_lila = Solid("#2B1B3F")

default sc11_raton_fisico = False
default sc11_raton_clic = True

## --- Opciones: dónde está el selector de idioma (calíbralo con
##     showcase_v11_calibrar_opciones). Solo se usa para mover el puntero:
##     el cambio de idioma lo hace el código, así que un error de posición
##     nunca hace clic en otro botón.
define SC11_OPC_X = 1140
define SC11_OPC_Y = 600

## --- Tarjetas de decisión: centros de las tres tarjetas (calíbralos con
##     showcase_v11_calibrar_cartas).
define SC11_CARTAS_X = [400, 960, 1520]
define SC11_CARTAS_Y = 667

## --- Opciones con el aspecto del menú principal (fondo del menú y sin
##     Guardar/Historial). Si se ve raro en tu proyecto, ponlo en False.
define SC11_OPCIONES_COMO_MENU_PRINCIPAL = True

## --- Tiempos (segundos) ---
define SC11_OPC_MOVER    = 0.5    ## empieza a mover el puntero hacia el selector
define SC11_OPC_CAMBIO   = 1.5    ## cambia a inglés
define SC11_OPC_SALIR    = 3.6    ## cierra Opciones (2 s con todo en inglés)
define SC11_LINEA_MIKU   = 3.4    ## pasa la línea de Miku (si no da tiempo a leerla, sube)
define SC11_MAPA_INICIO  = 1.0    ## el puntero empieza a recorrer el mapa
define SC11_MAPA_PASO    = 0.4    ## segundos entre una banda y la siguiente
define SC11_AULA_PAUSA   = 1.0    ## aula con la cinta ENCUENTRO antes de las tarjetas
define SC11_YOTSUBA_T    = 2.8    ## Yotsuba nueva en pantalla
define SC11_ISANARI_1_T  = 1.4    ## Isanari neutral
define SC11_ISANARI_2_T  = 1.4    ## Isanari sonriendo
define SC11_MJ_MARCO_T   = 2.0    ## marco del minijuego tras la animación de entrada


################################################################################
##  PILOTO AUTOMÁTICO DEL RATÓN
################################################################################

init python:

    def sc11_mover(x, y, dur):
        """Mueve el puntero (coordenadas virtuales 1920x1080)."""
        if store.sc11_raton_fisico:
            ancho, alto = renpy.get_physical_size()
            x = x * ancho / float(config.screen_width)
            y = y * alto / float(config.screen_height)
        renpy.set_mouse_pos(int(x), int(y), dur)

    def sc11_clic():
        """Pulsa lo que esté bajo el puntero."""
        if store.sc11_raton_clic:
            renpy.queue_event("button_select")

    def sc11_avanzar():
        """Pasa la línea de diálogo en pantalla."""
        renpy.queue_event("dismiss")

    def sc11_idioma(codigo):
        """Cambia el idioma igual que el selector de Opciones. None = español."""
        renpy.run(Language(codigo))

    def sc11_ejecutar(accion, args):
        if accion == "mover":
            sc11_mover(args[0], args[1], args[2])
        elif accion == "clic":
            sc11_clic()
        elif accion == "avanzar":
            sc11_avanzar()
        elif accion == "idioma":
            sc11_idioma(args[0])
        elif accion == "volver":
            renpy.end_interaction(True)


## Cada paso es (segundos desde que se muestra la pantalla, acción, argumentos).
## No dibuja nada: solo dispara los temporizadores.
screen sc11_piloto(pasos):

    zorder 200

    for p in pasos:
        timer p[0] action Function(sc11_ejecutar, p[1], p[2])


## Coordenadas del ratón en vivo, para calibrar. Solo en los labels de prueba.
screen sc11_coordenadas():

    zorder 300

    timer 0.1 repeat True action Function(renpy.restart_interaction)

    $ sc11_mx, sc11_my = renpy.get_mouse_pos()

    frame:
        xpos 20
        ypos 20
        padding (18, 10, 18, 10)
        background Solid("#000000C0")

        text ("x = " + str(int(sc11_mx)) + "     y = " + str(int(sc11_my))):
            size 44
            color "#FFFFFF"


################################################################################
##  PRUEBAS Y CALIBRACIÓN
################################################################################

label showcase_v11_prueba_raton:

    $ quick_menu = False
    scene bg_negro
    show screen sc11_coordenadas

    python:
        sc11_pasos = [
            (0.5, "mover", (960, 540, 0.8)),
            (2.0, "mover", (40, 40, 1.0)),
            (3.5, "mover", (1880, 40, 1.0)),
            (5.0, "mover", (1880, 1040, 1.0)),
            (6.5, "mover", (40, 1040, 1.0)),
        ]

    show screen sc11_piloto(sc11_pasos)
    pause 8.0
    hide screen sc11_piloto
    hide screen sc11_coordenadas

    $ quick_menu = True
    return


label showcase_v11_calibrar_opciones:

    ## Mueve tú el ratón sobre el selector de idioma y apunta x e y.
    ## Cierra con «Volver».
    $ quick_menu = False
    show screen sc11_coordenadas
    $ main_menu = SC11_OPCIONES_COMO_MENU_PRINCIPAL
    call screen preferences
    $ main_menu = False
    hide screen sc11_coordenadas

    $ quick_menu = True
    return


label showcase_v11_calibrar_cartas:

    ## Pasa el ratón por el centro de cada tarjeta y apunta x e y.
    ## Elige cualquiera para terminar.
    $ quick_menu = False
    scene bg_aula_tarde
    show itsuki neutral at pj(0.5)
    show screen sc11_coordenadas

    $ decision_peso("itsuki", _("¿Qué le dirás a Itsuki?"), _("Tres intentos, el mismo error. No te va a pedir ayuda."))

    menu:

        "Señalarle dónde mirar. Solo eso.":
            pass

        "¿Quieres que lo revisemos desde el principio?":
            pass

        "Quitarle el cuaderno y resolverlo. Le ahorro la tarde.":
            pass

    hide screen sc11_coordenadas
    $ quick_menu = True
    return


################################################################################
##  SHOWCASE · jump showcase_v11
################################################################################

label showcase_v11:

    ## --- Preparación ---------------------------------------------------------
    $ hub_visitadas = []
    $ tiempo_restante = "casi cuatro semanas"
    $ quick_menu = False
    $ ui_escena("normal")
    window hide
    stop music
    stop ambiente
    $ sc11_idioma(None)
    $ sc11_mover(960, 540, 0.0)

    scene bg_negro
    with fade
    pause 0.2

    ## --- 1 · OPCIONES: ES -> EN (unos 4 s) ---------------------------------
    ## El puntero se acerca al selector, el texto cambia a inglés y se queda
    ## un momento para que se lea «Options».
    python:
        sc11_pasos = [
            (SC11_OPC_MOVER, "mover", (SC11_OPC_X, SC11_OPC_Y, 1.2)),
            (SC11_OPC_CAMBIO, "idioma", ("english",)),
            (SC11_OPC_SALIR, "volver", ()),
        ]

    show screen sc11_piloto(sc11_pasos)
    $ main_menu = SC11_OPCIONES_COMO_MENU_PRINCIPAL
    call screen preferences
    $ main_menu = False
    hide screen sc11_piloto

    ## --- 2 · CG DEL PRÓLOGO CON SU LÍNEA EN INGLÉS (unos 5 s) ------------------
    ## La línea es la real del prólogo; el idioma ya está en inglés.
    scene cg_miku_sofa
    with dissolve

    $ sc11_pasos = [(SC11_LINEA_MIKU, "avanzar", ())]
    show screen sc11_piloto(sc11_pasos)

    $ miku(_("Las batallas las gana quien mueve el arroz. No quien mueve la espada."))

    hide screen sc11_piloto
    window hide

    ## --- 3 · MAPA DEL HUB (unos 6 s) ----------------------------------------
    ## El puntero recorre las cinco bandas de izquierda a derecha y elige la
    ## última (Itsuki). Las posiciones salen de hub_slot_cx, la misma función
    ## que usa la pantalla mapa_hub.
    scene bg_negro
    with fade
    pause 0.2

    python:
        sc11_pasos = []
        sc11_t = SC11_MAPA_INICIO
        for sc11_i in range(HUB_N):
            sc11_pasos.append((sc11_t, "mover", (hub_slot_cx(sc11_i), HUB_H / 2.0, SC11_MAPA_PASO - 0.05)))
            sc11_t = sc11_t + SC11_MAPA_PASO
        sc11_pasos.append((sc11_t + 0.1, "clic", ()))

    show screen sc11_piloto(sc11_pasos)
    call screen mapa_hub(1)
    hide screen sc11_piloto

    ## --- 4 · AULA + DECISIÓN (unos 8 s) ---------------------------------------
    ## Cinta ENCUENTRO, y luego las tarjetas: el puntero pasa por las tres,
    ## vuelve a la del centro y la elige. Es el texto real del evento.
    $ ui_escena("hub", "itsuki", HUB_LUGAR["itsuki"])
    $ quick_menu = True
    scene bg_aula_tarde
    with fade
    show itsuki neutral at pj(0.5)
    with dissolve
    pause SC11_AULA_PAUSA

    $ quick_menu = False
    $ decision_peso("itsuki", _("¿Qué le dirás a Itsuki?"), _("Tres intentos, el mismo error. No te va a pedir ayuda."))

    python:
        sc11_pasos = [
            (1.4, "mover", (SC11_CARTAS_X[0], SC11_CARTAS_Y, 0.45)),
            (2.0, "mover", (SC11_CARTAS_X[1], SC11_CARTAS_Y, 0.45)),
            (2.6, "mover", (SC11_CARTAS_X[2], SC11_CARTAS_Y, 0.45)),
            (3.3, "mover", (SC11_CARTAS_X[1], SC11_CARTAS_Y, 0.5)),
            (4.0, "clic", ()),
        ]

    show screen sc11_piloto(sc11_pasos)

    menu:

        "Señalarle dónde mirar. Solo eso.":
            pass

        "¿Quieres que lo revisemos desde el principio?":
            pass

        "Quitarle el cuaderno y resolverlo. Le ahorro la tarde.":
            pass

    hide screen sc11_piloto
    window hide
    $ ui_escena("normal")

    ## --- 5 · SPRITES NUEVOS: YOTSUBA E ISANARI (unos 5 s) ----------------------
    ## Sobre un fondo liso del color de la interfaz, para no inventar un lugar.
    scene bg_sc11_lila
    with fade

    show yotsuba sonriendo at pj(0.5)
    with dissolve
    pause SC11_YOTSUBA_T

    hide yotsuba
    show isanari neutral at pj(0.5)
    with dissolve
    pause SC11_ISANARI_1_T

    show isanari sonriendo at pj(0.5)
    with dissolve
    pause SC11_ISANARI_2_T

    hide isanari

    ## --- 6 · MINIJUEGO DE ITSUKI: entrada animada (unos 4 s) --------------------
    ## Solo la animación de entrada y el marco quieto, como en tu showcase del
    ## lanzamiento. Si tu proyecto no tiene esa animación, se salta.
    ## (La jugabilidad real se graba aparte, ver las notas.)
    if renpy.has_label("mj_transicion") and renpy.has_screen("mj_transicion_prueba_marco"):

        scene bg_aula_tarde
        with Dissolve(0.4)

        call mj_transicion("entrada", "itsuki", MJ_REGISTRO[E6_MJ_JUEGO["itsuki"]]["titulo"])

        show screen mj_transicion_prueba_marco("itsuki", "neutral")
        pause SC11_MJ_MARCO_T
        hide screen mj_transicion_prueba_marco

        stop cortinilla fadeout 0.5

    ## --- 7 · VUELTA AL MENÚ PRINCIPAL ------------------------------------------
    ## Deja el idioma en español, como estaba, y reinicia hasta el menú.
    ## Sigue grabando unos 4 s: es el plano del logo nuevo.
    scene bg_negro
    with fade
    pause 0.2

    $ sc11_idioma(None)
    $ main_menu = False
    $ quick_menu = True
    $ ui_escena("normal")
    $ renpy.full_restart()

translate english strings:

    old "Las batallas las gana quien mueve el arroz. No quien mueve la espada."
    new "Battles are won by whoever moves the rice. Not whoever moves the sword."

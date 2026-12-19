################################################################################
##  SHOWCASE · DEVLOG 2 (reel, R03)  ·  35 s
##  Solo para grabar pantalla. La voz y la música se añaden en la edición.
##
##  CÓMO LANZARLO (en una partida de prueba, NO en tu partida buena):
##      1. Comenzar partida nueva y, en el primer diálogo, Shift+O (consola).
##      2. Escribir:   jump showcase_devlog2
##
##  EL RATÓN SE MUEVE SOLO (se esconde en una esquina). No lo toques.
##  Empieza con un segundo en negro (carga de imágenes); los 35 s cuentan desde
##  el obturador del primer plano. Al acabar: 1 s en negro y vuelve al menú principal.
##
##  QUÉ HACE
##       0,0 -  3,0   obturador: las cinco con su ropa de calle
##       3,0 - 12,0   primeros planos (1,8 s cada una, con zoom lento)
##      12,0 - 13,0   página (transición)
##      13,0 - 21,0   «Hora de decidir» del álbum, con textos de relleno
##      21,0 - 22,0   obturador (transición)
##      22,0 - 27,0   CG cg_yotsuba_entradas con zoom lento
##      27,0 - 28,0   corte a la azotea
##      28,0 - 35,0   «Gratis en itch.io · Discord» (ES arriba, EN abajo)
##
##  Todo se dibuja con pantallas y no con scene/show: scene/show apuntan la
##  imagen en persistent y te desbloquearían los CG en la Galería.
##
##  Solo de grabación: options.rpy lo deja fuera del build.
################################################################################


################################################################################
##  TIEMPOS (segundos desde el primer fotograma; cambia SOLO estos)
################################################################################

define SD2_FIN_FILA      = 3.0
define SD2_FIN_PLANOS    = 12.0    ## 3 - 12, a partes iguales entre los primeros planos
define SD2_DECISION      = 13.0    ## la página empieza en SD2_FIN_PLANOS
define SD2_FIN_DECISION  = 21.0
define SD2_FIN_CG        = 27.0    ## el obturador empieza en SD2_FIN_DECISION
define SD2_TEXTO         = 28.0    ## el corte a la azotea es en SD2_FIN_CG
define SD2_FIN           = 35.0

define SD2_ZOOM_PLANO    = 0.12    ## zoom extra que gana cada primer plano
define SD2_ZOOM_CG       = 0.08

define SD2_ENTRADA       = 1.0     ## negro antes de empezar (carga de imágenes)
define SD2_COLA          = 1.0     ## negro al final, antes del menú principal


################################################################################
##  PLANOS
################################################################################

## De izquierda a derecha. (sprite, corrimiento en x para centrar la cara)
define SD2_PLANOS = [
    ("ichika c2_sonriendo", 0),
    ("nino c2_sonriendo", 0),
    ("miku c2_sonriendo", 0),
    ("yotsuba c2_sonriendo", 0),
    ("itsuki c2_sonriendo", 0),
]

## Posición de cada una en la fila (mismo orden que SD2_PLANOS).
define SD2_XS = [0.10, 0.30, 0.50, 0.70, 0.90]

## El hub del Cap. 2 es el mapa de corcho (prohibido en este guion): el sitio
## donde se reúnen las cinco en casa es el departamento.
define SD2_FONDO_FILA   = "bg_departamento"
define SD2_FONDO_DECISION = "bg_azotea_tarde"
define SD2_CG           = "cg_yotsuba_entradas"
define SD2_FONDO_FINAL  = "bg_azotea_tarde"


init python:
    import time

    def sd2_hasta(t):
        """Espera hasta el segundo t del video: las transiciones y las cargas no
        corren el reloj."""
        resta = store.sd2_t0 + t - time.time()
        if resta > 0:
            renpy.pause(resta, hard=True)

    def sd2_poner(pantalla, *args):
        """Cambia de plano. Cada uno con etiqueta nueva, para que su ATL empiece
        de cero."""
        renpy.hide_screen("sd2_%d" % store.sd2_n)
        store.sd2_n += 1
        renpy.show_screen(pantalla, *args, _tag="sd2_%d" % store.sd2_n)

    def sd2_decision(saltando=False):
        """La pantalla de decisión con textos de relleno (sin _(): no van a
        traducción). Sin decision_peso(): apunta la animación en persistent.
        saltando=True la dibuja ya quieta y muda."""
        store.decision_hermana = "yotsuba"
        store.decision_titulo = "· · ·"
        store.decision_motivo = "· · ·"
        store.decision_pistas = ["calida", "tibia", "fria"]
        store.decision_orden = [0, 1, 2]
        store.decision_saltando = saltando
        renpy.show_screen("choice_peso", [DecItemPrueba("· · ·") for i in range(3)])


screen sd2_negro():
    add "#000000"


screen sd2_telon():
    zorder 300
    add "#000000"


screen sd2_fila():
    add SD2_FONDO_FILA
    for i in range(len(SD2_PLANOS)):
        add SD2_PLANOS[i][0] at pj(SD2_XS[i])


## Los ojos de los sprites c2_ quedan a unos 730 px del borde de abajo.
transform sd2_cara_zoom(dx):
    xanchor 0.5
    yanchor 1.0
    xpos (960 + dx)
    ypos 1867
    zoom 1.9
    linear 1.8 zoom (1.9 + SD2_ZOOM_PLANO)

transform sd2_desenfoque:
    align (0.5, 0.5)
    zoom 1.06
    blur 7.0

screen sd2_cara(sprite, dx):
    add SD2_FONDO_FILA at sd2_desenfoque
    add sprite at sd2_cara_zoom(dx)


transform sd2_zoom_lento:
    align (0.5, 0.5)
    zoom 1.0
    linear 6.0 zoom (1.0 + SD2_ZOOM_CG)

screen sd2_cg(img):
    add img at sd2_zoom_lento


screen sd2_fondo(img):
    add img


transform sd2_aparece:
    alpha 0.0
    linear 0.4 alpha 1.0

## Texto plano, sin _(): no entra en las traducciones.
screen sd2_cierre(img):
    add img
    vbox:
        at sd2_aparece
        xalign 0.5
        yalign 0.5
        spacing 24
        text "Gratis en itch.io · Discord" xalign 0.5 size 84 color "#ffffff" outlines [(5, "#000000b0", 0, 0)]
        text "Free on itch.io · Discord" xalign 0.5 size 60 color "#ffffffe0" outlines [(4, "#000000b0", 0, 0)]


################################################################################
##  SHOWCASE · jump showcase_devlog2
################################################################################

label showcase_devlog2:

    ## --- Preparación ---------------------------------------------------------
    $ sd2_estilo_previo = ui_estilo
    $ sd2_visitadas_previas = hub_visitadas_cap2
    $ ui_estilo = "album"
    $ hub_visitadas_cap2 = []
    $ quick_menu = False
    $ ui_escena("normal")
    window hide
    stop music
    stop ambiente
    stop cortinilla
    stop sound
    hide screen lugar_aviso
    scene

    show screen sd2_telon
    $ sd2_n = 0
    $ renpy.set_mouse_pos(1919, 1079, 0.0)

    python:
        renpy.start_predict(SD2_FONDO_FILA, SD2_FONDO_DECISION, SD2_FONDO_FINAL, SD2_CG, "ui/album/visor.png")
        for sd2_plano in SD2_PLANOS:
            renpy.start_predict(sd2_plano[0])

    ## Todo se dibuja una vez, tapado: sin esto sale 0,4 - 0,7 s tarde.
    $ sd2_poner("sd2_fila")
    $ sd2_decision(saltando=True)
    $ renpy.pause(SD2_ENTRADA, hard=True)
    hide screen choice_peso

    ## --- 1 · LAS CINCO (0 - 3) -------------------------------------------------
    $ sd2_t0 = time.time()
    hide screen sd2_telon
    with obturador
    $ sd2_hasta(SD2_FIN_FILA)

    ## --- 2 · PRIMEROS PLANOS (3 - 12) ------------------------------------------
    $ sd2_k = 0
    while sd2_k < len(SD2_PLANOS):
        $ sd2_poner("sd2_cara", *SD2_PLANOS[sd2_k])
        $ sd2_k += 1
        $ sd2_hasta(SD2_FIN_FILA + (SD2_FIN_PLANOS - SD2_FIN_FILA) * sd2_k / len(SD2_PLANOS))

    ## --- 3 · PÁGINA + «HORA DE DECIDIR» (12 - 21) ------------------------------
    $ sd2_poner("sd2_fondo", SD2_FONDO_DECISION)
    with pagina
    $ sd2_hasta(SD2_DECISION)

    ## No se elige nada: las tarjetas no hacen nada.
    $ sd2_decision()
    $ sd2_hasta(SD2_FIN_DECISION)

    ## --- 4 · CG DE LA CITA (21 - 27) -------------------------------------------
    hide screen choice_peso
    $ sd2_poner("sd2_cg", SD2_CG)
    with obturador
    $ sd2_hasta(SD2_FIN_CG)

    ## --- 5 · CIERRE (27 - 35) --------------------------------------------------
    $ sd2_poner("sd2_fondo", SD2_FONDO_FINAL)
    $ sd2_hasta(SD2_TEXTO)
    $ sd2_poner("sd2_cierre", SD2_FONDO_FINAL)
    $ sd2_hasta(SD2_FIN)

    ## --- Cierre ----------------------------------------------------------------
    $ sd2_poner("sd2_negro")
    $ decision_hermana = None
    $ ui_estilo = sd2_estilo_previo
    $ hub_visitadas_cap2 = sd2_visitadas_previas
    $ renpy.pause(SD2_COLA, hard=True)
    $ quick_menu = True
    $ renpy.full_restart()

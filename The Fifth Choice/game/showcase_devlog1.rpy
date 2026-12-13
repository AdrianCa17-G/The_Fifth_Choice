################################################################################
##  SHOWCASE · DEVLOG 1 (reel), Parte 1  ·  17 s
##  Solo para grabar pantalla. La voz y la música se añaden en la edición.
##
##  CÓMO LANZARLO (en una partida de prueba, NO en tu partida buena):
##      1. Comenzar partida nueva y, en el primer diálogo, Shift+O (consola).
##      2. Escribir:   jump showcase_devlog1
##
##  EL RATÓN SE MUEVE SOLO. No lo toques. En OBS activa «Capturar cursor».
##  Empieza con un segundo y pico en negro; los 17 s cuentan desde el primer plano
##  de las tres. Al acabar: 1 s en negro y vuelve al menú principal.
##
##  QUÉ HACE
##      0,0 -  3,0   Yotsuba, Ichika y Miku en la entrada del instituto
##      3,0 -  5,0   mapa del hub del Cap. 2: el puntero recorre las bandas
##      5,0 -  9,0   primeros planos de Yotsuba, Ichika y Miku
##      9,0 - 13,0   obturador y cuatro CG del acuario
##     13,0 - 17,0   página y «Hora de decidir» del álbum, con textos de relleno
##
##  Todo se dibuja con pantallas y no con scene/show: scene/show apuntan la
##  imagen en persistent y te desbloquearían los CG en la Galería.
##
##  Solo de grabación: options.rpy lo deja fuera del build.
################################################################################


################################################################################
##  TIEMPOS (segundos desde el primer fotograma; cambia SOLO estos)
################################################################################

define SD1_FIN_TRIO      = 3.0
define SD1_FIN_MAPA      = 5.0
define SD1_FIN_PLANOS    = 9.0     ## se reparte a partes iguales entre los primeros planos
define SD1_CG            = 1.0     ## cada CG; el primero incluye el obturador
define SD1_DECISION      = 13.75   ## justo tras la página (empieza al acabar los CG)
define SD1_FIN           = 17.0

define SD1_PUNTERO_INICIO = 0.2    ## desde que se abre el mapa
define SD1_PUNTERO_PASO   = 0.32   ## entre una banda y la siguiente

define SD1_ENTRADA       = 1.0     ## negro antes de empezar (carga de imágenes)
define SD1_COLA          = 1.0     ## negro al final, antes del menú principal


################################################################################
##  PLANOS
################################################################################

## (sprite, fondo, corrimiento en x para centrar la cara)
define SD1_PLANOS = [
    ("yotsuba c2_sonriendo", "ph_bg_pista", -55),
    ("ichika c2_sonriendo", "ph_bg_ensayo", 0),
    ("miku c2_sonrojada", "ph_bg_biblioteca", 25),
]

## Sin cg_miku_acuario: el devlog 1 se grabó antes de rehacerlo (A18c, 13/12).
define SD1_CGS = ["cg_yotsuba_acuario", "cg_ichika_acuario", "cg_nino_acuario", "cg_itsuki_acuario"]

define SD1_FONDO_FINAL = "bg_azotea_tarde"


init python:
    import time

    def sd1_hasta(t):
        """Espera hasta el segundo t del video: las transiciones y las cargas no
        corren el reloj."""
        resta = store.sd1_t0 + t - time.time()
        if resta > 0:
            renpy.pause(resta, hard=True)

    def sd1_poner(pantalla, *args):
        """Cambia de plano. Cada uno con etiqueta nueva, para que su ATL empiece
        de cero."""
        renpy.hide_screen("sd1_%d" % store.sd1_n)
        store.sd1_n += 1
        renpy.show_screen(pantalla, *args, _tag="sd1_%d" % store.sd1_n)

    def sd1_decision(saltando=False):
        """La pantalla de decisión con textos de relleno (sin _(): no van a
        traducción). Sin decision_peso(): apunta la animación en persistent.
        saltando=True la dibuja ya quieta y muda."""
        store.decision_hermana = "yotsuba"
        store.decision_titulo = "¿Qué le dirás?"
        store.decision_motivo = "· · ·"
        store.decision_pistas = ["calida", "tibia", "fria"]
        store.decision_orden = [0, 1, 2]
        store.decision_saltando = saltando
        renpy.show_screen("choice_peso", [DecItemPrueba("· · ·") for i in range(3)])

    def sd1_mover(x, y, dur):
        """Mueve el puntero (coordenadas virtuales 1920x1080)."""
        renpy.set_mouse_pos(int(x), int(y), dur)


## Cada paso es (segundos, (x, y, duración)). Al llegar a `fin`, cierra la
## pantalla llamada (el mapa) sin haber hecho clic.
screen sd1_piloto(pasos, fin):

    zorder 200

    for p in pasos:
        timer p[0] action Function(sd1_mover, *p[1])

    ## Return(True) y no Return(None): en el menú principal, None abre el menú en
    ## vez de cerrar el mapa y la pantalla se queda en negro.
    timer fin action Return(True)


screen sd1_negro():
    add "#000000"


screen sd1_telon():
    zorder 300
    add "#000000"


screen sd1_trio():
    add "bg_escuela"
    add "yotsuba c2_saludando" at pj(0.23)
    add "ichika c2_guino" at pj(0.50)
    add "miku c2_sonriendo" at pj(0.77)


## Los ojos de los sprites c2_ quedan a unos 730 px del borde de abajo.
transform sd1_cara_zoom(dx):
    xanchor 0.5
    yanchor 1.0
    xpos (960 + dx)
    ypos 1867
    zoom 1.9

transform sd1_desenfoque:
    align (0.5, 0.5)
    zoom 1.06
    blur 7.0

screen sd1_cara(sprite, fondo, dx):
    add fondo at sd1_desenfoque
    add sprite at sd1_cara_zoom(dx)


transform sd1_zoom_lento:
    align (0.5, 0.5)
    zoom 1.0
    linear 1.5 zoom 1.08

screen sd1_cg(img):
    add img at sd1_zoom_lento


screen sd1_fondo(img):
    add img


################################################################################
##  SHOWCASE · jump showcase_devlog1
################################################################################

label showcase_devlog1:

    ## --- Preparación ---------------------------------------------------------
    $ sd1_estilo_previo = ui_estilo
    $ sd1_visitadas_previas = hub_visitadas_cap2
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

    show screen sd1_telon
    $ sd1_n = 0
    $ sd1_mover(1919, 1079, 0.0)

    python:
        renpy.start_predict(SD1_FONDO_FINAL, "ui/album/visor.png", *SD1_CGS)
        for sd1_plano in SD1_PLANOS:
            renpy.start_predict(sd1_plano[0], sd1_plano[1])

    ## Las tres, la decisión y el mapa se dibujan una vez, tapados: sin esto salen
    ## 0,4 - 0,7 s tarde.
    $ sd1_poner("sd1_trio")
    $ sd1_decision(saltando=True)
    show screen sd1_piloto([], SD1_ENTRADA)
    call screen mapa_hub(1, cap=2)
    hide screen sd1_piloto
    hide screen choice_peso

    ## --- 1 · LAS TRES (0 - 3) --------------------------------------------------
    hide screen sd1_telon
    $ sd1_t0 = time.time()
    $ sd1_hasta(SD1_FIN_TRIO)

    ## --- 2a · MAPA DEL HUB (3 - 5) ----------------------------------------------
    $ sd1_poner("sd1_negro")

    python:
        sd1_pasos = []
        for sd1_i in range(HUB_N):
            sd1_pasos.append((SD1_PUNTERO_INICIO + SD1_PUNTERO_PASO * sd1_i,
                              (hub_slot_cx(sd1_i), HUB_H / 2.0, 0.2 if sd1_i else 0.0)))

    show screen sd1_piloto(sd1_pasos, max(0.01, sd1_t0 + SD1_FIN_MAPA - time.time()))
    call screen mapa_hub(1, cap=2)
    hide screen sd1_piloto
    $ sd1_mover(1919, 1079, 0.0)

    ## --- 2b · PRIMEROS PLANOS (5 - 9) -------------------------------------------
    $ sd1_k = 0
    while sd1_k < len(SD1_PLANOS):
        $ sd1_poner("sd1_cara", *SD1_PLANOS[sd1_k])
        $ sd1_k += 1
        $ sd1_hasta(SD1_FIN_MAPA + (SD1_FIN_PLANOS - SD1_FIN_MAPA) * sd1_k / len(SD1_PLANOS))

    ## --- 3 · ACUARIO (9 - 13) ---------------------------------------------------
    $ sd1_poner("sd1_cg", SD1_CGS[0])
    with obturador
    $ sd1_k = 1
    while sd1_k < len(SD1_CGS):
        $ sd1_hasta(SD1_FIN_PLANOS + SD1_CG * sd1_k)
        $ sd1_poner("sd1_cg", SD1_CGS[sd1_k])
        $ sd1_k += 1
    $ sd1_hasta(SD1_FIN_PLANOS + SD1_CG * sd1_k)

    ## --- 4 · PÁGINA + «HORA DE DECIDIR» (13 - 17) --------------------------------
    $ sd1_poner("sd1_fondo", SD1_FONDO_FINAL)
    with pagina
    $ sd1_hasta(SD1_DECISION)

    ## No se elige nada: las tarjetas no hacen nada.
    $ sd1_decision()
    $ sd1_hasta(SD1_FIN)

    ## --- Cierre ----------------------------------------------------------------
    hide screen choice_peso
    $ sd1_poner("sd1_negro")
    $ decision_hermana = None
    $ ui_estilo = sd1_estilo_previo
    $ hub_visitadas_cap2 = sd1_visitadas_previas
    $ renpy.pause(SD1_COLA, hard=True)
    $ quick_menu = True
    $ renpy.full_restart()

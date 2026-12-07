################################################################################
##  13b_cortinillas_album.rpy — Cortinillas del Cap. 2 («Álbum de primavera», U02)
##
##  Dos transiciones normales de Ren'Py, para usar con `with`:
##
##      scene bg_acuario
##      with obturador        # el diafragma de la cámara cierra y abre (~0,68 s)
##
##      scene bg_parque_diversiones
##      with pagina           # la página del álbum gira y deja ver la siguiente (~0,72 s)
##
##  Obturador: cambio de escena o de lugar dentro de una cita o de la apertura.
##  Página: entrar y salir de un hub, de un minijuego y de una sección del capítulo.
##
##  Por ser transiciones, el motor ya resuelve lo difícil: un clic las acaba en la
##  escena nueva, el modo saltar y «Transiciones» apagado las quitan, y no guardan
##  estado, así que «Atrás» no puede dejarlas a medias. No hay elección: no llevan
##  fix_rollback.
##
##  SONIDO: lo pone album_con_sonido (config.with_callback) al empezar la
##  transición, por el canal `audio`: obturador.mp3 y pagina.mp3, derivados de
##  camara.mp3 y hoja.mp3 con `python generar_cortinillas.py album`. Si se salta
##  la transición, el motor nos pasa None y no suena nada.
##
##  SOLO EN EL CAP. 2: con ui_estilo distinto de "album" (Cap. 1, Replay sin
##  scope, entrada por consola) se cambian por un dissolve mudo.
##
##  PNG: ui/album/obturador_mascara.png y obturador_laminas.png
##  (`python generar_ui.py album`); la página no usa ninguno. OBT_CIERRE y PAGINA_GIRO están copiados en
##  ALBUM_SFX de generar_cortinillas.py: si cambias uno, cambia el otro.
##
##  PROBARLAS: consola (Shift+O) → jump cortinillas_album_prueba
################################################################################

init python:
    import math

    OBT_CIERRE   = 0.24   # el diafragma se cierra (cae en el «clac» del sonido)
    OBT_PAUSA    = 0.08   # cerrado
    OBT_APERTURA = 0.36   # se abre sobre la escena nueva
    PAGINA_GIRO  = 0.60   # la página gira hasta quedar de canto (golpe del papel)
    PAGINA_TOTAL = 0.72   # la página nueva acaba de salir de la sombra
    PAGINA_CAMARA = 2500.0  # distancia de la cámara en px (perspectiva de la hoja)
    ## La cámara mira desde el centro de la pantalla: la hoja, que gira sobre el
    ## borde izquierdo, solo queda de canto (y desaparece) pasados los 90°.
    PAGINA_ANGULO = 180.0 - math.degrees(math.atan2(PAGINA_CAMARA, config.screen_width / 2.0))

    OBT_MASCARA = Transform("ui/album/obturador_mascara.png",
                            xysize=(config.screen_width, config.screen_height))
    OBT_LAMINAS = Transform("ui/album/obturador_laminas.png",
                            xysize=(config.screen_width, config.screen_height))

    ## transición → (sonido, volumen). Volumen 1.0: los .mp3 ya salen con el pico a
    ## -1 dB (+3,5 y +3,9 dB sobre camara y hoja), que equivale a esos a ~1.5.
    ALBUM_SONIDOS = {
        "obturador": ("audio/sfx/obturador.mp3", 1.0),
        "pagina": ("audio/sfx/pagina.mp3", 1.0),
    }

    def album_con_sonido(trans, paired):
        """config.with_callback: suena la cortinilla del álbum que empieza, o la
        cambia por un dissolve si no estamos en el Cap. 2. Lo demás pasa igual."""
        for nombre in ALBUM_SONIDOS:
            if trans is not None and trans is getattr(store, nombre):
                if store.ui_estilo != "album":
                    return dissolve
                ruta, volumen = ALBUM_SONIDOS[nombre]
                renpy.music.play(ruta, channel="audio", relative_volume=volumen)
        return trans

    config.with_callback = album_con_sonido


## Obturador: cierra desde el borde (lo blanco de la máscara va primero), se
## queda un instante cerrado y abre desde el centro (reverse: lo negro primero).
define obturador = MultipleTransition([
    False,
    ImageDissolve(OBT_MASCARA, OBT_CIERRE, ramplen=8, time_warp=_warper.easein),
    OBT_LAMINAS,
    Pause(OBT_PAUSA),
    OBT_LAMINAS,
    ImageDissolve(OBT_MASCARA, OBT_APERTURA, ramplen=8, reverse=True, time_warp=_warper.easeout),
    True,
])


## Página: la escena vieja es la hoja, que gira en 3D sobre el lomo (borde
## izquierdo) alejándose hasta quedar de canto (PAGINA_ANGULO): se levanta
## despacio y cae rápido (easeout), y se oscurece al girar. Debajo, la escena
## nueva sale de la sombra. Es una sola matriz por fotograma (perspective +
## RotateMatrix): nada de shaders propios. PAGINA_CAMARA: cuanto más baja, más se nota el trapecio.
transform pagina(old_widget=None, new_widget=None):
    delay PAGINA_TOTAL
    contains:
        new_widget
        matrixcolor TintMatrix("#a89e97")
        linear PAGINA_TOTAL matrixcolor TintMatrix("#ffffff")
    contains:
        old_widget
        perspective (100.0, PAGINA_CAMARA, 100000.0)
        matrixanchor (0.0, 0.5)
        matrixtransform RotateMatrix(0.0, 0.0, 0.0)
        matrixcolor TintMatrix("#ffffff")
        easeout PAGINA_GIRO matrixtransform RotateMatrix(0.0, PAGINA_ANGULO, 0.0) matrixcolor TintMatrix("#6c645f")


################################################################################
##  PRUEBA
################################################################################

label cortinillas_album_prueba:

    $ cort_album_estilo_previo = ui_estilo
    $ cort_album_qm_previo = quick_menu
    $ quick_menu = False
    $ ui_estilo = "album"

    scene bg_cuarto_mc
    with dissolve
    $ renpy.pause(1.0)

    ## Obturador: dos cambios de lugar seguidos.
    scene bg_escuela
    with obturador
    $ renpy.pause(1.0)
    scene cg_nino_acuario
    with obturador
    $ renpy.pause(1.0)

    ## Página: entrar y salir de una sección.
    scene bg_comedor
    with pagina
    $ renpy.pause(1.0)
    scene bg_azotea_tarde
    with pagina
    $ renpy.pause(1.0)

    ## Con el estilo del Cap. 1 las dos salen como un dissolve mudo.
    $ ui_estilo = "cap1"
    scene bg_escuela
    with obturador
    $ renpy.pause(1.0)
    scene bg_cuarto_mc
    with pagina
    $ renpy.pause(1.0)

    $ ui_estilo = cort_album_estilo_previo
    $ quick_menu = cort_album_qm_previo
    return

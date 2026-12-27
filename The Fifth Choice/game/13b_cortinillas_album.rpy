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
##  CALENDARIO DE HOJAS (U05) — la cuenta atrás del 5 de mayo
##
##  El calendario que lleva Yotsuba: la hoja vieja se arranca y deja ver la nueva.
##  Es el «Quedan X» del Cap. 2 (en el Cap. 1 iba en la tarjeta del hub y en la cinta).
##
##  Uso, DESPUÉS de cambiar tiempo_restante (que ya queda guardado pase lo que pase):
##      $ tiempo_restante = _("29 días")
##      call calendario_hoja(30, 29) from _call_calendario_hoja_...
##
##  Mismas reglas que «Cita completada» (citac_animar, hub_corcho.rpy): un clic la
##  corta; saltando, con «Transiciones» apagado o en rollback no sale. Solo con
##  ui_estilo "album". Sonido: hoja.mp3 al arrancarla.
##  PNG: ui/album/cal_*.png (`python generar_ui.py album`).
##  PRUEBA: consola (Shift+O) → jump calendario_hoja_prueba
################################################################################

define CAL_HOJA = (420, 470)            # = CAL_HOJA de generar_ui.py
define CAL_TAPA = (460, 100)            # = CAL_TAPA
define CAL_ARRANCA = 0.55               # segundo en que se arranca la hoja
define CAL_TOTAL = 1.75                 # antes del fundido de 0,3 s

screen calendario_hoja(antes, ahora):
    zorder 95

    add Solid("#1B1026") at cal_velo

    fixed:
        xysize (CAL_TAPA[0], 560)
        xalign 0.5 ypos 170
        at cal_entra

        add "ui/album/cal_base.png" pos (-40, -40)
        use cal_hoja_vista(ahora, mjtr_quieto)
        use cal_hoja_vista(antes, cal_arranca)
        add "ui/album/cal_tapa.png"
        text _("5 DE MAYO"):
            align (0.5, 0.0) yoffset 30
            font HUD_FUENTE size 36 kerning 4 color "#FFFFFF"

    text (_("Queda [tiempo_restante!t]") if ahora == 1 else _("Quedan [tiempo_restante!t]")):
        xalign 0.5 ypos 800
        font gui.name_text_font size 56 color "#FFF8FC"
        outlines [(5, "#1B1026", 0, 0)]
        at cal_texto

    timer CAL_ARRANCA action Play("audio", audio.sfx_hoja)


## Una hoja con su número. Va bajo la cabecera, que tapa el borde rasgado.
screen cal_hoja_vista(numero, t_hoja):
    fixed:
        xysize CAL_HOJA
        pos (20, 70)
        at t_hoja
        add "ui/album/cal_hoja.png"
        text str(numero):
            align (0.5, 0.5) yoffset 10
            font gui.libreta_font size 250 color "#3E2E24"


transform cal_velo:
    alpha 0.0
    linear 0.25 alpha 0.6

transform cal_entra:
    alpha 0.0 yoffset -40
    easein 0.28 alpha 1.0 yoffset 0

## Un tironcito y cae girando.
transform cal_arranca:
    transform_anchor True anchor (0.0, 0.0) rotate_pad False
    rotate 0 offset (0, 0) alpha 1.0
    pause (CAL_ARRANCA - 0.10)
    easein 0.10 offset (0, 10) rotate 2
    parallel:
        easeout 0.50 offset (170, 620) rotate 24
    parallel:
        pause 0.25
        linear 0.25 alpha 0.0

transform cal_texto:
    alpha 0.0
    pause (CAL_ARRANCA + 0.25)
    linear 0.2 alpha 1.0


default cal_qm_previo = True

label calendario_hoja(antes, ahora):

    if ui_estilo != "album" or not citac_animar():
        return

    $ cal_qm_previo = quick_menu
    $ quick_menu = False
    window hide

    ## 0,3 s blindados: el clic de la última línea no se la lleva. Después, un clic corta.
    show screen calendario_hoja(antes, ahora)
    $ renpy.pause(0.3, hard=True)
    $ renpy.pause(CAL_TOTAL - 0.3)
    hide screen calendario_hoja
    with Dissolve(0.3)

    $ quick_menu = cal_qm_previo
    window auto

    return


label calendario_hoja_prueba:
    $ ui_estilo = "album"
    scene bg_departamento
    with dissolve
    $ tiempo_restante = _("29 días")
    call calendario_hoja(30, 29) from _call_calendario_hoja_prueba
    $ renpy.say(narrador, "Fin: 30 a 29.")
    $ tiempo_restante = _("11 días")
    call calendario_hoja(12, 11) from _call_calendario_hoja_prueba_1
    $ renpy.say(narrador, "Fin: 12 a 11.")
    return


################################################################################
##  TARJETA DEL CAPÍTULO 2 (U05) — «La lista de invitados»
##
##  La página gira, bajan los papeles de primavera de las cinco, sus fotos del mapa (A21)
##  caen una por nota, y entran el capítulo, el título y la washi «Primavera».
##  Los tiempos son los de CORT_RITMOS["largo"] (13_transiciones.rpy): el jingle
##  cort_capitulo.ogg está escrito sobre ellos.
##  Un clic la corta; saltando o con «Transiciones» apagado no sale (citac_animar).
##  PRUEBA: consola (Shift+O) → jump cortinilla_cap2_prueba
################################################################################

define CORT2_TOTAL = 5.4

init python:
    ## Canal de las tarjetas del Cap. 2, en el volumen de SONIDO: con la música silenciada
    ## se siguen oyendo. El `cortinilla` del Cap. 1 va en el de Música.
    renpy.music.register_channel("tarjeta", "sfx", loop=False)

    CORT2_VOLUMEN = 0.6     # algo por encima del paso de página

    def cort2_sonar(jingle):
        """cort_sonar (13_transiciones.rpy), por el canal `tarjeta`."""
        ruta = "audio/sfx/cort_" + jingle + ".ogg"
        if renpy.loadable(ruta):
            renpy.music.play(ruta, channel="tarjeta", loop=False, relative_volume=CORT2_VOLUMEN)

## Motivos de cada papel: (x, y, zoom, giro) dentro de su franja de 384 px.
define CORT2_PRIMAVERA = [
    (40, 70, 0.80, -14), (344, 150, 0.95, 12), (36, 330, 1.00, 10), (350, 430, 0.75, -12),
    (60, 590, 0.95, -8), (200, 545, 0.60, 14), (330, 660, 1.00, 10), (70, 830, 0.80, 16),
    (320, 890, 0.90, -14), (190, 1025, 1.05, 6), (40, 1020, 0.70, -10), (350, 1045, 0.70, 12),
]

## mayo=True: su variante del cumpleaños (cortinilla_cap2_mayo, abajo).
screen cortinilla_cap2(mayo=False):
    zorder 95

    default fotos = corcho_fotos()
    $ r = CORT_RITMOS["largo"]

    if not mayo:
        timer 0.01 action Function(cort2_sonar, "capitulo")

    add Tile("ui/album/papel.png")

    ## Los papeles de primavera: uno por hermana, con su color y sus motivos.
    for i, h in enumerate(PETALO_ORDEN):
        fixed:
            pos (384 * i, 0) xysize (384, 1080)
            at cort2_baja(0.40 + i * 0.10)
            add Tile("ui/album/papel.png") matrixcolor TintMatrix(hub_claro(PETALO_COLOR[h], 0.35))
            for x, y, z, giro in CORT2_PRIMAVERA:
                add ("ui/hub_motivo_" + h + ".png") matrixcolor TintMatrix("#FFFFFF") at corcho_colocar((x, y), giro, z, 0.70)
            add Tile("ui/album/papel.png") xysize (8, 1080) xpos 376

    if mayo:
        ## Con el cambio de cinta suben los mundos de las cinco, uno por nota.
        for i, h in enumerate(PETALO_ORDEN):
            fixed:
                xysize (1920, 1080)
                at cort2_sube(r["cambio"] + 0.45 + i * r["paso_flor"])
                use cort2_franja(h, 384 * i, 384)

    for i, h in enumerate(PETALO_ORDEN):
        $ p = corcho_plan(h)
        fixed:
            xysize (1920, 1080)
            at citac_cae(r["hermanas"] + i * r["paso"])
            fixed:
                xysize CORCHO_POL
                at corcho_colocar((192 + 384 * i, 278 + 26 * (i % 2)), p["giro"] * 2, 0.82, 1.0)
                use cort2_polaroid(p, fotos[h][0])
                add ("ui/album/washi_" + h + ".png") at corcho_colocar((180, 4), -4, 0.85, 1.0)

    ## El papel del título, con una tira de cada una arriba y abajo.
    fixed:
        xysize (1920, 1080)
        at cort_aparece(r["rotulo"] - 0.15, 0.25)
        add Solid("#1B1026", xysize=(1300, 430)) pos (320, 592) alpha 0.28
        fixed:
            pos (310, 580) xysize (1300, 430)
            add Tile("ui/album/papel.png")
        for i, h in enumerate(PETALO_ORDEN):
            add ("ui/album/washi_" + h + ".png") at corcho_colocar((440 + 260 * i, 584), 0, 1.1, 1.0)
            add ("ui/album/washi_" + h + ".png") at corcho_colocar((1480 - 260 * i, 1006), 0, 1.1, 1.0)

    text _("CAPÍTULO 02"):
        xalign 0.5 ypos 630
        font HUD_FUENTE size 40 kerning 10 color "#3E2E24"
        at cort_aparece(r["rotulo"], 0.5)

    text _("La lista de invitados"):
        xalign 0.5 ypos 690
        font gui.libreta_font size 120 color "#3E2E24"
        at cort_aparece(r["titulo"], 0.5)

    fixed:
        xysize (460, 72)
        xalign 0.5 ypos 874
        at cort_aparece(r["cinta"], 0.4)
        fixed:
            if mayo:
                at cort2_arranca(r["cambio"])
            add Transform(Frame("ui/album/mj_cinta.png", 40, 0, 40, 0), matrixcolor=TintMatrix("#D9D2E6"))
            text _("Primavera"):
                align (0.5, 0.5)
                font gui.libreta_font size 40 color "#3E2E24"

    add "sakura_petals" at cort_aparece(r["titulo"], 0.6)

    if mayo:
        fixed:
            ypos 874 ysize 72
            at cort2_aprieta(r["cambio"] + 0.25)
            use cort2_cinta(_("5 de mayo"), CORT_ORO)
        add "sakura_petals" xoffset 300 at cort_aparece(r["cambio"] + 0.6, 0.4)


label cortinilla_cap2_inicio:

    if not cort2_animar("inicio"):
        scene bg_negro
        return

    $ cort_qm_previo = quick_menu
    $ quick_menu = False
    window hide
    stop music fadeout 0.6

    ## Blindada mientras gira la página, como «Cita completada».
    show screen cortinilla_cap2
    $ citac_dismiss_previo = _dismiss_pause
    $ _dismiss_pause = False
    with pagina
    $ _dismiss_pause = citac_dismiss_previo
    $ renpy.pause(CORT2_TOTAL - PAGINA_TOTAL)

    stop tarjeta fadeout 0.6
    scene bg_negro
    hide screen cortinilla_cap2
    with Dissolve(0.8)

    $ quick_menu = cort_qm_previo
    window auto

    return


label cortinilla_cap2_prueba:
    $ ui_estilo = "album"
    $ cort2_vistas = Cort2Vistas()
    scene bg_cuarto_mc
    with dissolve
    call cortinilla_cap2_inicio from _call_cortinilla_cap2_prueba
    $ renpy.say(narrador, "Fin de la tarjeta.")
    return


################################################################################
##  TARJETAS DE U15 — Encuentro, Cumpleaños, Fin del capítulo y Final malo
##
##  Mismas reglas que las demás del álbum (citac_animar): un clic las corta; saltando,
##  con «Transiciones» apagado o en rollback no salen. Además, cada una sale UNA vez por
##  partida: volver atrás y avanzar no la repite (cort2_animar).
##  Suenan por el canal `tarjeta` (cort2_sonar), para poder callarlas al cortar. El
##  sonido lo lanza un `timer` de la pantalla y no el label: la animación empieza a contar
##  con las fotos ya cargadas, y desde el label sonaba hasta 1 s antes que la imagen.
##
##  CORT2_RITMOS: segundo en que entra cada pieza, desde que sale la tarjeta. Los que
##  tienen sonido están copiados en RITMOS_ALBUM de generar_cortinillas.py: si cambias
##  uno, cambia el otro y regenera (`python generar_cortinillas.py album`).
################################################################################

define CORT2_RITMOS = {
    "encuentro": dict(vuelo=0.34, washi=0.52, texto=0.46, cinta=0.62, total=1.9),
    "cumple": dict(fotos=0.75, paso_foto=0.10, velas=1.45, paso=0.26, rotulo=2.75,
                   titulo=2.95, cinta=3.40, soplo=4.55, total=5.8),
    "fin": dict(tapa=1.10, golpe=1.65, rotulo=2.0, titulo=2.30, cinta=3.10, total=6.4),
    "malo": dict(caen=1.0, paso=0.24, rotulo=2.7, titulo=3.1, cinta=3.8, total=7.2),
    "mayo": dict(total=7.6),            # el resto, CORT_RITMOS["largo"], como cort_examen.ogg
}


init python:
    class Cort2Vistas(NoRollback):
        """Las tarjetas que ya salieron en esta partida, una por atributo. NoRollback: al
        volver atrás no se olvida; se guarda con la partida."""

    def cort2_animar(clave):
        """¿Sale la tarjeta? Si dice que sí, la apunta como vista."""
        if store.ui_estilo != "album" or not citac_animar():
            return False
        if getattr(store.cort2_vistas, clave, False):
            return False
        setattr(store.cort2_vistas, clave, True)
        return True

default cort2_vistas = Cort2Vistas()


## La polaroid del mapa, sin colocar (va dentro de un fixed de CORCHO_POL).
screen cort2_polaroid(p, foto):
    add "ui/album/mapa_sombra.png" pos (-34, -28)
    add foto pos (CORCHO_BORDE, CORCHO_BORDE)
    add "ui/album/mapa_polaroid.png"
    add corcho_pop(p) pos (CORCHO_BORDE, CORCHO_BORDE)


## La cinta de washi con su texto; crece con él (otros idiomas).
screen cort2_cinta(texto, color):
    frame:
        xalign 0.5
        xminimum 400 ysize 72
        padding (56, 0)
        background Transform(Frame("ui/album/mj_cinta.png", 40, 0, 40, 0), matrixcolor=TintMatrix(color))
        text texto:
            align (0.5, 0.5)
            font gui.libreta_font size 40 color CORCHO_TINTA
            layout "nobreak"


################################################################################
##  ENCUENTRO — del mapa a la cita
##
##  La polaroid elegida se despega del corcho, desde donde estaba, y cae en la página de
##  su hermana (el fondo de su collage de la víspera); su washi la sujeta y al lado queda
##  la nota con su nombre y el lugar.
##
##  Uso (solo en cap2_hub, entre el mapa y la cita):
##      call cortinilla_encuentro(destino) from _call_cortinilla_encuentro
##  NO tiene salida propia: se esconde sin `with`, así que el `with pagina` que abre cada
##  cita coge la tarjeta como escena vieja y la pasa como una hoja.
##  PRUEBA: consola (Shift+O) → jump cortinilla_encuentro_prueba
################################################################################

screen cortinilla_encuentro(h):
    zorder 95

    default foto = corcho_foto(corcho_plan(h))
    $ p = corcho_plan(h)
    $ r = CORT2_RITMOS["encuentro"]

    timer 0.01 action Function(cort2_sonar, "album_encuentro")

    add ("ui/album/collage_" + h + ".webp") at cort_aparece(0.0, 0.25)

    ## La nota, detrás de la foto.
    fixed:
        xysize (820, 430)
        pos (1290, 540) anchor (0.5, 0.5)
        at cort2_nota(r["texto"])
        add Solid("#1B1026", xysize=(820, 430)) alpha 0.22 pos (8, 12)
        add Tile("ui/album/papel.png")
        vbox:
            xalign 0.5 yalign 0.5
            spacing 14
            text _("ENCUENTRO"):
                xalign 0.5
                font HUD_FUENTE size 34 kerning 10 color TARJETA_TONO[h]
            text p["nombre"]:
                xalign 0.5
                font gui.libreta_font size 130 color CORCHO_TINTA
            fixed:
                xysize (820, 72)
                at cort_aparece(r["cinta"], 0.2)
                use cort2_cinta(p["lugar"], ui_mezclar(PETALO_COLOR[h], "#FFFFFF", 0.35))

    fixed:
        xysize CORCHO_POL
        at cort2_despega(p["pos"], p["giro"], r["vuelo"])
        use cort2_polaroid(p, foto)
        use corcho_pie(p)
        add ("ui/album/washi_" + h + ".png") at citac_pega((180, 4), -4, r["washi"])


## Sale de donde la dejó el foco del mapa (corcho_pol: derecha, a 1,05 y 10 px más arriba).
transform cort2_despega(xy, giro, dur):
    anchor (0.5, 0.5)
    pos xy yoffset -10 rotate 0 zoom 1.05
    parallel:
        easein dur pos (560, 540) yoffset 0
    parallel:
        easein dur rotate (giro * 2)
    parallel:
        easeout (dur * 0.5) zoom 1.55
        easein (dur * 0.5) zoom 1.42

transform cort2_nota(espera):
    alpha 0.0 xoffset -60 rotate 1.2
    pause espera
    parallel:
        linear 0.16 alpha 1.0
    parallel:
        easein 0.26 xoffset 0


label cortinilla_encuentro(h):

    ## Una por tarde.
    if not cort2_animar("encuentro_%d" % len(hub_visitadas_cap2)):
        return

    $ cort_qm_previo = quick_menu
    $ quick_menu = False
    window hide

    show screen cortinilla_encuentro(h)
    ## La primera pausa se gasta en cargar las fotos. Después, 0,3 s blindados: el clic del
    ## mapa no se la lleva. Luego, un clic la corta.
    $ renpy.pause(0.01, hard=True)
    $ renpy.pause(0.3, hard=True)
    $ renpy.pause(CORT2_RITMOS["encuentro"]["total"] - 0.3)

    stop tarjeta fadeout 0.2
    hide screen cortinilla_encuentro

    $ quick_menu = cort_qm_previo
    window auto

    return


label cortinilla_encuentro_prueba:
    $ ui_estilo = "album"
    $ prueba_i = 0
    while prueba_i < 5:
        $ cort2_vistas = Cort2Vistas()
        scene mapa_corcho_fondo
        with dissolve
        call cortinilla_encuentro(PETALO_ORDEN[prueba_i]) from _call_cortinilla_encuentro_prueba
        scene expression corcho_plan(PETALO_ORDEN[prueba_i])["fondo"]
        with pagina
        $ renpy.pause(0.6)
        $ prueba_i += 1
    $ renpy.say(narrador, "Fin de los cinco encuentros.")
    return


################################################################################
##  5 DE MAYO, CUMPLEAÑOS, FIN DEL CAPÍTULO y FINAL MALO
##
##  Uso (se enganchan en C07 y C10):
##      call cortinilla_cap2_mayo       # la del inicio, cuya cinta cambia a «5 de mayo»
##      call cortinilla_cap2_cumple     # «Cinco deseos», en el cumpleaños
##      call cortinilla_cap2_fin        # justo antes de progreso_chicas, en cap2_barra
##      call cortinilla_cap2_malo       # abre o cierra el final malo; no suena
##  Todas acaban en negro, como cortinilla_cap2_inicio, y también sin animación.
##  PRUEBA: consola (Shift+O) → jump cortinilla_cap2_<mayo|cumple|fin|malo>_prueba
##  TODAS DE UNA VEZ: jump cortinillas_cap2_prueba
################################################################################

## Rótulo y título, centrados en x; la cinta, debajo.
screen cort2_textos(rotulo, titulo, cinta, r, x, y, color, tinta=CORCHO_TINTA):
    fixed:
        xysize (1400, 400)
        xpos x xanchor 0.5 ypos y
        text rotulo:
            xalign 0.5
            font HUD_FUENTE size 40 kerning 10 color tinta
            at cort_aparece(r["rotulo"], 0.4)
        text titulo:
            xalign 0.5 ypos 48
            font gui.libreta_font size 120 color tinta
            at cort_aparece(r["titulo"], 0.4)
        fixed:
            ypos 222 ysize 72
            at cort_aparece(r["cinta"], 0.25)
            use cort2_cinta(cinta, color)


transform cort2_sombra(espera, dur):
    alpha 0.0
    pause espera
    linear dur alpha 0.45


## El mundo de una hermana (el fondo de su collage), recortado a una franja vertical.
screen cort2_franja(h, x, ancho):
    add ("ui/album/collage_" + h + ".webp"):
        crop ((1920 - ancho) // 2, 0, ancho, 1080)
        xpos x


## --- 5 de mayo: la tarjeta del capítulo vuelve y su cinta cambia, como «Semana de
## exámenes» en el Cap. 1 (cortinilla_cap1_examenes); con su mismo jingle, que es el del
## inicio más el cambio.
screen cortinilla_cap2_mayo():
    zorder 95

    timer 0.01 action Function(cort2_sonar, "examen")
    use cortinilla_cap2(mayo=True)

transform cort2_sube(espera):
    yoffset 1080
    pause espera
    easein 0.45 yoffset 0

## La cinta vieja se despega y cae.
transform cort2_arranca(espera):
    pause espera
    parallel:
        easeout 0.35 yoffset 220 rotate 14
    parallel:
        pause 0.15
        linear 0.20 alpha 0.0

transform cort2_aprieta(espera):
    alpha 0.0 yoffset -26
    pause espera
    parallel:
        linear 0.08 alpha 1.0
    parallel:
        easein 0.16 yoffset 0


## --- Cumpleaños: las cinco, cada una delante de su mundo y detrás de la mesa. Empieza en
## penumbra; cada vela (una tira de su washi con un pétalo de llama) que se enciende aclara
## la sala, y al final un soplo las apaga.
## (x de su centro, y de la coronilla) en el PNG de c2_radiante.
define CORT2_FIESTA = {
    "ichika":  (403, 54),
    "nino":    (392, 48),
    "miku":    (387, 58),
    "yotsuba": (364, 104),
    "itsuki":  (396, 92),
}
define CORT2_FIESTA_ZOOM = 1.12
define CORT2_MESA_Y = 676

screen cortinilla_cap2_cumple():
    zorder 95

    $ r = CORT2_RITMOS["cumple"]

    timer 0.01 action Function(cort2_sonar, "album_cumple")

    add Tile("ui/album/papel.png")

    for i, h in enumerate(PETALO_ORDEN):
        fixed:
            xysize (1920, 1080)
            at cort2_baja(r["fotos"] - 0.45 + i * r["paso_foto"])
            use cort2_franja(h, 384 * i, 384)
            add Tile("ui/album/papel.png") xysize (10, 1080) xpos (384 * i - 5)

    ## Las de los lados, primero: Miku queda delante.
    for i in (0, 4, 1, 3, 2):
        $ h = PETALO_ORDEN[i]
        $ cx, cy = CORT2_FIESTA[h]
        add ("images/sprites/" + h + "_sprites/cap2/" + h + "_c2_radiante.png"):
            pos (192 + 384 * i - int(cx * CORT2_FIESTA_ZOOM), 150 - int(cy * CORT2_FIESTA_ZOOM))
            zoom CORT2_FIESTA_ZOOM
            at cort2_asoma(r["fotos"] + i * r["paso_foto"])

    ## La penumbra: cinco velos, uno menos por vela.
    for i in range(5):
        add Solid("#1B1026") at cort2_aclara(r["velas"] + i * r["paso"], 0.16)

    ## La mesa: un mantel de los cinco colores con sus motivos, y la washi de cada una de cenefa.
    for i, h in enumerate(PETALO_ORDEN):
        fixed:
            pos (384 * i, CORT2_MESA_Y) xysize (384, 404)
            add Tile("ui/album/papel.png") matrixcolor TintMatrix(hub_claro(PETALO_COLOR[h], 0.25))
            for x, y, z, giro in CORT2_CONFETI:
                add ("ui/hub_motivo_" + h + ".png") matrixcolor TintMatrix("#FFFFFF") at corcho_colocar((x, y), giro, z, 0.75)
        add ("ui/album/washi_" + h + ".png") at corcho_colocar((192 + 384 * i, CORT2_MESA_Y), 0, 1.64, 1.0)

    for i, h in enumerate(PETALO_ORDEN):
        $ x = 192 + 384 * i
        add ("ui/album/washi_" + h + ".png") matrixcolor TintMatrix("#FFF4F4") at corcho_colocar((x, CORT2_MESA_Y - 92), 90, 0.72, 1.0)
        fixed:
            xysize (200, 200)
            pos (x, CORT2_MESA_Y - 172) anchor (0.5, 1.0)
            at cort2_llama(r["velas"] + i * r["paso"], r["soplo"] + 0.05 * i)
            add "ui/mj_foco.png" align (0.5, 1.0) xysize (190, 190) matrixcolor TintMatrix("#FFC04D") alpha 0.35
            add "ui/petalo.png" align (0.5, 1.0) crop (51, 2, 58, 81) rotate 180 zoom 1.25 matrixcolor TintMatrix("#F7A531")
            add "ui/petalo.png" align (0.5, 0.96) crop (51, 2, 58, 81) rotate 180 zoom 0.65 matrixcolor TintMatrix("#FFF0B5")

    ## La tarjeta de la tarta.
    fixed:
        pos (560, 748) xysize (800, 318)
        at cort_aparece(r["rotulo"] - 0.15, 0.25)
        add Solid("#1B1026", xysize=(800, 318)) pos (8, 10) alpha 0.22
        add Tile("ui/album/papel.png")
    use cort2_textos(_("CAPÍTULO 02"), _("Cinco deseos"), _("5 de mayo"), r, 960, 762, "#D9D2E6")

    ## Pedido el deseo, llueven pétalos de los cinco colores.
    add "sakura_petals" at cort_aparece(r["soplo"] + 0.15, 0.4)
    add "sakura_petals" xoffset 300 at cort_aparece(r["soplo"] + 0.15, 0.4)


## Motivos de cada franja del mantel: (x, y, zoom, giro).
define CORT2_CONFETI = [
    (66, 104, 0.60, -12), (196, 84, 0.42, 10), (322, 118, 0.60, 14),
    (130, 206, 0.48, 16), (262, 214, 0.52, -14),
    (62, 322, 0.56, 8), (194, 332, 0.42, -10), (326, 316, 0.58, -8),
]

transform cort2_baja(espera):
    yoffset -1080
    pause espera
    easein 0.40 yoffset 0

transform cort2_asoma(espera):
    alpha 0.0 yoffset 260
    pause espera
    parallel:
        linear 0.10 alpha 1.0
    parallel:
        easein 0.28 yoffset -18
        ease 0.14 yoffset 0

transform cort2_aclara(espera, a):
    alpha a
    pause espera
    linear 0.18 alpha 0.0

## Prende con un saltito, tiembla y se va hacia la derecha con el soplo.
transform cort2_llama(prende, apaga):
    alpha 0.0 xoffset 0
    parallel:
        yzoom 0.3
        pause prende
        easein 0.12 yzoom 1.15
        block:
            ease 0.22 yzoom 0.94
            ease 0.26 yzoom 1.06
            repeat
    parallel:
        pause prende
        linear 0.06 alpha 1.0
        pause (apaga - prende - 0.06)
        easeout 0.16 alpha 0.0 xoffset 34


## --- Fin del capítulo: la página de esta partida (sus tres tardes, con las fotos de cada
## cita sobre el mundo de cada hermana) y la tapa del álbum que se cierra encima: un mural
## con las fotos del capítulo. El giro es el de `pagina`, al revés.
define CORT2_CARTON = "#B98F6B"

## Las fotos de la tapa: (centro, giro), en orden de dibujo. Las cinco del acuario y, en
## los sitios que quedan, las de las citas de esta partida.
define CORT2_MURAL = [
    ((330, 545), -4), ((1720, 540), 5),
    ((345, 190), 3), ((800, 165), -3), ((1260, 185), 2), ((1700, 175), -4),
    ((360, 965), -3), ((815, 985), 2), ((1275, 965), -2), ((1705, 975), 4),
]

init python:
    def cort2_mural(visitadas):
        """[(hermana, n de su foto)] en el orden de CORT2_MURAL. Solo CG que esta partida ya
        vio: los del acuario (1) salen siempre, y los dos de cada cita elegida (2 y 3), en
        cualquier rama. La 4 y la 5 no: dependen del beat o de la rama."""
        citas = [(h, n) for n in (2, 3) for h in visitadas]
        acuario = [(h, 1) for h in PETALO_ORDEN]
        return citas[3:5] + acuario[:2] + citas[:1] + acuario[2:3] + citas[1:2] + acuario[3:4] + citas[2:3] + acuario[4:]

screen cortinilla_cap2_fin():
    zorder 95

    default fotos = corcho_fotos()
    default visitadas = list(hub_lista(2)[:3])
    $ r = CORT2_RITMOS["fin"]

    timer 0.01 action Function(cort2_sonar, "album_fin")

    add Tile("ui/album/papel.png")
    for k, h in enumerate(visitadas):
        $ x = 320 + 640 * k
        $ p = corcho_plan(h)
        use cort2_franja(h, x - 312, 624)
        use cort2_foto(h, 2, (x - 36, 205), -3, 1.02)
        use cort2_foto(h, 3, (x + 34, 868), 3, 1.06)
        fixed:
            xysize CORCHO_POL
            at corcho_colocar((x - 130, 540), p["giro"] * 2, 0.66, 1.0)
            use cort2_polaroid(p, fotos[h][0])
            use corcho_pie(p)
        fixed:
            xysize (180, 180)
            at corcho_colocar((x + 165, 530), 0, 1.0, 1.0)
            add "ui/flor.png" align (0.5, 0.5) zoom 3.6 matrixcolor TintMatrix("#FFFDF6")
            fixed:
                xysize (132, 132) align (0.5, 0.5)
                use corcho_sello(k + 1, TARJETA_TONO[h])
    add Solid("#1B1026") at cort2_sombra(r["tapa"], r["golpe"] - r["tapa"])

    fixed:
        xysize (1920, 1080)
        at cort2_tapa(r["tapa"], r["golpe"] - r["tapa"])

        add Tile("ui/album/papel.png") matrixcolor TintMatrix(CORT2_CARTON)
        for (h, n), (xy, giro) in zip(cort2_mural(visitadas), CORT2_MURAL):
            use cort2_foto(h, n, xy, giro, 1.04)

        ## El lomo, con una tira de cada una.
        add Tile("ui/album/papel.png") xysize (104, 1080) matrixcolor TintMatrix("#7A5A44")
        add Solid("#1B1026", xysize=(14, 1080)) xpos 104 alpha 0.25
        for i, h in enumerate(PETALO_ORDEN):
            add ("ui/album/washi_" + h + ".png") at corcho_colocar((52, 140 + 200 * i), 0, 0.90, 1.0)

        ## La etiqueta: papel con un marco de las cinco washi.
        add Solid("#1B1026", xysize=(1290, 440)) pos (403, 334) alpha 0.35
        fixed:
            pos (390, 320) xysize (1290, 440)
            add Tile("ui/album/papel.png")
            add Solid(CORCHO_TINTA, xysize=(1250, 2)) pos (20, 52)
            add Solid(CORCHO_TINTA, xysize=(1250, 2)) pos (20, 386)
        for i, h in enumerate(PETALO_ORDEN):
            add ("ui/album/washi_" + h + ".png") at corcho_colocar((519 + 258 * i, 326), 0, 1.1, 1.0)
            add ("ui/album/washi_" + h + ".png") at corcho_colocar((1551 - 258 * i, 756), 0, 1.1, 1.0)

        use cort2_textos(_("CAPÍTULO 02"), _("La lista de invitados"), _("Fin del capítulo"), r, 1035, 388, "#D9D2E6")


## Una foto del capítulo con su washi, por su centro.
screen cort2_foto(h, n, xy, giro, z):
    $ pw, ph, capas = collage_album_capas(h, n)
    fixed:
        xysize (pw, ph)
        at corcho_colocar(xy, giro, z, 1.0)
        for c in capas:
            add c
        add ("ui/album/washi_" + h + ".png") at corcho_colocar((pw // 2, -4), -3, 0.80, 1.0)


## La tapa espera de canto (invisible) y cae sobre la página; el golpe la asienta.
transform cort2_tapa(espera, dur):
    perspective (100.0, PAGINA_CAMARA, 100000.0)
    matrixanchor (0.0, 0.5)
    matrixtransform RotateMatrix(0.0, PAGINA_ANGULO, 0.0)
    matrixcolor TintMatrix("#6c645f")
    alpha 0.0
    pause espera
    alpha 1.0
    easeout dur matrixtransform RotateMatrix(0.0, 0.0, 0.0) matrixcolor TintMatrix("#ffffff")


## --- Final malo: el departamento de las cinco, en gris y a pantalla completa, con sus
## polaroids delante. Ellas se borran una a una y por los huecos solo se ve la sala vacía.
## Muda a propósito, también la entrada (sin `with pagina`).
define CORT2_MALO_ORDEN = [2, 0, 4, 1, 3]           # turno en que se borra cada una

screen cortinilla_cap2_malo():
    zorder 95

    default fotos = corcho_fotos()
    $ r = CORT2_RITMOS["malo"]

    fixed:
        xysize (1920, 1080)
        at cort2_gris

        add "bg_departamento" xysize (1920, 1080)
        add Solid("#000000") alpha 0.25

        add "sakura_petals" alpha 0.35

        for i, h in enumerate(PETALO_ORDEN):
            $ p = corcho_plan(h)
            fixed:
                xysize CORCHO_POL
                at corcho_colocar((212 + 374 * i, 338 + 22 * (i % 2)), p["giro"] * 2, 0.98, 1.0)
                add "ui/album/mapa_sombra.png" pos (-34, -28) alpha 0.35
                ## El hueco: la misma sala, algo más clara.
                add Solid("#FFFFFF", xysize=CORCHO_VENTANA) pos (CORCHO_BORDE, CORCHO_BORDE) alpha 0.10
                add "ui/album/mapa_polaroid.png"
                fixed:
                    xysize CORCHO_POL
                    at cort2_borra(r["caen"] + CORT2_MALO_ORDEN[i] * r["paso"])
                    use cort2_polaroid(p, fotos[h][0])
                add ("ui/album/washi_" + h + ".png") at corcho_colocar((180, 4), -4, 0.85, 1.0)

        ## La oscuridad sube desde abajo y deja sitio al título.
        for k in range(6):
            add Solid("#000000", xysize=(1920, 440 - 24 * k)) ypos (640 + 24 * k) alpha 0.20

        use cort2_textos(_("FINAL MALO"), _("Fuera de la lista"), _("Fin"), r, 960, 740, "#C9C9C9", "#FFFFFF")


transform cort2_gris:
    matrixcolor SaturationMatrix(0.0)

transform cort2_borra(espera):
    alpha 1.0
    pause espera
    ease 0.7 alpha 0.0


label cortinilla_cap2_mayo:
    call cort2_tarjeta("mayo") from _call_cort2_tarjeta_3
    return

label cortinilla_cap2_cumple:
    call cort2_tarjeta("cumple") from _call_cort2_tarjeta
    return

label cortinilla_cap2_fin:
    call cort2_tarjeta("fin") from _call_cort2_tarjeta_1
    return

label cortinilla_cap2_malo:
    call cort2_tarjeta("malo") from _call_cort2_tarjeta_2
    return


## Lo común de todas. clave = la de CORT2_RITMOS y la de su pantalla.
label cort2_tarjeta(clave):

    if not cort2_animar(clave):
        scene bg_negro
        return

    $ cort_qm_previo = quick_menu
    $ quick_menu = False
    window hide
    stop music fadeout 0.6

    ## Blindada mientras entra, como «Cita completada». Las del cumpleaños pasan página:
    ## en la del fin el álbum se cierra y la del final malo no suena.
    ## Los nombres, escritos enteros: así Ren'Py puede cargar las fotos por adelantado.
    if clave == "mayo":
        show screen cortinilla_cap2_mayo
    elif clave == "cumple":
        show screen cortinilla_cap2_cumple
    elif clave == "fin":
        show screen cortinilla_cap2_fin
    else:
        show screen cortinilla_cap2_malo
    $ citac_dismiss_previo = _dismiss_pause
    $ _dismiss_pause = False
    if clave in ("mayo", "cumple"):
        with pagina
    else:
        with Dissolve(PAGINA_TOTAL)
    $ _dismiss_pause = citac_dismiss_previo
    $ renpy.pause(CORT2_RITMOS[clave]["total"] - PAGINA_TOTAL)

    stop tarjeta fadeout 0.6
    scene bg_negro
    $ renpy.hide_screen("cortinilla_cap2_" + clave)
    with Dissolve(0.8)

    $ quick_menu = cort_qm_previo
    window auto

    return


label cortinilla_cap2_mayo_prueba:
    $ ui_estilo = "album"
    $ cort2_vistas = Cort2Vistas()
    scene bg_cuarto_mc_dia
    with dissolve
    call cortinilla_cap2_mayo from _call_cortinilla_cap2_mayo_prueba
    $ renpy.say(narrador, "Fin de la tarjeta.")
    return


label cortinilla_cap2_cumple_prueba:
    $ ui_estilo = "album"
    $ cort2_vistas = Cort2Vistas()
    scene bg_cuarto_mc_dia
    with dissolve
    call cortinilla_cap2_cumple from _call_cortinilla_cap2_cumple_prueba
    $ renpy.say(narrador, "Fin de la tarjeta.")
    return


## Cambia hub_visitadas_cap2 y tres ramas del Cap. 2: en una partida de prueba.
label cortinilla_cap2_fin_prueba:
    $ ui_estilo = "album"
    $ cort2_vistas = Cort2Vistas()
    $ hub_visitadas_cap2 = ["nino", "yotsuba", "miku"]
    $ nino_rama_cap2 = "calida"
    $ yotsuba_rama_cap2 = "tibia"
    $ miku_rama_cap2 = "calida"
    scene bg_departamento
    with dissolve
    call cortinilla_cap2_fin from _call_cortinilla_cap2_fin_prueba
    $ renpy.say(narrador, "Fin de la tarjeta.")
    return


label cortinilla_cap2_malo_prueba:
    $ ui_estilo = "album"
    $ cort2_vistas = Cort2Vistas()
    scene bg_departamento
    with dissolve
    call cortinilla_cap2_malo from _call_cortinilla_cap2_malo_prueba
    $ renpy.say(narrador, "Fin de la tarjeta.")
    return


## TODAS seguidas y sin tocar nada, en el orden del juego: jump cortinillas_cap2_prueba
## Un clic pasa a la siguiente. Cambia las citas del Cap. 2: en una partida de prueba.
label cortinillas_cap2_prueba:
    $ ui_estilo = "album"
    $ cort2_vistas = Cort2Vistas()
    $ hub_visitadas_cap2 = ["nino", "yotsuba", "miku"]
    $ quick_menu = False
    window hide
    call cortinilla_cap2_inicio from _call_cort2_todas_1
    $ prueba_i = 0
    while prueba_i < 5:
        $ cort2_vistas = Cort2Vistas()
        scene mapa_corcho_fondo
        with dissolve
        call cortinilla_encuentro(PETALO_ORDEN[prueba_i]) from _call_cort2_todas_2
        scene expression corcho_plan(PETALO_ORDEN[prueba_i])["fondo"]
        with pagina
        $ renpy.pause(0.6)
        $ prueba_i += 1
    call cortinilla_cap2_mayo from _call_cort2_todas_3
    call cortinilla_cap2_cumple from _call_cort2_todas_4
    call cortinilla_cap2_fin from _call_cort2_todas_5
    call cortinilla_cap2_malo from _call_cort2_todas_6
    $ quick_menu = True
    $ renpy.say(narrador, "Fin de las tarjetas del Capítulo 2.")
    return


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

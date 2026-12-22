################################################################################
##  18_puntos_control.rpy — Puntos de control automáticos (U11)
##
##  Un jugador pidió autoguardado. Ren'Py ya guarda solo en la página «Auto», pero
##  los jugadores no lo encuentran: en puntos fijos del guion, `$ punto_control()`
##  guarda allí (las ranuras que rotan; nunca toca las del jugador) y avisa en una
##  esquina. Sin pregunta en pantalla.
##
##  «CONTINUAR»: en los dos menús principales, con alguna partida guardada, el
##  renglón «Cargar» pasa a «Continuar» (idea de Adrian, 21/12/2026) y abre
##  continuar_elegir: la captura de la más reciente, «Seguir donde lo dejé»
##  (Continue(), la más reciente de cualquier página) o «Cargar» (la pantalla de
##  siempre). Sin partidas, el menú queda como antes.
##
##  DÓNDE: Cap. 1 (fin del prólogo, fin de la apertura, tras cada tarde, inicio del
##  Evento 6, cierre en cap1_continuara) y Cap. 2 (fin de la apertura, tras cada
##  cita en cap2_hub). Lo que aún no existe del Cap. 2 lleva `# U11: punto_control()`.
##  Nunca dentro de un final malo, de un minijuego ni de una animación.
##
##  AL CARGAR se sigue justo después del punto: el checkpoint blando de aquí es el
##  sitio al que vuelve la carga (GUIA_RENPY §3, «Puntos de control»).
##
##  PRUEBA: consola (Shift+O) → jump punto_control_prueba.
################################################################################

define PC_AVISO_DURA = 2.0       # segundos en pantalla, entrada y salida incluidas

## Con default existe desde el inicio: Ren'Py solo guarda en la partida las variables
## que ya cambiaron antes (ever_been_changed), y punto_control la pone en False solo
## mientras guarda (ver abajo).
default _greedy_rollback = True

init python:

    ## En el store, `renpy` es renpy.exports: estos dos van con alias propio.
    import renpy.game as _pc_game
    import renpy.loadsave as _pc_loadsave

    def punto_control():
        """Guarda en «Auto» y avisa. No hace nada en un Replay, en el menú, al
        cargar ni al rehacer (la partida ya está en este punto)."""
        if _in_replay or main_menu:
            return

        ## Al cargar, o al rehacer tras «Atrás», la partida ya pasó por aquí.
        rehacer = renpy.in_rollback() or _pc_game.after_rollback

        ## Blando: la carga vuelve aquí y no antes de la última decisión, y
        ## «Atrás» no se para en él (no es una línea que releer). Con datos, para que
        ## al rehacer cuente como rollback; se llama también al rehacer, para
        ## consumir su entrada y no dejar renpy.in_rollback() encendido.
        renpy.checkpoint(data="u11", hard=False)
        if rehacer:
            return

        ## Si Ren'Py está terminando su propio autoguardado (al elegir en un menú),
        ## force_autosave no haría nada: se espera a que acabe.
        _pc_loadsave.autosave_not_running.wait(5.0)
        ## Sin esto, la carga vuelve (greedy) hasta la última línea y repite lo de en
        ## medio (cortinilla, sello): esa animación apaga after_rollback y el punto
        ## guardaría otra vez. Ren'Py lee _greedy_rollback del store guardado al
        ## cargar; el rollback de la carga lo devuelve a su valor de antes.
        store._greedy_rollback = False
        renpy.force_autosave(take_screenshot=True, block=True)
        store._greedy_rollback = True

        if not renpy.is_skipping():
            renpy.show_screen("punto_control_aviso")

    def menu_continuar_visible():
        """«Continuar» sale en los menús solo si hay alguna partida (la misma
        regla que Continue(): cualquier ranura salvo las internas, con «_»)."""
        return renpy.newest_slot(r"[^_]") is not None


## El aviso: arriba a la izquierda, bajo la cinta del lugar. No es modal ni pausa
## nada. Cap. 1: una cinta del HUD; álbum: una tira de papel con washi.
screen punto_control_aviso():

    zorder 92

    $ animar = preferences.transitions != 0
    $ anim = pc_aviso_anim if animar else pc_aviso_fijo

    if ui_estilo == "album":
        fixed:
            pos (40, 104)
            fit_first True
            at anim

            frame:
                background Fixed(
                    Transform(Solid("#3E2E24"), alpha=0.18, xoffset=4, yoffset=6),
                    Tile("ui/album/papel.png"))
                padding (64, 12, 34, 14)
                text _("Punto de control guardado"):
                    font gui.libreta_font
                    size 32
                    color MJ_TINTA_PAPEL

            add "ui/album/washi_yotsuba.png":
                matrixcolor TintMatrix("#D9D2E6") * BrightnessMatrix(0.18) * SaturationMatrix(0.0)
                zoom 0.42
                rotate -62
                rotate_pad False
                anchor (0.5, 0.5)
                pos (26, 34)
    else:
        fixed:
            ypos 82
            use hud_cinta_vista(_("Punto de control guardado"), "", "flor", "#E8E0F2", "#2B1B3F", anim, False)

    timer PC_AVISO_DURA action Hide("punto_control_aviso")


## Tarjeta de «Continuar» (sobre el menú principal), con el estilo de cada menú.
screen continuar_elegir():

    modal True
    zorder 150

    default slot = renpy.newest_slot(r"[^_]")
    $ foto = renpy.slot_screenshot(slot) if slot else None
    $ cerrar = Hide("continuar_elegir", dissolve)
    $ seguir = [Hide("continuar_elegir"), Continue()]
    $ elegir = [Hide("continuar_elegir"), ShowMenu("load")]

    if menu_es_cap2():
        add Solid("#1B1026B0") at cort_aparece(0.0, 0.3)

        fixed:
            xysize (880, 760)
            align (0.5, 0.5)
            at cort_aparece(0.0, 0.3)

            add Frame("ui/album/polaroid.png", POLAROID_BORDE, POLAROID_BORDE, POLAROID_BORDE, POLAROID_BORDE + POLAROID_PIE)
            add Tile("ui/album/papel.png") pos (20, 20) xysize (840, 720)
            add "ui/album/washi_ichika.png" zoom 0.7 anchor (0.5, 0.5) pos (200, 14) rotate -6
            add "ui/album/washi_nino.png" zoom 0.7 anchor (0.5, 0.5) pos (680, 14) rotate 5

            if foto:
                add Transform(foto, fit="contain", xysize=(576, 324)) xalign 0.5 ypos 70

            button:
                xalign 0.5 ypos 440
                xysize (600, 90)
                background Transform(Frame("ui/album/mj_cinta.png", 40, 0, 40, 0), matrixcolor=TintMatrix("#FFB7C5"))
                hover_background Transform(Frame("ui/album/mj_cinta.png", 40, 0, 40, 0), matrixcolor=TintMatrix("#FF9FBE"))
                hover_sound audio.sfx_hover
                activate_sound audio.sfx_click
                action seguir
                text _("Seguir donde lo dejé") align (0.5, 0.5) font gui.libreta_font size 44 color MENU2_TINTA

            button:
                xalign 0.5 ypos 550
                xysize (420, 76)
                background Transform(Frame("ui/album/mj_cinta.png", 40, 0, 40, 0), matrixcolor=TintMatrix(PETALO_COLOR["nino"]))
                hover_background Transform(Frame("ui/album/mj_cinta.png", 40, 0, 40, 0), matrixcolor=TintMatrix(ui_mezclar(PETALO_COLOR["nino"], "#FFFFFF", 0.35)))
                hover_sound audio.sfx_hover
                activate_sound audio.sfx_click
                action elegir
                text _("Cargar") align (0.5, 0.5) font gui.libreta_font size 38 color MENU2_TINTA

            button:
                xalign 0.5 ypos 650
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
    else:
        add Solid("#0B0712CC")

        fixed:
            xalign 0.5
            yalign 0.5
            xysize (900, 720)

            add Transform(Frame("ui/opcion_neutra.png", 40, 40, 40, 40), matrixcolor=TintMatrix("#2B1B3F"))
            add Transform(Frame("ui/opcion_marco.png", 40, 40, 40, 40), matrixcolor=TintMatrix("#D9D2E6"))

            if foto:
                add Transform(foto, fit="contain", xysize=(576, 324)) xalign 0.5 ypos 60

            vbox:
                xalign 0.5
                ypos 420
                spacing 22
                use cinta_boton(_("Seguir donde lo dejé"), seguir, "ichika", 560, 72, 32)
                use cinta_boton(_("Cargar"), elegir, "nino", 560, 64, 28)
                use cinta_boton(_("Ahora no"), cerrar, "flor", 560, 56, 24)

    key "game_menu" action cerrar


transform pc_aviso_anim:
    xoffset -800
    ease 0.3 xoffset 0
    pause PC_AVISO_DURA - 0.6
    ease 0.3 xoffset -800

transform pc_aviso_fijo:
    xoffset 0


## PRUEBA — consola: jump punto_control_prueba. Lo enseña con los dos estilos y
## guarda dos veces en «Auto» (mira Cargar → A al acabar).
label punto_control_prueba:
    ## renpy.say: sin líneas nuevas que traducir.
    $ _estilo_antes = ui_estilo
    scene bg_negro
    $ ui_estilo = "cap1"
    $ renpy.say(narrador, "Prueba U11: estilo del Cap. 1.")
    $ punto_control()
    $ renpy.say(narrador, "¿Salió la cinta arriba a la izquierda?")
    $ ui_estilo = "album"
    $ renpy.say(narrador, "Prueba U11: estilo del álbum.")
    $ punto_control()
    $ renpy.say(narrador, "¿Salió la tira de papel?")
    $ ui_estilo = _estilo_antes
    return

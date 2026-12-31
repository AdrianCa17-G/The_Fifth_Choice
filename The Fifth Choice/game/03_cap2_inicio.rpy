################################################################################
##  03_cap2_inicio.rpy — Entrada del Capítulo 2.
##
##  cap2_inicio:      llega desde cap1_continuara (16_creditos.rpy) con el estado
##                    de la partida tal cual, si CAP2_DISPONIBLE es True.
##  cap2_desde_menu:  llega desde «Empezar el Capítulo 2» (menú principal) con el
##                    estado limpio: lo recupera de persistent.cap1_estado.
##  cap2_desde_v11:   llega desde la tarjeta cap2_aviso (06b_menu_cap2.rpy) quien
##                    terminó el Cap. 1 en la v1.1. Pregunta el domingo, lo único que
##                    aquella versión no guardó, y deja hecha persistent.cap1_estado.
##
##  Guion: docs/CAPITULO_2/CAP2_DEFINICION.md.
################################################################################

label cap2_desde_menu:
    $ cargar_estado_cap1()
    jump cap2_inicio


## Las opciones son las de evento_6 (02_cap1_evento6.rpy), palabra por palabra: ya
## están traducidas.
label cap2_desde_v11:
    $ cargar_estado_cap1(cap1_desde_v11())
    $ save_name = _("Capítulo 2")
    $ ui_estilo = "album"
    $ e6_p1 = e6_promesas[0].capitalize()
    $ e6_p2 = e6_promesas[1].capitalize()

    scene bg_cuarto_mc
    with dissolve
    play music hogar fadein 1.0 volume 0.6

    narrador "Sábado por la noche. Los exámenes ya habían terminado."

    menu:

        mc_pensamiento "Mañana es domingo. ¿Qué hago con un domingo libre?"

        "Llevar a Raiha a algún sitio.":
            $ e6_domingo = "raiha"

        "Contestar al grupo.":
            $ e6_domingo = "grupo"

        "Cumplir una promesa.":
            $ e6_domingo = "promesa"

            menu:

                mc_pensamiento "¿Por cuál empiezo?"

                "[e6_p1!t]":
                    $ e6_domingo_hermana = e6_promesas[0]

                "[e6_p2!t]":
                    $ e6_domingo_hermana = e6_promesas[1]

        "Dormir hasta tarde. Por una vez.":
            $ e6_domingo = "dormir"

    $ guardar_estado_cap1()
    $ renpy.block_rollback()
    jump cap2_inicio


## Mientras CAP2_DISPONIBLE sea False, aquí solo se llega por consola (jump cap2_inicio).
## Recorrido del esqueleto (C01): apertura → interc. 1 → hub 1 → … → cap3_inicio
## (03_cap2_apertura, _conexiones, _hubs, _<Hermana>, _beat_<Hermana>, _vispera,
## _cumpleanos y _cierre).
label cap2_inicio:
    $ save_name = _("Capítulo 2")
    $ ui_estilo = "album"
    jump cap2_apertura

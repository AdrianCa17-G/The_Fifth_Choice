################################################################################
##  03_cap2_inicio.rpy — Entrada del Capítulo 2.
##
##  cap2_inicio:      llega desde cap1_continuara (16_creditos.rpy) con el estado
##                    de la partida tal cual, si CAP2_DISPONIBLE es True.
##  cap2_desde_menu:  llega desde «Empezar el Capítulo 2» (menú principal) con el
##                    estado limpio: lo recupera de persistent.cap1_estado.
##
##  Guion: docs/CAPITULO_2/CAP2_DEFINICION.md.
################################################################################

label cap2_desde_menu:
    $ cargar_estado_cap1()
    jump cap2_inicio


label cap2_inicio:
    ## El Capítulo 2 aún no está escrito: de momento vuelve al menú principal.
    $ renpy.full_restart()

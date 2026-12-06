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


## Mientras CAP2_DISPONIBLE sea False, aquí solo se llega por consola (jump cap2_inicio).
## Recorrido del esqueleto (C01): apertura → interc. 1 → hub 1 → … → cap3_inicio
## (03_cap2_apertura, _conexiones, _hubs, _<Hermana>, _beat_<Hermana>, _vispera,
## _cumpleanos y _cierre).
label cap2_inicio:
    $ save_name = _("Capítulo 2")
    $ ui_estilo = "album"
    jump cap2_apertura

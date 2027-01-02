################################################################################
##  03_cap2_cierre.rpy — Barra, créditos y «Continuará» del Capítulo 2.
##
##  La barra (U06) es la de 14_progreso_chicas.rpy: con ui_estilo "album" sale
##  «páginas del álbum», con techo del 60 % y la leyenda. Créditos e inicio del
##  Cap. 3: marcadores de C09.
##  Guion: docs/CAPITULO_2/CAP2_DEFINICION.md §2 y §9.
################################################################################

label cap2_barra:
    call cortinilla_cap2_fin from _call_cortinilla_cap2_fin

    ## Solo lee puntos_*. Escribe persistent.prog_mejor (U07): es un máximo, y
    ## las elecciones quedan fijas (V01), así que volver atrás no lo infla.
    call progreso_chicas from _call_progreso_chicas_cap2
    jump cap2_creditos


label cap2_creditos:
    ## U11: punto_control()  ← cierre del Cap. 2, antes de créditos y «Continuará» (como
    ## cap1_continuara); C08 lo engancha con `$ punto_control()`.
    narrador "[[CAP2 · pendiente C09] Créditos del Capítulo 2"
    jump cap2_continuara


## «Continuará» del Cap. 2 en estilo álbum (continuara_album, 16_creditos.rpy).
label cap2_continuara:
    $ quick_menu = False
    $ renpy.block_rollback()
    call screen continuara_album with Dissolve(0.8)
    jump cap3_inicio


## Provisional: cuando empiece el Cap. 3 pasa a su propio 04_cap3_inicio.rpy.
label cap3_inicio:
    narrador "[[CAP2 · pendiente C09] Inicio del Capítulo 3"
    $ renpy.full_restart()

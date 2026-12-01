################################################################################
##  03_cap2_cierre.rpy — Barra, créditos y «Continuará» del Capítulo 2.
##
##  ESQUELETO (C01): marcadores provisionales; los sustituyen U06 (barra y «Continuará») y C09.
##  Guion: docs/CAPITULO_2/CAP2_DEFINICION.md §2 y §9.
################################################################################

label cap2_barra:
    narrador "[[CAP2 · pendiente U06] Barra «páginas del álbum» con leyenda"
    jump cap2_creditos


label cap2_creditos:
    narrador "[[CAP2 · pendiente C09] Créditos del Capítulo 2"
    jump cap2_continuara


label cap2_continuara:
    narrador "[[CAP2 · pendiente U06] «Continuará»"
    jump cap3_inicio


## Provisional: cuando empiece el Cap. 3 pasa a su propio 04_cap3_inicio.rpy.
label cap3_inicio:
    narrador "[[CAP2 · pendiente C09] Inicio del Capítulo 3"
    $ renpy.full_restart()

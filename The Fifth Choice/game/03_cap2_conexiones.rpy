################################################################################
##  03_cap2_conexiones.rpy — Las seis interconexiones del Capítulo 2.
##
##  ESQUELETO (C01): marcadores provisionales; los sustituyen G14 (1–3) y G15 (4–6).
##  Guion: docs/CAPITULO_2/CAP2_DEFINICION.md §3 y §7.
################################################################################

## Las que siguen a una cita (2, 4 y 6) leen a la hermana del hub como en el Cap. 1,
## pero con la rama del Cap. 2: $ rama_hub = rama_cap(destino, 2)  y  $ nombre_h = destino.capitalize()

label cap2_interconexion_1:
    narrador "[[CAP2 · pendiente G14] Interconexión 1 · apertura → hub 1"
    jump cap2_hub_1


label cap2_interconexion_2:
    $ rama_hub = rama_cap(destino, 2)
    $ nombre_h = destino.capitalize()
    narrador "[[CAP2 · pendiente G14] Interconexión 2 · cita de [nombre_h!t] ([rama_hub]) → beat de Yotsuba"
    jump cap2_beat_yotsuba


label cap2_interconexion_3:
    narrador "[[CAP2 · pendiente G14] Interconexión 3 · beat de Yotsuba → hub 2"
    jump cap2_hub_2


label cap2_interconexion_4:
    $ rama_hub = rama_cap(destino, 2)
    $ nombre_h = destino.capitalize()
    narrador "[[CAP2 · pendiente G15] Interconexión 4 · cita de [nombre_h!t] ([rama_hub]) → beat de Ichika"
    jump cap2_beat_ichika


label cap2_interconexion_5:
    narrador "[[CAP2 · pendiente G15] Interconexión 5 · beat de Ichika → hub 3"
    jump cap2_hub_3


label cap2_interconexion_6:
    $ rama_hub = rama_cap(destino, 2)
    $ nombre_h = destino.capitalize()
    narrador "[[CAP2 · pendiente G15] Interconexión 6 · cita de [nombre_h!t] ([rama_hub]) → beat de Miku"
    jump cap2_beat_miku

################################################################################
##  03_cap2_Ichika.rpy — Cita de Ichika · «La escena».
##
##  ESQUELETO (C01): marcador provisional; lo sustituye G03. Se llama desde cap2_hub y vuelve con return.
##  Guion: docs/CAPITULO_2/CAP2_DEFINICION.md §5.
################################################################################

## La escena escribe ichika_rama_cap2 y suma con sumar_punto (cálida 3, tibia 1, fría desaires_cap2 += 1).
label cap2_cita_ichika:
    narrador "[[CAP2 · pendiente G03] Cita de Ichika · «La escena»"
    $ ichika_visitada_cap2 = True
    return

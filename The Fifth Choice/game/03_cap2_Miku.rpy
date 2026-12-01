################################################################################
##  03_cap2_Miku.rpy — Cita de Miku · «La guía».
##
##  ESQUELETO (C01): marcador provisional; lo sustituye G04. Se llama desde cap2_hub y vuelve con return.
##  Guion: docs/CAPITULO_2/CAP2_DEFINICION.md §5.
################################################################################

## La escena escribe miku_rama_cap2 y suma con sumar_punto (cálida 3, tibia 1, fría desaires_cap2 += 1).
label cap2_cita_miku:
    narrador "[[CAP2 · pendiente G04] Cita de Miku · «La guía»"
    $ miku_visitada_cap2 = True
    return

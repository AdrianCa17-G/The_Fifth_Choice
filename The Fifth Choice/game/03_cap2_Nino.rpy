################################################################################
##  03_cap2_Nino.rpy — Cita de Nino · «La receta».
##
##  ESQUELETO (C01): marcador provisional; lo sustituye G05. Se llama desde cap2_hub y vuelve con return.
##  Guion: docs/CAPITULO_2/CAP2_DEFINICION.md §5.
################################################################################

## La escena escribe nino_rama_cap2 y suma con sumar_punto (cálida 3, tibia 1, fría desaires_cap2 += 1).
label cap2_cita_nino:
    narrador "[[CAP2 · pendiente G05] Cita de Nino · «La receta»"
    $ nino_visitada_cap2 = True
    return

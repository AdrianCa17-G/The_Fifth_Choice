################################################################################
##  03_cap2_Yotsuba.rpy — Cita de Yotsuba · «Un día sin cuenta».
##
##  ESQUELETO (C01): marcador provisional; lo sustituye G02. Se llama desde cap2_hub y vuelve con return.
##  Guion: docs/CAPITULO_2/CAP2_DEFINICION.md §5.
################################################################################

## La escena escribe yotsuba_rama_cap2 y suma con sumar_punto (cálida 3, tibia 1, fría desaires_cap2 += 1).
label cap2_cita_yotsuba:
    narrador "[[CAP2 · pendiente G02] Cita de Yotsuba · «Un día sin cuenta»"
    $ yotsuba_visitada_cap2 = True
    return

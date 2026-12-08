################################################################################
##  03_cap2_hubs.rpy — Los tres hubs del Capítulo 2.
##
##  MAPA PROVISIONAL (C03a): el de las bandas del Cap. 1 (mapa_hub con cap=2, sin
##  la línea del lugar) hasta el corcho con polaroids de U04.
##  Guion: docs/CAPITULO_2/CAP2_DEFINICION.md §3 y §5.
################################################################################

## Citas ya integradas. Las demás llevan a cap2_cita_pendiente hasta que entren
## (Miku en C03b; Nino e Itsuki en C04).
define CAP2_CITAS_LISTAS = ["yotsuba", "ichika"]


## Una cita por hermana y partida: el mapa bloquea con «VISITADA» las de
## hub_visitadas_cap2. Elegir un plan es renunciar a los otros cuatro de esta tarde.
## Cada cita marca su <h>_visitada_cap2 y vuelve con return; el hub solo apunta el orden.
label cap2_hub(n=1):

    scene bg_negro
    with pagina

    play music hub fadein 1.5

    $ quick_menu = False
    call screen mapa_hub(n, cap=2)
    $ quick_menu = True
    $ destino = _return

    stop music fadeout 0.8

    $ ui_escena("hub", destino)
    if destino in CAP2_CITAS_LISTAS:
        call expression ("cap2_cita_" + destino) from _call_expression_cap2_cita
    else:
        call cap2_cita_pendiente(destino) from _call_cap2_cita_pendiente
    $ ui_escena("normal")
    $ hub_visitadas_cap2.append(destino)
    return


## Provisional (C03a): plan del mapa cuya cita aún no está integrada. Hace lo
## mismo que haría la cita al acabar (marca la visita, sin rama ni puntos) y vuelve.
label cap2_cita_pendiente(hermana):
    $ nombre_h = hermana.capitalize()
    narrador "[[CAP2 · pendiente C03b/C04] Cita de [nombre_h!t]: aún no está integrada"
    $ setattr(store, hermana + "_visitada_cap2", True)
    return


label cap2_hub_1:
    call cap2_hub(1) from _call_cap2_hub_1
    jump cap2_interconexion_2


label cap2_hub_2:
    call cap2_hub(2) from _call_cap2_hub_2
    jump cap2_interconexion_4


label cap2_hub_3:
    call cap2_hub(3) from _call_cap2_hub_3
    jump cap2_interconexion_6

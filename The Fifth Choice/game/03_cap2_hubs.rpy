################################################################################
##  03_cap2_hubs.rpy — Los tres hubs del Capítulo 2.
##
##  ESQUELETO (C01): solo la elección de la hermana. Mapa provisional en C03a, corcho en U04.
##  Guion: docs/CAPITULO_2/CAP2_DEFINICION.md §3.
################################################################################

## Orden canónico del menú del hub.
define HERMANAS_CAP2 = ["ichika", "nino", "miku", "yotsuba", "itsuki"]


## Una cita por hermana y partida: el hub solo ofrece las que no han tenido la suya.
## Cada cita es independiente (cap2_cita_<hermana>) y sirve en cualquiera de los tres huecos.
label cap2_hub:
    ## shortcut: menú con los nombres, sin texto nuevo que traducir; C03a lo cambia por el mapa.
    $ destino = renpy.display_menu([(h.capitalize(), h) for h in HERMANAS_CAP2 if h not in hub_visitadas_cap2])
    call expression ("cap2_cita_" + destino) from _call_expression_cap2_cita
    $ hub_visitadas_cap2.append(destino)
    return


label cap2_hub_1:
    call cap2_hub from _call_cap2_hub_1
    jump cap2_interconexion_2


label cap2_hub_2:
    call cap2_hub from _call_cap2_hub_2
    jump cap2_interconexion_4


label cap2_hub_3:
    call cap2_hub from _call_cap2_hub_3
    jump cap2_interconexion_6

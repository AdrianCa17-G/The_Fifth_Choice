################################################################################
##  03_cap2_hubs.rpy — Los tres hubs del Capítulo 2.
##
##  MAPA (U04a): el corcho «Flor de rutas» (mapa_corcho, hub_corcho.rpy) con el
##  estilo álbum; sin él (entrada por consola sin cap2_inicio), el de bandas del
##  Cap. 1 (mapa_hub con cap=2). Al volver de la cita, «Cita completada» (U04b).
##  Guion: docs/CAPITULO_2/CAP2_DEFINICION.md §3 y §5.
################################################################################

## Citas integradas (las cinco desde C04). cap2_cita_pendiente se queda para las
## partidas guardadas dentro de él.
define CAP2_CITAS_LISTAS = ["yotsuba", "ichika", "miku", "nino", "itsuki"]


## Una cita por hermana y partida: el mapa bloquea con «VISITADA» las de
## hub_visitadas_cap2. Elegir un plan es renunciar a los otros cuatro de esta tarde.
## Cada cita marca su <h>_visitada_cap2 y vuelve con return; el hub solo apunta el orden.
label cap2_hub(n=1):

    ## La página gira hacia el corcho vacío y las polaroids se clavan encima.
    if ui_estilo == "album":
        scene mapa_corcho_fondo
        with pagina
    else:
        scene bg_negro
        with pagina

    play music hub fadein 1.5

    $ quick_menu = False
    if ui_estilo == "album":
        call screen mapa_corcho(n)
    else:
        call screen mapa_hub(n, cap=2)
    $ quick_menu = True
    $ destino = _return

    stop music fadeout 0.8

    ## U15: la tarjeta se queda puesta y la pasa como hoja el `with pagina` de la cita.
    call cortinilla_encuentro(destino) from _call_cortinilla_encuentro

    $ ui_escena("hub", destino)
    if destino in CAP2_CITAS_LISTAS:
        call expression ("cap2_cita_" + destino) from _call_expression_cap2_cita
    else:
        call cap2_cita_pendiente(destino) from _call_cap2_cita_pendiente
    $ ui_escena("normal")
    $ hub_visitadas_cap2.append(destino)
    call cita_completada from _call_cita_completada
    ## U11: punto de control tras cada cita (una línea cubre las tres). Va antes de la
    ## comprobación del final malo (C10, en cap2_hub_2 y cap2_hub_3): quien cargue
    ## tras la cita 2 con dos frías entra en la variante A, como en el Cap. 1.
    $ punto_control()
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


## PRUEBA — consola (Shift+O): jump cap2_citas_prueba. Fuerza la rama del Cap. 1 (la
## llegada y sus ecos) y juega la cita; la del Cap. 2 se elige en su decisión.
## Menús con renpy.display_menu y texto con renpy.say: no generan líneas que traducir.
label cap2_citas_prueba:
    $ ui_estilo = "album"
    $ prueba_h = renpy.display_menu([("Ichika", "ichika"), ("Nino", "nino"), ("Miku", "miku"), ("Yotsuba", "yotsuba"), ("Itsuki", "itsuki")])
    $ prueba_r = renpy.display_menu([("Cap. 1 cálida", "calida"), ("Cap. 1 tibia", "tibia"), ("Cap. 1 fría", "fria"), ("No visitada", "no")])
    $ setattr(store, prueba_h + "_visitada_cap1", prueba_r != "no")
    if prueba_r == "no":
        $ prueba_r = None
    $ setattr(store, prueba_h + "_rama_cap1", prueba_r)
    if prueba_h == "nino":
        $ nino_rama_beat = prueba_r
    call expression ("cap2_cita_" + prueba_h) from _call_cap2_citas_prueba
    $ renpy.say(narrador, "Fin: %s, rama %s, %d puntos." % (prueba_h, rama_cap(prueba_h, 2), getattr(store, "puntos_" + prueba_h)))
    return

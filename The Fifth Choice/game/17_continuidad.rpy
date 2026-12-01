################################################################################
##  17_continuidad.rpy — El estado del Cap. 1 pasa al Cap. 2.
##
##  cap1_continuara (16_creditos.rpy) guarda una copia en persistent.cap1_estado
##  antes del rol de créditos (nunca dentro de un Replay). Desde el menú principal,
##  «Empezar el Capítulo 2» la devuelve al store con cargar_estado_cap1() y entra
##  en cap2_inicio (03_cap2_inicio.rpy). Ver docs/CAPITULO_1/CAP1.md, «Continuidad
##  con el Cap. 2».
##
##  PRUEBA — consola (Shift+O), al terminar el Cap. 1:
##    persistent.cap1_estado
##    cap1_estado_faltan()      # [] = están todas las variables
################################################################################

## True cuando el Cap. 2 se pueda jugar: cap1_continuara salta a cap2_inicio y el
## menú principal enseña «Empezar el Capítulo 2».
define CAP2_DISPONIBLE = False

default persistent.cap1_estado = None

init python:

    ## Variables del Cap. 1 que lee el Cap. 2 (CAP2_DEFINICION.md §12). Todas
    ## tienen su `default` en 00_definiciones.rpy, salvo las e6_disculpa/e6_domingo
    ## (02_cap1_evento6.rpy) y chat_opcion (15_chat_grupo.rpy).
    CAP1_ESTADO_VARS = [
        "nombre_jugador",
        "puntos_ichika", "puntos_nino", "puntos_miku", "puntos_yotsuba", "puntos_itsuki",
        "primera_conexion", "primera_decision_hecha",
        "ichika_rama_cap1", "nino_rama_cap1", "miku_rama_cap1", "yotsuba_rama_cap1", "itsuki_rama_cap1",
        "ichika_visitada_cap1", "nino_visitada_cap1", "miku_visitada_cap1", "yotsuba_visitada_cap1", "itsuki_visitada_cap1",
        "nino_rama_beat", "clima_cap1", "desaires_cap1",
        "e6_estado_entrada", "e6_promesas", "e6_disculpa_pendiente", "e6_domingo", "e6_domingo_hermana",
        "chat_opcion", "mc_motivo", "hub_visitadas",
        "eco_rendirse", "eco_azotea", "eco_cena", "eco_almuerzo", "eco_fechas",
    ]

    def cap1_copiar(valor):
        ## Las listas se copian: si no, la copia y la partida compartirían la misma lista.
        if isinstance(valor, list):
            return list(valor)
        return valor

    def guardar_estado_cap1():
        """Copia el estado del Cap. 1 a persistent.cap1_estado. No hace nada en un Replay."""
        if store._in_replay:
            return
        estado = {}
        for nombre in CAP1_ESTADO_VARS:
            estado[nombre] = cap1_copiar(getattr(store, nombre))
        persistent.cap1_estado = estado
        renpy.save_persistent()

    def cargar_estado_cap1():
        """Devuelve al store la copia guardada al final del Cap. 1."""
        estado = persistent.cap1_estado
        if not estado:
            return
        for nombre in CAP1_ESTADO_VARS:
            if nombre in estado:
                setattr(store, nombre, cap1_copiar(estado[nombre]))

    def cap1_estado_faltan():
        """Prueba: variables de la lista que no están en la copia guardada."""
        estado = persistent.cap1_estado
        if not estado:
            return list(CAP1_ESTADO_VARS)
        faltan = []
        for nombre in CAP1_ESTADO_VARS:
            if nombre not in estado:
                faltan.append(nombre)
        return faltan

    def rama_cap(hermana, cap):
        """Rama de una hermana en el capítulo `cap` (1 o 2). rama_de() sigue leyendo solo el Cap. 1."""
        return getattr(store, hermana + "_rama_cap" + str(cap), None)

    def contar_ramas_cap(tipo, cap):
        """Cuántas hermanas tienen la rama `tipo` en el capítulo `cap`. contar_ramas() sigue leyendo solo el Cap. 1."""
        total = 0
        for hermana in ["ichika", "nino", "miku", "yotsuba", "itsuki"]:
            if rama_cap(hermana, cap) == tipo:
                total += 1
        return total

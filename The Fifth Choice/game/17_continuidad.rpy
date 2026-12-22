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

    def cargar_estado_cap1(estado=None):
        """Devuelve al store la copia guardada al final del Cap. 1 (o la que se pase)."""
        if estado is None:
            estado = persistent.cap1_estado
        if not estado:
            return
        for nombre in CAP1_ESTADO_VARS:
            if nombre in estado:
                setattr(store, nombre, cap1_copiar(estado[nombre]))

    ## --- Quien terminó el Cap. 1 antes de que existiera cap1_estado (v1.1) ------
    ## La v1.1 ya guardaba persistent.foto_hub3 (Extras → Repetir → Semana de
    ## exámenes). Desde ahí hasta el final no cambian ni los puntos ni las ramas: lo
    ## demás sale con las mismas reglas del Cap. 1. Solo falta el domingo, que se
    ## pregunta en cap2_desde_v11 (03_cap2_inicio.rpy).

    def cap1_desde_v11():
        """Estado del Cap. 1 sacado de la foto de la v1.1, o None si no sirve."""
        foto = persistent.foto_hub3
        ramas = ("calida", "tibia", "fria")
        if not foto or foto.get("despido_cap1") or foto.get("nino_rama_beat") not in ramas:
            return None

        vistas = []
        for h in E6_ORDEN_EXAMEN:
            if foto.get(h + "_rama_cap1") in ramas:
                vistas.append(foto[h + "_rama_cap1"])
        if len(vistas) != 3 or vistas.count("fria") > 1:
            return None

        estado = {}
        for nombre in CAP1_ESTADO_VARS:
            if nombre in foto:
                estado[nombre] = cap1_copiar(foto[nombre])

        ## = cap1_interconexion_6 (clima) y e6_iniciar (entrada y promesas).
        estado["clima_cap1"] = "mixta"
        estado["e6_estado_entrada"] = "mixto"
        if vistas.count("fria") == 0 and vistas.count("calida") >= 2:
            estado["clima_cap1"] = "buena"
            estado["e6_estado_entrada"] = "bueno"
        if foto.get("maruo_ultimatum"):
            estado["e6_estado_entrada"] = "superado"
        estado["e6_promesas"] = []
        for h in E6_ORDEN_EXAMEN:
            if foto.get(h + "_rama_cap1") not in ramas:
                estado["e6_promesas"].append(h)
        estado["e6_disculpa_pendiente"] = True      # e6_intento pasa siempre
        return estado

    _cap2_aviso = {"cerrado": False}

    def cap2_aviso_pendiente():
        """¿Enseñar «Continúa al Capítulo 2» (cap2_aviso) en el menú del Cap. 1?"""
        return (CAP2_DISPONIBLE and bool(persistent.cap1_completado)
                and not persistent.cap1_estado and not _cap2_aviso["cerrado"])

    def cap2_aviso_cerrar():
        """Hasta la próxima vez que se abra el juego."""
        _cap2_aviso["cerrado"] = True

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

    def marca_beat(hermana):
        """Rama que marca la llegada de un beat (también la usan miku_c2 y los celos de G15):
        la del Cap. 2 si su cita ya pasó; si no, la del Cap. 1; None si nunca la visitó."""
        if getattr(store, hermana + "_visitada_cap2", False):
            return rama_cap(hermana, 2)
        if getattr(store, hermana + "_visitada_cap1", False):
            return rama_de(hermana)
        return None

    def contar_ramas_cap(tipo, cap):
        """Cuántas hermanas tienen la rama `tipo` en el capítulo `cap`. contar_ramas() sigue leyendo solo el Cap. 1."""
        total = 0
        for hermana in ["ichika", "nino", "miku", "yotsuba", "itsuki"]:
            if rama_cap(hermana, cap) == tipo:
                total += 1
        return total

################################################################################
##  10_mj_miku_cap2.rpy — M4 · ¿Qué le pasó al pastel? (Cap. 2, cumpleaños)
##
##  Verbo: DEDUCCIÓN. M07a (25/12/2026), con el diseño de M01b:
##  docs/MINIJUEGOS/MJ_MIKU_CAP2.md. Nivel base y caída tras un fallo: regla A del
##  Cap. 2 (mj_nivel(2), mj_hasta en 10_minijuegos.rpy). Sin reloj.
##
##  Fases: intro (solo el primer intento) → examina ↔ bien, tres castellas → cierre
##  (el cartel en blanco). Cada error deja SIEMPRE todas sus señales: lo que se ve es
##  la suma de las de sus culpables, y no se escribe a mano en ninguna partida.
##  Fallo: se pierde una oportunidad y sale una sola razón (m4_razon). Sin
##  oportunidades, el siguiente intento trae otra partida.
##  Al cambiar una señal o una partida: m4_autocomprobar() (la llama la prueba).
##
##  Uso:     call mj_ejecutar("m4", "miku")  →  cumple_mj["miku"]
##           datos = {errores, partida, cartel}; cartel = "miku" / "dos" / "tocar", y
##           None si se saltó (leerlo con .get: sin jugar, datos va vacío).
##  Prueba:  jump mj_probar_miku_cap2  (consola Shift+O)
##
##  [NUEVO] arte provisional:
##    · la castella (A26): images/mj_m4/<nombre>, .webp o .png, 512×512, transparente.
##      Tres por fuera y seis por dentro (ficha, §11). La que falte se dibuja con
##      formas; la negra y la pálida salen por matrixcolor.
##    · chibis con la ropa de calle (A12): hoy los del Cap. 1.
################################################################################

define M4_T_GUARDA = 0.5        ## tras cambiar de fase, el botón no responde a un doble clic
define M4_T_MOTIVO = 3.5        ## lo que dura en el globo cada motivo de Miku
define M4_BOTON_Y = 846         ## el botón principal no se mueve entre fases (acaba en 926)
define M4_IZQ = (450, 620)      ## vitrina y cartel: x, ancho
define M4_DER = (1100, 770)     ## lista de errores: x, ancho (acaba en 1870)
define M4_FILA = 72             ## alto de una fila: 8 × 72 + 7 × 6 = 618 (de 214 a 832)
define M4_LADO = 270            ## castella en la vitrina

## Las señales: (dónde se ve, palabra, aviso si queda sin explicar). La palabra es la
## misma en el cartel, en la lista y en los avisos: sin sinónimos.
define M4_SENALES = {
    "negra":    ("arriba", _("negra"), _("Eso no explica lo negro.")),
    "hundida":  ("arriba", _("hundida"), _("Eso no explica lo hundido.")),
    "palida":   ("arriba", _("pálida"), _("Eso no explica lo pálido.")),
    "cruda":    ("dentro", _("cruda"), _("Eso no explica lo crudo.")),
    "seca":     ("dentro", _("seca"), _("Eso no explica lo seco.")),
    "apretada": ("dentro", _("apretada"), _("Eso no explica lo apretado.")),
    "salada":   ("sabor", _("salada"), _("Eso no explica lo salado.")),
    "nada":     ("sabor", _("no sabe a nada"), _("Eso no explica que no sepa a nada.")),
}

## Los errores, en el orden de la lista: (clave, nombre, {señal que deja: aviso si no
## está}, lo que dice Miku al acertar).
define M4_ERRORES = [
    ("horno", _("Horno a 230"),
        {"negra": _("Si fuera el horno a 230, estaría negra. Y no lo está."),
         "cruda": _("Si fuera el horno a 230, estaría cruda. Y no lo está.")},
        _("Estaba puesto para la comida de Nino. A 160. Sin prisa.")),
    ("abrir", _("Abrir el horno a medias"),
        {"hundida": _("Si hubiera abierto el horno, estaría hundida. Y no lo está."),
         "cruda": _("Si hubiera abierto el horno, estaría cruda. Y no lo está.")},
        _("Solo quería ver cómo iba.")),
    ("antes", _("Sacarla antes de tiempo"),
        {"palida": _("Si la hubiera sacado antes, estaría pálida. Y no lo está."),
         "cruda": _("Si la hubiera sacado antes, estaría cruda. Y no lo está.")},
        _("Quise que saliera rápido.")),
    ("demas", _("Dejarla de más"),
        {"negra": _("Si la hubiera dejado de más, estaría negra. Y no lo está."),
         "seca": _("Si la hubiera dejado de más, estaría seca. Y no lo está.")},
        _("Te estaba contando lo de Kawanakajima.")),
    ("huevos", _("Huevos poco batidos"),
        {"hundida": _("Si fueran los huevos, estaría hundida. Y no lo está."),
         "apretada": _("Si fueran los huevos, estaría apretada. Y no lo está.")},
        _("Se me cansó el brazo.")),
    ("harina", _("Demasiada harina"),
        {"seca": _("Si fuera la harina, estaría seca. Y no lo está."),
         "apretada": _("Si fuera la harina, estaría apretada. Y no lo está.")},
        _("Se me fue la mano.")),
    ("azucar", _("Poco azúcar"),
        {"palida": _("Si le faltara azúcar, estaría pálida. Y no lo está."),
         "nada": _("Si le faltara azúcar, no sabría a nada. Y a algo sabe.")},
        _("No quise pasarme.")),
    ("frasco", _("El otro frasco"),
        {"salada": _("Si fuera el otro frasco, estaría salada. Y no lo está.")},
        _("Nino los cambió de sitio.")),
]

## Lo que dice Miku al probarla (la clave "" es «bien»).
define M4_SABOR = {
    "salada": _("Está salada."),
    "nada": _("No sabe a nada."),
    "": _("De sabor, bien."),
}

## Las partidas de cada nivel (0 asistida, 1 media, 2 difícil): (clave, los dos
## sospechosos que nunca son, culpables de cada castella). En media y difícil la lista
## lleva los ocho errores. En difícil, la segunda sale tapada con azúcar.
define M4_PARTIDAS = [
    [
        ("A1", ["abrir", "antes"], [["horno"], ["frasco"], ["huevos"]]),
        ("A2", ["horno", "demas"], [["abrir"], ["harina"], ["azucar"]]),
        ("A3", ["harina", "horno"], [["demas"], ["antes"], ["frasco"]]),
    ],
    [
        ("M1", [], [["frasco"], ["horno", "huevos"], ["abrir", "azucar"]]),
        ("M2", [], [["horno"], ["abrir", "azucar"], ["demas", "huevos"]]),
        ("M3", [], [["harina"], ["abrir", "azucar"], ["antes", "huevos"]]),
    ],
    [
        ("D1", [], [["horno", "huevos"], ["harina", "frasco"], ["abrir", "azucar"]]),
        ("D2", [], [["antes", "huevos"], ["demas", "harina"], ["abrir", "azucar"]]),
        ("D3", [], [["antes", "azucar"], ["demas", "frasco"], ["horno", "huevos"]]),
    ],
]

define M4_PIEZAS = [_("PIEZA 1"), _("PIEZA 2"), _("PIEZA 3")]

define M4_CIERRE = [
    (_("Hecha por Miku."), "miku"),
    (_("Hecha por los dos."), "dos"),
    (_("Se ruega tocar."), "tocar"),
]

## Clave de la partida que fuerza la etiqueta de prueba; None = al azar.
default m4_partida_prueba = None

style m4_tinta is default:
    font gui.libreta_font
    size 28
    color "#2F2A44"

style m4_senal is m4_tinta:
    size 22

style m4_rotulo is m4_tinta:
    size 22
    color "#2C6E91"


init python:

    import itertools

    ## --- Reglas ---

    def m4_tapada(nivel, k):
        return nivel == 2 and k == 1

    def m4_senales(claves, tapada=False):
        """Señales que dejan esos errores, en el orden de M4_SENALES. Con la castella
        tapada, sin las de arriba: no se ven."""
        deja = []
        for x in M4_ERRORES:
            if x[0] in claves:
                deja += list(x[2])
        res = []
        for s in M4_SENALES:
            if s in deja and not (tapada and M4_SENALES[s][0] == "arriba"):
                res.append(s)
        return res

    def m4_lista(nivel, partida):
        """Los sospechosos de la partida, en el orden de M4_ERRORES."""
        todos = [x[0] for x in M4_ERRORES]
        if nivel > 0:
            return todos
        salen = list(partida[1])
        for culpables in partida[2]:
            salen += culpables
        return [c for c in todos if c in salen]

    def m4_razon(elegidos, culpables, tapada):
        """Por qué no fueron esos: primero, una señal que habrían dejado y no está; si
        no, una que se queda sin explicar. None si lo explican todo."""
        hay = m4_senales(culpables, tapada)
        for x in M4_ERRORES:
            if x[0] in elegidos:
                for s in m4_senales([x[0]], tapada):
                    if s not in hay:
                        return x[2][s]
        explicadas = m4_senales(elegidos, tapada)
        for s in hay:
            if s not in explicadas:
                return M4_SENALES[s][2]
        return None

    def m4_autocomprobar():
        """Las comprobaciones de la ficha (§5) sobre las nueve partidas: una sola
        respuesta por castella y un aviso para cada respuesta equivocada."""
        for x in M4_ERRORES:
            for s in x[2]:
                e6_verificar(s in M4_SENALES, "M4: señal desconocida en " + x[0] + ": " + s)
        tabla = MJ_PARAMS["m4"]
        niveles = [tabla["dificil"], tabla["media"], tabla["asistida"],
                   mj_mezclar(tabla["dificil"], tabla["asistida"], 0.5),
                   mj_mezclar(tabla["media"], tabla["asistida"], 0.5)]
        for p in niveles:
            e6_verificar(p["partida"] in (0, 1, 2), "M4: nivel de partida inválido: " + str(p["partida"]))
        cuantos = [[1, 1, 1], [1, 2, 2], [2, 2, 2]]
        for nivel in range(3):
            for partida in M4_PARTIDAS[nivel]:
                clave = partida[0]
                e6_verificar([len(c) for c in partida[2]] == cuantos[nivel], "M4: " + clave + " no lleva los culpables de su nivel.")
                quedan = m4_lista(nivel, partida)
                e6_verificar(len(quedan) == [5, 8, 8][nivel], "M4: " + clave + " no lleva los sospechosos de su nivel.")
                for k in range(3):
                    culpables = partida[2][k]
                    donde = clave + ", castella " + str(k + 1)
                    tapada = m4_tapada(nivel, k)
                    todas = m4_senales(culpables)
                    for a, b in (("negra", "palida"), ("cruda", "seca"), ("salada", "nada")):
                        e6_verificar(not (a in todas and b in todas), "M4: señales que se contradicen en " + donde)
                    for c in culpables:
                        e6_verificar(c in quedan, "M4: " + c + " no está en la lista en " + donde)
                    for elegidos in itertools.combinations(quedan, len(culpables)):
                        razon = m4_razon(elegidos, culpables, tapada)
                        if sorted(elegidos) == sorted(culpables):
                            e6_verificar(razon is None, "M4: la respuesta buena da un aviso en " + donde)
                        else:
                            e6_verificar(razon is not None, "M4: más de una respuesta en " + donde + ": " + " + ".join(elegidos))
                    quedan = [c for c in quedan if c not in culpables]

    ## --- La castella: la imagen de A26 en cuanto exista; si no, formas ---

    def m4_imagen(nombre):
        for ext in (".webp", ".png"):
            ruta = "images/mj_m4/" + nombre + ext
            if renpy.loadable(ruta):
                return Transform(ruta, xysize=(512, 512))
        return None

    def m4_fuera(senales=(), tapada=False):
        """La castella por fuera, 512×512. Sin señales es la que sale bien."""
        nombre = "fuera_lisa"
        if tapada:
            nombre = "fuera_azucar"
        elif "hundida" in senales:
            nombre = "fuera_hundida"
        d = m4_imagen(nombre)
        if d is None:
            d = m4_formas_fuera(nombre)
        if tapada:
            return d
        if "negra" in senales:
            return Transform(d, matrixcolor=TintMatrix("#3F3436"))
        if "palida" in senales:
            return Transform(d, matrixcolor=SaturationMatrix(0.35) * BrightnessMatrix(0.08))
        return d

    def m4_dentro(senales=()):
        """El corte de cerca, 512×512."""
        nombre = "dentro"
        for s in ("cruda", "seca", "apretada"):
            if s in senales:
                nombre += "_" + s
        if nombre == "dentro":
            nombre = "dentro_bien"
        d = m4_imagen(nombre)
        if d is None:
            d = m4_formas_dentro(nombre)
        return d

    def m4_formas_fuera(nombre):
        piezas = [Solid("#FFFFFF", xsize=432, ysize=14, xpos=40, ypos=406)]
        corteza = "#B9702E"
        if nombre == "fuera_azucar":
            corteza = "#FBF8F2"
        for i in range(32):
            hondo = 0
            if nombre == "fuera_hundida":
                hondo = int(100 * (1.0 - ((i - 15.5) / 16.0) ** 2))
            piezas.append(Solid("#F2CB6C", xsize=12, ysize=226 - hondo, xpos=64 + i * 12, ypos=180 + hondo))
            piezas.append(Solid(corteza, xsize=12, ysize=52, xpos=64 + i * 12, ypos=180 + hondo))
        return Fixed(*piezas, xysize=(512, 512))

    def m4_formas_dentro(nombre):
        miga = "#F6DA88"
        poro = "#D9B257"
        if "seca" in nombre:
            miga = "#EADFC0"
            poro = "#B8A67C"
        piezas = [Solid(miga, xsize=384, ysize=300, xpos=64, ypos=106)]
        if "cruda" in nombre:
            piezas.append(Solid("#E3A52F", xsize=264, ysize=170, xpos=124, ypos=190))
            piezas.append(Solid("#F3C75B", xsize=170, ysize=10, xpos=150, ypos=212))
        if "apretada" in nombre:
            for i in range(11):
                piezas.append(Solid(poro, xsize=360, ysize=5, xpos=76, ypos=124 + i * 26))
        else:
            for i in range(24):
                piezas.append(Solid(poro, xsize=14, ysize=14, xpos=88 + (i % 6) * 62 + (i // 6 % 2) * 24, ypos=130 + (i // 6) * 70))
        if "seca" in nombre:
            for x, y, alto in ((150, 106, 120), (262, 180, 150), (356, 106, 90)):
                piezas.append(Solid("#8A7850", xsize=6, ysize=alto, xpos=x, ypos=y))
        return Fixed(*piezas, xysize=(512, 512))

    ## --- Estado vivo ---

    class MJM4(object):
        """Estado vivo de ¿Qué le pasó al pastel? Lo crea la screen (default), no se
        guarda: al cargar, el intento empieza otra vez."""

        def __init__(self, params, con_intro):
            self.p = params
            self.reloj = MJReloj()
            self.globo = MJGlobo("miku")
            self.nivel = int(params["partida"])
            ## El intento perdido deja su partida en los datos: el siguiente es otra.
            previa = store.mj_estado["datos"].get("partida")
            opciones = [x for x in M4_PARTIDAS[self.nivel] if x[0] != previa]
            self.partida = renpy.random.choice(opciones)
            for x in opciones:
                if x[0] == store.m4_partida_prueba:
                    self.partida = x
            self.lista = m4_lista(self.nivel, self.partida)
            self.oport = int(params["oportunidades"])
            self.errores = 0
            self.arreglados = []
            self.img_silueta = Transform(m4_fuera(), matrixcolor=TintMatrix("#3A3348"))
            self.empezar(0)
            if con_intro:
                self.cambiar("intro")

        ## --- lectura ---

        def culpables(self):
            return self.partida[2][self.k]

        def tapada(self):
            return m4_tapada(self.nivel, self.k)

        def hechas(self):
            if self.fase == "bien":
                return self.k + 1
            return self.k

        def fallo(self):
            """La respuesta marcada es la que acaba de fallar: se ve su razón."""
            return self.razon != "" and sorted(self.marcas) == self.fallada

        def expresion(self):
            estado = ""
            if self.fase == "bien":
                estado = "feliz"
            elif self.fallo():
                estado = "triste"
            return mj_chibi_expresion(self.hechas(), 3, estado)

        def anim(self):
            if self.fase == "bien":
                return "salto"
            if self.fallo():
                return "tiembla"
            return "quieto"

        def cartel(self, zona):
            """Las señales de esa línea del cartel; None si todavía no se sabe."""
            if zona == "dentro" and not self.cortada:
                return None
            if zona == "sabor" and not self.probada:
                return None
            return [s for s in m4_senales(self.culpables()) if M4_SENALES[s][0] == zona]

        def iluminadas(self):
            """Asistencia: lo que dejaría lo marcado."""
            if not self.p["senales"]:
                return []
            return m4_senales(self.marcas)

        def listo(self):
            """«Fue eso» responde. La respuesta que acaba de fallar no se repite: un
            doble clic costaría otra oportunidad."""
            return self.cortada and self.probada and len(self.marcas) == len(self.culpables()) and not self.fallo()

        def en_guarda(self):
            return self.reloj.t - self.t_fase < M4_T_GUARDA

        def pista(self):
            """La línea bajo el número: qué toca hacer ahora."""
            if self.fase == "perdido":
                return _("Sin oportunidades. Las próximas castellas serán otras.")
            if self.fase == "bien":
                return _("Ya está arreglado. No vuelve a pasar.")
            if not self.cortada or not self.probada:
                return _("Córtala y que la pruebe Miku. Después, toca lo que falló.")
            if len(self.marcas) > len(self.culpables()):
                return _("Elegiste de más. Toca otra vez para quitar.")
            return _("Toca en la lista lo que falló.")

        def datos(self, cartel=None):
            return {"errores": self.errores, "partida": self.partida[0], "cartel": cartel}

        ## --- acciones ---

        def cambiar(self, fase):
            self.fase = fase
            self.t_fase = self.reloj.t

        def empezar(self, k):
            """Sale la castella k (0, 1, 2)."""
            self.k = k
            self.cortada = False
            self.probada = False
            self.marcas = []
            self.fallada = []
            self.razon = ""
            self.motivos = []
            self.img_fuera = m4_fuera(m4_senales(self.culpables()), self.tapada())
            self.img_dentro = m4_dentro(m4_senales(self.culpables()))
            self.cambiar("examina")

        def cortar(self):
            self.cortada = True

        def probar(self):
            self.probada = True
            sabor = ""
            for s in self.cartel("sabor"):
                sabor = s
            self.globo.poner(M4_SABOR[sabor])

        def tocar(self, clave):
            if clave in self.marcas:
                self.marcas.remove(clave)
            else:
                self.marcas.append(clave)

        def responder(self):
            """«Fue eso»."""
            if sorted(self.marcas) == sorted(self.culpables()):
                mj_sfx("acierto")
                self.arreglados += self.culpables()
                self.motivos = [x[3] for x in M4_ERRORES if x[0] in self.marcas]
                self.marcas = []
                self.razon = ""
                self.globo.restante = 0.0
                self.cambiar("bien")
                return
            mj_sfx("fallo")
            self.errores += 1
            self.oport -= 1
            self.fallada = sorted(self.marcas)
            self.razon = m4_razon(self.marcas, self.culpables(), self.tapada())
            if self.oport <= 0:
                self.cambiar("perdido")

        def seguir(self):
            """«Empezar», «Siguiente castella» y, al perder, «Seguir»."""
            if self.fase == "perdido":
                return {"resultado": "perdido", "progreso": self.k, "datos": self.datos()}
            if self.fase == "intro":
                self.cambiar("examina")
            elif self.k < 2:
                self.empezar(self.k + 1)
            else:
                self.k = 3
                self.motivos = []
                self.img_fuera = m4_fuera()
                self.cambiar("cierre")
                self.globo.poner(_("Falta el cartel."), 999.0)
            return None

        def escribir(self, cartel):
            return {"resultado": "ganado", "progreso": 3, "datos": self.datos(cartel)}

        def tick(self):
            self.globo.avanzar(self.reloj.avanzar())
            if self.motivos and not self.globo.visible():
                self.globo.poner(self.motivos.pop(0), M4_T_MOTIVO)

    mj_registrar("m4", "mj_m4", _("¿Qué le pasó al pastel?"), True, cap=2)


################################################################################
##  SCREENS
################################################################################

screen mj_m4(hermana, params, inicio, intento, fallos, nivel, titulo):

    modal True
    zorder 95

    default vivo = MJM4(params, intento == 1)

    timer 0.05 repeat True action Function(vivo.tick)

    $ aviso = ""
    if vivo.fallo():
        $ aviso = vivo.razon

    add "bg_museo_sengoku" fit "cover"

    use mj_marco(hermana, titulo, intento, fallos, nivel, vivo.hechas(), 3, None, None, _("CASTELLAS"), vidas=vivo.oport, vidas_max=int(params["oportunidades"]), vidas_txt=_("OPORTUNIDADES"), chibi=vivo.expresion(), globo=vivo.globo, anim=vivo.anim(), aviso=aviso, aviso_tipo="mal"):

        if vivo.fase == "intro":
            use m4_intro(vivo, __(Y2_NIVEL_TXT[nivel]))
        elif vivo.fase == "cierre":
            use m4_cierre(vivo)
        else:
            use m4_vitrina(M4_IZQ[0], 124, M4_IZQ[1], 290):
                add Transform(vivo.img_fuera, xysize=(M4_LADO, M4_LADO)) xpos 30 ypos 10
                if vivo.cortada:
                    add Transform(vivo.img_dentro, xysize=(M4_LADO, M4_LADO)) xpos 320 ypos 10
            use m4_cartel(vivo)
            use m4_errores(vivo)


## La vitrina del museo: fondo claro (la castella negra tiene que verse), peana y canto de cristal.
screen m4_vitrina(x, y, ancho, alto):

    fixed:
        pos (x, y)
        xysize (ancho, alto)
        add Solid("#A89A8C")
        add Solid("#5C4636", xsize=ancho, ysize=50) ypos (alto - 50)
        transclude
        add Solid("#CFE6F2B0", xsize=ancho, ysize=3)
        add Solid("#CFE6F2B0", xsize=ancho, ysize=3) ypos (alto - 3)
        add Solid("#CFE6F2B0", xsize=3, ysize=alto)
        add Solid("#CFE6F2B0", xsize=3, ysize=alto) xpos (ancho - 3)


## Botón principal, siempre en el mismo sitio de su columna. cx = centro.
screen m4_boton(texto, accion, cx, activo):

    $ b = MJ_BOTON["primario"]

    fixed:
        xpos cx
        xanchor 0.5
        ypos M4_BOTON_Y
        xysize (b[0], b[1])
        use cinta_boton(texto, accion, "miku", b[0], b[1], b[2], activo)


## Tarjeta de papel con la washi de Miku: el cartel de la pieza.
screen m4_papel(ancho, alto):

    add Solid("#0B071259", xsize=ancho, ysize=alto) pos (6, 8)
    add Solid(IT1_PAPEL, xsize=ancho, ysize=alto)
    add "ui/album/washi_miku.png" at polaroid_cinta(3) xpos (ancho // 2) xanchor 0.5 ypos 2 yanchor 0.5


## 1 · La intro: la regla.
screen m4_intro(vivo, etiqueta):

    vbox:
        xpos MJ_AREA_CX
        xanchor 0.5
        ypos (MJ_AREA_Y + 14)
        spacing 6
        text _("TRES CASTELLAS FALLIDAS") style "mj_titulo" xalign 0.5
        text etiqueta style "mj_etiqueta" xalign 0.5 substitute False

    ## Todavía no han salido del horno: solo la silueta.
    use m4_vitrina(MJ_AREA_CX - 480, 224, 960, 250):
        for k in range(3):
            add Transform(vivo.img_silueta, xysize=(230, 230)) xpos (60 + k * 305) ypos 10
            if gesto_cap2.get("miku") == "mapa":
                add Solid(IT1_PAPEL, xsize=52, ysize=52) xpos (149 + k * 305) ypos 100
                text str(k + 1) style "m4_tinta" size 38 color "#6B6780" xpos (175 + k * 305) ypos 126 anchor (0.5, 0.5)

    vbox:
        xpos MJ_AREA_CX
        xanchor 0.5
        ypos 500
        xsize 1200
        spacing 14

        ## Eco del menú de gesto de la cita: solo si él le marcó el mapa.
        if gesto_cap2.get("miku") == "mapa":
            text _("Miku las numeró a lápiz, como tú las piezas de su mapa.") style "mj_cuerpo" xalign 0.5 text_align 0.5
        text _("A Miku le salen mal las castellas. Averigua qué falló en cada una."):
            style "mj_cuerpo"
            xalign 0.5
            text_align 0.5
        text _("Mírala por arriba, córtala y que Miku la pruebe. No hay reloj."):
            style "mj_cuerpo"
            xalign 0.5
            text_align 0.5
        text _("Cada error deja siempre todas sus señales. Si falta una, no fue ese."):
            style "mj_cuerpo"
            size 30
            color "#FFFFFF"
            xalign 0.5
            text_align 0.5
        text _("Si fallas, pierdes una oportunidad y Miku te dice por qué no fue eso."):
            style "mj_cuerpo"
            xalign 0.5
            text_align 0.5
        if vivo.p["senales"]:
            text _("Al tocar un error, en el cartel se iluminan las señales que deja."):
                style "mj_cuerpo"
                xalign 0.5
                text_align 0.5

    use m4_boton(_("Empezar"), Function(vivo.seguir), MJ_AREA_CX, not vivo.en_guarda())


## 2 · A la izquierda, lo que se sabe de la castella.
screen m4_cartel(vivo):

    $ libre = (vivo.fase == "examina")
    $ luces = vivo.iluminadas()

    hbox:
        pos (M4_IZQ[0], 428)
        spacing 20
        use cinta_boton(_("Cortar"), Function(vivo.cortar), "miku", 200, 64, 26, libre and not vivo.cortada)
        use cinta_boton(_("Que la pruebe Miku"), Function(vivo.probar), "miku", 400, 64, 26, libre and not vivo.probada)

    fixed:
        pos (M4_IZQ[0], 516)
        xysize (M4_IZQ[1], 410)
        use m4_papel(M4_IZQ[1], 410)

        text __(M4_PIEZAS[vivo.k]) style "m4_tinta" size 34 xalign 0.5 ypos 26 substitute False

        for i, x in enumerate([("arriba", _("Por arriba")), ("dentro", _("Por dentro")), ("sabor", _("Sabor"))]):
            $ hay = vivo.cartel(x[0])
            fixed:
                pos (36, 88 + i * 104)
                xysize (M4_IZQ[1] - 72, 100)
                add Solid("#2F2A4433", xsize=M4_IZQ[1] - 72, ysize=2)
                text __(x[1]) style "m4_rotulo" ypos 8 substitute False
                if x[0] == "arriba" and vivo.tapada():
                    text _("Tapada con azúcar. No se ve.") style "m4_tinta" size 32 pos (10, 42)
                elif hay is None:
                    text "?" style "m4_tinta" size 32 pos (10, 42) color "#2F2A4480"
                elif not hay:
                    text _("bien") style "m4_tinta" size 32 pos (10, 42)
                else:
                    hbox:
                        ypos 40
                        spacing 16
                        for s in hay:
                            $ luz = None
                            if s in luces:
                                $ luz = Solid("#8FD0EE")
                            frame:
                                padding (10, 2, 10, 4)
                                background luz
                                text __(M4_SENALES[s][1]) style "m4_tinta" size 32 substitute False


## 3 · A la derecha, lo que pudo fallar.
screen m4_errores(vivo):

    $ cx = M4_DER[0] + M4_DER[1] // 2
    $ cuantos = _("Fue 1 cosa.")
    if len(vivo.culpables()) == 2:
        $ cuantos = _("Fueron 2 cosas.")

    text __(cuantos) style "mj_titulo" xpos cx xanchor 0.5 ypos 110 substitute False
    text __(vivo.pista()) style "mj_cuerpo" xpos cx xanchor 0.5 ypos 166 substitute False

    vbox:
        pos (M4_DER[0], 214)
        spacing 6
        for x in M4_ERRORES:
            if x[0] in vivo.lista:
                use m4_fila(vivo, x)

    if vivo.fase == "perdido":
        use m4_boton(_("Seguir"), Function(vivo.seguir), cx, not vivo.en_guarda())
    elif vivo.fase == "examina":
        use m4_boton(_("Fue eso"), Function(vivo.responder), cx, vivo.listo())
    elif vivo.k < 2:
        use m4_boton(_("Siguiente castella"), Function(vivo.seguir), cx, not vivo.en_guarda())
    else:
        use m4_boton(_("Sacar la última"), Function(vivo.seguir), cx, not vivo.en_guarda())


## Un error: su nombre y sus señales. Arreglado, va tachado y con el motivo de Miku.
screen m4_fila(vivo, x):

    $ marcado = x[0] in vivo.marcas
    $ arreglado = x[0] in vivo.arreglados
    $ fondo = IT1_PAPEL
    $ tinta = "#2F2A44"
    if marcado:
        $ fondo = ui_mezclar(PETALO_COLOR["miku"], "#FFFFFF", 0.45)
    elif arreglado:
        $ fondo = "#CFC7B8"
        $ tinta = "#5E5870"

    button:
        xysize (M4_DER[1], M4_FILA)
        padding (0, 0, 0, 0)
        background Solid(fondo)
        hover_foreground Solid("#FFFFFF28")
        sensitive (vivo.fase == "examina" and not arreglado)
        action Function(vivo.tocar, x[0])
        hover_sound audio.sfx_hover
        activate_sound audio.sfx_click

        if not arreglado:
            add Solid("#2F2A44", xsize=30, ysize=30) pos (18, 21)
            add Solid("#FFFFFF", xsize=24, ysize=24) pos (21, 24)
            if marcado:
                add Solid("#2C6E91", xsize=18, ysize=18) pos (24, 27)

        text __(x[1]) style "m4_tinta" color tinta strikethrough arreglado pos (66, 0) substitute False
        if arreglado:
            text __(x[3]) style "m4_senal" color tinta pos (66, 36) substitute False
        else:
            hbox:
                pos (66, 36)
                spacing 12
                for i, s in enumerate(x[2]):
                    if i > 0:
                        text "·" style "m4_senal"
                    text __(M4_SENALES[s][1]) style "m4_senal" substitute False


## 4 · El cierre: la dorada y el cartel en blanco. Ninguna respuesta es mala.
screen m4_cierre(vivo):

    text _("LA ÚLTIMA"):
        style "mj_titulo"
        xpos MJ_AREA_CX
        xanchor 0.5
        ypos (MJ_AREA_Y + 14)
    text _("Salió dorada. Miku deja el cartel en blanco y te da el lápiz."):
        style "mj_cuerpo"
        xpos MJ_AREA_CX
        xanchor 0.5
        ypos 186

    use m4_vitrina(MJ_AREA_CX - 480, 236, 960, 300):
        add Transform(vivo.img_fuera, xysize=(290, 290)) xpos 90 ypos 0
        fixed:
            pos (480, 70)
            xysize (400, 160)
            use m4_papel(400, 160)
            add Solid("#2F2A4433", xsize=320, ysize=2) pos (40, 110)

    vbox:
        xpos MJ_AREA_CX
        xanchor 0.5
        ypos 580
        spacing 26
        for texto, valor in M4_CIERRE:
            use cinta_boton(__(texto), Function(vivo.escribir, valor), "miku", 700, 80, 30, not vivo.en_guarda())


################################################################################
##  PRUEBA — jump mj_probar_miku_cap2  (consola Shift+O)
##  Comprueba las partidas (m4_autocomprobar) y abre el minijuego con el estilo del
##  álbum y la cita de Miku cálida.
################################################################################

label mj_probar_miku_cap2:

    scene bg_museo_sengoku
    with dissolve

    $ m4_autocomprobar()
    $ m4_previo = (ui_estilo, miku_rama_cap2, dict(gesto_cap2), yotsuba_beat_cap2, ichika_beat_cap2, miku_beat_cap2)
    $ ui_estilo = "album"
    $ miku_rama_cap2 = "calida"
    $ persistent.mj_ganado_m4 = False

    menu:
        "Probar M4 · ¿qué nivel base?"

        "Regla A · 1 beat cálido (sale difícil)":
            $ mj_extra_nivel = None
            $ yotsuba_beat_cap2, ichika_beat_cap2, miku_beat_cap2 = ("calida", "tibia", None)
        "Regla A · 2 beats cálidos (sale media)":
            $ mj_extra_nivel = None
            $ yotsuba_beat_cap2, ichika_beat_cap2, miku_beat_cap2 = ("calida", "fria", "calida")
        "Forzar difícil":
            $ mj_extra_nivel = "dificil"
        "Forzar media":
            $ mj_extra_nivel = "media"
        "Forzar asistida":
            $ mj_extra_nivel = "asistida"

    $ narrator("¿Qué partida?", interact=False)
    $ m4_partida_prueba = renpy.display_menu([("Al azar", None)] + [(x[0], x[0]) for x in M4_PARTIDAS[MJ_PARAMS["m4"][mj_nivel(2)]["partida"]]])

    menu:
        "¿Le marcó el mapa en la cita?"

        "Sí (la intro lleva los números)":
            $ gesto_cap2["miku"] = "mapa"
        "No":
            $ gesto_cap2["miku"] = "silencio"

    call mj_ejecutar("m4", "miku") from _call_mj_ejecutar_m4_prueba

    $ mj_extra_nivel = None
    $ m4_partida_prueba = None
    $ ui_estilo, miku_rama_cap2, gesto_cap2, yotsuba_beat_cap2, ichika_beat_cap2, miku_beat_cap2 = m4_previo
    $ m4_info = cumple_mj["miku"]
    $ narrator("Resultado: " + m4_info["resultado"] + " · intentos " + str(m4_info["intentos"]) + " · nivel " + m4_info["nivel"] + " · beats " + str(m4_info["beats"]) + " · datos " + str(m4_info["datos"]).replace("{", "{{"))
    return

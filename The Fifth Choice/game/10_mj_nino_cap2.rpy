################################################################################
##  10_mj_nino_cap2.rpy — N2 · Los pasos de la receta (Cap. 2, cumpleaños)
##
##  Verbo: SECUENCIA. M05a (25/12/2026), con el diseño de M01a y las reglas que
##  lo completan: docs/MINIJUEGOS/MJ_NINO_CAP2.md. Nivel base y caída tras un
##  fallo: regla A del Cap. 2 (mj_nivel(2), mj_hasta en 10_minijuegos.rpy). Sin reloj.
##
##  Fases: intro (solo el primer intento) → cocina ↔ fallo → cierre.
##  Cada toque es un turno: un paso, sacar algo del fuego o «Esperar». Lo que está al
##  fuego suma 1 con cada toque posterior al que lo puso.
##  Fallo: se pierde una oportunidad y la cocina vuelve al momento JUSTO ANTES de poner
##  el plato quemado (n2_vuelta). Justo después no vale: puede no tener salida.
##  Las reglas son funciones puras (n2_falta, n2_avanzar): las usan el juego y el
##  buscador (n2_grafo). Al cambiar una regla o una cifra: n2_autocomprobar().
##
##  Uso:     call mj_ejecutar("n2", "nino")  →  cumple_mj["nino"]
##           datos = {quemados, turnos, optimo, tandas, ultima}; ultima = "itsuki" /
##           "nino" / "medias" (leerlo con .get: sin jugar, datos va vacío).
##  Prueba:  jump mj_probar_nino_cap2  (consola Shift+O)
##
##  Arte: images/mj_n2/, .webp de 512×512 con su fondo (N2_IMAGENES). Entra solo al
##  soltar los archivos y abrir el juego. Mientras falte, papel con el nombre del plato.
##  [NUEVO] provisional: chibis con la ropa de calle (A11); hoy, los del Cap. 1.
################################################################################

define N2_T_GUARDA = 0.5         ## tras cambiar de fase, el botón no responde a un doble clic
define N2_T_AVISO = 4.0          ## lo que dura «qué le falta» en la franja de avisos
define N2_CARTA = (350, 150)     ## tarjeta de la receta: 4 × 350 + 3 × 10 = 1430
define N2_FUEGO = (712, 336)     ## panel de cada fuego: 2 × 712 + 16 = 1440
define N2_FUEGO_Y = 498
define N2_BOTON_Y = 846          ## Esperar, Servir y Seguir (acaban en 926)
define N2_FOTO = 292

## Turnos al fuego de cada plato y toques de la solución más corta según las tandas.
define N2_DURA = {"cebolla": 2, "carne": 2, "salsa": 3}
define N2_OPTIMO = {1: 12, 2: 16, 3: 20}

## Los pasos, en el orden de la receta: (clave, nombre, lo que pone la receta, qué
## necesita). Lo último solo se escribe en media: en asistida la línea es n2_falta().
define N2_PASOS = [
    ("picar", _("Picar la cebolla"), _("Muy fina."), ""),
    ("sofreir", _("Sofreír la cebolla"), _("Sartén, 2 turnos."), _("Necesita la cebolla picada.")),
    ("pan", _("Mojar el pan rallado"), _("En leche."), ""),
    ("mezclar", _("Mezclarlo todo"), _("Carne, huevo y cebolla fría."), _("Necesita el pan mojado y la cebolla sofrita.")),
    ("formar", _("Formar hamburguesas"), _("Todas iguales."), _("Necesita la mezcla.")),
    ("salsa", _("Salsa de tomate"), _("Olla, 3 turnos."), ""),
    ("miel", _("Miel en la salsa"), _("Al final."), _("Cuando a la salsa le falte 1 turno.")),
    ("freir", "", _("Sartén, 2 turnos."), _("Necesita las hamburguesas y la sartén libre.")),
]

## El paso de freír se llama según la tanda. En difícil, la última es la de Itsuki.
define N2_TANDAS = {
    1: [_("Freír hamburguesas")],
    2: [_("Freír la tanda 1 de 2"), _("Freír la tanda 2 de 2")],
    3: [_("Freír la tanda 1 de 3"), _("Freír la tanda 2 de 3"), _("Freír las de Itsuki")],
}

define N2_NOMBRE = {
    "cebolla": _("Cebolla"),
    "carne": _("Hamburguesas"),
    "itsuki": _("Las de Itsuki"),
    "salsa": _("Salsa de tomate"),
    "miel": _("Salsa con miel"),
}

## Lo que dice cada fuego, siempre con palabras.
define N2_FALTAN = {1: _("Falta 1 turno."), 2: _("Faltan 2 turnos."), 3: _("Faltan 3 turnos.")}
## Listo: por los turnos que aguanta todavía (0 = el próximo toque lo quema).
define N2_LISTO = {
    "cebolla": [_("Lista. Sácala ya o se quema."), _("Lista. Aguanta 1 turno más."), _("Lista. Aguanta 2 turnos más.")],
    "carne": [_("Listas. Sácalas ya o se queman."), _("Listas. Aguantan 1 turno más."), _("Listas. Aguantan 2 turnos más.")],
    "salsa": [_("Lista y sin miel. Ya no se salva."), _("Lista, pero sin miel. Échasela ya."), _("Lista, pero sin miel. Aguanta 2 turnos más.")],
    "miel": [_("Lista. Sácala ya o se quema."), _("Lista. Aguanta 1 turno más."), _("Lista. Aguanta 2 turnos más.")],
}
define N2_QUEMADO = {
    "cebolla": _("Se quemó la cebolla."),
    "carne": _("Se quemaron las hamburguesas."),
    "salsa": _("Se quemó la salsa."),
    "miel": _("La miel se quemó. Al final, no al principio."),
}

define N2_MARGEN = [
    _("Lo que está listo hay que sacarlo ya: al turno siguiente se quema."),
    _("Lo que está listo aguanta 1 turno más. Después se quema."),
    _("Lo que está listo aguanta 2 turnos más. Después se quema."),
]

define N2_CIERRE = [
    (_("Para Itsuki. Siempre repite."), "itsuki"),
    (_("Para ti. No te has sentado."), "nino"),
    (_("A medias, tú y yo."), "medias"),
]

## El arte: nombre → (texto del papel si falta, imagen que la sustituye). Las que no
## tienen sustituta son las necesarias. Quemada: la que hubiera en ese momento.
define N2_IMAGENES = {
    "sarten_vacia": (_("Sartén vacía"), None),
    "sarten_cebolla": (_("Cebolla"), None),
    "sarten_carne": (_("Hamburguesas"), None),
    "sarten_carne_lista": (_("Hamburguesas listas"), None),
    "olla_vacia": (_("Olla vacía"), None),
    "olla_salsa": (_("Salsa de tomate"), None),
    "plato_ultima": (_("La última hamburguesa"), None),
    "sarten_cebolla_lista": ("", "sarten_cebolla"),
    "olla_salsa_miel": ("", "olla_salsa"),
    "sarten_quemada": ("", "la que hubiera"),
    "olla_quemada": ("", "la que hubiera"),
}

transform n2_calle_fuera(t):
    on appear, show:
        alpha 1.0
    on hide:
        linear t alpha 0.0

style n2_tinta is default:
    font gui.libreta_font
    size 28
    color "#3A2440"

style n2_linea is n2_tinta:
    size 24

style n2_rotulo is n2_tinta:
    size 24
    color "#7A3F86"


init python:

    import collections

    ## --- Reglas (funciones puras) ---

    ## La cocina. frio: None = sin sofreír, 0 = recién sacada, 1 = ya fría. sarten:
    ## None o (plato, puntos). olla: None o puntos de la salsa. hechas = tandas sacadas.
    N2Cocina = collections.namedtuple("N2Cocina", "picada pan frio mezcla formadas hechas sarten olla miel salsa")

    N2_INICIO = N2Cocina(False, False, None, False, False, 0, None, None, False, False)

    N2_TOQUES = ["picar", "sofreir", "pan", "mezclar", "formar", "salsa", "miel", "freir", "sacar_sarten", "sacar_olla", "esperar"]

    def n2_hecho(c, paso, tandas):
        """El paso ya está terminado (su tarjeta va tachada)."""
        return {
            "picar": c.picada,
            "sofreir": c.frio is not None,
            "pan": c.pan,
            "mezclar": c.mezcla,
            "formar": c.formadas,
            "salsa": c.salsa,
            "miel": c.miel,
            "freir": c.hechas >= tandas,
        }.get(paso, False)

    def n2_al_fuego(c, paso):
        """El plato de esa tarjeta está ahora mismo al fuego."""
        if paso == "salsa":
            return c.olla is not None
        if c.sarten is None:
            return False
        return (paso, c.sarten[0]) in (("sofreir", "cebolla"), ("freir", "carne"))

    def n2_miel_pronto(c):
        """La miel ahora se quemaría: a la salsa le falta más de un turno."""
        return c.olla is not None and c.olla < N2_DURA["salsa"] - 1

    def n2_falta(c, paso, tandas):
        """Qué le falta a ese toque, con palabras; "" si se puede hacer. La miel antes de
        tiempo sí se puede tocar: es un fallo, no un paso apagado."""
        if n2_hecho(c, paso, tandas):
            return _("Eso ya está hecho.")
        if n2_al_fuego(c, paso):
            return _("Ya está al fuego.")
        if paso == "sofreir" and not c.picada:
            return _("Primero pica la cebolla.")
        if paso == "mezclar":
            if c.frio is None:
                return _("Falta la cebolla, sofrita y fría.")
            if not c.pan:
                return _("Falta el pan mojado en leche.")
            if c.frio < 1:
                return _("La cebolla aún está caliente. Falta 1 turno.")
        if paso == "formar" and not c.mezcla:
            return _("Primero haz la mezcla.")
        if paso == "miel" and c.olla is None:
            return _("Primero pon la salsa al fuego.")
        if paso == "freir":
            if not c.formadas:
                return _("Primero forma las hamburguesas.")
            if c.sarten is not None:
                return _("La sartén está ocupada.")
        if paso == "sacar_sarten":
            if c.sarten is None:
                return _("La sartén está vacía.")
            if c.sarten[1] < N2_DURA[c.sarten[0]]:
                return _("Todavía no. Espera a que se llenen los puntos.")
        if paso == "sacar_olla":
            if c.olla is None:
                return _("La olla está vacía.")
            if c.olla < N2_DURA["salsa"]:
                return _("Todavía no. Espera a que se llenen los puntos.")
            if not c.miel:
                return _("A la salsa le falta la miel. Sin miel no se saca.")
        return ""

    def n2_avanzar(c, paso, margen):
        """Un turno: (cocina nueva, puntos de lo quemado, plato quemado). Sin nada
        quemado, (cocina, None, ""). Si se queman dos a la vez, cuenta el que se puso
        antes: al volver a ese momento se deshacen los dos."""
        d = c._asdict()
        ## Primero pasa el turno; lo que se pone o se saca con este toque lo pisa después.
        if c.frio == 0:
            d["frio"] = 1
        if c.sarten is not None:
            d["sarten"] = (c.sarten[0], c.sarten[1] + 1)
        if c.olla is not None:
            d["olla"] = c.olla + 1

        if paso == "picar":
            d["picada"] = True
        elif paso == "sofreir":
            d["sarten"] = ("cebolla", 0)
        elif paso == "pan":
            d["pan"] = True
        elif paso == "mezclar":
            d["mezcla"] = True
        elif paso == "formar":
            d["formadas"] = True
        elif paso == "salsa":
            d["olla"] = 0
        elif paso == "miel":
            d["miel"] = True
        elif paso == "freir":
            d["sarten"] = ("carne", 0)
        elif paso == "sacar_sarten":
            d["sarten"] = None
            if c.sarten[0] == "cebolla":
                d["frio"] = 0
            else:
                d["hechas"] = c.hechas + 1
        elif paso == "sacar_olla":
            d["olla"] = None
            d["salsa"] = True

        quemado = []
        if d["sarten"] is not None and d["sarten"][1] > N2_DURA[d["sarten"][0]] + margen:
            quemado.append((d["sarten"][1], d["sarten"][0]))
        if d["olla"] is not None and d["olla"] > N2_DURA["salsa"] + margen:
            quemado.append((d["olla"], "salsa"))
        nueva = N2Cocina(**d)
        if not quemado:
            return (nueva, None, "")
        puntos, plato = max(quemado)
        return (nueva, puntos, plato)

    def n2_vuelta(hist, puntos):
        """hist[i] = la cocina antes del toque i. Devuelve (cocina, hist) de justo antes
        de poner lo que lleva esos puntos: se puso hace `puntos` toques."""
        i = len(hist) - 1 - puntos
        return (hist[i], hist[:i])

    def n2_completa(c, tandas):
        for x in N2_PASOS:
            if not n2_hecho(c, x[0], tandas):
                return False
        return True

    ## --- Buscador (solo para comprobar) ---

    def n2_grafo(tandas, margen):
        """Todas las cocinas a las que se puede llegar sin fallar, de menos a más
        turnos: {cocina: hist de su camino más corto}."""
        caminos = collections.OrderedDict([(N2_INICIO, [])])
        cola = collections.deque([N2_INICIO])
        while cola:
            c = cola.popleft()
            for paso in N2_TOQUES:
                if n2_falta(c, paso, tandas) != "" or (paso == "miel" and n2_miel_pronto(c)):
                    continue
                nueva, puntos, plato = n2_avanzar(c, paso, margen)
                if puntos is None and nueva not in caminos:
                    caminos[nueva] = caminos[c] + [c]
                    cola.append(nueva)
        return caminos

    def n2_autocomprobar():
        """Para el juego si una regla o una cifra está mal: cada nivel (y los medios
        caminos de mj_mezclar) tiene solución dentro de sus turnos y todo retroceso deja
        una cocina válida y con salida. Devuelve los avisos de imágenes que faltan, sin
        parar: [necesarias, opcionales]."""
        tabla = MJ_PARAMS["n2"]
        niveles = [tabla["dificil"], tabla["media"], tabla["asistida"],
                   mj_mezclar(tabla["dificil"], tabla["asistida"], 0.5),
                   mj_mezclar(tabla["media"], tabla["asistida"], 0.5)]
        for p in niveles:
            tandas, margen = p["tandas"], p["margen"]
            donde = " con " + str(tandas) + " tandas y margen " + str(margen)
            caminos = n2_grafo(tandas, margen)
            finales = [c for c in caminos if n2_completa(c, tandas)]
            e6_verificar(len(finales) > 0, "N2: sin solución" + donde)
            optimo = len(caminos[finales[0]])
            e6_verificar(optimo == N2_OPTIMO[tandas], "N2: el óptimo es " + str(optimo) + donde)
            if p["extra"] is not None:
                e6_verificar(p["extra"] >= 0, "N2: turnos por debajo del óptimo" + donde)

            ## Qué cocinas tienen salida: desde el final hacia atrás.
            antes = {}
            quemas = []
            for c in caminos:
                for paso in N2_TOQUES:
                    if n2_falta(c, paso, tandas) != "" or (paso == "miel" and n2_miel_pronto(c)):
                        continue
                    nueva, puntos, plato = n2_avanzar(c, paso, margen)
                    if puntos is None:
                        antes.setdefault(nueva, []).append(c)
                    else:
                        quemas.append((c, puntos, plato))
            salida = set(finales)
            cola = collections.deque(finales)
            while cola:
                for c in antes.get(cola.popleft(), []):
                    if c not in salida:
                        salida.add(c)
                        cola.append(c)

            pone = {"cebolla": "sofreir", "carne": "freir", "salsa": "salsa"}
            e6_verificar(len(quemas) > 0, "N2: nada se quema nunca" + donde)
            for c, puntos, plato in quemas:
                vuelta, hist = n2_vuelta(caminos[c] + [c], puntos)
                e6_verificar(vuelta in salida, "N2: retroceso sin salida al quemar " + plato + donde)
                e6_verificar(n2_falta(vuelta, pone[plato], tandas) == "", "N2: tras el retroceso no se puede volver a poner " + plato + donde)

        faltan = [[], []]
        for nombre in N2_IMAGENES:
            if not renpy.loadable(n2_ruta(nombre)):
                opcional = N2_IMAGENES[nombre][1] is not None
                faltan[int(opcional)].append(nombre)
        avisos = ["Imágenes necesarias: están todas.", "Imágenes opcionales: están todas."]
        if faltan[0]:
            avisos[0] = "Faltan imágenes NECESARIAS en images/mj_n2/: " + ", ".join(faltan[0])
        if faltan[1]:
            avisos[1] = "Faltan imágenes opcionales en images/mj_n2/: " + ", ".join(faltan[1])
        return avisos

    ## --- Las fotos: images/mj_n2/ ---

    def n2_ruta(nombre):
        return "images/mj_n2/" + nombre + ".webp"

    def n2_foto(nombre, quemada=None):
        """(ruta, texto): la foto que toca o, si no está ni su sustituta, None y el
        nombre del plato para el papel. quemada = la foto de quemado, si la hay."""
        if quemada is not None and renpy.loadable(n2_ruta(quemada)):
            return (n2_ruta(quemada), "")
        if not renpy.loadable(n2_ruta(nombre)) and N2_IMAGENES[nombre][1] is not None:
            nombre = N2_IMAGENES[nombre][1]
        if renpy.loadable(n2_ruta(nombre)):
            return (n2_ruta(nombre), "")
        return (None, N2_IMAGENES[nombre][0])

    ## --- Estado vivo ---

    class MJN2(object):
        """Estado vivo de Los pasos de la receta. Lo crea la screen (default), no se
        guarda: al cargar, el intento empieza otra vez."""

        def __init__(self, params, con_intro):
            self.p = params
            self.reloj = MJReloj()
            self.globo = MJGlobo("nino")
            self.tandas = int(params["tandas"])
            self.margen = int(params["margen"])
            self.oport = int(params["oportunidades"])
            self.optimo = N2_OPTIMO[self.tandas]
            self.total = None
            if params["extra"] is not None:
                self.total = self.optimo + int(params["extra"])
            self.c = N2_INICIO
            self.hist = []            ## la cocina antes de cada toque: su largo son los turnos
            self.quemados = 0
            self.motivo = ""          ## qué se quemó (fase «fallo»)
            self.puntos = None        ## puntos de lo quemado; None = la miel
            self.aviso = ""
            self.t_aviso = 0.0
            self.cambiar("cocina")
            if con_intro:
                self.cambiar("intro")

        ## --- lectura ---

        def restantes(self):
            if self.total is None:
                return None
            return self.total - len(self.hist)

        def pasos(self):
            return len(N2_PASOS) - 1 + self.tandas

        def hechos(self):
            n = self.c.hechas
            for x in N2_PASOS:
                if x[0] != "freir" and n2_hecho(self.c, x[0], self.tandas):
                    n += 1
            return n

        def completa(self):
            return n2_completa(self.c, self.tandas)

        def expresion(self):
            estado = ""
            if self.fase in ("fallo", "perdido"):
                estado = "triste"
            elif self.fase == "cierre":
                estado = "feliz"
            return mj_chibi_expresion(self.hechos(), self.pasos(), estado)

        def anim(self):
            if self.fase in ("fallo", "perdido"):
                return "tiembla"
            if self.fase == "cierre":
                return "salto"
            return "quieto"

        def en_guarda(self):
            return self.reloj.t - self.t_fase < N2_T_GUARDA

        def tanda(self):
            """Qué tanda toca (0, 1, 2); la última, si ya están todas."""
            return min(self.c.hechas, self.tandas - 1)

        def titulo(self, x):
            if x[0] == "freir":
                return N2_TANDAS[self.tandas][self.tanda()]
            return x[1]

        def puede(self, paso):
            return self.fase == "cocina" and self.falta(paso) == ""

        def falta(self, paso):
            """n2_falta más lo que depende de la partida: los turnos y servir."""
            if paso == "servir":
                if not self.completa():
                    return _("Para servir, toda la receta tiene que estar tachada.")
                return ""
            if self.restantes() == 0:
                return _("Ya no quedan turnos. Toca servir.")
            return n2_falta(self.c, paso, self.tandas)

        def linea(self, x):
            """La segunda línea de la tarjeta, según la ayuda del nivel."""
            if n2_al_fuego(self.c, x[0]) and not n2_hecho(self.c, x[0], self.tandas):
                return _("Ya está al fuego.")
            if self.p["ayuda"] == "tarjeta":
                return x[3]
            if self.p["ayuda"] == "viva":
                if x[0] == "miel" and n2_miel_pronto(self.c):
                    return _("Espera: a la salsa le falta más de 1 turno.")
                falta = n2_falta(self.c, x[0], self.tandas)
                if falta == "":
                    return _("Ya se puede.")
                return falta
            return ""

        def resaltada(self, x):
            """Asistencia: lo que se puede hacer ahora sin fallar."""
            return self.p["ayuda"] == "viva" and self.puede(x[0]) and not (x[0] == "miel" and n2_miel_pronto(self.c))

        def fuego(self, cual):
            """Todo lo que enseña ese fuego: nombre, puntos, duración, estado
            (vacio / falta / listo / ya / quemado), frase y foto."""
            plato = None
            n = 0
            if cual == "sarten" and self.c.sarten is not None:
                plato, n = self.c.sarten
            elif cual == "olla" and self.c.olla is not None:
                plato, n = ("salsa", self.c.olla)
            if plato is None:
                return {"nombre": _("Vacía"), "n": 0, "dura": 0, "estado": "vacio", "frase": "", "foto": n2_foto(cual + "_vacia")}

            dura = N2_DURA[plato]
            nombre = plato
            frases = plato
            foto = cual + "_" + plato
            if plato == "salsa" and self.c.miel:
                nombre = "miel"
                frases = "miel"
                foto = "olla_salsa_miel"
            elif plato != "salsa" and n >= dura:
                foto = foto + "_lista"
            if plato == "carne" and self.tandas == 3 and self.c.hechas == 2:
                nombre = "itsuki"

            quemada = None
            if n > dura + self.margen:
                estado = "quemado"
                frase = N2_QUEMADO[plato]
                quemada = cual + "_quemada"
            elif n < dura:
                estado = "falta"
                frase = N2_FALTAN[dura - n]
            else:
                aguanta = dura + self.margen - n
                estado = "listo"
                ## Sin miel, el último momento llega un turno antes: echarla también es un turno.
                if aguanta == 0 or (frases == "salsa" and aguanta == 1):
                    estado = "ya"
                frase = N2_LISTO[frases][aguanta]
            return {"nombre": N2_NOMBRE[nombre], "n": n, "dura": dura, "estado": estado, "frase": frase, "foto": n2_foto(foto, quemada)}

        def tabla(self):
            """Lo que hay en la tabla: cada cosa, una palabra suelta."""
            c = self.c
            res = []
            if not c.mezcla:
                if c.frio == 0:
                    res.append(_("cebolla caliente"))
                elif c.frio == 1:
                    res.append(_("cebolla fría"))
                elif c.picada and c.sarten is None:
                    res.append(_("cebolla picada"))
                if c.pan:
                    res.append(_("pan mojado"))
            elif not c.formadas:
                res.append(_("la mezcla"))
            elif c.hechas + int(n2_al_fuego(c, "freir")) < self.tandas:
                res.append(_("hamburguesas por freír"))
            if not res:
                res.append(_("vacía"))
            return res

        def explica(self):
            """Qué pasa al tocar «Seguir» tras un fallo."""
            if self.fase == "perdido":
                return _("Sin turnos. Hay que empezar otra vez.")
            if self.oport <= 0:
                return _("Sin oportunidades. Hay que empezar otra vez.")
            if self.puntos is None:
                return _("Solo se deshace la miel. La salsa sigue igual.")
            return _("Vuelves al momento antes de ponerlo al fuego.")

        def datos(self, ultima=None):
            return {"quemados": self.quemados, "turnos": len(self.hist), "optimo": self.optimo, "tandas": self.tandas, "ultima": ultima}

        ## --- acciones ---

        def cambiar(self, fase):
            self.fase = fase
            self.t_fase = self.reloj.t
            self.aviso = ""

        def tocar(self, paso):
            """Una tarjeta, «Sacar», «Esperar» o «Servir». Apagado, dice qué le falta."""
            if self.fase != "cocina":
                return
            self.aviso = self.falta(paso)
            self.t_aviso = self.reloj.t
            if self.aviso != "":
                return
            if paso == "servir":
                mj_sfx("acierto")
                self.cambiar("cierre")
                self.globo.poner(_("¿Para quién es la última?"), 999.0)
                return
            if paso == "miel" and n2_miel_pronto(self.c):
                self.quemar("miel", None)
                return
            self.hist.append(self.c)
            self.c, puntos, plato = n2_avanzar(self.c, paso, self.margen)
            if puntos is not None:
                self.quemar(plato, puntos)
            elif self.restantes() == 0 and not self.completa():
                mj_sfx("fallo")
                self.cambiar("perdido")
            elif paso in ("sacar_sarten", "sacar_olla"):
                mj_sfx("acierto")
                if self.completa():
                    self.globo.poner(_("Ya está. Sírvelas."))
                else:
                    self.globo.poner(_("Bien. Siguiente."))

        def quemar(self, plato, puntos):
            mj_sfx("fallo")
            self.quemados += 1
            self.oport -= 1
            self.motivo = N2_QUEMADO[plato]
            self.puntos = puntos
            self.cambiar("fallo")
            self.globo.poner(_("Tsk."))

        def seguir(self):
            """«Empezar» y «Seguir»."""
            if self.fase == "perdido" or (self.fase == "fallo" and self.oport <= 0):
                return {"resultado": "perdido", "progreso": self.hechos(), "datos": self.datos()}
            if self.fase == "fallo" and self.puntos is not None:
                self.c, self.hist = n2_vuelta(self.hist, self.puntos)
            self.cambiar("cocina")
            return None

        def repartir(self, ultima):
            return {"resultado": "ganado", "progreso": self.pasos(), "datos": self.datos(ultima)}

        def tick(self):
            self.globo.avanzar(self.reloj.avanzar())
            if self.aviso != "" and self.reloj.t - self.t_aviso > N2_T_AVISO:
                self.aviso = ""

    mj_registrar("n2", "mj_n2", _("Los pasos de la receta"), True, cap=2)


################################################################################
##  SCREENS
################################################################################

screen mj_n2(hermana, params, inicio, intento, fallos, nivel, titulo):

    modal True
    zorder 95

    default vivo = MJN2(params, intento == 1)

    timer 0.05 repeat True action Function(vivo.tick)

    $ aviso = vivo.aviso
    $ tipo = "info"
    if vivo.fase == "fallo":
        $ aviso = vivo.motivo
        $ tipo = "mal"
    elif vivo.fase == "perdido":
        $ aviso = _("Llegaron las demás y falta comida.")
        $ tipo = "mal"

    ## La intro, en el lugar de su cita; al empezar, fundido a la cocina. Mientras no
    ## exista calle_comercial.webp (A09), todo pasa en la cocina.
    add "bg_cocina" fit "cover"
    if renpy.loadable("images/bg/cap2_citas/calle_comercial.webp"):
        $ fundido = 0.6
        if not _preferences.transitions:
            $ fundido = 0.0
        showif vivo.fase == "intro":
            add "bg_calle_comercial_tarde" fit "cover" at n2_calle_fuera(fundido)

    use mj_marco(hermana, titulo, intento, fallos, nivel, vivo.hechos(), vivo.pasos(), vivo.restantes(), vivo.total, _("PASOS"), _("LLEGAN EN"), "", vidas=vivo.oport, vidas_max=int(params["oportunidades"]), vidas_txt=_("OPORTUNIDADES"), chibi=vivo.expresion(), globo=vivo.globo, anim=vivo.anim(), aviso=aviso, aviso_tipo=tipo):

        if vivo.fase == "intro":
            use n2_intro(vivo, __(Y2_NIVEL_TXT[nivel]))
        elif vivo.fase == "cierre":
            use n2_cierre(vivo)
        else:
            use n2_receta(vivo)
            use n2_fuego(vivo, "sarten", _("SARTÉN"), MJ_AREA_X)
            use n2_fuego(vivo, "olla", _("OLLA"), MJ_AREA_X + N2_FUEGO[0] + 16)
            use n2_abajo(vivo)


## Hoja de la receta: papel con sombra y la washi de Nino.
screen n2_papel(ancho, alto):

    add Solid("#0B071259", xsize=ancho, ysize=alto) pos (6, 8)
    add Solid(IT1_PAPEL, xsize=ancho, ysize=alto)


## Botón que apagado también se toca, para decir qué le falta (cinta_boton apagada no
## responde: se le pone encima uno transparente). mudo = apagado del todo (la guarda).
screen n2_boton(texto, accion, x, y, medida, vale, mudo=False):

    fixed:
        pos (x, y)
        xysize (medida[0], medida[1])
        use cinta_boton(texto, accion, "nino", medida[0], medida[1], medida[2], vale)
        if not vale and not mudo:
            button:
                xysize (medida[0], medida[1])
                background None
                hover_foreground Solid("#FFFFFF14")
                action accion
                activate_sound audio.sfx_click


## Una foto enmarcada. Si falta, papel liso con el nombre del plato.
screen n2_marco_foto(foto, lado):

    fixed:
        xysize (lado + 16, lado + 16)
        add Solid("#3A244040", xsize=lado + 16, ysize=lado + 16) pos (4, 5)
        add Solid("#FFFFFF", xsize=lado + 16, ysize=lado + 16)
        if foto[0] is not None:
            add Transform(foto[0], xysize=(lado, lado)) pos (8, 8)
        else:
            add Solid("#E9DFCB", xsize=lado, ysize=lado) pos (8, 8)
            text __(foto[1]) style "n2_tinta" align (0.5, 0.5) text_align 0.5 xmaximum (lado - 30) substitute False


## 1 · La intro: las reglas, en el papel de la receta.
screen n2_intro(vivo, etiqueta):

    fixed:
        pos (MJ_AREA_X + 100, MJ_AREA_Y + 14)
        xysize (1240, 690)
        use n2_papel(1240, 690)
        add "ui/album/washi_nino.png" at polaroid_cinta(-3) xpos 620 xanchor 0.5 ypos 2 yanchor 0.5

        text _("Las hamburguesas de Nino") style "n2_tinta" size 44 xalign 0.5 ypos 34
        text etiqueta style "n2_rotulo" xalign 0.5 ypos 98 substitute False

        vbox:
            xpos 70
            ypos 150
            xsize 1100
            spacing 24

            text _("Haz la receta entera y sirve. No hay reloj: cada toque es un turno, también esperar.") style "n2_tinta" color "#7A3F86"
            text _("Lo que está al fuego avanza un punto por turno. Cuando esté listo, sácalo tú.") style "n2_tinta"
            text __(N2_MARGEN[vivo.margen]) style "n2_tinta" substitute False
            text _("La cebolla se mezcla fría: déjala 1 turno entero fuera del fuego.") style "n2_tinta"
            text _("La miel va cuando a la salsa le falte 1 turno. Antes, se quema.") style "n2_tinta"
            text _("Si algo se quema, pierdes una oportunidad y vuelves al momento antes de ponerlo.") style "n2_tinta"
            if vivo.total is None:
                text _("Las demás llegan cuando esté todo. No hay límite de turnos.") style "n2_tinta"
            else:
                text __("Las demás llegan en {} turnos.").format(vivo.total) style "n2_tinta" substitute False

    use n2_boton(_("Empezar"), Function(vivo.seguir), MJ_AREA_CX - 210, N2_BOTON_Y, MJ_BOTON["primario"], not vivo.en_guarda(), True)


## 2 · Arriba, la receta.
screen n2_receta(vivo):

    fixed:
        pos (MJ_AREA_X, MJ_AREA_Y)
        xysize (MJ_AREA_W, 376)
        use n2_papel(MJ_AREA_W, 376)

        for i, x in enumerate(N2_PASOS):
            use n2_carta(vivo, x, 5 + (i % 4) * (N2_CARTA[0] + 10), 8 + (i // 4) * (N2_CARTA[1] + 10))

        text _("Una cucharada de miel. La que me salga.") style "n2_tinta" size 26 pos (22, 330)
        ## Eco del menú de gesto de la cita: ella la apuntó en la lista que él tachaba.
        if gesto_cap2.get("nino") == "lista":
            text _("La sal") style "n2_tinta" size 26 strikethrough True xpos (MJ_AREA_W - 40) xanchor 1.0 ypos 330


## Un paso de la receta. Hecho, va tachado; apagado, dice qué le falta al tocarlo.
screen n2_carta(vivo, x, px, py):

    $ hecho = n2_hecho(vivo.c, x[0], vivo.tandas)
    $ fondo = "#FFFDF6"
    $ tinta = "#3A2440"
    if vivo.resaltada(x):
        $ fondo = ui_mezclar(PETALO_COLOR["nino"], "#FFFFFF", 0.6)
    elif not vivo.puede(x[0]):
        $ fondo = "#D8CFBF"
        $ tinta = "#5F5466"

    button:
        pos (px, py)
        xysize N2_CARTA
        padding (0, 0, 0, 0)
        background Solid(fondo)
        hover_foreground Solid("#FFFFFF28")
        sensitive (vivo.fase == "cocina" and not hecho)
        action Function(vivo.tocar, x[0])
        hover_sound audio.sfx_hover
        activate_sound audio.sfx_click

        text __(vivo.titulo(x)) style "n2_tinta" color tinta strikethrough hecho pos (14, 6) substitute False
        if not hecho:
            text __(x[2]) style "n2_rotulo" pos (14, 44) substitute False
            text __(vivo.linea(x)) style "n2_linea" color tinta pos (14, 78) xmaximum (N2_CARTA[0] - 24) line_spacing -4 substitute False


## 3 · Un fuego: la foto y, fuera de ella, qué hay, sus puntos y cómo está.
screen n2_fuego(vivo, cual, rotulo, x):

    $ f = vivo.fuego(cual)
    $ paso = "sacar_" + cual
    $ fondos = {"vacio": None, "falta": Solid("#E4DAC6"), "listo": Solid("#BFE3C4"), "ya": Solid("#FFC98A"), "quemado": Solid("#7A2A22")}
    $ tinta = "#3A2440"
    if f["estado"] == "quemado":
        $ tinta = "#FFFFFF"

    fixed:
        pos (x, N2_FUEGO_Y)
        xysize N2_FUEGO
        use n2_papel(N2_FUEGO[0], N2_FUEGO[1])

        fixed:
            pos (14, 14)
            xysize (N2_FOTO + 16, N2_FOTO + 16)
            use n2_marco_foto(f["foto"], N2_FOTO)

        text __(rotulo) style "n2_rotulo" pos (344, 12) substitute False
        text __(f["nombre"]) style "n2_tinta" size 34 pos (344, 42) substitute False

        ## Los puntos: llenos, los que lleva; vacíos, los que le faltan.
        hbox:
            pos (344, 98)
            spacing 12
            for k in range(f["dura"]):
                fixed:
                    xysize (34, 34)
                    add Solid("#3A2440", xsize=34, ysize=34)
                    if k >= f["n"]:
                        add Solid(IT1_PAPEL, xsize=26, ysize=26) pos (4, 4)

        if f["frase"] != "":
            frame:
                pos (344, 146)
                xsize 352
                padding (12, 6, 12, 8)
                background fondos[f["estado"]]
                text __(f["frase"]) style "n2_tinta" size 26 color tinta line_spacing -4 substitute False

        use n2_boton(_("Sacar"), Function(vivo.tocar, paso), 344, 242, (352, 80, 30), vivo.puede(paso))


## 4 · Abajo: la tabla y los botones. Tras un fallo, qué va a pasar y «Seguir».
screen n2_abajo(vivo):

    $ b = MJ_BOTON["primario"]

    fixed:
        pos (MJ_AREA_X, N2_BOTON_Y)
        xysize (640, 80)
        use n2_papel(640, 80)

        if vivo.fase == "cocina":
            text _("EN LA TABLA") style "n2_rotulo" pos (18, 6)
            hbox:
                pos (18, 38)
                spacing 14
                for i, cosa in enumerate(vivo.tabla()):
                    if i > 0:
                        text "·" style "n2_tinta" size 26
                    text __(cosa) style "n2_tinta" size 26 substitute False
        else:
            text __(vivo.explica()) style "n2_tinta" size 26 align (0.5, 0.5) text_align 0.5 xmaximum 610 substitute False

    if vivo.fase == "cocina":
        use n2_boton(_("Esperar"), Function(vivo.tocar, "esperar"), 1104, N2_BOTON_Y, (340, 80, 30), vivo.puede("esperar"))
        use n2_boton(_("Servir"), Function(vivo.tocar, "servir"), 1460, N2_BOTON_Y, b, vivo.puede("servir"))
    else:
        use n2_boton(_("Seguir"), Function(vivo.seguir), 1460, N2_BOTON_Y, b, not vivo.en_guarda(), True)


## 5 · El cierre: la última hamburguesa. Ninguna respuesta es mala.
screen n2_cierre(vivo):

    text _("LA ÚLTIMA"):
        style "mj_titulo"
        xpos MJ_AREA_CX
        xanchor 0.5
        ypos (MJ_AREA_Y + 4)
    text _("Queda una en el plato. Nino sigue de pie."):
        style "mj_cuerpo"
        size 28
        xpos MJ_AREA_CX
        xanchor 0.5
        ypos 176

    fixed:
        pos (MJ_AREA_CX - 178, 226)
        xysize (356, 356)
        use n2_marco_foto(n2_foto("plato_ultima"), 340)

    for i, x in enumerate(N2_CIERRE):
        use n2_boton(x[0], Function(vivo.repartir, x[1]), MJ_AREA_CX - 350, 620 + i * 104, (700, 80, 30), not vivo.en_guarda(), True)


################################################################################
##  PRUEBA — jump mj_probar_nino_cap2  (consola Shift+O)
##  Comprueba las reglas (n2_autocomprobar), dice qué imágenes faltan y abre el
##  minijuego con el estilo del álbum y la cita de Nino cálida.
################################################################################

label mj_probar_nino_cap2:

    scene bg_cocina
    with dissolve

    $ n2_avisos = n2_autocomprobar()
    $ narrator(n2_avisos[0])
    $ narrator(n2_avisos[1])
    $ n2_previo = (ui_estilo, nino_rama_cap2, dict(gesto_cap2), yotsuba_beat_cap2, ichika_beat_cap2, miku_beat_cap2)
    $ ui_estilo = "album"
    $ nino_rama_cap2 = "calida"
    $ persistent.mj_ganado_n2 = False

    menu:
        "Probar N2 · ¿qué nivel base?"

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

    menu:
        "¿Le tachó la lista en la cita?"

        "Sí (la receta trae «La sal» tachada)":
            $ gesto_cap2["nino"] = "lista"
        "No":
            $ gesto_cap2["nino"] = "bolsas"

    call mj_ejecutar("n2", "nino") from _call_mj_ejecutar_n2_prueba

    $ mj_extra_nivel = None
    $ ui_estilo, nino_rama_cap2, gesto_cap2, yotsuba_beat_cap2, ichika_beat_cap2, miku_beat_cap2 = n2_previo
    $ n2_info = cumple_mj["nino"]
    $ narrator("Resultado: " + n2_info["resultado"] + " · intentos " + str(n2_info["intentos"]) + " · nivel " + n2_info["nivel"] + " · beats " + str(n2_info["beats"]) + " · datos " + str(n2_info["datos"]).replace("{", "{{"))
    return

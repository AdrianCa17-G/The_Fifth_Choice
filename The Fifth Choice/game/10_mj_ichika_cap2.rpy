################################################################################
##  10_mj_ichika_cap2.rpy — I2 · El horario de la fiesta (Cap. 2, cumpleaños)
##
##  Verbo: LÓGICA. M06a (29/12/2026), con el diseño de M01b:
##  docs/MINIJUEGOS/MJ_ICHIKA_CAP2.md. Pulido en M06b (30/12/2026). Nivel base y caída tras un fallo: regla A del
##  Cap. 2 (mj_nivel(2), mj_hasta en 10_minijuegos.rpy). Sin reloj.
##
##  Fases: intro (solo el primer intento) → juego → cierre («¿Y este hueco?»), o
##  perdido. Se toca una tarjeta y después una casilla de su lugar; ocupada, se cambian.
##  Fallo: al pulsar «Así queda», Ichika dice una sola cosa (el primer choque por hora;
##  si no hay, la primera frase sin cumplir), eso mismo se marca en rojo hasta que se
##  mueve algo, y se pierde una oportunidad. Sin oportunidades, el siguiente intento trae otro horario del mismo nivel.
##  Difícil: al cuadrar, una hermana cambia su hora y hay que recolocar.
##  Las horas son números de columna (0 a 3); lo que se lee sale de I2_HORAS.
##  Al cambiar una frase, una hora o un horario: i2_autocomprobar() (la llama la prueba).
##
##  Uso:     call mj_ejecutar("i2", "ichika")  →  cumple_mj["ichika"]
##           datos = {errores, horario, hueco}; hueco = "ichika" / "dos" / "vacio", y
##           None si se saltó (leerlo con .get: sin jugar, datos va vacío).
##  Prueba:  jump mj_probar_ichika_cap2  (consola Shift+O)
##
##  [NUEVO] arte: los diez iconos (A26), images/mj_i2/<actividad>.png, 256×256. Cada uno
##    sale en su tarjeta en cuanto existe; mientras falte, solo el nombre.
##  [NUEVO] provisional: chibi con la ropa de calle (A11); hoy, el del Cap. 1.
################################################################################

define I2_T_GUARDA = 0.5         ## tras cambiar de fase, los botones no responden a un doble clic
define I2_CASILLA = (316, 132)   ## 130 de rótulo + 4 × 316 + 3 × 10 = 1424 ≤ 1440
define I2_PASO = 326             ## de una columna a la siguiente
define I2_ROTULO = 130           ## ancho de SALA y COCINA, a la izquierda
define I2_FRASE = (714, 46)      ## dos por fila; con el cambio son tres filas (acaban en 258)
define I2_HORA_Y = 274
define I2_LUGAR_Y = {"sala": 296, "cocina": 436}
define I2_BANDEJA_Y = {"sala": 588, "cocina": 712}  ## tarjetas por colocar, de 116 (acaban en 828)
define I2_BANDEJA_ALTO = 116
define I2_BOTON_Y = 846          ## el botón principal acaba en 926
define I2_ROJO = "#C8443C"
define I2_ROSA = "#D8486E"

## Cada lugar, con su papel (las tarjetas) y su fondo (las casillas vacías). El de la sala es
## IT1_PAPEL, que se define en un archivo posterior.
define I2_PAPEL = {"sala": "#F6EEDC", "cocina": "#D3E6F0"}
define I2_VACIA = {"sala": "#2A211C", "cocina": "#1B2832"}

## Lo que se lee de cada columna. En las frases, la hora en punto va corta (i2_hora).
define I2_HORAS = ["4:00", "4:30", "5:00", "5:30"]

define I2_LUGARES = ["sala", "cocina"]
define I2_LUGAR_TXT = {"sala": _("SALA"), "cocina": _("COCINA")}
define I2_ELIGE_TXT = {"sala": _("Ahora toca una hora de la sala."), "cocina": _("Ahora toca una hora de la cocina.")}

## Las actividades: (nombre, lugar, quién va).
define I2_ACTIVIDADES = {
    "karaoke":   (_("Karaoke"), "sala", ["ichika", "yotsuba"]),
    "cartas":    (_("Cartas"), "sala", ["miku", "itsuki"]),
    "mimica":    (_("Mímica"), "sala", ["ichika", "nino"]),
    "baile":     (_("Baile"), "sala", ["nino", "yotsuba"]),
    "trivia":    (_("Trivia de samuráis"), "sala", ["miku", "yotsuba"]),
    "limonada":  (_("Limonada"), "cocina", ["yotsuba", "itsuki"]),
    "palomitas": (_("Palomitas"), "cocina", ["ichika", "itsuki"]),
    "platos":    (_("Fregar los platos"), "cocina", ["nino", "miku"]),
    "te":        (_("Té"), "cocina", ["miku"]),
    "bocadillos": (_("Bocadillos"), "cocina", ["nino", "itsuki"]),
}

## Ichika es quien avisa: de lo suyo habla en primera persona.
## Los horarios de cada nivel (0 asistida, 1 media, 2 difícil).
##   frases:   (quién, frase, aviso si no se cumple, regla). {} = la hora de la regla.
##   solucion: una casilla por columna; None = el hueco.
##   puestas:  tarjetas que ya vienen colocadas y no se mueven.
##   cambio:   (qué frase se tacha, la nueva, la solución nueva). En la nueva, el primer
##             {} es la hora de antes.
## Solo hay seis reglas (ficha §5); una frase nueva tiene que usar una de ellas:
##   ("en", X, col)  ("no", X, col)  ("antes", X, Y)  ("tras", X, Y): X justo después de Y
##   ("junto", X, Y)  ("sin", hermana, col): ninguna tarjeta suya a esa hora
define I2_HORARIOS = [
    [
        {"clave": "A1",
            "frases": [
                ("miku", _("La trivia, antes que los platos."), _("Miku pidió la trivia antes que los platos."), ("antes", "trivia", "platos")),
                ("yotsuba", _("¡La limonada, a las {}!"), _("Yotsuba pidió la limonada a las {}."), ("en", "limonada", 1)),
            ],
            "solucion": {"sala": ["trivia", None, "karaoke"], "cocina": ["bocadillos", "limonada", "platos"]},
            "puestas": [], "cambio": None},
        {"clave": "A2",
            "frases": [
                ("yotsuba", _("¡El karaoke, justo después del baile!"), _("Yotsuba pidió el karaoke justo después del baile."), ("tras", "karaoke", "baile")),
                ("itsuki", _("A las {} no cuenten conmigo."), _("Itsuki no puede a las {}."), ("sin", "itsuki", 1)),
            ],
            "solucion": {"sala": [None, "baile", "karaoke"], "cocina": ["limonada", "te", "bocadillos"]},
            "puestas": [], "cambio": None},
        {"clave": "A3",
            "frases": [
                ("yotsuba", _("¡La trivia, justo después de la limonada!"), _("Yotsuba pidió la trivia justo después de la limonada."), ("tras", "trivia", "limonada")),
                ("miku", _("La trivia, antes que el baile."), _("Miku pidió la trivia antes que el baile."), ("antes", "trivia", "baile")),
            ],
            "solucion": {"sala": [None, "trivia", "baile"], "cocina": ["limonada", "bocadillos", "palomitas"]},
            "puestas": [], "cambio": None},
    ],
    [
        {"clave": "M1",
            "frases": [
                ("nino", _("Los platos, a las {}."), _("Nino pidió los platos a las {}."), ("en", "platos", 1)),
                ("ichika", _("El karaoke, antes que el baile."), _("Yo pedí el karaoke antes que el baile."), ("antes", "karaoke", "baile")),
                ("yotsuba", _("¡A las {} no cuenten conmigo!"), _("Yotsuba no puede a las {}."), ("sin", "yotsuba", 1)),
            ],
            "solucion": {"sala": ["mimica", None, "karaoke", "baile"], "cocina": ["te", "platos", "bocadillos", "palomitas"]},
            "puestas": ["mimica", "te"], "cambio": None},
        {"clave": "M2",
            "frases": [
                ("ichika", _("Las palomitas, justo después de los platos."), _("Yo pedí las palomitas justo después de los platos."), ("tras", "palomitas", "platos")),
                ("itsuki", _("Los bocadillos, antes que la limonada."), _("Itsuki pidió los bocadillos antes que la limonada."), ("antes", "bocadillos", "limonada")),
                ("miku", _("A las {} no cuenten conmigo."), _("Miku no puede a las {}."), ("sin", "miku", 2)),
            ],
            "solucion": {"sala": ["karaoke", "trivia", None, "mimica"], "cocina": ["platos", "palomitas", "bocadillos", "limonada"]},
            "puestas": ["karaoke", "platos"], "cambio": None},
        {"clave": "M3",
            "frases": [
                ("miku", _("Los platos, justo después de las palomitas."), _("Miku pidió los platos justo después de las palomitas."), ("tras", "platos", "palomitas")),
                ("nino", _("El baile, a las {}."), _("Nino pidió el baile a las {}."), ("en", "baile", 1)),
                ("yotsuba", _("¡A las {} no cuenten conmigo!"), _("Yotsuba no puede a las {}."), ("sin", "yotsuba", 3)),
            ],
            "solucion": {"sala": ["mimica", "baile", "karaoke", None], "cocina": ["limonada", "palomitas", "platos", "bocadillos"]},
            "puestas": ["mimica", "limonada"], "cambio": None},
    ],
    [
        {"clave": "D1",
            "frases": [
                ("itsuki", _("A las {} no cuenten conmigo."), _("Itsuki no puede a las {}."), ("sin", "itsuki", 3)),
                ("yotsuba", _("¡El karaoke, a las {} no!"), _("Yotsuba no quiere el karaoke a las {}."), ("no", "karaoke", 2)),
                ("nino", _("La mímica, a las {}."), _("Nino pidió la mímica a las {}."), ("en", "mimica", 0)),
                ("ichika", _("El karaoke y los bocadillos, a la vez."), _("Yo pedí el karaoke y los bocadillos a la vez."), ("junto", "karaoke", "bocadillos")),
            ],
            "solucion": {"sala": ["mimica", "karaoke", "trivia", None], "cocina": ["limonada", "bocadillos", "palomitas", "te"]},
            "puestas": [],
            "cambio": (2,
                ("nino", _("La mímica no es a las {}. Es a las {}."), _("Nino pidió la mímica a las {}."), ("en", "mimica", 1)),
                {"sala": ["karaoke", "mimica", "trivia", None], "cocina": ["bocadillos", "limonada", "palomitas", "te"]})},
        {"clave": "D2",
            "frases": [
                ("nino", _("A las {} no cuenten conmigo."), _("Nino no puede a las {}."), ("sin", "nino", 1)),
                ("ichika", _("El karaoke y el té, a la vez."), _("Yo pedí el karaoke y el té a la vez."), ("junto", "karaoke", "te")),
                ("itsuki", _("Las cartas, antes que las palomitas."), _("Itsuki pidió las cartas antes que las palomitas."), ("antes", "cartas", "palomitas")),
                ("miku", _("El té, a las {}."), _("Miku pidió el té a las {}."), ("en", "te", 3)),
            ],
            "solucion": {"sala": ["trivia", "cartas", "baile", "karaoke"], "cocina": ["bocadillos", None, "palomitas", "te"]},
            "puestas": [],
            "cambio": (3,
                ("miku", _("El té no es a las {}. Es a las {}."), _("Miku pidió el té a las {}."), ("en", "te", 2)),
                {"sala": ["trivia", "cartas", "karaoke", "baile"], "cocina": ["bocadillos", None, "te", "palomitas"]})},
        {"clave": "D3",
            "frases": [
                ("nino", _("Los platos, a las {}."), _("Nino pidió los platos a las {}."), ("en", "platos", 3)),
                ("ichika", _("La mímica, antes que las palomitas."), _("Yo pedí la mímica antes que las palomitas."), ("antes", "mimica", "palomitas")),
                ("yotsuba", _("¡El baile, antes que la trivia!"), _("Yotsuba pidió el baile antes que la trivia."), ("antes", "baile", "trivia")),
                ("itsuki", _("El baile y las palomitas, a la vez."), _("Itsuki pidió el baile y las palomitas a la vez."), ("junto", "baile", "palomitas")),
            ],
            "solucion": {"sala": ["mimica", "baile", "trivia", "karaoke"], "cocina": ["te", "palomitas", None, "platos"]},
            "puestas": [],
            "cambio": (0,
                ("nino", _("Los platos no son a las {}. Son a las {}."), _("Nino pidió los platos a las {}."), ("en", "platos", 2)),
                {"sala": ["mimica", "baile", "karaoke", "trivia"], "cocina": ["te", "palomitas", "platos", None]})},
    ],
]

define I2_REGLAS = [
    _("Cada cosa dura media hora y va en su lugar."),
    _("Nadie puede estar en dos sitios a la vez."),
    _("Y lo que ellas pidan, se cumple."),
]

define I2_CIERRE = [
    (_("Tuyo."), "ichika"),
    (_("De los dos."), "dos"),
    (_("Déjalo vacío."), "vacio"),
]

## Clave del horario que fuerza la etiqueta de prueba; None = al azar.
default i2_horario_prueba = None

style i2_tinta is default:
    font gui.libreta_font
    size 26
    color "#2F2A44"


init python:

    import itertools

    ## --- Reglas (funciones puras: las usan el juego y la autocomprobación) ---
    ## Un tablero es como «solucion»: {"sala": [actividad o None por columna], "cocina": [...]}.

    def i2_hora(c):
        """La hora como se dice en una frase: «4», «4:30»."""
        return I2_HORAS[c].replace(":00", "")

    def i2_frase(frase, vieja=None):
        """La frase con sus horas puestas: (quién, texto, aviso, regla)."""
        quien, texto, aviso, regla = frase
        horas = []
        if regla[0] in ("en", "no", "sin"):
            horas.append(i2_hora(regla[2]))
        aviso = __(aviso).format(*horas)
        if vieja is not None:
            horas.insert(0, i2_hora(vieja[3][2]))
        return (quien, __(texto).format(*horas), aviso, regla)

    def i2_columna(tablero, act):
        """En qué columna está; None si no está puesta."""
        fila = tablero[I2_ACTIVIDADES[act][1]]
        if act in fila:
            return fila.index(act)
        return None

    def i2_de(h):
        """Las actividades a las que va esa hermana."""
        return [a for a in I2_ACTIVIDADES if h in I2_ACTIVIDADES[a][2]]

    def i2_cumple(regla, tablero):
        """Con todas sus tarjetas puestas."""
        forma, x, y = regla
        if forma == "sin":
            for a in i2_de(x):
                if i2_columna(tablero, a) == y:
                    return False
            return True
        cx = i2_columna(tablero, x)
        if forma == "en":
            return cx == y
        if forma == "no":
            return cx != y
        cy = i2_columna(tablero, y)
        if forma == "antes":
            return cx < cy
        if forma == "tras":
            return cx == cy + 1
        e6_verificar(forma == "junto", "I2: regla desconocida: " + str(forma))
        return cx == cy

    def i2_choques(tablero):
        """Quién está en dos sitios a la vez: [(columna, hermana)], por orden de hora."""
        res = []
        for c in range(len(tablero["sala"])):
            a = tablero["sala"][c]
            b = tablero["cocina"][c]
            if a is not None and b is not None:
                for h in PETALO_ORDEN:
                    if h in I2_ACTIVIDADES[a][2] and h in I2_ACTIVIDADES[b][2]:
                        res.append((c, h))
        return res

    def i2_aviso(frases, tablero):
        """Lo único que señala Ichika: (lo que dice, qué se marca). Se marca un choque
        (columna, hermana) o la frase. (None, None) si todo cuadra. frases, ya con i2_frase."""
        choques = i2_choques(tablero)
        if choques:
            c, h = choques[0]
            if h == "ichika":
                return (__("Yo estoy en la sala y en la cocina. A las {}.").format(i2_hora(c)), choques[0])
            return (__("{} está en la sala y en la cocina. A las {}.").format(__(Y3_NOMBRE[h]), i2_hora(c)), choques[0])
        for f in frases:
            if not i2_cumple(f[3], tablero):
                return (f[2], f)
        return (None, None)

    ## --- Autocomprobación (ficha §5) ---

    def i2_colocaciones(solucion, puestas):
        """Todos los tableros sin choques con esas tarjetas y ese número de casillas."""
        filas = []
        for lugar in I2_LUGARES:
            fila = solucion[lugar]
            libres = [c for c in range(len(fila)) if fila[c] is None or fila[c] not in puestas]
            opciones = []
            for orden in itertools.permutations([fila[c] for c in libres]):
                nueva = list(fila)
                for c, a in zip(libres, orden):
                    nueva[c] = a
                opciones.append(nueva)
            filas.append(opciones)
        res = []
        for sala, cocina in itertools.product(*filas):
            tablero = {"sala": sala, "cocina": cocina}
            if not i2_choques(tablero):
                res.append(tablero)
        return res

    def i2_soluciones(reglas, tableros):
        return [t for t in tableros if all([i2_cumple(r, t) for r in reglas])]

    def i2_autocomprobar():
        """Los nueve horarios y los tres de después del cambio: una sola solución, la de
        la ficha; no sobra ninguna frase; y el hueco es de Ichika."""
        tabla = MJ_PARAMS["i2"]
        for p in [tabla["dificil"], tabla["media"], tabla["asistida"],
                  mj_mezclar(tabla["dificil"], tabla["asistida"], 0.5),
                  mj_mezclar(tabla["media"], tabla["asistida"], 0.5)]:
            e6_verificar(p["horario"] in (0, 1, 2), "I2: nivel de horario inválido: " + str(p["horario"]))
        for nivel in range(3):
            for horario in I2_HORARIOS[nivel]:
                clave = horario["clave"]
                e6_verificar((horario["cambio"] is not None) == (nivel == 2), "I2: el cambio es solo de difícil: " + clave)
                casos = [(clave, horario["frases"], horario["solucion"])]
                if horario["cambio"] is not None:
                    k, nueva, solucion = horario["cambio"]
                    e6_verificar(nueva[0] == horario["frases"][k][0], "I2: el cambio de " + clave + " lo dice otra hermana.")
                    frases = horario["frases"][:k] + horario["frases"][k + 1:] + [nueva]
                    casos.append((clave + " tras el cambio", frases, solucion))
                    for lugar in I2_LUGARES:
                        e6_verificar(set(solucion[lugar]) == set(horario["solucion"][lugar]), "I2: el cambio de " + clave + " trae otras tarjetas.")
                for donde, frases, solucion in casos:
                    for lugar in I2_LUGARES:
                        e6_verificar(len(solucion[lugar]) == [3, 4, 4][nivel], "I2: " + donde + " no lleva las horas de su nivel.")
                        for a in solucion[lugar]:
                            e6_verificar(a is None or I2_ACTIVIDADES[a][1] == lugar, "I2: " + str(a) + " no va en ese lugar en " + donde)
                    reglas = [f[3] for f in frases]
                    e6_verificar(len(reglas) == [2, 3, 4][nivel], "I2: " + donde + " no lleva las frases de su nivel.")
                    for f in frases:
                        e6_verificar(f[0] != "ichika" or f[3][0] != "sin", "I2: Ichika descubre el hueco en " + donde)
                    tableros = i2_colocaciones(solucion, horario["puestas"])
                    buenos = i2_soluciones(reglas, tableros)
                    e6_verificar(len(buenos) == 1, "I2: " + donde + " tiene " + str(len(buenos)) + " soluciones.")
                    e6_verificar(buenos[0] == solucion, "I2: la solución de " + donde + " no es la de la ficha.")
                    for k in range(len(reglas)):
                        e6_verificar(len(i2_soluciones(reglas[:k] + reglas[k + 1:], tableros)) > 1, "I2: sobra una frase en " + donde + ": " + frases[k][1])
                    huecos = [c for lugar in I2_LUGARES for c in range(len(solucion[lugar])) if solucion[lugar][c] is None]
                    e6_verificar(len(huecos) == 1, "I2: " + donde + " no tiene un solo hueco.")
                    for a in i2_de("ichika"):
                        e6_verificar(i2_columna(solucion, a) != huecos[0], "I2: el hueco de " + donde + " no es de Ichika.")

    def i2_esquina(lado):
        """La esquina de arriba a la derecha, doblada: el corte y el pliegue."""
        pliegue = Transform(Solid("#CDBFA6"), xysize=(lado * 2, lado * 2), rotate=45, rotate_pad=True, anchor=(0.5, 0.5), pos=(0, lado))
        return Transform(Fixed(Solid("#1C1410"), pliegue, xysize=(lado, lado)), crop=(0, 0, lado, lado))

    ## --- Estado vivo ---

    class MJI2(object):
        """Estado vivo de El horario de la fiesta. Lo crea la screen (default), no se
        guarda: al cargar, el intento empieza otra vez."""

        def __init__(self, params, con_intro):
            self.p = params
            self.reloj = MJReloj()
            self.globo = MJGlobo("ichika")
            ## El intento perdido deja su horario en los datos: el siguiente es otro.
            previo = store.mj_estado["datos"].get("horario")
            opciones = [x for x in I2_HORARIOS[int(params["horario"])] if x["clave"] != previo]
            self.horario = renpy.random.choice(opciones)
            for x in opciones:
                if x["clave"] == store.i2_horario_prueba:
                    self.horario = x
            self.frases = [i2_frase(f) for f in self.horario["frases"]]
            self.tachada = None
            self.puestas = self.horario["puestas"]
            self.tablero = {}
            self.tarjetas = []
            for lugar in I2_LUGARES:
                fila = self.horario["solucion"][lugar]
                self.tablero[lugar] = [None] * len(fila)
                for c, a in enumerate(fila):
                    if a in self.puestas:
                        self.tablero[lugar][c] = a
            ## En el orden de la tabla: el de la solución la descubriría.
            for a in I2_ACTIVIDADES:
                lugar = I2_ACTIVIDADES[a][1]
                if a in self.horario["solucion"][lugar] and a not in self.puestas:
                    self.tarjetas.append(a)
            ## Abajo, una fila por lugar, como en el tablero: actividad → columna.
            self.sitio = {}
            for lugar in I2_LUGARES:
                for c, a in enumerate([x for x in self.tarjetas if I2_ACTIVIDADES[x][1] == lugar]):
                    self.sitio[a] = c
            self.columnas = len(self.tablero["sala"])
            self.oport = int(params["oportunidades"])
            self.errores = 0
            self.sel = None
            self.aviso = ""
            self.tipo = "info"
            self.juzgado = False
            self.senal = None
            self.guiar = con_intro
            if con_intro:
                self.cambiar("intro")
                self.globo.poner(_("Tú colocas. Yo aviso si alguien choca."))
            else:
                self.cambiar("juego")

        ## --- lectura ---

        def colocadas(self):
            return len([a for a in self.tarjetas if i2_columna(self.tablero, a) is not None])

        def completo(self):
            return self.colocadas() == len(self.tarjetas)

        def activas(self):
            """Las frases que valen ahora, de arriba abajo (sin la tachada)."""
            return [f for k, f in enumerate(self.frases) if k != self.tachada]

        def x(self, c):
            """Borde izquierdo de la columna c; -1 = el rótulo. El horario va centrado."""
            ancho = I2_ROTULO + self.columnas * I2_PASO - (I2_PASO - I2_CASILLA[0])
            izq = MJ_AREA_CX - ancho // 2
            if c < 0:
                return izq
            return izq + I2_ROTULO + c * I2_PASO

        def destino(self, lugar, c):
            """La casilla admite la tarjeta elegida."""
            if self.fase != "juego" or self.sel is None or I2_ACTIVIDADES[self.sel][1] != lugar:
                return False
            return self.tablero[lugar][c] not in self.puestas

        def tocable(self, lugar, c):
            hay = self.tablero[lugar][c]
            if self.fase != "juego" or hay in self.puestas:
                return False
            return hay is not None or self.destino(lugar, c)

        def fallo(self):
            """Recién juzgado y mal: dura hasta que se mueve algo."""
            return self.juzgado and self.tipo == "mal"

        def choca(self, act):
            """Quiénes de esa tarjeta salen en rojo: con asistencia, todo el que choca; sin
            ella, solo el choque que acaba de decir Ichika."""
            c = i2_columna(self.tablero, act)
            if self.p["marcar"]:
                rojos = i2_choques(self.tablero)
            elif self.fallo():
                rojos = [self.senal]
            else:
                rojos = []
            return [x[1] for x in rojos if x[0] == c and x[1] in I2_ACTIVIDADES[act][2]]

        def franja(self):
            """El aviso de abajo. En el primer intento, dice qué tocar hasta colocar una."""
            if self.fase == "juego" and self.guiar:
                if self.sel is None:
                    return _("Toca una de las tarjetas de abajo.")
                return I2_ELIGE_TXT[I2_ACTIVIDADES[self.sel][1]]
            return self.aviso

        def cumplida(self, regla):
            """Asistencia: la frase ya se cumple, con todas sus tarjetas puestas."""
            if not self.p["marcar"]:
                return False
            actos = [a for a in regla[1:] if a in I2_ACTIVIDADES]
            if regla[0] == "sin":
                actos = i2_de(regla[1])
            for a in actos:
                if a in self.tarjetas and i2_columna(self.tablero, a) is None:
                    return False
            return i2_cumple(regla, self.tablero)

        def listo(self):
            """«Así queda» responde. Un tablero ya juzgado no se repite: un doble clic
            costaría otra oportunidad."""
            return self.completo() and not self.juzgado

        def en_guarda(self):
            return self.reloj.t - self.t_fase < I2_T_GUARDA

        def expresion(self):
            estado = ""
            if self.fase == "cierre":
                estado = "feliz"
            elif self.fallo():
                estado = "triste"
            elif self.completo():
                ## Aún puede no cuadrar: contenta, solo en el cierre; con esfuerzo parecería mal.
                return "animo"
            return mj_chibi_expresion(self.colocadas(), len(self.tarjetas), estado)

        def anim(self):
            if self.fase == "cierre":
                return "salto"
            if self.fallo():
                return "tiembla"
            return "quieto"

        def pista(self):
            """Donde estaban las tarjetas, cuando ya no queda ninguna."""
            if self.fase == "perdido":
                return _("Sin oportunidades. El próximo horario será otro.")
            if self.fallo():
                return _("Mueve algo y vuelve a probar. Si la casilla está ocupada, las tarjetas se cambian de sitio.")
            if self.juzgado:
                return _("Recoloca lo que haga falta para la hora nueva.")
            return _("Ya está todo puesto. Si cuadra, pulsa «Así queda».")

        def datos(self, hueco=None):
            return {"errores": self.errores, "horario": self.horario["clave"], "hueco": hueco}

        ## --- acciones ---

        def cambiar(self, fase):
            self.fase = fase
            self.t_fase = self.reloj.t

        def elegir(self, act):
            """Toca una tarjeta de abajo; otra vez, la suelta."""
            if self.sel == act:
                self.sel = None
            else:
                self.sel = act

        def casilla(self, lugar, c):
            """Toca una casilla: coloca la elegida (o la cambia con la que haya) o elige
            la que hay."""
            hay = self.tablero[lugar][c]
            if hay == self.sel or not self.destino(lugar, c):
                self.elegir(hay)
                return
            origen = i2_columna(self.tablero, self.sel)
            if origen is not None:
                self.tablero[lugar][origen] = hay
            self.tablero[lugar][c] = self.sel
            self.sel = None
            self.guiar = False
            self.juzgado = False
            self.aviso = ""

        def boton(self):
            """«Empezar», «Así queda» y, al perder, «Seguir»."""
            if self.fase == "intro":
                self.cambiar("juego")
                return None
            if self.fase == "perdido":
                return {"resultado": "perdido", "progreso": 0, "datos": self.datos()}
            self.sel = None
            self.juzgado = True
            aviso, self.senal = i2_aviso(self.activas(), self.tablero)
            if aviso is not None:
                mj_sfx("fallo")
                self.errores += 1
                self.oport -= 1
                self.aviso = aviso
                self.tipo = "mal"
                if self.oport <= 0:
                    self.cambiar("perdido")
                return None
            mj_sfx("acierto")
            if self.horario["cambio"] is not None and self.tachada is None:
                k, nueva, solucion = self.horario["cambio"]
                self.tachada = k
                self.frases.append(i2_frase(nueva, self.horario["frases"][k]))
                self.aviso = __("Cuadraba, pero {} cambió su hora.").format(__(Y3_NOMBRE[nueva[0]]))
                self.tipo = "info"
                self.globo.poner(_("Cambio de última hora."))
                return None
            self.aviso = ""
            self.cambiar("cierre")
            self.globo.poner(_("¿Y este hueco?"), 999.0)
            return None

        def cerrar(self, hueco):
            return {"resultado": "ganado", "progreso": 1, "datos": self.datos(hueco)}

        def tick(self):
            self.globo.avanzar(self.reloj.avanzar())

    mj_registrar("i2", "mj_i2", _("El horario de la fiesta"), True, cap=2)


################################################################################
##  SCREENS
################################################################################

screen mj_i2(hermana, params, inicio, intento, fallos, nivel, titulo):

    modal True
    zorder 95

    default vivo = MJI2(params, intento == 1)

    timer 0.05 repeat True action Function(vivo.tick)

    add "bg_salon_actos_una_luz" fit "cover"

    use mj_marco(hermana, titulo, intento, fallos, nivel, vivo.colocadas(), len(vivo.tarjetas), None, None, _("COLOCADAS"), vidas=vivo.oport, vidas_max=int(params["oportunidades"]), vidas_txt=_("OPORTUNIDADES"), chibi=vivo.expresion(), globo=vivo.globo, anim=vivo.anim(), aviso=vivo.franja(), aviso_tipo=vivo.tipo):

        if vivo.fase == "intro":
            use i2_intro(vivo, __(Y2_NIVEL_TXT[nivel]))
        else:
            use i2_frases(vivo)
            use i2_tablero(vivo)
            if vivo.fase == "cierre":
                use i2_cierre(vivo)
            else:
                use i2_bandeja(vivo)


screen i2_boton(vivo, texto, activo):

    $ b = MJ_BOTON["primario"]

    fixed:
        xpos MJ_AREA_CX
        xanchor 0.5
        ypos I2_BOTON_Y
        xysize (b[0], b[1])
        use cinta_boton(texto, Function(vivo.boton), "ichika", b[0], b[1], b[2], activo)


## Una hermana: su motivo y su nombre. En rojo, choca.
screen i2_quien(h, choca=False, tam=26, aire=(4, 0, 6, 0)):

    $ tono = ui_mezclar(PETALO_COLOR[h], "#000000", 0.6)
    $ fondo = None
    if choca:
        $ tono = "#FFFFFF"
        $ fondo = Solid(I2_ROJO)

    frame:
        background fondo
        padding aire
        hbox:
            spacing 4
            add Transform("ui/hud_icono_" + h + ".png", zoom=0.7, matrixcolor=TintMatrix(tono)) yalign 0.5
            text __(Y3_NOMBRE[h]) style "i2_tinta" size tam color tono yalign 0.5 substitute False


## 1 · La intro: las tres reglas, en el papel de Ichika.
screen i2_intro(vivo, etiqueta):

    vbox:
        xpos MJ_AREA_CX
        xanchor 0.5
        ypos (MJ_AREA_Y + 14)
        spacing 6
        text _("DOS SITIOS Y CINCO HERMANAS") style "mj_titulo" xalign 0.5
        text etiqueta style "mj_etiqueta" xalign 0.5 substitute False

    fixed:
        xpos MJ_AREA_CX
        xanchor 0.5
        ypos 240
        xysize (1000, 290)
        use it2_hoja(1000, 290, 70)
        for k, regla in enumerate(I2_REGLAS):
            text (str(k + 1) + ".") style "i2_tinta" size 34 color "#B94A6A" xpos 50 ypos (66 + k * 70) yanchor 1.0
            text __(regla) style "i2_tinta" size 34 xpos 110 ypos (66 + k * 70) yanchor 1.0 substitute False

        ## Eco del menú de gesto de la cita: solo si él le apuntó la toma en el guion.
        if gesto_cap2.get("ichika") == "apunte":
            add i2_esquina(46) xpos 1000 xanchor 1.0
            fixed:
                pos (690, 222)
                xysize (290, 54)
                fixed:
                    at polaroid_giro(-3)
                    xysize (290, 54)
                    add Solid(ui_mezclar(PETALO_COLOR["ichika"], "#FFFFFF", 0.3))
                    text _("Toma 5: la buena") style "i2_tinta" size 28 align (0.5, 0.5)

    frame:
        xpos MJ_AREA_CX
        xanchor 0.5
        ypos 688
        yanchor 0.5
        xsize 1380
        padding (40, 18, 40, 20)
        background Solid("#1B1026CC")

        vbox:
            xalign 0.5
            spacing 10

            use i2_instruccion(_("Cada tarjeta dice quién va. Tócala y elige una hora en su fila."))
            use i2_instruccion(_("Puedes moverla las veces que quieras."))
            if vivo.puestas:
                use i2_instruccion(_("Las que llevan cinta ya están decididas: no se mueven."))
            use i2_instruccion(_("Si algo no cuadra, pierdes una oportunidad e Ichika te dice qué es. No hay reloj."))
            if vivo.p["marcar"]:
                use i2_instruccion(_("Quien esté en dos sitios sale en rojo. Lo que ya se cumple lleva un ✓."))

    use i2_boton(vivo, _("Empezar"), not vivo.en_guarda())


screen i2_instruccion(texto):

    text __(texto) style "mj_cuerpo" size 28 xalign 0.5 text_align 0.5 substitute False


## 2 · Lo que piden ellas, siempre a la vista. La tercera fila es para el cambio.
screen i2_frases(vivo):

    $ w, h = I2_FRASE

    vbox:
        xpos MJ_AREA_X
        ypos MJ_AREA_Y
        spacing 4
        for k in range(0, len(vivo.frases), 2):
            hbox:
                spacing 12
                for j in range(k, min(k + 2, len(vivo.frases))):
                    $ quien, texto, aviso, regla = vivo.frases[j]
                    $ vieja = (j == vivo.tachada)
                    $ papel = IT1_PAPEL
                    if vieja:
                        $ papel = "#B8AE9E"
                    ## El borde: en rojo, la que acaba de fallar; en rosa, la hora nueva.
                    $ borde = papel
                    if vivo.fallo() and vivo.senal is vivo.frases[j]:
                        $ borde = I2_ROJO
                    elif vivo.tachada is not None and j == len(vivo.frases) - 1:
                        $ borde = I2_ROSA
                    fixed:
                        xysize (w, h)
                        add Solid(borde)
                        add Solid(papel, xsize=w - 8, ysize=h - 8) pos (4, 4)
                        hbox:
                            xpos 8
                            yalign 0.5
                            spacing 8
                            use i2_quien(quien, False, 24, (0, 4, 0, 0))
                            text texto style "i2_tinta" size 28 strikethrough vieja yalign 0.5 substitute False
                        if not vieja and vivo.cumplida(regla):
                            ## Klee One no tiene el ✓: va en la fuente de las frases.
                            text "✓" style "mj_aviso_texto" size 30 color "#2E7D4F" xpos (w - 4) xanchor 1.0 yalign 0.5


## 3 · El horario: una columna por media hora y dos filas.
screen i2_tablero(vivo):

    for c in range(vivo.columnas):
        text I2_HORAS[c] style "mj_cifra" xpos (vivo.x(c) + I2_CASILLA[0] // 2) xanchor 0.5 ypos I2_HORA_Y yanchor 0.5

    for lugar in I2_LUGARES:
        use i2_rotulo(vivo, lugar, I2_LUGAR_Y[lugar] + I2_CASILLA[1] // 2)
        for c in range(vivo.columnas):
            $ hay = vivo.tablero[lugar][c]
            if hay is not None:
                use i2_tarjeta(vivo, hay, vivo.x(c), I2_LUGAR_Y[lugar], I2_CASILLA[1], Function(vivo.casilla, lugar, c), vivo.tocable(lugar, c), vivo.destino(lugar, c))
            else:
                use i2_vacia(vivo, lugar, c)


## SALA o COCINA, a la izquierda de su fila.
screen i2_rotulo(vivo, lugar, y):

    text __(I2_LUGAR_TXT[lugar]) style "mj_etiqueta" size 24 kerning 1 color I2_PAPEL[lugar] xpos vivo.x(-1) ypos y yanchor 0.5 substitute False


screen i2_vacia(vivo, lugar, c):

    $ w, h = I2_CASILLA
    $ borde = "#8A7C70"
    $ fondo = I2_VACIA[lugar]
    if vivo.destino(lugar, c) or vivo.fase == "cierre":
        $ borde = PETALO_COLOR["ichika"]
        $ fondo = "#6B4650"

    button:
        pos (vivo.x(c), I2_LUGAR_Y[lugar])
        xysize (w, h)
        padding (0, 0, 0, 0)
        background Solid(borde)
        hover_foreground Solid("#FFFFFF28")
        sensitive vivo.tocable(lugar, c)
        action Function(vivo.casilla, lugar, c)
        hover_sound audio.sfx_hover
        activate_sound audio.sfx_click

        add Solid(fondo, xsize=w - 8, ysize=h - 8) pos (4, 4)
        ## El cierre: el hueco que señala Ichika.
        if vivo.fase == "cierre":
            add Transform("ui/hud_icono_ichika.png", zoom=1.6, matrixcolor=TintMatrix(borde)) align (0.5, 0.5)


## Una tarjeta, abajo o en su casilla: actividad y quién va. El papel dice su lugar.
screen i2_tarjeta(vivo, act, x, y, alto, accion, activa, destino=False):

    $ nombre, lugar, van = I2_ACTIVIDADES[act]
    $ ancho = I2_CASILLA[0]
    $ icono = "images/mj_i2/" + act + ".png"
    $ con_icono = renpy.loadable(icono)
    $ tam, centro, maximo = (32, ancho // 2, ancho - 16)
    if con_icono:
        $ tam, centro, maximo = (26, 195, 230)
    $ choca = vivo.choca(act)
    $ borde = "#9C8F80"
    $ fondo = I2_PAPEL[lugar]
    if choca:
        $ borde = I2_ROJO
    if destino:
        $ borde = PETALO_COLOR["ichika"]
    if vivo.sel == act:
        $ borde = I2_ROSA
        $ fondo = ui_mezclar(PETALO_COLOR["ichika"], "#FFFFFF", 0.35)

    button:
        pos (x, y)
        xysize (ancho, alto)
        padding (0, 0, 0, 0)
        background Solid(borde)
        hover_foreground Solid("#FFFFFF28")
        sensitive activa
        action accion
        hover_sound audio.sfx_hover
        activate_sound audio.sfx_click

        add Solid(fondo, xsize=ancho - 10, ysize=alto - 10) pos (5, 5)
        if con_icono:
            add Transform(icono, xysize=(64, 64)) pos (12, 8)
        text __(nombre):
            style "i2_tinta"
            size tam
            line_leading -6
            text_align 0.5
            xpos centro
            xanchor 0.5
            xmaximum maximo
            ypos (alto // 2 - 18)
            yanchor 0.5
            substitute False
        hbox:
            xpos (ancho // 2)
            xanchor 0.5
            ypos (alto - 8)
            yanchor 1.0
            spacing 6
            for h in van:
                use i2_quien(h, h in choca)
        ## Fija: la cinta, en la esquina (en el centro tapaba la hora). A la izquierda: por la
        ## derecha la cortaría la casilla siguiente, que se dibuja después.
        if act in vivo.puestas:
            add Transform("ui/album/washi_ichika.png", zoom=0.42, rotate=-38, rotate_pad=False) pos (14, 12) anchor (0.5, 0.5)


## 4 · Las tarjetas por colocar, una fila por lugar. Cada una guarda su sitio: las demás
## no se corren.
screen i2_bandeja(vivo):

    if vivo.completo():
        text __(vivo.pista()):
            style "mj_cuerpo"
            size 28
            text_align 0.5
            xpos MJ_AREA_CX
            xanchor 0.5
            ypos 700
            yanchor 0.5
            xmaximum 1300
            substitute False
    else:
        for lugar in I2_LUGARES:
            $ quedan = [a for a in vivo.tarjetas if I2_ACTIVIDADES[a][1] == lugar and i2_columna(vivo.tablero, a) is None]
            if quedan:
                use i2_rotulo(vivo, lugar, I2_BANDEJA_Y[lugar] + I2_BANDEJA_ALTO // 2)
            for act in quedan:
                use i2_tarjeta(vivo, act, vivo.x(vivo.sitio[act]), I2_BANDEJA_Y[lugar], I2_BANDEJA_ALTO, Function(vivo.elegir, act), vivo.fase == "juego")

    if vivo.fase == "perdido":
        use i2_boton(vivo, _("Seguir"), not vivo.en_guarda())
    else:
        use i2_boton(vivo, _("Así queda"), vivo.listo())


## 5 · El cierre: todo cuadra y sobra una casilla. Ninguna respuesta es mala.
screen i2_cierre(vivo):

    text _("Todo cuadra. Ichika pone el dedo en la casilla vacía."):
        style "mj_cuerpo"
        size 28
        xpos MJ_AREA_CX
        xanchor 0.5
        ypos 588

    vbox:
        xpos MJ_AREA_CX
        xanchor 0.5
        ypos 640
        spacing 20
        for texto, valor in I2_CIERRE:
            use cinta_boton(__(texto), Function(vivo.cerrar, valor), "ichika", 700, 80, 30, not vivo.en_guarda())


################################################################################
##  PRUEBA — jump mj_probar_ichika_cap2  (consola Shift+O)
##  Comprueba los horarios (i2_autocomprobar) y abre el minijuego con el estilo del
##  álbum y la cita de Ichika cálida.
################################################################################

label mj_probar_ichika_cap2:

    scene bg_salon_actos_una_luz
    with dissolve

    $ i2_autocomprobar()
    $ i2_previo = (ui_estilo, ichika_rama_cap2, dict(gesto_cap2), yotsuba_beat_cap2, ichika_beat_cap2, miku_beat_cap2)
    $ ui_estilo = "album"
    $ ichika_rama_cap2 = "calida"
    $ persistent.mj_ganado_i2 = False

    ## Con los otros dos beats iguales, el de Ichika (abajo) no cambia el nivel.
    menu:
        "Probar I2 · ¿qué nivel base?"

        "Regla A · 0 o 1 beats cálidos (sale difícil)":
            $ mj_extra_nivel = None
            $ yotsuba_beat_cap2, miku_beat_cap2 = ("tibia", None)
        "Regla A · 2 o 3 beats cálidos (sale media)":
            $ mj_extra_nivel = None
            $ yotsuba_beat_cap2, miku_beat_cap2 = ("calida", "calida")
        "Forzar difícil":
            $ mj_extra_nivel = "dificil"
        "Forzar media":
            $ mj_extra_nivel = "media"
        "Forzar asistida":
            $ mj_extra_nivel = "asistida"

    $ narrator("¿Qué horario?", interact=False)
    $ i2_horario_prueba = renpy.display_menu([("Al azar", None)] + [(x["clave"], x["clave"]) for x in I2_HORARIOS[MJ_PARAMS["i2"][mj_nivel(2)]["horario"]]])

    menu:
        "¿Cómo acabó el beat de Ichika?"

        "Cálido":
            $ ichika_beat_cap2 = "calida"
        "Tibio":
            $ ichika_beat_cap2 = "tibia"
        "Frío":
            $ ichika_beat_cap2 = "fria"

    menu:
        "¿Le apuntó la toma en la cita?"

        "Sí (la intro lleva su nota)":
            $ gesto_cap2["ichika"] = "apunte"
        "No":
            $ gesto_cap2["ichika"] = "luz"

    call mj_ejecutar("i2", "ichika") from _call_mj_ejecutar_i2_prueba

    $ mj_extra_nivel = None
    $ i2_horario_prueba = None
    $ ui_estilo, ichika_rama_cap2, gesto_cap2, yotsuba_beat_cap2, ichika_beat_cap2, miku_beat_cap2 = i2_previo
    $ i2_info = cumple_mj["ichika"]
    $ narrator("Resultado: " + i2_info["resultado"] + " · intentos " + str(i2_info["intentos"]) + " · nivel " + i2_info["nivel"] + " · beats " + str(i2_info["beats"]) + " · datos " + str(i2_info["datos"]).replace("{", "{{"))
    return

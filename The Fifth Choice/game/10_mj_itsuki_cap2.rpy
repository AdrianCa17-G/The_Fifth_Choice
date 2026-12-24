################################################################################
##  10_mj_itsuki_cap2.rpy — It2 · La ruta de los puestos (Cap. 2, cumpleaños)
##
##  Verbo: MEMORIA. M04a (22/12/2026), con el diseño de M01a:
##  docs/MINIJUEGOS/MJ_ITSUKI_CAP2.md. Pulido en M04b (23/12/2026). Nivel base y caída tras
##  un fallo: regla A del Cap. 2 (mj_nivel(2), mj_hasta en 10_minijuegos.rpy).
##
##  Fases: repaso (seis polaroids) → encargo (la página de la libreta) → calle
##  (seis puestos, sin volver atrás) → cierre («¿Esto lo apunto?»). Sin reloj.
##  Fallo: al dejar un puesto, si falta o sobra alguien o la cantidad no es esa, se
##  pierde una oportunidad; se ve la corrección y la ruta sigue. Sin oportunidades,
##  el intento se pierde y el siguiente trae otro encargo (IT2_PEDIDOS).
##  Difícil: cada pedido se dice por lo que pasó en la cita. Cada pista vale para
##  UN solo puesto: antes de tocar una, mirar la tabla de la ficha (§5).
##
##  Uso:     call mj_ejecutar("it2", "itsuki")  →  cumple_mj["itsuki"]
##           datos = {errores, pedidos, libreta, encargo}; libreta = "nada" / "plan" /
##           "mia", y None si se saltó (leerla con .get: sin jugar, datos va vacío).
##  Prueba:  jump mj_probar_itsuki_cap2  (consola Shift+O)
##
##  [NUEVO] arte provisional:
##    · fondo: bg_calle_puestos_noche en cuanto exista calle_puestos.webp (A10);
##      mientras tanto, bg_departamento.
##    · chibis con la ropa de calle (A11–A12): hoy los del Cap. 1.
##    · chibi de Raiha (A13): images/chibis/raiha_neutral.png; mientras falte, una «R».
##    · fotos de los seis puestos (A27): images/mj_it2/<clave>.webp (512×512). Con las
##      seis, salen en el repaso y en la calle; mientras falte una, solo texto.
##    · él va siempre sin cara: solo texto.
################################################################################

define IT2_FONDO = "bg_calle_puestos_noche" if renpy.loadable("images/bg/cap2_citas/calle_puestos.webp") else "bg_departamento"
define IT2_T_BIEN = 1.4         ## el puesto acertado se queda a la vista
define IT2_T_GUARDA = 0.5       ## tras cambiar de fase, los botones no responden: un doble clic
                                ## en «Seguir» cerraría la libreta sin haberla leído, y un toque
                                ## en las fichas elegiría la respuesta del cierre
define IT2_BOTON_Y = 846        ## el botón principal no se mueve entre fases (acaba en 926)
define IT2_FOTO = (216, 300)    ## polaroid del repaso: 6 × 216 + 5 × 20 = 1396 ≤ 1440
define IT2_FOTO_ALTO = 384      ## con las fotos (A27), la polaroid crece para que quepa el nombre
define IT2_FICHA = (180, 236)   ## ficha de quién pide: 7 × 180 + 6 × 20 = 1380 ≤ 1440
define IT2_CHIBI_ZOOM = 0.26

## Los puestos, en el orden de la cita: (clave, nombre, pie del repaso, pistas de difícil).
define IT2_PUESTOS = [
    ("bolitas", _("bolitas de pulpo"), _("quemaba: no cuenta"),
        [_("lo que me comí sin soplar"), _("lo que quemaba"), _("donde empezó la ruta")]),
    ("bollos", _("bollos al vapor"), _("compartido: sí cuenta"),
        [_("lo que compartimos, como en la azotea"), _("lo que apunté como compartido"), _("lo que vino justo después de las bolitas")]),
    ("fideos", _("fideos chinos"), _("demasiada salsa"),
        [_("el que llevaba demasiada salsa"), _("el que se quedó con toda la salsa"), _("lo que hubo entre los bollos y el maíz")]),
    ("maiz", _("maíz asado"), _("poca salsa"),
        [_("el que no tenía suficiente salsa"), _("el que se quedó corto de salsa"), _("lo que vino justo antes del postre")]),
    ("pastelitos", _("pastelitos con forma de pez"), _("postre: va aparte"),
        [_("lo que va aparte"), _("el postre"), _("el dulce, el mejor de la calle")]),
    ("pinchos", _("pinchos de pollo"), _("el final"),
        [_("el final"), _("donde quedó saldada la deuda"), _("lo que está al fondo de la calle")]),
]

## Las fotos van todas o ninguna: una ruta a medias parecería una pista.
define IT2_FOTOS = all([renpy.loadable("images/mj_it2/" + x[0] + ".webp") for x in IT2_PUESTOS])

## Quién puede pedir («mc» = él), en el orden de las fichas.
define IT2_GENTE = ["ichika", "nino", "miku", "yotsuba", "itsuki", "mc", "raiha"]

## Los encargos: (quién, puesto, cuántos). Los seis que comen; Nino cocinó y pide
## «nada» (sale en la libreta solo con los siete pedidos). Máximo 3 por puesto.
define IT2_PEDIDOS = [
    [("yotsuba", "bolitas", 2), ("ichika", "bollos", 1), ("miku", "maiz", 1), ("raiha", "pastelitos", 1), ("mc", "pinchos", 1), ("itsuki", "fideos", 2)],
    [("ichika", "fideos", 1), ("miku", "bolitas", 1), ("yotsuba", "maiz", 2), ("itsuki", "pastelitos", 2), ("raiha", "pastelitos", 1), ("mc", "bollos", 1)],
    [("miku", "bollos", 2), ("raiha", "bolitas", 1), ("mc", "bolitas", 1), ("ichika", "pinchos", 1), ("itsuki", "pinchos", 2), ("yotsuba", "pastelitos", 1)],
    [("yotsuba", "fideos", 1), ("mc", "maiz", 2), ("ichika", "maiz", 1), ("raiha", "bollos", 1), ("miku", "pastelitos", 1), ("itsuki", "bolitas", 2)],
    [("itsuki", "maiz", 1), ("ichika", "bolitas", 1), ("yotsuba", "pinchos", 2), ("miku", "fideos", 1), ("mc", "fideos", 2), ("raiha", "pinchos", 1)],
    [("raiha", "maiz", 1), ("yotsuba", "bollos", 2), ("itsuki", "bollos", 1), ("miku", "pinchos", 1), ("mc", "pastelitos", 1), ("ichika", "pastelitos", 2)],
]

## Globo de Itsuki. Sin vocabulario de la Cadena de conversiones (paso, cuadra, tiempo).
define IT2_GLOBOS = {
    "repaso":  [_("Esta fue la ruta. En orden."), _("Seis puestos. Los repaso contigo.")],
    "encargo": [_("Este es el encargo. Léelo bien."), _("Lo leo una vez. Con eso basta.")],
    "calle":   [_("Libreta cerrada. Esta vez, de memoria.")],
    "ojeada":  [_("...Una esquina quedó abierta. No la mires mucho.")],
    "acierto": [_("Correcto."), _("Eso era lo que pedían."), _("Bien recordado.")],
    "fallo":   [_("La libreta decía otra cosa."), _("Eso no era lo que pedían.")],
    "ultimo":  [_("Los pinchos son el final.")],
}


init python:

    def it2_nombre(q):
        if q == "mc":
            return nombre_jugador
        return __(Y3_NOMBRE[q])

    def it2_lineas(encargo, p):
        """Las líneas de la libreta, en orden al azar: (quién, puesto, cuántos, texto)."""
        encargo = list(encargo)
        renpy.random.shuffle(encargo)
        textos = {}
        for clave, nombre, pie, pistas in IT2_PUESTOS:
            textos[clave] = [nombre] * len(pistas)
            if p["pistas"]:
                textos[clave] = list(pistas)
                renpy.random.shuffle(textos[clave])
        lineas = []
        for quien, clave, cuantos in encargo[:int(p["pedidos"])]:
            if not p["cantidades"]:
                cuantos = 1
            lineas.append((quien, clave, cuantos, textos[clave].pop()))
        if p["pedidos"] > len(encargo):
            lineas.insert(renpy.random.randint(0, len(lineas)), ("nino", None, 0, _("nada")))
        return lineas

    def it2_autocomprobar():
        """Invariantes de las tablas y de los encargos, en los tres niveles y en los
        medios caminos de la asistencia. La llama la etiqueta de prueba. Que una pista
        valga para un solo puesto no se puede comprobar aquí: tabla en la ficha, §5."""
        claves = []
        pistas = []
        for x in IT2_PUESTOS:
            claves.append(x[0])
            pistas += x[3]
        e6_verificar(len(pistas) == len(set(pistas)), "It2: hay una pista repetida.")
        for i, encargo in enumerate(IT2_PEDIDOS):
            quienes = sorted([x[0] for x in encargo] + ["nino"])
            e6_verificar(quienes == sorted(IT2_GENTE), "It2: en el encargo " + str(i) + " falta o sobra alguien.")
            for x in encargo:
                e6_verificar(x[1] in claves and x[2] in (1, 2), "It2: pedido inválido en el encargo " + str(i) + ": " + str(x))
        tabla = MJ_PARAMS["it2"]
        niveles = [tabla["dificil"], tabla["media"], tabla["asistida"],
                   mj_mezclar(tabla["dificil"], tabla["asistida"], 0.5),
                   mj_mezclar(tabla["media"], tabla["asistida"], 0.5)]
        for p in niveles:
            for encargo in IT2_PEDIDOS:
                for _k in range(20):
                    lineas = it2_lineas(encargo, p)
                    e6_verificar(len(lineas) == int(p["pedidos"]), "It2: " + str(len(lineas)) + " pedidos, se esperaban " + str(p["pedidos"]))
                    e6_verificar(("nino" in [x[0] for x in lineas]) == (len(lineas) == len(IT2_GENTE)), "It2: Nino solo sale con los siete.")
                    if p["pistas"]:
                        e6_verificar(len(set([x[3] for x in lineas])) == len(lineas), "It2: dos pedidos con la misma pista.")

    class MJIt2(object):
        """Estado vivo de La ruta de los puestos. Lo crea la screen (default), no se
        guarda: al cargar, el intento empieza otra vez desde el repaso."""

        def __init__(self, params):
            self.p = params
            self.reloj = MJReloj()
            self.globo = MJGlobo("itsuki")
            ## El intento perdido deja su encargo en los datos: el siguiente es otro.
            previo = store.mj_estado["datos"].get("encargo")
            self.encargo = renpy.random.choice([i for i in range(len(IT2_PEDIDOS)) if i != previo])
            self.lineas = it2_lineas(IT2_PEDIDOS[self.encargo], params)
            self.oport = int(params["oportunidades"])
            self.errores = 0
            self.puesto = 0
            self.marcas = {}
            self.aviso = ""
            self.espera = 0.0
            self.cambiar("repaso")
            self.decir("repaso")

        ## --- lectura ---

        def pide(self, q):
            """Cuántos pide q en el puesto actual."""
            for quien, clave, cuantos, texto in self.lineas:
                if quien == q and clave == IT2_PUESTOS[self.puesto][0]:
                    return cuantos
            return 0

        def revisado(self):
            return self.fase in ("bien", "mal", "perdido")

        def hechos(self):
            if self.revisado():
                return self.puesto + 1
            return self.puesto

        def expresion(self):
            estado = {"bien": "feliz", "mal": "triste", "perdido": "triste"}.get(self.fase, "")
            return mj_chibi_expresion(self.hechos(), len(IT2_PUESTOS), estado)

        def anim(self):
            return {"bien": "salto", "mal": "tiembla", "perdido": "tiembla"}.get(self.fase, "quieto")

        def esquina(self):
            """Lo que se ve de la libreta con la ojeada: la mitad de abajo de la página."""
            return self.lineas[-(len(self.lineas) // 2):]

        def datos(self, libreta=None):
            return {"errores": self.errores, "pedidos": len(self.lineas), "libreta": libreta, "encargo": self.encargo}

        ## --- acciones ---

        def decir(self, evento):
            self.globo.poner(__(renpy.random.choice(IT2_GLOBOS[evento])))

        def cambiar(self, fase):
            self.fase = fase
            self.t_fase = self.reloj.t

        def en_guarda(self):
            return self.reloj.t - self.t_fase < IT2_T_GUARDA

        def boton(self):
            """El botón principal, en todas las fases menos el cierre."""
            if self.fase == "repaso":
                self.cambiar("encargo")
                self.decir("encargo")
            elif self.fase == "encargo":
                self.cerrar()
            elif self.fase == "calle":
                self.servir()
            elif self.fase == "mal":
                self.pasar()
            elif self.fase == "perdido":
                return {"resultado": "perdido", "progreso": self.puesto, "datos": self.datos()}
            return None

        def cerrar(self):
            self.cambiar("calle")
            if self.p["ojeada"]:
                self.decir("ojeada")
            else:
                self.decir("calle")

        def tocar(self, q):
            """Suma uno; al pasarse del máximo, vuelve a cero."""
            maximo = 2 if self.p["cantidades"] else 1
            self.marcas[q] = (self.marcas.get(q, 0) + 1) % (maximo + 1)

        def texto_fallo(self):
            """El aviso explica un solo error (antes quien falta que quien sobra); las
            fichas los enseñan todos."""
            sobra = None
            for q in IT2_GENTE:
                pide = self.pide(q)
                hay = self.marcas.get(q, 0)
                if pide > 0 and hay == 0:
                    return __("{}: {}. Se te pasó.").format(it2_nombre(q), __(IT2_PUESTOS[self.puesto][1]))
                if pide > 0 and hay != pide:
                    return __("{}: {}, no {}. Las cantidades también cuentan.").format(it2_nombre(q), pide, hay)
                if hay > pide and sobra is None:
                    sobra = q
            if sobra == "nino":
                return __("Nino: nada. Ella cocinó.")
            return __("{}: aquí no pidió nada.").format(it2_nombre(sobra))

        def servir(self):
            """«Siguiente puesto»: se revisa el que se deja."""
            pedidos = 0
            bien = True
            for q in IT2_GENTE:
                pedidos += self.pide(q)
                if self.marcas.get(q, 0) != self.pide(q):
                    bien = False
            if bien:
                mj_sfx("acierto")
                self.cambiar("bien")
                self.espera = IT2_T_BIEN
                self.aviso = _("Todo lo de este puesto, en la bandeja.")
                if pedidos == 0:
                    self.aviso = _("Aquí nadie pedía nada.")
                self.decir("acierto")
                return
            mj_sfx("fallo")
            self.errores += 1
            self.oport -= 1
            self.aviso = self.texto_fallo()
            self.cambiar("mal")
            self.decir("fallo")
            if self.oport <= 0:
                self.cambiar("perdido")
                self.aviso = _("Sin oportunidades. El próximo encargo será otro.")

        def pasar(self):
            """Al puesto siguiente. No hay vuelta atrás: es la ruta."""
            self.puesto += 1
            self.marcas = {}
            self.cambiar("calle")
            if self.puesto == len(IT2_PUESTOS) - 1:
                self.decir("ultimo")
            elif self.puesto == len(IT2_PUESTOS):
                self.cambiar("cierre")

        def apuntar(self, libreta):
            return {"resultado": "ganado", "progreso": self.puesto, "datos": self.datos(libreta)}

        def tick(self):
            dt = self.reloj.avanzar()
            self.globo.avanzar(dt)
            if self.espera > 0.0:
                self.espera -= dt
                if self.espera <= 0.0:
                    self.pasar()

    mj_registrar("it2", "mj_it2", _("La ruta de los puestos"), True, cap=2)


################################################################################
##  SCREENS
################################################################################

screen mj_it2(hermana, params, inicio, intento, fallos, nivel, titulo):

    modal True
    zorder 95

    default vivo = MJIt2(params)

    timer 0.05 repeat True action Function(vivo.tick)

    $ aviso = ""
    if vivo.revisado():
        $ aviso = vivo.aviso
    $ tipo = "mal"
    if vivo.fase == "bien":
        $ tipo = "bien"
    $ etiqueta = __(Y2_NIVEL_TXT[nivel]) + "  ·  " + __("{} PEDIDOS").format(len(vivo.lineas))

    add IT2_FONDO fit "cover"

    use mj_marco(hermana, titulo, intento, fallos, nivel, vivo.hechos(), len(IT2_PUESTOS), None, None, _("PUESTOS"), vidas=vivo.oport, vidas_max=int(params["oportunidades"]), vidas_txt=_("OPORTUNIDADES"), chibi=vivo.expresion(), globo=vivo.globo, anim=vivo.anim(), aviso=aviso, aviso_tipo=tipo):

        if vivo.fase == "repaso":
            use it2_repaso(vivo, etiqueta)
        elif vivo.fase == "encargo":
            use it2_encargo(vivo, etiqueta)
        elif vivo.fase == "cierre":
            use it2_cierre(vivo)
        else:
            use it2_calle(vivo)


## Título centrado en el área y, debajo, una etiqueta pequeña.
screen it2_titulo(titulo, etiqueta=""):

    vbox:
        xpos MJ_AREA_CX
        xanchor 0.5
        ypos (MJ_AREA_Y + 14)
        spacing 6

        text __(titulo) style "mj_titulo" xalign 0.5 substitute False
        if etiqueta != "":
            text etiqueta style "mj_etiqueta" xalign 0.5 substitute False


screen it2_texto(texto, y):

    text __(texto):
        style "mj_cuerpo"
        text_align 0.5
        xpos MJ_AREA_CX
        xanchor 0.5
        ypos y
        xmaximum 1360
        substitute False


screen it2_boton(vivo, texto):

    $ b = MJ_BOTON["primario"]

    fixed:
        xpos MJ_AREA_CX
        xanchor 0.5
        ypos IT2_BOTON_Y
        xysize (b[0], b[1])
        use cinta_boton(texto, Function(vivo.boton), "itsuki", b[0], b[1], b[2], not vivo.en_guarda())


## Una hoja de la libreta: papel, sombra y un renglón cada `renglon` px.
screen it2_hoja(ancho, alto, renglon):

    add Solid("#0B071259", xsize=ancho, ysize=alto) pos (6, 8)
    add Solid(IT1_PAPEL, xsize=ancho, ysize=alto)
    for k in range(1, (alto - 10) // renglon + 1):
        add Solid("#8FB3D966", xsize=ancho - 40, ysize=2) pos (20, k * renglon)


## Foto de un puesto, con su número en una esquina.
screen it2_foto(k, lado):

    fixed:
        xysize (lado, lado)
        add "images/mj_it2/" + IT2_PUESTOS[k][0] + ".webp" xysize (lado, lado) fit "cover"
        add Solid(IT1_PAPEL, xsize=40, ysize=40)
        text str(k + 1) style "it1_rotulo" size 28 kerning 0 pos (20, 20) anchor (0.5, 0.5)


## 1 · El repaso: la ruta de la cita, en orden.
screen it2_repaso(vivo, etiqueta):

    $ w, h = IT2_FOTO
    if IT2_FOTOS:
        $ h = IT2_FOTO_ALTO

    use it2_titulo(_("LA RUTA DE LA CITA"), etiqueta)
    use it2_texto(_("Seis puestos, en orden. Mírala con calma: la vas a necesitar."), 230)

    hbox:
        xpos MJ_AREA_CX
        xanchor 0.5
        ypos (300 if IT2_FOTOS else 320)
        spacing 20

        for k, x in enumerate(IT2_PUESTOS):
            fixed:
                xysize (w, h)
                fixed:
                    at polaroid_giro(POLAROID_GIRO[k % len(POLAROID_GIRO)])
                    xysize (w, h)
                    add Solid(IT1_PAPEL, xsize=w - 2 * POLAROID_BORDE, ysize=h - 2 * POLAROID_BORDE - POLAROID_PIE) pos (POLAROID_BORDE, POLAROID_BORDE)
                    if IT2_FOTOS:
                        fixed:
                            pos (POLAROID_BORDE, POLAROID_BORDE)
                            use it2_foto(k, w - 2 * POLAROID_BORDE)
                    add Frame("ui/album/polaroid.png", POLAROID_BORDE, POLAROID_BORDE, POLAROID_BORDE, POLAROID_BORDE + POLAROID_PIE)
                    if not IT2_FOTOS:
                        text str(k + 1) style "it1_rotulo" size 30 xalign 0.5 ypos (POLAROID_BORDE + 10)
                    text __(x[1]):
                        style "it1_tinta"
                        size (26 if IT2_FOTOS else 28)
                        text_align 0.5
                        xsize (w - 2 * POLAROID_BORDE - 8)
                        xalign 0.5
                        ypos (POLAROID_BORDE + (232 if IT2_FOTOS else 118))
                        yanchor 0.5
                        substitute False
                    text __(x[2]).replace(": ", ":\n"):
                        style "it1_tinta"
                        size 22
                        line_leading -4
                        text_align 0.5
                        xsize (w - 24)
                        xalign 0.5
                        ypos (h - (POLAROID_BORDE + POLAROID_PIE) // 2)
                        yanchor 0.5
                        substitute False

    ## Eco del menú de gesto de la cita: solo si él le llevó el té.
    if gesto_cap2.get("itsuki") == "bebida":
        use it2_texto(_("Té frío: líquido, no cuenta."), 710 if IT2_FOTOS else 680)

    use it2_boton(vivo, _("Seguir"))


## 2 · El encargo: la página de la libreta. Al cerrarla no vuelve a abrirse.
screen it2_encargo(vivo, etiqueta):

    $ alto = 24 + 62 * len(IT2_GENTE)

    use it2_titulo(_("EL ENCARGO"), etiqueta)

    fixed:
        xpos MJ_AREA_CX
        xanchor 0.5
        ypos 240
        xysize (1040, alto)

        use it2_hoja(1040, alto, 62)

        for k, x in enumerate(vivo.lineas):
            fixed:
                ypos (k * 62)
                ysize 62
                text it2_nombre(x[0]) style "it1_tinta" size 32 color "#B94A4A" xpos 40 yalign 0.75 substitute False
                text __(x[3]) style "it1_tinta" size 32 xpos 210 yalign 0.75 substitute False
                if vivo.p["cantidades"] and x[2] > 0:
                    text ("×" + str(x[2])) style "it1_tinta" size 32 xpos 1000 xanchor 1.0 yalign 0.75 substitute False

    if vivo.p["pistas"]:
        use it2_texto(_("Itsuki lo apuntó según lo que pasó en la cita. Cuando cierres la libreta, no se vuelve a abrir."), 730)
    else:
        use it2_texto(_("Lee lo que pide cada uno. Cuando cierres la libreta, no se vuelve a abrir."), 730)

    use it2_boton(vivo, _("Cerrar la libreta"))


## 3 · La calle: el puesto actual y las fichas de quién puede pedir.
screen it2_calle(vivo):

    use it2_titulo(_("¿QUIÉN PIDE AQUÍ?"))

    fixed:
        xpos MJ_AREA_CX
        xanchor 0.5
        ypos 216
        xysize (520, 200)
        add Solid("#0B071259", xsize=520, ysize=200) pos (6, 8)
        add Solid(IT1_PAPEL, xsize=520, ysize=200)
        add "ui/album/washi_itsuki.png" at polaroid_cinta(3) xpos 260 xanchor 0.5 ypos 2 yanchor 0.5
        if IT2_FOTOS:
            fixed:
                pos (20, 20)
                use it2_foto(vivo.puesto, 160)
        else:
            text str(vivo.puesto + 1) style "it1_rotulo" size 34 xalign 0.5 ypos 34
        text __(IT2_PUESTOS[vivo.puesto][1]):
            style "it1_tinta_grande"
            text_align 0.5
            xsize (310 if IT2_FOTOS else 480)
            xpos (350 if IT2_FOTOS else 260)
            xanchor 0.5
            ypos (104 if IT2_FOTOS else 126)
            yanchor 0.5
            substitute False

    ## Asistida: se le escapa una ojeada.
    if vivo.p["ojeada"]:
        fixed:
            pos (1500, 170)
            xysize (350, 260)
            fixed:
                at polaroid_giro(3)
                xysize (350, 260)
                use it2_hoja(350, 260, 42)
                vbox:
                    xpos 20
                    ypos 12
                    xsize 310
                    spacing 6
                    for x in vivo.esquina():
                        text (it2_nombre(x[0]) + ": " + __(x[3])) style "it1_tinta" size 24 substitute False

    if vivo.revisado():
        pass
    elif vivo.p["cantidades"]:
        use it2_texto(_("Toca a quien pide aquí. Si pide dos, toca dos veces. No se puede volver atrás."), 462)
    else:
        use it2_texto(_("Toca a quien pide aquí. No se puede volver atrás."), 462)

    hbox:
        xpos MJ_AREA_CX
        xanchor 0.5
        ypos 560
        spacing 20

        for k, q in enumerate(IT2_GENTE):
            use it2_ficha(vivo, k, q)

    if vivo.fase in ("mal", "perdido"):
        use it2_boton(vivo, _("Seguir"))
    elif vivo.fase == "calle":
        use it2_boton(vivo, _("Siguiente puesto"))


## Ficha de una persona. Banda: lo que pide según el jugador; al revisar un puesto
## fallado, en rojo lo que pedía de verdad, y tachado quien no pedía.
screen it2_ficha(vivo, k, q):

    $ w, h = IT2_FICHA
    $ hueco = h - 2 * POLAROID_BORDE - POLAROID_PIE
    $ hay = vivo.marcas.get(q, 0)
    $ pide = hay
    if vivo.revisado():
        $ pide = vivo.pide(q)
    $ tono = "#D9D2C8"
    if q in PETALO_COLOR:
        $ tono = ui_mezclar(PETALO_COLOR[q], "#FFFFFF", 0.55)
    $ banda = _("PIDE")
    $ color_banda = "#1B1026E6"
    if pide != hay:
        $ banda = _("PEDÍA")
        $ color_banda = "#A8322AF2"

    button:
        xysize (w, h)
        background None
        sensitive (vivo.fase == "calle")
        action Function(vivo.tocar, q)
        hover_sound audio.sfx_hover
        activate_sound audio.sfx_click
        hover_foreground Solid("#FFFFFF30")

        fixed:
            at polaroid_giro(POLAROID_GIRO[k % len(POLAROID_GIRO)])
            xysize (w, h)
            add Solid(tono, xsize=w - 2 * POLAROID_BORDE, ysize=hueco) pos (POLAROID_BORDE, POLAROID_BORDE)
            add Frame("ui/album/polaroid.png", POLAROID_BORDE, POLAROID_BORDE, POLAROID_BORDE, POLAROID_BORDE + POLAROID_PIE)
            if q in PETALO_COLOR:
                add mj_chibi(q, "neutral", IT2_CHIBI_ZOOM) xalign 0.5 ypos (POLAROID_BORDE + hueco + 6) yanchor 1.0
            elif q == "raiha" and renpy.loadable(MJ_CHIBI_RUTA + "raiha_neutral.png"):
                add Transform(MJ_CHIBI_RUTA + "raiha_neutral.png", zoom=IT2_CHIBI_ZOOM) xalign 0.5 ypos (POLAROID_BORDE + hueco + 6) yanchor 1.0
            else:
                ## Raiha sin chibi todavía (A13) y él, que va siempre sin cara.
                text ui_mayus(it2_nombre(q)[:1]) style "mj_cifra_grande" size 84 xalign 0.5 ypos (POLAROID_BORDE + hueco // 2) yanchor 0.5 substitute False
            text it2_nombre(q) style "mj_cifra_papel" size 24 xalign 0.5 ypos (h - POLAROID_BORDE - 18) yanchor 0.5 substitute False

            if pide > 0:
                fixed:
                    pos (POLAROID_BORDE, POLAROID_BORDE + hueco - 44)
                    xysize (w - 2 * POLAROID_BORDE, 44)
                    add Solid(color_banda)
                    if vivo.p["cantidades"]:
                        text (__(banda) + " " + str(pide)) style "mj_cifra" size 26 align (0.5, 0.5) substitute False
                    else:
                        text __(banda) style "mj_cifra" size 26 align (0.5, 0.5) substitute False
            elif hay > 0:
                add Solid("#140C08B8", xsize=w, ysize=h)
                text "×" style "mj_cifra_grande" color "#FF8A8A" xalign 0.5 yalign 0.4


## 4 · El cierre: la página nueva, en blanco. Ninguna respuesta es mala.
screen it2_cierre(vivo):

    use it2_titulo(_("LA PÁGINA NUEVA"))
    use it2_texto(_("El encargo está completo. Itsuki abre la libreta por una página en blanco."), 200)

    fixed:
        xpos MJ_AREA_CX
        xanchor 0.5
        ypos 270
        xysize (1040, 220)
        use it2_hoja(1040, 220, 62)
        text _("«¿Esto lo apunto?»") style "it1_tinta_grande" xalign 0.5 ypos 122 yanchor 1.0

    vbox:
        xpos MJ_AREA_CX
        xanchor 0.5
        ypos 550
        spacing 26
        for texto, valor in [(_("No lo apuntes."), "nada"), (_("Apúntalo como un plan, no como una deuda."), "plan"), (_("Apúntalo a mi nombre: la próxima invito yo."), "mia")]:
            use cinta_boton(__(texto), Function(vivo.apuntar, valor), "itsuki", 940, 80, 28, not vivo.en_guarda())


################################################################################
##  PRUEBA — jump mj_probar_itsuki_cap2  (consola Shift+O)
##  Comprueba las tablas (it2_autocomprobar) y abre el minijuego con el estilo del
##  álbum y la cita de Itsuki cálida.
################################################################################

label mj_probar_itsuki_cap2:

    scene bg_departamento
    with dissolve

    $ it2_autocomprobar()
    $ it2_previo = (ui_estilo, itsuki_rama_cap2, dict(gesto_cap2), yotsuba_beat_cap2, ichika_beat_cap2, miku_beat_cap2)
    $ ui_estilo = "album"
    $ itsuki_rama_cap2 = "calida"
    $ persistent.mj_ganado_it2 = False

    menu:
        "Probar It2 · ¿qué nivel base?"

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
        "¿Le llevó algo de beber en la cita?"

        "Sí (el repaso añade el té frío)":
            $ gesto_cap2["itsuki"] = "bebida"
        "No":
            $ gesto_cap2["itsuki"] = "servilleta"

    call mj_ejecutar("it2", "itsuki") from _call_mj_ejecutar_it2_prueba

    $ mj_extra_nivel = None
    $ ui_estilo, itsuki_rama_cap2, gesto_cap2, yotsuba_beat_cap2, ichika_beat_cap2, miku_beat_cap2 = it2_previo
    $ it2_info = cumple_mj["itsuki"]
    $ narrator("Resultado: " + it2_info["resultado"] + " · intentos " + str(it2_info["intentos"]) + " · nivel " + it2_info["nivel"] + " · beats " + str(it2_info["beats"]) + " · datos " + str(it2_info["datos"]).replace("{", "{{"))
    return

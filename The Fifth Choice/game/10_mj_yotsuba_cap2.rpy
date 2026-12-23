################################################################################
##  10_mj_yotsuba_cap2.rpy — Y3 · El juego de las cinco (Cap. 2, cumpleaños)
##
##  Verbo: OBSERVACIÓN. M03a (15/12/2026), pulido en M03b (17/12/2026) con el
##  diseño de M01a: docs/MINIJUEGOS/MJ_YOTSUBA_CAP2.md. Nivel base y caída tras
##  un fallo: regla A del Cap. 2 (mj_nivel(2), mj_hasta en 10_minijuegos.rpy).
##
##  Yotsuba enseña una foto de cerca (un recorte de un sprite de calle c2_ o un
##  objeto de una cita que se hizo) y el jugador toca de quién es. Sin reloj.
##  Fallo: se pierde una oportunidad, esa opción se descarta y la foto se abre.
##  La última foto siempre es el corazón de la rueda de la fortuna (solo existe
##  en la cálida, y el minijuego solo se activa en la cálida).
##  Difícil: fotos en blanco y negro y Raiha como sexta opción. El llavero del
##  tiburón ballena lo lleva Yotsuba: Raiha se lo prestó en la apertura (A5).
##
##  Uso:     call mj_ejecutar("y3", "yotsuba")  →  cumple_mj["yotsuba"]
##  Prueba:  jump mj_probar_yotsuba_cap2  (consola Shift+O)
##
##  [NUEVO] arte provisional:
##    · chibis de Yotsuba con la ropa de calle (A11): hoy los del Cap. 1 (images/chibis/).
##    · objetos (A13): images/mj_y3/<clave>.png (512×512, fondo transparente):
##      guion, receta, entrada, libreta. Mientras falten, la foto enseña el
##      objeto escrito. El corazón y el llavero ya salen de los CG de la cita
##      (Y3_CG, A06); si algún día hay icono, manda el icono.
##    · chibi de Raiha (A13): images/chibis/raiha_neutral.png. Hoy no tiene
##      ninguno; mientras falte, su tarjeta enseña una «R».
##    · fondo: bg_parque_diversiones_atardecer, el de su cita (23/12/2026).
################################################################################

define Y3_FOTO = 380            ## lado del hueco de la foto grande
define Y3_FOTO_Y = 204          ## y del borde superior de la polaroid grande (acaba en 680);
                                ## más arriba, la washi pisa la pregunta
define Y3_TARJETA_W = 200       ## tarjetas de las opciones: 6 × 200 + 5 × 24 = 1320 ≤ 1440
define Y3_TARJETA_H = 236
define Y3_TARJETA_Y = 694       ## acaban en y 930 (< 932)
define Y3_CHIBI_ZOOM = 0.27
define Y3_ABRE = 1.5            ## cuánto se abre el recorte con cada fallo
define Y3_T_ACIERTO = 1.4       ## la foto resuelta se queda a la vista
define Y3_T_FIN = 1.8
define Y3_T_PERDIDO = 1.6
define Y3_T_REACCION = 0.45
define Y3_OBJ_RUTA = "images/mj_y3/"
define Y3_PAPEL = "#F4EEE6"

define Y3_NOMBRE = {
    "ichika": _("Ichika"), "nino": _("Nino"), "miku": _("Miku"),
    "yotsuba": _("Yotsuba"), "itsuki": _("Itsuki"), "raiha": _("Raiha"),
}

## Detalles de la ropa de calle (FICHAS_VESTUARIO_CAP2, A00): (hermana, centro x,
## centro y, lado del recorte en el sprite c2_neutral, qué es). Dos por hermana.
define Y3_DETALLES = [
    ("ichika",  510, 350, 150, _("el tirante del suéter caído")),
    ("ichika",  400, 600, 170, _("el cinturón del vaquero blanco")),
    ("nino",    250, 160, 150, _("el lazo de mariposa")),
    ("nino",    375, 330, 130, _("el lazo de la blusa")),
    ("miku",    365, 310, 170, _("los audífonos al cuello")),
    ("miku",    370, 820, 170, _("la falda plisada")),
    ("yotsuba", 365,  75, 160, _("el lazo verde")),
    ("yotsuba", 325, 400, 140, _("el tirante del overol")),
    ("itsuki",  300, 210, 110, _("la horquilla de estrella")),
    ("itsuki",  485, 840, 150, _("las cerezas de la falda")),
]

## Objetos de las citas (solo salen los de las citas que se hicieron):
## (clave del icono, qué se ve, pista si se falla).
define Y3_OBJETOS = {
    "ichika": ("guion", _("El guion de «El faro de abril»"), _("Salió en el salón de actos.")),
    "nino":   ("receta", _("Una tarjeta de receta con una mancha vieja"), _("Salió en la calle comercial.")),
    "miku":   ("entrada", _("Una entrada de la exposición de Takeda"), _("Salió en el museo.")),
    "itsuki": ("libreta", _("Una libreta de bolsillo con casi todo tachado"), _("Salió en la calle de puestos.")),
}
define Y3_CORAZON = ("corazon", _("Un corazón recto, de rotulador, en una muñeca"), _("Salió en la rueda de la fortuna."))
define Y3_LLAVERO = ("llavero", _("Un llavero del tiburón ballena"), _("Cuelga del bolsillo de un overol."))

## Fotos recortadas de los CG de la cita de Yotsuba (A06): (imagen, centro x,
## centro y, lado del recorte). Se abren al fallar, como la ropa.
define Y3_CG = {
    "corazon": ("images/cg/cap2_citas/yotsuba_rueda.webp", 1190, 840, 240),
    "llavero": ("images/cg/cap2_citas/yotsuba_entradas.webp", 1080, 496, 220),
}

## Globo de Yotsuba. Sin vocabulario del Relevo (testigo, tramo, meta, vuelta).
define Y3_GLOBOS = {
    "inicio":  [_("¡A ver si nos distingues!"), _("¡Mira bien! ¡Sin prisa!")],
    "acierto": [_("¡Esa es!"), _("¡Bien visto!"), _("¡Nos conoces!")],
    "fallo":   [_("¡Casi! ¡Mira otra vez!"), _("¡Ojo, que nos parecemos!")],
    "ultima":  [_("La última... es mía.")],
    "final":   [_("Me encontraste.")],
}


init python:

    def y3_sprite(h):
        return "sprites/" + h + "_sprites/cap2/" + h + "_c2_neutral.png"

    def y3_caja(ruta, cx, cy, lado_base, escala, abre):
        """Rectángulo (x, y, lado, lado) centrado en (cx, cy), dentro de la imagen."""
        w, alto = renpy.image_size(ruta)
        lado = lado_base * escala * (Y3_ABRE ** abre)
        lado = min(lado, w, alto)
        x = min(max(cx - lado / 2.0, 0), w - lado)
        y = min(max(cy - lado / 2.0, 0), alto - lado)
        return (int(x), int(y), int(lado), int(lado))

    def y3_recorte(i, escala, abre):
        """Rectángulo del detalle i dentro de su sprite."""
        d = Y3_DETALLES[i]
        return y3_caja(y3_sprite(d[0]), d[1], d[2], d[3], escala, abre)

    def y3_rondas(p, visitadas):
        """Rondas: detalles de ropa (una por hermana antes de repetir), los objetos
        de las citas visitadas, el llavero (difícil) y, la última, el corazón."""
        n = int(p["rondas"])
        especiales = []
        for h in visitadas:
            if h in Y3_OBJETOS:
                ya = False
                for e in especiales:
                    if e["h"] == h:
                        ya = True
                if not ya:
                    especiales.append({"tipo": "objeto", "h": h, "obj": Y3_OBJETOS[h]})
        if p["senuelo"]:
            especiales.append({"tipo": "llavero", "h": "yotsuba", "obj": Y3_LLAVERO})
        ## Siempre al menos dos fotos de ropa.
        while len(especiales) > 0 and n - 1 - len(especiales) < 2:
            especiales.pop(0)
        resto = n - 1 - len(especiales)

        mezcla = list(range(len(Y3_DETALLES)))
        renpy.random.shuffle(mezcla)
        primeras = []
        otras = []
        vistas = []
        for i in mezcla:
            h = Y3_DETALLES[i][0]
            if h in vistas:
                otras.append(i)
            else:
                vistas.append(h)
                primeras.append(i)
        rondas = []
        for i in (primeras + otras)[:resto]:
            rondas.append({"tipo": "detalle", "h": Y3_DETALLES[i][0], "detalle": i})
        rondas = rondas + especiales
        renpy.random.shuffle(rondas)
        rondas.append({"tipo": "corazon", "h": "yotsuba", "obj": Y3_CORAZON})
        return rondas

    def y3_autocomprobar():
        """Invariantes de las rondas y de los recortes, en los tres niveles y en los
        intermedios de la asistencia. La llama la etiqueta de prueba."""
        tabla = MJ_PARAMS["y3"]
        ## Los tres niveles y los medios caminos de la asistencia (Cap. 2: de
        ## difícil también se cae hacia asistida).
        niveles = [tabla["dificil"], tabla["media"], tabla["asistida"],
                   mj_mezclar(tabla["dificil"], tabla["media"], 0.5),
                   mj_mezclar(tabla["media"], tabla["asistida"], 0.5),
                   mj_mezclar(tabla["dificil"], tabla["asistida"], 0.5)]
        casos = [[], ["yotsuba"], ["ichika", "yotsuba", "nino"], ["miku", "yotsuba", "itsuki"],
                 ["ichika", "nino", "miku", "yotsuba", "itsuki"]]
        for p in niveles:
            for v in casos:
                for _k in range(20):
                    r = y3_rondas(p, v)
                    e6_verificar(len(r) == int(p["rondas"]), "Y3: " + str(len(r)) + " rondas, se esperaban " + str(p["rondas"]))
                    e6_verificar(r[-1]["tipo"] == "corazon", "Y3: la última no es el corazón")
                    vistos = []
                    for x in r:
                        e6_verificar(x["h"] in PETALO_ORDEN, "Y3: respuesta inválida " + str(x["h"]))
                        if x["tipo"] == "detalle":
                            e6_verificar(x["detalle"] not in vistos, "Y3: detalle repetido")
                            vistos.append(x["detalle"])
                        if x["tipo"] == "objeto":
                            e6_verificar(x["h"] in v, "Y3: objeto de una cita no visitada (" + x["h"] + ")")
                        if x["tipo"] == "llavero":
                            e6_verificar(p["senuelo"], "Y3: llavero sin señuelo")
                    e6_verificar(len(vistos) >= 2, "Y3: menos de dos fotos de ropa")
        ## Recortes: todas las escalas y todo lo que se puede abrir (un fallo por
        ## oportunidad, más los dos pasos de la foto resuelta).
        escalas = []
        abre_max = 0
        for p in niveles:
            escalas.append(p["escala"])
            abre_max = max(abre_max, int(p["oportunidades"]) + 2)
        cajas = []
        for i in range(len(Y3_DETALLES)):
            d = Y3_DETALLES[i]
            cajas.append((y3_sprite(d[0]), d[1], d[2], d[3]))
        for k in Y3_CG:
            e6_verificar(renpy.loadable(Y3_CG[k][0]), "Y3: falta el CG " + Y3_CG[k][0])
            cajas.append(Y3_CG[k])
        for c in cajas:
            w, alto = renpy.image_size(c[0])
            for escala in escalas:
                for abre in range(abre_max + 1):
                    x, y, lado, _l = y3_caja(c[0], c[1], c[2], c[3], escala, abre)
                    e6_verificar(x >= 0 and y >= 0 and x + lado <= w and y + lado <= alto, "Y3: recorte fuera de la imagen (" + c[0] + ")")

    class MJY3(object):
        """Estado vivo de El juego de las cinco. Lo crea la screen (default), no se
        guarda: al cargar, el intento empieza otra vez desde el punto de control."""

        def __init__(self, params, inicio, con_intro):
            self.p = params
            self.reloj = MJReloj()
            self.globo = MJGlobo("yotsuba")
            self.rondas = y3_rondas(params, store.hub_visitadas_cap2)
            self.n = len(self.rondas)
            self.hechas = min(inicio, self.n - 1)
            self.oport = int(params["oportunidades"])
            self.opciones = list(PETALO_ORDEN)
            if params["senuelo"]:
                self.opciones.append("raiha")
            self.descartadas = []
            self.abre = 0
            self.errores = 0
            self.raiha = 0
            self.espera = 0.0
            self.aviso = ""
            self.aviso_tipo = "info"
            self.aviso_t = 0.0
            self.anim = "quieto"
            self.anim_t = 0.0
            self.expr_tmp = "neutral"
            self.expr_t = 0.0
            if con_intro:
                self.fase = "intro"
            else:
                self.fase = "juega"
                self.decir("inicio")

        ## --- lectura ---

        def ronda(self):
            return self.rondas[min(self.hechas, self.n - 1)]

        def resuelta(self):
            return self.fase == "resuelto" or self.fase == "fin"

        def progreso(self):
            if self.resuelta():
                return self.hechas + 1
            return self.hechas

        def expresion(self):
            if self.expr_t > 0.0:
                return self.expr_tmp
            return mj_chibi_expresion(self.progreso(), self.n)

        def pregunta(self):
            t = self.ronda()["tipo"]
            if t == "llavero":
                return _("¿QUIÉN LO LLEVA?")
            if t == "corazon":
                return _("¿QUIÉN LO DIBUJÓ?")
            return _("¿DE QUIÉN ES?")

        def pie(self):
            if self.resuelta():
                return __(Y3_NOMBRE[self.ronda()["h"]])
            return "?"

        def foto(self):
            """Displayable de la foto, o None si es un objeto sin icono ni CG (se escribe).
            Objetos: manda el icono de A13; si no hay, el recorte del CG (Y3_CG)."""
            r = self.ronda()
            abre = self.abre
            if self.resuelta():
                abre = abre + 2
            if r["tipo"] == "detalle":
                caja = y3_recorte(r["detalle"], self.p["escala"], abre)
                d = Transform(y3_sprite(r["h"]), crop=caja, xysize=(Y3_FOTO, Y3_FOTO))
            else:
                clave = r["obj"][0]
                ruta = Y3_OBJ_RUTA + clave + ".png"
                if renpy.loadable(ruta):
                    d = Transform(ruta, xysize=(Y3_FOTO, Y3_FOTO))
                elif clave in Y3_CG:
                    c = Y3_CG[clave]
                    caja = y3_caja(c[0], c[1], c[2], c[3], self.p["escala"], abre)
                    d = Transform(c[0], crop=caja, xysize=(Y3_FOTO, Y3_FOTO))
                else:
                    return None
            if not self.p["color"]:
                d = Transform(d, matrixcolor=SaturationMatrix(0.0))
            return d

        def reglas(self):
            res = [_("Yotsuba te enseña una foto de cerca. Toca de quién es."),
                   _("No hay reloj: mira la foto todo lo que quieras."),
                   _("Si fallas, pierdes una oportunidad y la foto se abre un poco.")]
            for r in self.rondas:
                if r["tipo"] == "objeto":
                    res.append(_("Algunas fotos son de cosas que viste estas vacaciones."))
                    break
            if not self.p["color"]:
                res.append(_("Las fotos van en blanco y negro: fíjate en la forma, no en el color."))
            if self.p["senuelo"]:
                res.append(_("Raiha también juega. Ojo: no todo lo que alguien lleva es suyo."))
            return res

        ## --- textos de los avisos ---

        def texto_acierto(self, r):
            nombre = __(Y3_NOMBRE[r["h"]])
            if r["tipo"] == "detalle":
                return __("Es de {}: {}.").format(nombre, __(Y3_DETALLES[r["detalle"]][4]))
            if r["tipo"] == "llavero":
                return __("Lo lleva Yotsuba. Raiha se lo prestó.")
            if r["tipo"] == "corazon":
                return __("Lo dibujó Yotsuba.")
            return __("Es de {}.").format(nombre)

        def texto_fallo(self, r, h):
            nombre = __(Y3_NOMBRE[h])
            if r["tipo"] == "detalle":
                return __("No es de {}. La foto se abre un poco.").format(nombre)
            if r["tipo"] == "llavero" and h == "raiha":
                return __("Es de Raiha, pero no lo lleva ella. {}").format(__(r["obj"][2]))
            if r["tipo"] == "corazon":
                return __("No fue {}. {}").format(nombre, __(r["obj"][2]))
            return __("No es de {}. {}").format(nombre, __(r["obj"][2]))

        ## --- acciones ---

        def decir(self, evento):
            self.globo.poner(__(renpy.random.choice(Y3_GLOBOS[evento])))

        def avisar(self, texto, tipo, dur=1.8):
            self.aviso = texto
            self.aviso_tipo = tipo
            self.aviso_t = dur

        def reaccion(self, anim, expr):
            self.anim = anim
            self.anim_t = Y3_T_REACCION
            self.expr_tmp = expr
            self.expr_t = Y3_T_ACIERTO

        def empezar(self):
            if self.fase == "intro":
                self.fase = "juega"
                self.reloj.ultimo = None
                self.decir("inicio")

        def elegir(self, h):
            if self.fase != "juega" or h in self.descartadas:
                return None
            r = self.ronda()
            if h == r["h"]:
                mj_sfx("acierto")
                self.avisar(self.texto_acierto(r), "bien", Y3_T_ACIERTO)
                self.reaccion("salto", "feliz")
                if self.hechas + 1 >= self.n:
                    self.fase = "fin"
                    self.espera = Y3_T_FIN
                    self.decir("final")
                else:
                    self.fase = "resuelto"
                    self.espera = Y3_T_ACIERTO
                    self.decir("acierto")
                return None
            mj_sfx("fallo")
            self.errores += 1
            if h == "raiha":
                self.raiha += 1
            self.descartadas.append(h)
            self.abre += 1
            self.oport -= 1
            self.reaccion("tiembla", "triste")
            if self.oport <= 0:
                self.fase = "perdido"
                self.espera = Y3_T_PERDIDO
                self.avisar(_("Sin oportunidades. ¡Otra vez!"), "mal", Y3_T_PERDIDO)
                return None
            self.avisar(self.texto_fallo(r, h), "mal", 2.4)
            self.decir("fallo")
            return None

        def datos(self):
            return {"errores": self.errores, "raiha": self.raiha, "rondas": self.n}

        def tick(self):
            dt = self.reloj.avanzar()
            self.globo.avanzar(dt)
            if self.aviso_t > 0.0:
                self.aviso_t -= dt
            if self.anim_t > 0.0:
                self.anim_t -= dt
                if self.anim_t <= 0.0:
                    self.anim = "quieto"
            if self.expr_t > 0.0:
                self.expr_t -= dt
            if self.espera <= 0.0:
                return None
            self.espera -= dt
            if self.espera > 0.0:
                return None
            if self.fase == "resuelto":
                self.hechas += 1
                self.descartadas = []
                self.abre = 0
                self.fase = "juega"
                if self.hechas == self.n - 1:
                    self.decir("ultima")
                return None
            if self.fase == "fin":
                return {"resultado": "ganado", "progreso": self.n, "datos": self.datos()}
            if self.fase == "perdido":
                return {"resultado": "perdido", "progreso": self.hechas, "datos": self.datos()}
            return None

    mj_registrar("y3", "mj_y3", _("El juego de las cinco"), True, cap=2)


################################################################################
##  SCREEN
################################################################################

screen mj_y3(hermana, params, inicio, intento, fallos, nivel, titulo):

    modal True
    zorder 95

    default vivo = MJY3(params, inicio, (intento == 1 and inicio == 0))

    timer 0.05 repeat True action Function(vivo.tick)

    $ r = vivo.ronda()
    $ foto = vivo.foto()
    $ jugando = (vivo.fase == "juega")
    $ aviso = ""
    if vivo.aviso_t > 0.0:
        $ aviso = vivo.aviso
    $ b = MJ_BOTON["primario"]
    $ pol_w = Y3_FOTO + 2 * POLAROID_BORDE
    $ pol_h = Y3_FOTO + 2 * POLAROID_BORDE + POLAROID_PIE
    $ hueco_t = Y3_TARJETA_H - 2 * POLAROID_BORDE - POLAROID_PIE

    add "bg_parque_diversiones_atardecer" fit "cover"

    use mj_marco(hermana, titulo, intento, fallos, nivel, vivo.progreso(), vivo.n, None, None, _("FOTOS"), vidas=vivo.oport, vidas_max=int(params["oportunidades"]), vidas_txt=_("OPORTUNIDADES"), chibi=vivo.expresion(), globo=vivo.globo, anim=vivo.anim, aviso=aviso, aviso_tipo=vivo.aviso_tipo):

        if vivo.fase != "intro":

            text __(vivo.pregunta()):
                style "mj_titulo"
                xpos MJ_AREA_CX
                xanchor 0.5
                ypos (MJ_AREA_Y + 14)
                substitute False

            ## --- La foto grande, en su polaroid ---
            fixed:
                xpos MJ_AREA_CX
                xanchor 0.5
                ypos Y3_FOTO_Y
                xysize (pol_w, pol_h)

                fixed:
                    at polaroid_giro(-1.2)
                    xysize (pol_w, pol_h)
                    add Solid(Y3_PAPEL, xsize=Y3_FOTO, ysize=Y3_FOTO) pos (POLAROID_BORDE, POLAROID_BORDE)
                    if foto is not None:
                        add foto pos (POLAROID_BORDE, POLAROID_BORDE)
                    else:
                        ## [NUEVO] icono del objeto: mientras falte, el objeto escrito.
                        text __(r["obj"][1]):
                            style "mj_cuerpo"
                            size 32
                            color MJ_TINTA_PAPEL
                            outlines []
                            text_align 0.5
                            xsize (Y3_FOTO - 60)
                            xpos (pol_w // 2)
                            xanchor 0.5
                            ypos (POLAROID_BORDE + Y3_FOTO // 2)
                            yanchor 0.5
                            substitute False
                    add Frame("ui/album/polaroid.png", POLAROID_BORDE, POLAROID_BORDE, POLAROID_BORDE, POLAROID_BORDE + POLAROID_PIE)
                    add "ui/album/washi_yotsuba.png":
                        at polaroid_cinta(4)
                        xpos (pol_w // 2)
                        xanchor 0.5
                        ypos 2
                        yanchor 0.5
                    text vivo.pie():
                        style "mj_cifra_papel"
                        xpos (pol_w // 2)
                        xanchor 0.5
                        ypos (POLAROID_BORDE + Y3_FOTO + POLAROID_PIE // 2)
                        yanchor 0.5
                        substitute False

            ## --- Las opciones: una polaroid pequeña por hermana (y Raiha) ---
            hbox:
                xpos MJ_AREA_CX
                xanchor 0.5
                ypos Y3_TARJETA_Y
                spacing 24

                for k, h in enumerate(vivo.opciones):
                    $ fuera = (h in vivo.descartadas)
                    $ tono = "#D9D2C8"
                    if h in PETALO_COLOR:
                        $ tono = ui_mezclar(PETALO_COLOR[h], "#FFFFFF", 0.55)

                    button:
                        xysize (Y3_TARJETA_W, Y3_TARJETA_H)
                        background None
                        sensitive (jugando and not fuera)
                        action Function(vivo.elegir, h)
                        hover_sound audio.sfx_hover
                        activate_sound audio.sfx_click
                        hover_foreground Solid("#FFFFFF30")

                        fixed:
                            at polaroid_giro(POLAROID_GIRO[k % len(POLAROID_GIRO)])
                            xysize (Y3_TARJETA_W, Y3_TARJETA_H)
                            add Solid(tono, xsize=Y3_TARJETA_W - 2 * POLAROID_BORDE, ysize=hueco_t) pos (POLAROID_BORDE, POLAROID_BORDE)
                            add Frame("ui/album/polaroid.png", POLAROID_BORDE, POLAROID_BORDE, POLAROID_BORDE, POLAROID_BORDE + POLAROID_PIE)
                            if h in PETALO_COLOR:
                                add mj_chibi(h, "neutral", Y3_CHIBI_ZOOM):
                                    xpos (Y3_TARJETA_W // 2)
                                    xanchor 0.5
                                    ypos (POLAROID_BORDE + hueco_t + 6)
                                    yanchor 1.0
                            elif renpy.loadable(MJ_CHIBI_RUTA + "raiha_neutral.png"):
                                add Transform(MJ_CHIBI_RUTA + "raiha_neutral.png", zoom=Y3_CHIBI_ZOOM):
                                    xpos (Y3_TARJETA_W // 2)
                                    xanchor 0.5
                                    ypos (POLAROID_BORDE + hueco_t + 6)
                                    yanchor 1.0
                            else:
                                ## [NUEVO] chibi de Raiha (A13): mientras falte, una «R».
                                text "R":
                                    style "mj_cifra_grande"
                                    size 90
                                    xpos (Y3_TARJETA_W // 2)
                                    xanchor 0.5
                                    ypos (POLAROID_BORDE + hueco_t // 2)
                                    yanchor 0.5
                            text __(Y3_NOMBRE[h]):
                                style "mj_cifra_papel"
                                size 24
                                xpos (Y3_TARJETA_W // 2)
                                xanchor 0.5
                                ypos (Y3_TARJETA_H - POLAROID_BORDE - 18)
                                yanchor 0.5
                                substitute False
                            if fuera:
                                add Solid("#140C08B8", xsize=Y3_TARJETA_W, ysize=Y3_TARJETA_H)
                                text "×":
                                    style "mj_cifra_grande"
                                    color "#FF8A8A"
                                    xalign 0.5
                                    yalign 0.4

        ## --- Pantalla de explicación (solo al empezar), dentro del área ---
        else:
            $ reglas = vivo.reglas()

            add Solid("#0B0712CC", xsize=MJ_AREA_W, ysize=MJ_AREA_H) xpos MJ_AREA_X ypos MJ_AREA_Y

            frame:
                xpos MJ_AREA_CX
                xanchor 0.5
                ypos (MJ_AREA_Y + MJ_AREA_H // 2)
                yanchor 0.5
                xsize 1360
                ymaximum MJ_AREA_H
                padding (60, 40, 60, 40)
                background Fixed(
                    Transform(Frame("ui/opcion_neutra.png", 40, 40, 40, 40), matrixcolor=TintMatrix("#1B1026")),
                    Transform(Frame("ui/opcion_marco.png", 40, 40, 40, 40), matrixcolor=TintMatrix(PETALO_COLOR["yotsuba"])))

                vbox:
                    xsize 1240
                    spacing 14

                    text _("EL JUEGO DE LAS CINCO"):
                        style "mj_titulo"
                        xalign 0.5

                    text (__(Y2_NIVEL_TXT[nivel]) + "  ·  " + __("{} FOTOS").format(vivo.n)):
                        style "mj_etiqueta"
                        color PETALO_COLOR["yotsuba"]
                        xalign 0.5
                        substitute False

                    null height 6

                    for regla in reglas:
                        hbox:
                            spacing 14
                            text "•" style "mj_cuerpo"
                            text __(regla):
                                style "mj_cuerpo"
                                xsize 1210
                                substitute False

                    null height 18

                    fixed:
                        xalign 0.5
                        xysize (b[0], b[1])
                        use cinta_boton(_("Empezar"), Function(vivo.empezar), "yotsuba", b[0], b[1], b[2])


################################################################################
##  PRUEBA — jump mj_probar_yotsuba_cap2  (consola Shift+O)
##  Comprueba las rondas y los recortes (y3_autocomprobar) y abre el minijuego
##  con el estilo del álbum, la cita de Yotsuba cálida y las citas que se elijan.
################################################################################

label mj_probar_yotsuba_cap2:

    scene bg_departamento
    with dissolve

    $ y3_autocomprobar()
    $ y3_estilo_previo = ui_estilo
    $ ui_estilo = "album"
    $ yotsuba_rama_cap2 = "calida"
    $ cumple_mj = {}
    $ persistent.mj_ganado_y3 = False
    $ y3_beats_previos = (yotsuba_beat_cap2, ichika_beat_cap2, miku_beat_cap2)

    menu:
        "Probar Y3 · ¿qué nivel base?"

        "Regla A · 1 beat cálido (sale difícil)":
            $ mj_extra_nivel = None
            $ yotsuba_beat_cap2 = "calida"
            $ ichika_beat_cap2 = "tibia"
            $ miku_beat_cap2 = None
        "Regla A · 2 beats cálidos (sale media)":
            $ mj_extra_nivel = None
            $ yotsuba_beat_cap2 = "calida"
            $ ichika_beat_cap2 = "fria"
            $ miku_beat_cap2 = "calida"
        "Forzar difícil":
            $ mj_extra_nivel = "dificil"
        "Forzar media":
            $ mj_extra_nivel = "media"
        "Forzar asistida":
            $ mj_extra_nivel = "asistida"

    menu:
        "¿Qué citas se hicieron, además de la de Yotsuba?"

        "Miku e Itsuki":
            $ hub_visitadas_cap2 = ["yotsuba", "miku", "itsuki"]
        "Ichika y Nino":
            $ hub_visitadas_cap2 = ["ichika", "yotsuba", "nino"]
        "Ninguna (solo ropa)":
            $ hub_visitadas_cap2 = ["yotsuba"]

    call mj_ejecutar("y3", "yotsuba") from _call_mj_ejecutar_y3_prueba

    $ mj_extra_nivel = None
    $ ui_estilo = y3_estilo_previo
    $ y3_res = _return
    $ y3_info = cumple_mj["yotsuba"]
    $ yotsuba_beat_cap2, ichika_beat_cap2, miku_beat_cap2 = y3_beats_previos
    $ narrator("Resultado: " + str(y3_res) + " · intentos " + str(y3_info["intentos"]) + " · nivel " + y3_info["nivel"] + " · beats " + str(y3_info["beats"]) + " · datos " + str(y3_info["datos"]).replace("{", "{{"))
    return

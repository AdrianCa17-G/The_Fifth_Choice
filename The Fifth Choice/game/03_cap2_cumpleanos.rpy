################################################################################
##  03_cap2_cumpleanos.rpy — El cumpleaños de las cinco (cierre del capítulo)
##
##  G11 · «Cumpleaños 1» (movimientos 1 a 7). Pulido el 29/12/2026.
##  G12 · «Cumpleaños 2» (movimientos 8 a 13), a partir de cap2_cumple_g12. Escrito el 29/12/2026.
##  G13 sigue en este mismo archivo, a partir de cap2_cumple_g13.
##
##  Mov. 1  cap2_cumpleanos    La puerta: 5 de mayo, los mensajes, la llegada, los saludos.
##  Mov. 2  cap2_cumple_m2     Siete personas, seis sillas: la merienda. CG de la mesa (A16).
##  Mov. 3  cap2_cumple_m3     El álbum de los cumpleaños (U21). El pelo de Nino.
##  Mov. 4  cap2_cumple_m4     El pastel de Miku y las velas.
##  Mov. 5  cap2_cumple_m5     «¡Vivan los novios!»: cuatro regalos (U22).
##  Mov. 6  cap2_cumple_m6     La última caja: el llavero y la campanita.
##  Mov. 7  cap2_cumple_m7     Dieciocho: la edad de todos, una sola vez.
##
##  Hora: llegan a las 3 y acaba casi a las 4. Nino cocina a las 7 (G12) y se come según van saliendo.
##  Música: cotidiano (en casa) → cumpleanos (al abrirse la puerta) → cena (a sentarse) → «Cinco deseos» → cumpleanos →
##          hogar (Mov. 3, foto de Nino) → cumpleanos (Miku cierra el álbum) → caos (Mov. 4, solo pastel
##          tibio) → cumpleanos → yotsuba (Mov. 6, su caja) → cumpleanos («¡Falta una cosa!»; extraneza en «¡Vivan los novios!») →
##          caos (Mov. 8) → cita_ichika (solo cita cálida; su tema en el minijuego) o extraneza (lo demás) →
##          tregua (solo beat cálido de Ichika) → Mov. 9: incomodo (solo beat tibio de Miku) →
##          cita_miku (cita cálida; su tema en el minijuego) o miku (lo demás) → cumpleanos (Mov. 10) →
##          cita_yotsuba (cita cálida; su tema en el minijuego) → descubrimiento (beat cálido de Yotsuba) →
##          Mov. 11: cita_nino (cita cálida; su tema en el minijuego) → hogar (el pelo) → cena; en lo demás,
##          nino → cena → Mov. 12: cita_itsuki (cita cálida; su tema en el minijuego) o itsuki (lo demás) →
##          Mov. 13: cumpleanos → main_theme (solo con 2 o 3 beats cálidos).
##
##  Lee: clima_cap2 (se calcula al abrir el Mov. 1), <h>_visitada_cap2, <h>_rama_cap2, ichika_beat_cap2,
##       miku_beat_cap2, yotsuba_beat_cap2, escondite_cap2, marca_beat("miku"),
##       marca_beat("yotsuba") y nombre_jugador. G12: cumple_mj, gesto_cap2 y atuendo_cap2.
##  CG [NUEVO]: cg_cumple_puerta, cg_cumple_banquito, cg_cumple_mesa, cg_cumple_velas,
##       cg_regalos_abiertos y cg_cumple_llaveros. Al entrar uno: scene + with dissolve en su marca,
##       fuera los show de su tramo y, al acabar, scene del departamento con las que sigan.
##  Escribe: nada que lean otras escenas (solo auxiliares del chat y de los regalos).
##  Las líneas de Miku van con miku_c2 y SIN «...»: se lo añade el hablante.
################################################################################

## FONDO [NUEVO] (A15b): departamento.webp decorado: globos en las esquinas y
## cintas de colores en la baranda de la escalera. Sin letras. PROVISIONAL: el actual.
image bg_departamento_cumple = "bg/departamento.webp"

## FONDO [NUEVO] (Mov. 12 y 13): el mismo departamento decorado, de noche y con las lámparas prendidas.
## Sin letras. PROVISIONAL: el departamento al anochecer.
image bg_departamento_cumple_noche = "images/bg/departamento_anochecer.webp"

## Mov. 12: la cocina con la luz apagada. Sin arte nuevo: el fondo del Cap. 1, oscurecido.
image bg_cocina_oscuras = Transform(
    "images/bg/cap1_beats/cocina.webp",
    matrixcolor = BrightnessMatrix(-0.28) * SaturationMatrix(0.55) * TintMatrix("#8f9ccf")
)

## CG · Mov. 2 [NUEVO] (A16, grupal): la mesa. Sostiene 27 líneas.
## Plano POV, sentado a la mesa: del protagonista, como mucho, las manos en el borde de
## abajo. Vale para los dos climas porque no se ve su sitio. Al frente, la mesa llena
## (sándwiches, ensalada, brochetas de fruta) y, en el centro, una fuente con UN solo huevo
## relleno. Las cinco, con ropa de calle, estiran la mano hacia él a la vez, riéndose. A un
## lado, Raiha, más baja, mira el huevo. Detrás, la escalera con cintas de colores y globos.
## Luz de tarde. Sin letras. PROVISIONAL: el departamento.
image cg_cumple_mesa = "bg/departamento.webp"

## --- Los chats del 5 de mayo, al mediodía (Mov. 1) ----------------------------------------
## Mismo formato que 15_chat_grupo.rpy. Miku lleva «...» si su última rama no es cálida,
## igual que miku_c2.
init python:

    def chat_cumple_grupo():
        """Clima «amigo»: el chat del grupo de siempre."""
        miku = _("...Se oyó en toda la casa.")
        if marca_beat("miku") == "calida":
            miku = _("Se oyó en toda la casa.")
        return [
            ("yotsuba", _("¡¡ES A LAS 3!! ¡¡VENGAN TODOS!!")),
            ("yotsuba", _("¡¡RAIHA LA PRIMERA!!")),
            ("nino", _("Te oímos desde la cocina. Deja de escribir gritando.")),
            ("miku", miku),
            ("itsuki", _("Las 3 es una hora excelente para merendar.")),
            ("pausa", 1.5),
            ("ichika", _("Buenos días.")),
        ]

    def chat_cumple_privado(quien):
        """Clima «invitado»: el chat individual de cada hermana (U20)."""
        if quien == "itsuki":
            return [
                ("itsuki", _("La fiesta es a las 3.")),
                ("itsuki", _("Llegar antes también es ser puntual.")),
            ]
        if quien == "miku":
            if marca_beat("miku") == "calida":
                return [("miku", _("¿3?"))]
            return [("miku", _("...¿3?"))]
        if quien == "nino":
            return [
                ("nino", _("A las 3. Ni antes ni después.")),
                ("pausa", 1.8),
                ("nino", _("¿Ya saliste?")),
            ]
        if quien == "yotsuba":
            return [
                ("yotsuba", _("¡¡Es a las 3!!")),
                ("yotsuba", _("¡¡Pero si vienes a las 2, te abro igual!!")),
            ]
        return [
            ("ichika", _("Me acabo de despertar.")),
            ("ichika", _("¿Por qué no estás aquí todavía?")),
        ]


## PROVISIONAL hasta U20: enseña el chat individual como una línea del narrador. Code lo
## sustituye por la pantalla (el celular en el color de `quien`, con su historial). La
## llamada no cambia: call chat_privado_ver(quien, lista, desde).
label chat_privado_ver(quien, lista, desde=0):

    play sound sfx_celular

    $ chat_privado_texto = " ".join([__(m[1]) for m in lista[desde:] if m[0] != "pausa"])
    $ renpy.say(narrador, __(quien.capitalize()) + ": «" + chat_privado_texto + "»")

    return


################################################################################
##  EL ÁLBUM DE LOS CUMPLEAÑOS (U21) — Mov. 3
##
##  Se ve la tapa sobre la mesa y se abre a dos páginas. Cada foto se pega cuando se habla
##  de ella; el sexto sitio se queda vacío: es el de la foto de hoy (G13). No es un CG.
##  Títulos, notas y nombres son texto de Ren'Py, para que se traduzcan.
##
##  Arte hecho, en ui/album/ (herramientas/generar_album_cumple.py):
##    album_cumple_tapa.webp, album_cumple_libro.webp y album_cumple_hueco.png.
##  Reutiliza las polaroid, las washi y los movimientos de U13.
##
##      call album_cumple_abrir         # tapa la sala; sin sprites mientras dura
##      $ album_cumple_foto(1)          # delante de la línea con la que entra (1-5)
##      $ album_cumple_hueco()          # las cuatro esquinas, sin foto
##      $ album_cumple_nombres()        # los siete nombres, uno a uno
##      call album_cumple_cerrar        # vuelve a la sala, sin sprites
##
##  FALTA [NUEVO], PixAI: 5 fotos 16:9 (960x540) en ui/album/. Sin ellas sale una provisional
##  del color de la hermana. Fotos caseras, con ropa de casa y flash; sin edades ni letras:
##    cumple_foto_1.webp  (13 años) Ichika dormida, de cara en un pastel de fresa.
##    cumple_foto_2.webp  (14) Miku de pie, muy seria, con una armadura de papel de aluminio.
##    cumple_foto_3.webp  (15) Un plato de fresas en la mesa. Nadie más.
##    cumple_foto_4.webp  (17, el año pasado) Las cinco alrededor de un pastel. Nino, con el pelo por la cintura.
##    cumple_foto_5.webp  (16) Cuatro hermanas posando y, delante, una mancha verde borrosa.
##  En la 1, la 2 y la 3, UNA MANO entra por una esquina (la de Itsuki): Raiha la encuentra.
##  Las edades son solo para dibujarlas: no salen en el texto. Nino, con el pelo largo en todas.
##  La 4 es la única que necesita a las cinco: se puede componer.
################################################################################

define ALBUM_CUMPLE_VENTANA = (448, 252)

## (washi de, centro, giro, zoom, nota de Yotsuba). Si cambian, volver a generar el arte. Todo por encima de la caja de texto (y 804).
define ALBUM_CUMPLE_FOTOS = [
    ("ichika",  (318, 232), -3, 0.80, _("¡¡Pide un deseo!!")),
    ("miku",    (708, 262),  3, 0.80, _("¡Miku brilla!")),
    ("itsuki",  (350, 592),  2, 0.84, _("Fresas (antes)")),
    ("nino",    (1210, 212), 3, 0.73, _("¡¡LAS CINCO!!")),
    ("yotsuba", (1610, 222), -3, 0.73, _("Intento 6 de 6")),
]
## El marco de la foto de hoy: centro y ventana. G13 puede pegar ahí cg_cumple_foto_*.
define ALBUM_CUMPLE_HUECO = (1395, 524)
define ALBUM_CUMPLE_HUECO_VENTANA = (384, 216)


init 600 python:

    def album_cumple_imagen(n):
        """La foto n (1-5) al tamaño de su ventana; sin archivo, una provisional."""
        w, alto = ALBUM_CUMPLE_VENTANA
        h = ALBUM_CUMPLE_FOTOS[n - 1][0]
        ruta = "ui/album/cumple_foto_" + str(n) + ".webp"
        if renpy.loadable(ruta, directory="images") or renpy.loadable(ruta):
            return Transform(ruta, xysize=(w, alto), fit="cover")
        return Fixed(
            Transform("ui/album/polaroid_foto.png", xysize=(w, alto), matrixcolor=TintMatrix(hub_claro(PETALO_COLOR[h], 0.35))),
            Transform("ui/hub_motivo_" + h + ".png", align=(0.5, 0.5), zoom=1.2, alpha=0.8),
            xysize=(w, alto))

    ## Con nombre, para que las partidas guarden el nombre y no la foto provisional.
    for _n in range(1, 6):
        renpy.image("album_cumple_f" + str(_n), album_cumple_imagen(_n))

    def album_cumple_letras(texto, size, xy, giro):
        """Una línea a mano, centrada en xy."""
        return At(Text(texto, font=gui.libreta_font, size=size, color=CORCHO_TINTA), corcho_colocar(xy, giro, 1.0, 1.0))

    renpy.image("album_cumple_tapa", Fixed(
        "ui/album/album_cumple_tapa.webp",
        album_cumple_letras(_("El álbum de"), 50, (996, 294), -2),
        album_cumple_letras(_("los cumpleaños"), 64, (1000, 366), -2),
        xysize=(1920, 1080)))

    ## Abierto. Caen despacio flores de las cinco, por detrás de las fotos.
    _capas = [
        "ui/album/album_cumple_libro.webp",
        album_cumple_letras(_("¡¡Otro año juntas!!"), 38, (742, 752), -2),
    ]
    for _h in PETALO_ORDEN:
        _capas.append(SnowBlossom("ui/caida_" + _h + "_flor.png", count=2, border=50, yspeed=(35, 70), xspeed=(-20, 20)))
    renpy.image("album_cumple_libro", Fixed(*_capas, xysize=(1920, 1080)))

    def album_cumple_polaroid(n, espera=None):
        """La foto n en su sitio, con su marco, su sombra y una washi. espera = segundos
        hasta que cae; None = ya pegada."""
        h, xy, giro, z, nota = ALBUM_CUMPLE_FOTOS[n - 1]
        w, alto = ALBUM_CUMPLE_VENTANA
        pw = w + 2 * POLAROID_BORDE
        ph = alto + 2 * POLAROID_BORDE + POLAROID_PIE
        marco = Frame("ui/album/polaroid.png", POLAROID_BORDE, POLAROID_BORDE, POLAROID_BORDE, POLAROID_BORDE + POLAROID_PIE)
        giro_tira = 4
        if n % 2:
            giro_tira = -4
        tira = corcho_colocar((pw // 2, -7), giro_tira, CITAC_WASHI, 1.0)
        if espera is not None:
            tira = citac_pega((pw // 2, -7), giro_tira, espera + 0.30)
        foto = Fixed(
            Transform(marco, xysize=(pw, ph), pos=(5, 8), matrixcolor=TintMatrix("#000000"), alpha=0.18),
            Transform("album_cumple_f" + str(n), pos=(POLAROID_BORDE, POLAROID_BORDE)),
            Transform(marco, xysize=(pw, ph)),
            album_cumple_letras(nota, 36, (pw // 2, alto + POLAROID_BORDE + 36), 0),
            At("ui/album/washi_" + h + ".png", tira),
            xysize=(pw, ph))
        pagina_foto = Fixed(At(foto, corcho_colocar(xy, giro, z, 1.0)), xysize=(1920, 1080))
        if espera is not None:
            return At(pagina_foto, citac_cae(espera))
        return pagina_foto

    def album_cumple_espera():
        """0 si hay animaciones; None si están apagadas."""
        if citac_animar():
            return 0
        return None

    def album_cumple_foto(n):
        """Pega la foto n (1-5)."""
        renpy.sound.play("audio/sfx/pagina.mp3")
        etiqueta = "album_cumple_foto_" + str(n)
        renpy.show(etiqueta, what=album_cumple_polaroid(n, album_cumple_espera()), tag=etiqueta)

    def album_cumple_hueco():
        """El marco de encaje de la foto de hoy, con sus cuatro esquinas y sin foto."""
        lamina = Fixed("ui/album/album_cumple_hueco.png", xysize=(1920, 1080))
        if citac_animar():
            lamina = At(lamina, citac_cae(0))
        renpy.sound.play("audio/sfx/pagina.mp3")
        renpy.show("album_cumple_hueco", what=lamina, tag="album_cumple_hueco")

    def album_cumple_lista(nombre_mc, espera=None):
        """Los siete nombres bajo el hueco, uno a uno. El suyo, el cuarto: en el medio."""
        filas = [("Ichika", "Nino", "Miku"), (nombre_mc,), ("Yotsuba", "Itsuki", "Raiha")]
        x0, y0 = ALBUM_CUMPLE_HUECO
        capas = []
        k = 0
        for f, fila in enumerate(filas):
            for c, nombre in enumerate(fila):
                x = x0 + 170 * c - 85 * (len(fila) - 1)
                t = corcho_colocar((x, y0 + 180 + 38 * f), 0, 1.0, 1.0)
                if espera is not None:
                    t = album_cumple_escrito((x, y0 + 180 + 38 * f), espera + 0.30 * k)
                ## substitute=False: un nombre con corchetes no rompe nada.
                capas.append(At(Text(nombre, font=gui.libreta_font, size=36, color=CORCHO_TINTA, substitute=False), t))
                k += 1
        return Fixed(*capas, xysize=(1920, 1080))

    def album_cumple_nombres():
        renpy.show("album_cumple_nombres", what=album_cumple_lista(nombre_jugador, album_cumple_espera()), tag="album_cumple_nombres")

    def album_cumple_lamina(espera=None):
        """Las cinco fotos, el hueco y los nombres juntos, para la Galería (U14)."""
        hueco = Fixed("ui/album/album_cumple_hueco.png", xysize=(1920, 1080))
        esperas = [None] * 7
        if espera is not None:
            esperas = [espera + 0.55 * k for k in range(7)]
            hueco = At(hueco, citac_cae(esperas[5]))
        capas = [album_cumple_polaroid(n, esperas[n - 1]) for n in range(1, 6)]
        capas.append(hueco)
        capas.append(album_cumple_lista(persistent.nombre_jugador or nombre_jugador, esperas[6]))
        return Fixed(*capas, xysize=(1920, 1080))


## Un nombre que se escribe en su sitio.
transform album_cumple_escrito(xy, espera):
    pos xy anchor (0.5, 0.5)
    alpha 0.0
    pause espera
    linear 0.22 alpha 1.0


## La tapa y, después, las páginas. Un clic adelanta la pausa.
label album_cumple_abrir:

    $ quick_menu = False

    scene album_cumple_tapa
    with dissolve

    pause 1.4

    scene album_cumple_libro
    with pagina

    return


label album_cumple_cerrar:

    scene album_cumple_tapa
    with pagina

    pause 0.7

    scene bg_departamento_cumple
    with dissolve

    $ quick_menu = True

    return


################################################################################
##  LOS REGALOS SE ABREN (U22) — Mov. 5 y 6
##
##  La caja cae encima de la escena, se levanta la tapa y sale el regalo. Cada una la abre
##  a su manera (REGALO_RITMO): Ichika, sin prisa; la de Nino pesa y golpea; Miku, con mucho
##  cuidado; Itsuki, volando; Yotsuba tarda en atreverse. La caja de Yotsuba lleva el daño
##  de escondite_cap2. No es un CG. Un clic adelanta la espera.
##
##      call regalo_abrir("nino")       # la animación; el regalo se queda en pantalla
##      ...una o dos líneas...
##      call regalo_cerrar
##      $ regalo_mostrar("itsuki_vacia")   # cambia el regalo por la caja vacía, sin caja
##
##  Arte hecho, en ui/album/ (herramientas/generar_regalos_cumple.py): regalo_*.png.
##  «¡Vivan los novios!» lo escribe Ren'Py en el frente, para que se traduzca.
##  Prueba: consola (Shift+O) → jump regalo_prueba
################################################################################

## (caída, espera, tapa, subida), en segundos.
define REGALO_RITMO = {
    "ichika":  (0.45, 0.80, 0.90, 1.10),
    "nino":    (0.20, 0.70, 0.40, 1.10),
    "miku":    (0.45, 0.60, 1.20, 0.80),
    "itsuki":  (0.35, 0.15, 0.20, 0.30),
    "yotsuba": (0.45, 1.20, 0.80, 0.90),
}
## La caja de Yotsuba: (frente, tapa, giro).
define REGALO_DANO = {
    "refrigerador": ("regalo_frente_nabo", "regalo_tapa", 0),
    "mesa":         ("regalo_frente_huella", "regalo_tapa", 0),
    "cojines":      ("regalo_frente_aplastada", "regalo_tapa_aplastada", 0),
    "nada":         ("regalo_frente", "regalo_tapa", -5),
}


## Todo se coloca por su centro. El velo oscurece la sala.
transform regalo_velo(alfa):
    alpha 0.0
    linear 0.25 alpha alfa

transform regalo_quieto(xy, giro, z, alfa):
    pos xy anchor (0.5, 0.5)
    rotate giro zoom z alpha alfa

transform regalo_cae(xy, giro, t):
    pos xy anchor (0.5, 0.5) rotate giro
    alpha 0.0 yoffset -420
    parallel:
        linear 0.12 alpha 1.0
    parallel:
        easeout_quad t yoffset 0
        easein 0.07 yoffset -16
        easeout 0.07 yoffset 0

transform regalo_tapa_sale(xy, giro, t_cae, t_espera, t_tapa):
    pos xy anchor (0.5, 0.5) rotate giro
    alpha 0.0 yoffset -420 xoffset 0
    parallel:
        linear 0.12 alpha 1.0
    parallel:
        easeout_quad t_cae yoffset 0
        easein 0.07 yoffset -16
        easeout 0.07 yoffset 0
        pause t_espera
        parallel:
            easein t_tapa yoffset -250
        parallel:
            easeout t_tapa xoffset 330
        parallel:
            linear t_tapa rotate (giro + 32)
        parallel:
            pause (t_tapa * 0.45)
            linear (t_tapa * 0.55) alpha 0.0

transform regalo_sube(xy, espera, t):
    pos xy anchor (0.5, 0.5)
    alpha 0.0 yoffset 290 zoom 0.55
    pause espera
    parallel:
        linear 0.10 alpha 1.0
    parallel:
        easein_back t yoffset 0
    parallel:
        easein t zoom 1.0
    block:
        ease 1.6 yoffset -10
        ease 1.6 yoffset 0
        repeat

transform regalo_brilla(xy, espera):
    pos xy anchor (0.5, 0.5)
    alpha 0.0 zoom 0.6 rotate 0
    pause espera
    parallel:
        easein 0.5 alpha 0.85 zoom 1.0
    parallel:
        linear 40.0 rotate 360
        repeat


init 600 python:

    def regalo_archivo(nombre):
        return "ui/album/" + nombre + ".png"

    def regalo_dura(h):
        return sum(REGALO_RITMO[h]) + 0.35

    def regalo_lamina(quien, animada=False):
        """El regalo de `quien`. animada = la caja cae y se abre."""
        h = quien.split("_")[0]
        color = hub_claro(PETALO_COLOR[h], 0.30)
        rayos = Transform(regalo_archivo("regalo_rayos"), matrixcolor=TintMatrix(color))
        regalo = regalo_archivo("regalo_" + quien)
        centro = (960, 270)
        if not animada:
            capas = [
                Transform(Solid("#1B1220"), alpha=0.62),
                At(rayos, regalo_quieto(centro, 0, 1.0, 0.85)),
                At(regalo, regalo_quieto(centro, 0, 1.0, 1.0)),
            ]
        else:
            t_cae, t_espera, t_tapa, t_sube = REGALO_RITMO[h]
            sale = t_cae + 0.14 + t_espera + t_tapa * 0.6
            a_frente, a_tapa, giro = "regalo_frente", "regalo_tapa", 0
            if h == "yotsuba":
                a_frente, a_tapa, giro = REGALO_DANO.get(escondite_cap2, REGALO_DANO["nada"])
            frente = Fixed(
                regalo_archivo(a_frente),
                Text(_("¡Vivan los novios!"), font=gui.libreta_font, size=42, color="#8B94A6", pos=(500, 590), anchor=(0.5, 0.5)),
                xysize=(1000, 800))
            caja = (960, 400)
            capas = [
                At(Solid("#1B1220"), regalo_velo(0.62)),
                At(rayos, regalo_brilla(centro, sale)),
                SnowBlossom("ui/caida_" + h + "_flor.png", count=6, border=50, yspeed=(60, 130), xspeed=(-30, 30)),
                At(regalo_archivo("regalo_dentro"), regalo_cae(caja, giro, t_cae)),
                At(regalo, regalo_sube(centro, sale, t_sube)),
                At(frente, regalo_cae(caja, giro, t_cae)),
                At(regalo_archivo(a_tapa), regalo_tapa_sale(caja, giro, t_cae, t_espera, t_tapa)),
            ]
        return Fixed(*capas, xysize=(1920, 1080))

    def regalo_mostrar(quien, animada=False):
        renpy.show("regalo", what=regalo_lamina(quien, animada), tag="regalo", zorder=90)

    def regalo_miniatura():
        """Los cinco regalos juntos, para su cuadro de la Galería."""
        capas = ["bg_departamento_cumple", Transform(Solid("#1B1220"), alpha=0.62)]
        for h, x, y in (("ichika", 400, 330), ("miku", 960, 300), ("itsuki", 1520, 330), ("nino", 680, 720), ("yotsuba", 1240, 720)):
            capas.append(At(regalo_archivo("regalo_" + h), regalo_quieto((x, y), 0, 1.1, 1.0)))
        return Fixed(*capas, xysize=(1920, 1080))

    def regalo_sonidos(h):
        """El golpe de la caja, el papel y el destello, a su tiempo."""
        t_cae, t_espera, t_tapa, t_sube = REGALO_RITMO[h]
        renpy.sound.play(["<silence %.2f>" % t_cae, "audio/sfx/papel_mesa.mp3"])
        renpy.play(["<silence %.2f>" % (t_cae + t_espera), "audio/sfx/hoja.mp3"], channel="audio")


label regalo_abrir(quien):

    $ regalo_anima = citac_animar()

    $ regalo_mostrar(quien, regalo_anima)

    if regalo_anima:

        $ regalo_sonidos(quien)

        ## La de Nino pesa: la pantalla tiembla al caer.
        if quien == "nino":

            pause 0.20

            with vpunch

        $ renpy.pause(regalo_dura(quien))

    else:

        with dissolve

    return


label regalo_cerrar:

    $ renpy.hide("regalo")
    with dissolve

    return


## PRUEBA — consola (Shift+O), en una partida de prueba: jump regalo_prueba
label regalo_prueba:

    scene bg_departamento_cumple
    with dissolve

    $ regalo_h = renpy.display_menu([("Ichika", "ichika"), ("Nino", "nino"), ("Miku", "miku"), ("Itsuki", "itsuki"), ("Yotsuba · nabo", "refrigerador"), ("Yotsuba · huella", "mesa"), ("Yotsuba · aplastada", "cojines"), ("Yotsuba · torcida", "nada"), ("Salir", "")])

    if not regalo_h:

        return

    if regalo_h in REGALO_DANO:

        $ escondite_cap2 = regalo_h

        $ regalo_h = "yotsuba"

    call regalo_abrir(regalo_h) from _call_regalo_abrir_prueba

    narrador "Un clic para seguir."

    call regalo_cerrar from _call_regalo_cerrar_prueba

    jump regalo_prueba


################################################################################
##  MOV. 1 · LA PUERTA
################################################################################

label cap2_cumpleanos:

    $ punto_control()

    ## Con dos frías entra como «amigo» hasta que exista el final malo (G17, C10).
    if contar_ramas_cap("fria", 2) == 0 and contar_ramas_cap("calida", 2) >= 2:
        $ clima_cap2 = "invitado"
    else:
        $ clima_cap2 = "amigo"

    ## Abre el día; acaba en negro.
    call cortinilla_cap2_mayo from _call_cortinilla_cap2_mayo

    scene bg_cuarto_mc_dia
    with fade

    play music cotidiano fadeout 1.5 fadein 1.5 volume 0.6

    narrador "El 5 de mayo me despertó Raiha, saltando de la emoción."

    show raiha hablando at pj_habla(0.5)
    with dissolve

    raiha "¿Estás despierto?"

    mc "Ahora sí."

    show raiha emocionada at pj_habla(0.5)
    with disolucion_lenta

    raiha "¡Ya es hoy!"

    show raiha emocionada at pj_calla(0.5)
    with disolucion_lenta

    narrador "Raiha se había levantado a las cinco, como prometió. Toda la casa olía a comida."

    narrador "Traía en brazos una caja envuelta en un pañuelo. Encima, una nota: «NO ES PARA TI»."

    mc "¿Esto va por mí?"

    show raiha regano at pj_habla(0.5)
    with disolucion_lenta

    raiha "Va por papá. Ya la probó dos veces."

    raiha "...Y por ti también."

    mc "¿Y papá?"

    show raiha hablando at pj_habla(0.5)
    with disolucion_lenta

    raiha "Se fue a trabajar. ¡Y se peinó!"

    mc_pensamiento "Mi padre solo se peina para las bodas y para pagarle al banco."

    raiha "Me dio un besito y me gritó desde la calle: «¡Nos vemos luego!». Iba riéndose solo."

    mc "Siempre se ríe solo."

    hide raiha
    with dissolve

    if nino_visitada_cap2 and nino_rama_cap2 == "calida":

        narrador "Me puse la camisa buena y me doblé el cuello tres veces. Las tres me quedó mal."

        mc_pensamiento "Perfecto."

    else:

        narrador "Me puse la camisa buena. Solo tengo una, así que no tardé en elegir."

    ## --- Los mensajes, según el clima ---------------------------------------------

    if clima_cap2 == "invitado":

        ## U20 [NUEVO]: el celular de cada una (chat individual). Los textos, en chat_cumple_privado().

        narrador "Al mediodía empezó a sonar el celular. No paró en diez minutos."

        call chat_privado_ver("itsuki", chat_cumple_privado("itsuki")) from _call_chat_cumple_itsuki

        call chat_privado_ver("miku", chat_cumple_privado("miku")) from _call_chat_cumple_miku

        call chat_privado_ver("nino", chat_cumple_privado("nino")) from _call_chat_cumple_nino

        call chat_privado_ver("yotsuba", chat_cumple_privado("yotsuba")) from _call_chat_cumple_yotsuba

        call chat_privado_ver("ichika", chat_cumple_privado("ichika")) from _call_chat_cumple_ichika

        show raiha hablando at pj_habla(0.5)
        with dissolve

        raiha "¿Quién te escribe tanto?"

        mc "Las cinco."

        raiha "¿En el grupo?"

        mc "No. Cada una por su lado."

        mc_pensamiento "Las cinco viven en la misma casa. Y me escribieron una por una, cada una por su cuenta."

        hide raiha
        with dissolve

    else:

        narrador "Al mediodía sonó el chat del grupo."

        call chat_ver(chat_cumple_grupo()) from _call_chat_cumple_grupo

        narrador "Ichika mandó los buenos días a las 12:07."

        hide screen chat_grupo
        with dissolve

        show raiha emocionada at pj_habla(0.5)
        with dissolve

        raiha "¿¡Yo también salgo!?"

        mc "En mayúsculas."

        mc_pensamiento "El mensaje era para todos. Hace dos meses, «todos» no me incluía a mí."

        hide raiha
        with dissolve

    ## --- El camino ----------------------------------------------------------------

    narrador "Metimos los cinco regalos en la bolsa más grande que había. Decía «Arroz, 20 kilos»."

    scene bg_entrada_edificio
    with obturador

    narrador "De camino, una señora leyó el papel que se salía de la bolsa y me felicitó por la boda."

    narrador "Raiha le dio las gracias y le aclaró que eran cinco. La señora se quedó boquiabierta."

    show raiha hablando at pj_habla(0.5)
    with dissolve

    narrador "Llegamos a las 2:55. Raiha no me dejó tocar el timbre."

    raiha "¡Los invitados especiales tenemos que ser puntuales!"

    narrador "Esperamos cinco minutos en la puerta. Ella, con la caja en brazos y el sobre verde encima."

    mc_pensamiento "Casi siempre llego a este edificio con libros. Hoy traía cinco regalos y una hermana."

    show raiha emocionada at pj_habla(0.5)
    with disolucion_lenta

    raiha "...¡Las 3! ¡Ya, ya, ya!"

    hide raiha
    with dissolve

    ## --- La puerta, según el clima --------------------------------------------------

    if clima_cap2 == "invitado":

        narrador "Arriba, levanté la mano para tocar el timbre. No llegué a tocarlo."

        play sound sfx_puerta_abre

        play music cumpleanos fadeout 0.5 fadein 1.0

        ## --- CG [NUEVO] · cg_cumple_puerta (solo «invitado»): sostiene 30 líneas ---
        ## Plano POV desde el pasillo: las cinco atascadas en el marco, apretadas y riéndose. Ropa de calle.
        ## Detrás, globos y cintas de colores. Sin Raiha ni él. Luz de tarde. Mientras no exista, la escena va con sprites, tal como está.

        scene bg_departamento_cumple
        with dissolve

        show yotsuba c2_radiante at pj_calla(0.70)
        show ichika c2_sonriendo at pj_calla(0.10)
        show nino c2_neutral at pj_calla(0.30)
        show miku c2_neutral at pj_calla(0.50)
        show itsuki c2_neutral at pj_calla(0.90)
        with dissolve

        narrador "La puerta se abrió de golpe. Ahí estaban las cinco, atascadas en el marco."

        show yotsuba c2_radiante at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Bienvenidos! ¡Abrí yo!"

        show yotsuba c2_radiante at pj_calla(0.70)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "Abrí yo. Tú empujaste."

        show nino c2_neutral at pj_calla(0.30)
        show itsuki c2_orgullosa at pj_habla(0.90)
        with disolucion_lenta

        itsuki "La manija la tenía yo. Que conste."

        show itsuki c2_orgullosa at pj_calla(0.90)
        show miku c2_sonrojada at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Alguien me está pisando."

        show miku c2_sonrojada at pj_calla(0.50)
        show yotsuba c2_radiante at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Perdón! ¡Creo que soy yo!"

        show yotsuba c2_radiante at pj_calla(0.70)
        show ichika c2_sonriendo at pj_habla(0.10)
        with disolucion_lenta

        ichika "Las 3 en punto. Se nota que leíste mi mensaje."

        narrador "Las otras cuatro la miraron."

        show ichika c2_sonriendo at pj_calla(0.10)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "¿Le escribiste?"

        show nino c2_neutral at pj_calla(0.30)
        show ichika c2_guino at pj_habla(0.10)
        with disolucion_lenta

        ichika "¿Tú no?"

        show ichika c2_guino at pj_calla(0.10)
        show nino c2_sonrojada at pj_habla(0.30)
        with disolucion_lenta

        nino "...Le di la hora. Es información."

        show nino c2_sonrojada at pj_calla(0.30)
        show itsuki c2_sonrojada at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Yo le hablé de la puntualidad. Por educación."

        show itsuki c2_sonrojada at pj_calla(0.90)
        show yotsuba c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Yo le ofrecí abrirle a las 2! ¿¡Todas le escribimos!?"

        show yotsuba c2_neutral at pj_calla(0.70)
        show miku c2_escondida at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Yo solo puse un número."

        show miku c2_escondida at pj_calla(0.50)
        show ichika c2_sonriendo at pj_habla(0.10)
        with disolucion_lenta

        ichika "¿Cuál?"

        show ichika c2_sonriendo at pj_calla(0.10)
        show miku c2_escondida at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "El 3."

        show miku c2_escondida at pj_calla(0.50)
        with disolucion_lenta

        raiha "¡Las cinco! ¡El celular casi se cae de la mesa!"

        narrador "Cinco caras giraron hacia otro lado. Cada una hacia uno distinto."

        mc "Feliz cumpleaños."

        show yotsuba c2_sonriendo at pj_calla(0.70)
        show ichika c2_sonriendo at pj_calla(0.10)
        show nino c2_sonriendo at pj_calla(0.30)
        show miku c2_sonriendo at pj_calla(0.50)
        show itsuki c2_sonriendo at pj_calla(0.90)
        with disolucion_lenta

        narrador "Contestaron las cinco a la vez. No se entendió nada, pero sonó muy bien."

        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "Entra ya. Llevamos media hora aquí de pie."

        narrador "Ichika tosió. Nino se puso roja."

        show nino c2_sonrojada at pj_habla(0.30)
        with disolucion_lenta

        nino "...Cinco minutos. Llevamos cinco minutos."

        show nino c2_sonrojada at pj_calla(0.30)
        show itsuki c2_sonriendo at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Fueron 31. Pero la espera no me molestó."

        show itsuki c2_sonriendo at pj_calla(0.90)
        show miku c2_sonriendo at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "A mí tampoco. Era una espera de las buenas."

        show miku c2_sonriendo at pj_calla(0.50)
        show ichika c2_sonriendo at pj_habla(0.10)
        with disolucion_lenta

        ichika "Raiha, tu hermano nos tuvo a las cinco pegadas a una puerta. Que no se le suba a la cabeza."

        show ichika c2_sonriendo at pj_calla(0.10)
        show yotsuba c2_sonriendo at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Es que no queríamos empezar sin ustedes!"

        narrador "Esperé a que alguna la corrigiera. Ninguna la corrigió."

        show yotsuba c2_sonriendo at pj_calla(0.70)
        with disolucion_lenta

        mc_pensamiento "En el contrato, el día de hoy estaba en blanco. Nadie me obligaba a venir."

        mc_pensamiento "Y a ellas nadie las obligaba a esperarme. Pero ahí estaban. Las cinco."

        ## --- Fin del CG · cg_cumple_puerta (solo «invitado») ---

    else:

        play sound audio.sfx_toque_puerta volume 1.5

        narrador "Arriba, Raiha tocó la puerta. Del otro lado, alguien venía corriendo."

        play sound sfx_puerta_abre

        play music cumpleanos fadeout 0.5 fadein 1.0

        scene bg_departamento_cumple
        with dissolve

        show raiha emocionada at pj_calla(0.25)
        show yotsuba c2_radiante at pj_habla(0.70)
        with dissolve

        yotsuba "¡¡Raiha!! ¡Viniste!"

        show yotsuba c2_radiante at pj_calla(0.70)
        show raiha emocionada at pj_habla(0.25)
        with disolucion_lenta

        raiha "¡Traje la invitación! ¡Por si me la pedían!"

        show raiha emocionada at pj_calla(0.25)
        show yotsuba c2_radiante at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡A ver! ...Tiburón ballena, correcto. ¡Pase, invitada especial!"

        narrador "Se la llevó de la mano. Tres pasos después, se acordó de mí y se dio la vuelta."

        show yotsuba c2_saludando at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Tú también, eh! ¡Tú no necesitas invitación!"

        scene bg_departamento_cumple
        with dissolve

        show yotsuba c2_sonriendo at pj_calla(0.70)
        show ichika c2_sonriendo at pj_calla(0.10)
        show nino c2_neutral at pj_calla(0.30)
        show miku c2_neutral at pj_calla(0.50)
        show itsuki c2_orgullosa at pj_calla(0.90)
        with dissolve

        narrador "Las demás estaban dentro, cada una en lo suyo."

        if ichika_beat_cap2 == "fria":

            ## Beat frío: Ichika pasa la fiesta de pie, repartiendo (CAP2_DEFINICION §9).
            show ichika c2_sonriendo at pj_habla(0.10)
            with disolucion_lenta

            ichika "¡Pasen, pasen! ¿Quieren té, jugo o agua?"

            show ichika c2_sonriendo at pj_calla(0.10)
            show nino c2_neutral at pj_habla(0.30)
            with disolucion_lenta

            nino "Ichika, siéntate. También es tu cumpleaños."

            show nino c2_neutral at pj_calla(0.30)
            show ichika c2_guino at pj_habla(0.10)
            with disolucion_lenta

            ichika "Enseguida."

            show ichika c2_guino at pj_calla(0.10)
            show nino c2_neutral at pj_habla(0.30)
            with disolucion_lenta

            nino "Llevas una hora diciendo «enseguida»."

        else:

            show ichika c2_guino at pj_habla(0.10)
            with disolucion_lenta

            ichika "Perdona que no me levante. Hoy es mi cumpleaños."

            show ichika c2_guino at pj_calla(0.10)
            show nino c2_neutral at pj_habla(0.30)
            with disolucion_lenta

            nino "También es el mío, y llevo de pie desde las 8."

        show nino c2_neutral at pj_calla(0.30)
        show itsuki c2_orgullosa at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Bienvenidos. Yo estoy vigilando la mesa."

        show itsuki c2_orgullosa at pj_calla(0.90)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "¿Vigilándola de quién?"

        show nino c2_neutral at pj_calla(0.30)
        show itsuki c2_sonrojada at pj_habla(0.90)
        with disolucion_lenta

        itsuki "...Es solo una precaución."

        show itsuki c2_sonrojada at pj_calla(0.90)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Cuidado con esas cintas de colores. Estoy atada a ellas."

        show miku c2_neutral at pj_calla(0.50)
        show yotsuba c2_sonriendo at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Se enredó sola hace media hora! ¡No quiere que la ayudemos!"

        show yotsuba c2_sonriendo at pj_calla(0.70)
        show miku c2_escondida at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Estoy a punto de lograrlo."

        show miku c2_escondida at pj_calla(0.50)
        show ichika c2_sonriendo at pj_habla(0.10)
        with disolucion_lenta

        ichika "Llevas a punto media hora."

        show ichika c2_sonriendo at pj_calla(0.10)
        show miku c2_escondida at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "28 minutos."

        narrador "Las cintas se soltaron solas. Yo creo que se rindieron."

        mc "Feliz cumpleaños."

        show yotsuba c2_sonriendo at pj_calla(0.70)
        show ichika c2_sonriendo at pj_calla(0.10)
        show nino c2_sonriendo at pj_calla(0.30)
        show miku c2_sonriendo at pj_calla(0.50)
        show itsuki c2_sonriendo at pj_calla(0.90)
        with disolucion_lenta

        narrador "Me dieron las gracias desde cinco sitios distintos. No supe a cuál mirar primero."

        mc_pensamiento "Nadie me esperaba en la puerta. Pero a nadie le extrañó verme entrar."

    ## --- Adentro (las dos llegadas se juntan) ----------------------------------------

    scene bg_departamento_cumple
    with dissolve

    narrador "Había globos en las esquinas y cintas de colores por toda la baranda de la escalera."

    if ichika_beat_cap2 == "tibia":

        mc_pensamiento "Las cintas las colgué yo ayer. De día se nota más que están torcidas."

    else:

        mc_pensamiento "Siete globos brillaban más que los otros. Los que Yotsuba infló anoche."

    narrador "En la entrada había cinco pares de zapatos, todos de la misma talla."

    narrador "Dejé los míos al final de la fila. Raiha puso los suyos en el medio."

    ## --- Saludos: las cinco, siempre. Cálida, largo; fría, tibia y sin cita, cortos. ---
    ## La que no tuvo cita saluda sin reclamos. En casi todos los cortos entra otra hermana o Raiha.

    if itsuki_visitada_cap2 and itsuki_rama_cap2 == "calida":

        show itsuki c2_neutral at pj_calla(0.5)
        with dissolve

        narrador "Itsuki me hizo una reverencia. A la mitad se llevó la mano al fajín. Estaba vacío."

        mc "¿Y la libreta?"

        show itsuki c2_orgullosa at pj_habla(0.5)
        with disolucion_lenta

        itsuki "En mi cuarto. Hoy no pienso apuntar nada."

        mc "¿Y si luego se te olvida algo?"

        show itsuki c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        itsuki "De aquella tarde no apunté nada, y me acuerdo de todo."

        mc "¿De todo?"

        show itsuki c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        narrador "Se miró la mano. Era la que había puesto encima de la mía."

        itsuki "...De los farolillos. Del pincho frío. De todo."

        mc_pensamiento "Yo tampoco lo había apuntado. Y tampoco se me había olvidado nada."

        itsuki "La próxima vez invito yo. Eso sigue en pie. Espero que vengas con hambre."

        mc "Tengo hambre desde ese día."

        narrador "No supo dónde poner las manos. Sin la libreta, le sobraban las dos."

        scene bg_departamento_cumple
        with dissolve

    elif itsuki_visitada_cap2 and itsuki_rama_cap2 == "fria":

        show itsuki c2_neutral at pj_habla(0.5)
        with dissolve

        itsuki "Buenas tardes. Puntual, como en las clases."

        mc "Hoy no hay clase."

        itsuki "Lo sé. Es una costumbre."

        narrador "Me hizo una reverencia impecable. Era la que se les hace a los profesores."

        scene bg_departamento_cumple
        with dissolve

    elif itsuki_visitada_cap2:

        ## Tibia: la línea de la disculpa sigue abierta.

        show itsuki c2_orgullosa at pj_habla(0.5)
        with dissolve

        narrador "Itsuki llevaba la libreta en el fajín. Hasta el día de su cumpleaños."

        itsuki "Hoy no se abre. En los cumpleaños no se cobra."

        mc "¿Ni la línea que falta?"

        show itsuki c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Esa sigue abierta. Pero hoy tiene el día libre."

        narrador "Le dio dos palmaditas a la libreta, para que no se ofendiera."

        scene bg_departamento_cumple
        with dissolve

    else:

        ## Sin cita.

        show itsuki c2_neutral at pj_habla(0.5)
        with dissolve

        narrador "Itsuki me recibió con un vaso de jugo en cada mano. Me dio uno."

        show itsuki c2_orgullosa at pj_habla(0.5)
        with disolucion_lenta

        itsuki "El otro es para mí. Un invitado no debe beber solo."

        narrador "Se terminó el suyo antes de que yo probara el mío."

        show itsuki c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        itsuki "...Voy por otro. Para seguir acompañándote."

        scene bg_departamento_cumple
        with dissolve

    if miku_visitada_cap2 and miku_rama_cap2 == "calida":

        show miku c2_neutral at pj_calla(0.5)
        with dissolve

        narrador "Miku se descolgó los audífonos del cuello y me puso un lado en la oreja."

        mc "Los tambores."

        show miku c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        miku_c2 "¿Todavía te acuerdas?"

        mc "Los pongo todas las noches para estudiar. Mi padre ya tararea la melodía."

        miku_c2 "Yo antes la oía para sentir que iba a caballo."

        mc "¿Y ahora?"

        miku_c2 "Ahora la oigo y estoy otra vez en aquel banco."

        narrador "Para oír por el otro lado tuvo que acercarse. Su pelo me rozaba la mejilla."

        mc_pensamiento "En aquel banco me pidió que no me moviera. Hoy no hizo falta que me lo pidiera."

        show miku c2_radiante at pj_habla(0.5)
        with disolucion_lenta

        narrador "La canción terminó. Ella no se apartó enseguida."

        miku_c2 "Ahora sí. Ahora ya empezó mi cumpleaños."

        scene bg_departamento_cumple
        with dissolve

    elif miku_visitada_cap2 and miku_rama_cap2 == "fria":

        show miku c2_neutral at pj_habla(0.5)
        with dissolve

        miku_c2 "Hola. Pasa."

        show miku c2_neutral at pj_calla(0.5)
        with disolucion_lenta

        narrador "Se había quitado un audífono para saludarme. Se lo volvió a poner."

        mc "¿Qué estás oyendo?"

        narrador "Ya no me oyó. O me oyó y prefirió la canción."

        scene bg_departamento_cumple
        with dissolve

    elif miku_visitada_cap2:

        ## Tibia: cobra el «Nada. Otro día.» de la puerta del museo. El «casi» lo corta Yotsuba.

        show miku c2_neutral at pj_habla(0.30)
        with dissolve

        narrador "Miku se descolgó los audífonos del cuello y me los acercó."

        miku_c2 "El otro día iba a enseñarte esto."

        narrador "Me puse un lado. Sonaban tambores. Y por encima de los tambores, alguien gritando."

        show miku c2_neutral at pj_calla(0.30)
        show yotsuba c2_radiante at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¿¡Qué oyen!? ¿¡Puedo!? ¿¡Puedo!?"

        show yotsuba c2_radiante at pj_calla(0.70)
        show miku c2_escondida at pj_habla(0.30)
        with disolucion_lenta

        miku_c2 "Luego. Cuando haya menos ruido."

        show miku c2_escondida at pj_calla(0.30)
        show yotsuba c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¿¡Qué ruido!?"

        narrador "Miku se los volvió a colgar. Pero esta vez alcancé a oír el principio."

        scene bg_departamento_cumple
        with dissolve

    else:

        ## Sin cita. El 5 de mayo es el Día del Niño en Japón: se exponen cascos de samurái.

        show miku c2_neutral at pj_habla(0.5)
        with dissolve

        miku_c2 "¿Sabes qué se celebra hoy?"

        mc "El cumpleaños de ustedes."

        miku_c2 "Y el Día del Niño. En todo el país ponen cascos de samurái en las casas."

        mc "¿Por eso te gustan tanto?"

        show miku c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        miku_c2 "No. De pequeña creía que los ponían por mí."

        narrador "Lo pensó un momento."

        miku_c2 "Todavía lo creo un poco."

        scene bg_departamento_cumple
        with dissolve

    if ichika_visitada_cap2 and ichika_rama_cap2 == "calida":

        show ichika c2_neutral at pj_calla(0.5)
        with dissolve

        narrador "Ichika esperó a que las demás estuvieran distraídas para acercarse."

        show ichika c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        ichika "Hoy dormí hasta el mediodía. ¿Y tú?"

        mc "A mí Raiha me despertó a saltos."

        ichika "Tienes cara de haber dormido poco."

        mc "Dormí con la luz prendida."

        show ichika c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        narrador "Abrió la boca para hacer una broma. No le salió ninguna."

        ichika "...¿Anoche?"

        mc "Todas las noches. Desde el ensayo."

        show ichika c2_sonrojada at pj_calla(0.5)
        with disolucion_lenta

        narrador "Ichika tiene una sonrisa para las fotos, otra para el escenario y otra para sus hermanas."

        narrador "Esta no se la había visto nunca. Era pequeña y le temblaba un poco."

        show ichika c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        ichika "Entonces no la apagues todavía."

        scene bg_departamento_cumple
        with dissolve

    elif ichika_visitada_cap2 and ichika_rama_cap2 == "fria":

        show ichika c2_sonriendo at pj_habla(0.5)
        with dissolve

        ichika "Gracias por venir. Estás en tu casa."

        narrador "Me estrechó la mano. Es la segunda vez que lo hace."

        mc "Qué formal."

        ichika "Hoy soy la anfitriona. Es un papel serio."

        mc_pensamiento "Le salía perfecto. Igual que la frase aquella tarde."

        scene bg_departamento_cumple
        with dissolve

    elif ichika_visitada_cap2:

        ## Tibia: la escena cuatro del ensayo.

        show ichika c2_guino at pj_habla(0.30)
        with dissolve

        ichika "Entraste por la izquierda, como en el ensayo. Te toca tu línea."

        mc "«¿Sigues despierta?»"

        narrador "Me salió peor que aquel día. Ichika me aplaudió."

        show ichika c2_guino at pj_calla(0.30)
        show nino c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        nino "¿Qué le pasa en la voz?"

        show nino c2_neutral at pj_calla(0.70)
        show ichika c2_sonriendo at pj_habla(0.30)
        with disolucion_lenta

        ichika "Está actuando."

        show ichika c2_sonriendo at pj_calla(0.30)
        show nino c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        nino "¿Eso era actuar?"

        mc_pensamiento "El chico del campamento de béisbol puede volver tranquilo."

        scene bg_departamento_cumple
        with dissolve

    else:

        ## Sin cita.

        show ichika c2_guino at pj_habla(0.30)
        with dissolve

        ichika "Si alguien pregunta, llevo toda la mañana decorando."

        mc "Te despertaste a las 12."

        show ichika c2_guino at pj_calla(0.30)
        show nino c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        nino "Y colgó un globo. Uno."

        show nino c2_neutral at pj_calla(0.70)
        show ichika c2_sonriendo at pj_habla(0.30)
        with disolucion_lenta

        ichika "Es el que mejor quedó."

        show ichika c2_sonriendo at pj_calla(0.30)
        show nino c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        nino "Es el que se está cayendo."

        show nino c2_neutral at pj_calla(0.70)
        show ichika c2_guino at pj_habla(0.30)
        with disolucion_lenta

        ichika "Está descansando. Lo entiendo perfectamente."

        scene bg_departamento_cumple
        with dissolve

    if yotsuba_visitada_cap2 and yotsuba_rama_cap2 == "calida":

        show yotsuba c2_neutral at pj_calla(0.5)
        with dissolve

        narrador "Yotsuba buscó el reloj de la pared, me vio a mí y se rió sola."

        mc "¿Qué pasa?"

        show yotsuba c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "¡Nada! Que ya no tengo que mirarlo más."

        mc "¿Estabas contando los minutos? ¿Como los 43 del acuario?"

        show yotsuba c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "No, no. Esos eran para que alguien los recibiera a ustedes."

        mc "¿Y los de hoy?"

        show yotsuba c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "Los de hoy eran míos. Quería que llegaras ya."

        narrador "Se agarró las dos puntas del lazo y las estiró hacia abajo, hasta taparse los ojos."

        mc "¿Y cuántos fueron?"

        yotsuba "...No sé. Empezaba a contar, me acordaba del parque y me perdía."

        mc_pensamiento "Yotsuba cuenta hasta dormida. Y hoy se había perdido por mi culpa."

        show yotsuba c2_radiante at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "¡Pero ya estás aquí! ¡Ya no hay nada que contar!"

        scene bg_departamento_cumple
        with dissolve

    elif yotsuba_visitada_cap2 and yotsuba_rama_cap2 == "fria":

        show yotsuba c2_sonriendo at pj_habla(0.5)
        with dissolve

        yotsuba "¡Buenas tardes, tutor! ¡Hoy no toca tarea, eh!"

        mc "Hoy no."

        show yotsuba c2_saludando at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "¡Menos mal! ¡Ya la tenía hecha, por si acaso!"

        mc_pensamiento "Cinco cumpleaños en la misma casa, y para ella yo seguía en horario de trabajo."

        scene bg_departamento_cumple
        with dissolve

    elif yotsuba_visitada_cap2:

        ## Tibia: otro «casi» que se corta.

        show yotsuba c2_radiante at pj_habla(0.70)
        with dissolve

        yotsuba "¡Mira! ¡Este lo inflé pensando en ti! ¡Es el más grande de todos!"

        play sound audio.sfx_globo volume 1.2
        narrador "Lo abrazó para enseñármelo mejor. El globo explotó."

        show yotsuba c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "...Era muy grande."

        show yotsuba c2_neutral at pj_calla(0.70)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "¡Van cinco, Yotsuba!"

        show nino c2_neutral at pj_calla(0.30)
        show yotsuba c2_sonrojada at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Cuatro! ¡El de ayer no cuenta!"

        narrador "Me puso en la mano lo que quedaba: un trocito verde y la cuerda."

        show yotsuba c2_sonriendo at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "Toma. Sigue siendo tuyo."

        scene bg_departamento_cumple
        with dissolve

    else:

        ## Sin cita: con Raiha.

        show yotsuba c2_radiante at pj_habla(0.70)
        with dissolve

        narrador "Yotsuba y Raiha se saludaron con tres palmadas, dos vueltas y un choque de cadera."

        mc "¿Cuándo ensayaron eso?"

        show yotsuba c2_radiante at pj_calla(0.70)
        show raiha emocionada at pj_habla(0.25)
        with disolucion_lenta

        raiha "¡Nunca!"

        show raiha emocionada at pj_calla(0.25)
        show yotsuba c2_radiante at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Nos salió solo!"

        narrador "Lo repitieron para mí. Esta vez chocaron de frente."

        show yotsuba c2_radiante at pj_calla(0.70)
        show raiha preocupada at pj_habla(0.25)
        with disolucion_lenta

        raiha "...Ahora sí hay que ensayarlo."

        scene bg_departamento_cumple
        with dissolve

    if nino_visitada_cap2 and nino_rama_cap2 == "calida":

        show nino c2_neutral at pj_habla(0.50)
        with dissolve

        narrador "Nino me revisó de arriba abajo. Se detuvo en el cuello de la camisa."

        nino "Ven aquí."

        narrador "Me agarró delante de todas y me lo arregló en dos tirones."

        nino "Te lo avisé. La única buena se lleva bien."

        show nino c2_neutral at pj_calla(0.70)
        with mover

        show raiha emocionada at pj_habla(0.25)
        with dissolve

        raiha "¡Así que fuiste tú!"

        show raiha emocionada at pj_calla(0.25)
        show nino c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        nino "¿Fui yo qué?"

        show nino c2_neutral at pj_calla(0.70)
        show raiha emocionada at pj_habla(0.25)
        with disolucion_lenta

        raiha "¡La del otro día! ¡Volvió con el cuello perfecto y me juró que no había sido nadie!"

        narrador "Nino no me soltó la camisa."

        show raiha emocionada at pj_calla(0.25)
        show nino c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        nino "¿Nadie?"

        mc "Era una forma de hablar."

        narrador "Miró a sus hermanas. Ya la estaban mirando todas. Y le dio igual."

        show nino c2_arreglandose at pj_habla(0.70)
        with disolucion_lenta

        nino "Pues hoy sí fue alguien. Y que lo vean."

        hide raiha
        with dissolve

        narrador "Raiha se fue corriendo a contárselo a Yotsuba. Nino se acercó un poco más y bajó la voz."

        show nino c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        nino "Este cuello no se dobla así de mal sin querer."

        mc "Lo intenté tres veces."

        show nino c2_sonrojada at pj_habla(0.70)
        with disolucion_lenta

        nino "Tonto. Con una bastaba. Te lo iba a arreglar igual."

        narrador "El cuello ya estaba perfecto. Ella siguió arreglándolo un buen rato."

        scene bg_departamento_cumple
        with dissolve

    elif nino_visitada_cap2 and nino_rama_cap2 == "fria":

        show nino c2_neutral at pj_habla(0.5)
        with dissolve

        nino "Gracias por venir. Las pantuflas de visita están ahí."

        narrador "Me las señaló con toda educación. Eran azules y tenían la etiqueta puesta."

        mc "¿Y no me vas a insultar?"

        nino "¿Por qué? Eres una visita."

        mc_pensamiento "Nunca pensé que iba a extrañar que me llamara idiota."

        scene bg_departamento_cumple
        with dissolve

    elif nino_visitada_cap2:

        ## Tibia: las bolsas de la calle comercial.

        show nino c2_neutral at pj_habla(0.5)
        with dissolve

        nino "Ponte derecho. Hoy no llevas cinco bolsas mías encima."

        mc "Es la costumbre. Todavía me duelen los brazos."

        nino "Eso no fue ayer."

        mc "Eran muchas bolsas."

        show nino c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        nino "...Las llevaste bien. No se rompió ni un huevo."

        mc_pensamiento "Viniendo de Nino, eso era una medalla."

        scene bg_departamento_cumple
        with dissolve

    else:

        ## Sin cita.

        show nino c2_neutral at pj_habla(0.30)
        with dissolve

        nino "¿Te lavaste las manos?"

        mc "Acabo de llegar."

        nino "O sea que no. Al fondo, a la izquierda."

        show nino c2_neutral at pj_calla(0.30)
        show itsuki c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        itsuki "A mí ya me mandó tres veces."

        show itsuki c2_neutral at pj_calla(0.70)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "Porque metiste el dedo en la ensalada tres veces."

        show nino c2_neutral at pj_calla(0.30)
        show itsuki c2_orgullosa at pj_habla(0.70)
        with disolucion_lenta

        itsuki "Había que comprobar la sal."

        scene bg_departamento_cumple
        with dissolve

    ## --- La bolsa de arroz: hablan las cinco --------------------------------------------

    show raiha hablando at pj_calla(0.10)
    show yotsuba c2_neutral at pj_calla(0.75)
    show ichika c2_neutral at pj_calla(0.30)
    show nino c2_neutral at pj_calla(0.45)
    show miku c2_neutral at pj_calla(0.60)
    show itsuki c2_neutral at pj_calla(0.90)
    with dissolve

    narrador "Intenté esconder la bolsa detrás de mí. Era una bolsa de 20 kilos. No cabía."

    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "¿Qué traes ahí?"

    show itsuki c2_neutral at pj_calla(0.90)
    show raiha preocupada at pj_habla(0.10)
    with disolucion_lenta

    raiha "¡Arroz!"

    narrador "La bolsa le daba la razón. El papel de campanitas que asomaba por arriba, no tanto."

    show raiha preocupada at pj_calla(0.10)
    show itsuki c2_sonriendo at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Me parece un regalo muy sensato."

    show itsuki c2_sonriendo at pj_calla(0.90)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "¿Veinte kilos? ¿Y los trajiste a pie?"

    mc "Es un arroz muy ligero."

    play sound audio.sfx_llavero volume 0.6
    narrador "Se me movió la bolsa. Algo tintineó dentro."

    show nino c2_neutral at pj_calla(0.45)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "El arroz no tintinea."

    show miku c2_neutral at pj_calla(0.60)
    show yotsuba c2_sonrojada at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡Este sí! ¡Es... es de los que tintinean!"

    narrador "Yotsuba miraba al techo con todas sus fuerzas. Era la peor cómplice del mundo."

    show yotsuba c2_sonrojada at pj_calla(0.75)
    show ichika c2_guino at pj_habla(0.30)
    with disolucion_lenta

    ichika "Ya la oyeron. Es arroz. Y el arroz se abre después de comer."

    show ichika c2_guino at pj_calla(0.30)
    show raiha emocionada at pj_habla(0.10)
    with disolucion_lenta

    raiha "¡Eso! ¡Después!"

    narrador "Dejé la bolsa junto al sofá. Las cinco la siguieron con la mirada hasta el final."

    show raiha emocionada at pj_calla(0.10)
    show nino c2_sonriendo at pj_habla(0.45)
    with disolucion_lenta

    nino "A la mesa. Todos."

    jump cap2_cumple_m2


################################################################################
##  MOV. 2 · SIETE PERSONAS, SEIS SILLAS
################################################################################

label cap2_cumple_m2:

    scene bg_departamento_cumple
    with dissolve

    narrador "La mesa estaba junto a la escalera. Nino la había llenado hasta los bordes."

    show raiha hablando at pj_calla(0.10)
    show yotsuba c2_sonriendo at pj_calla(0.75)
    show ichika c2_sonriendo at pj_calla(0.30)
    show nino c2_neutral at pj_calla(0.45)
    show miku c2_neutral at pj_calla(0.60)
    show itsuki c2_radiante at pj_calla(0.90)
    with dissolve

    show itsuki c2_radiante at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Sándwiches, ensalada de papa, pinchos de carne y huevos rellenos. Está todo."

    show itsuki c2_radiante at pj_calla(0.90)
    show ichika c2_sonriendo at pj_habla(0.30)
    with disolucion_lenta

    ichika "Itsuki, no hace falta que saludes a la comida."

    show ichika c2_sonriendo at pj_calla(0.30)
    show itsuki c2_orgullosa at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Es una cuestión de educación."

    show itsuki c2_orgullosa at pj_calla(0.90)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "Todo no. Iba a haber más huevos. Me desaparecieron del refrigerador."

    show nino c2_neutral at pj_calla(0.45)
    show miku c2_escondida at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Yo no sé nada de huevos."

    show miku c2_escondida at pj_calla(0.60)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "Nadie te preguntó, Miku."

    narrador "Nino miró a Miku. Miku miró por la ventana. No se resolvió nada."

    show nino c2_neutral at pj_calla(0.45)
    show raiha hablando at pj_habla(0.10)
    with disolucion_lenta

    raiha "¿Y las hamburguesas?"

    show raiha hablando at pj_calla(0.10)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "Esto es la merienda. Las hamburguesas son para la cena."

    show nino c2_neutral at pj_calla(0.45)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "¿Perdón?"

    show itsuki c2_neutral at pj_calla(0.90)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "Se hacen al momento. Lo mejor de la noche se hace esperar."

    show nino c2_neutral at pj_calla(0.45)
    show raiha emocionada at pj_habla(0.10)
    with disolucion_lenta

    raiha "¡La invitación promete hamburguesas! ¡Aquí la tengo!"

    show raiha emocionada at pj_calla(0.10)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Exacto. Hay un documento."

    show itsuki c2_neutral at pj_calla(0.90)
    show ichika c2_guino at pj_habla(0.30)
    with disolucion_lenta

    ichika "Respira, Itsuki. Solo faltan cuatro horas."

    show ichika c2_guino at pj_calla(0.30)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "¿¡Cuatro horas!?"

    show itsuki c2_neutral at pj_calla(0.90)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Hubo batallas más cortas."

    if nino_visitada_cap2 and nino_rama_cap2 == "calida":

        show miku c2_neutral at pj_calla(0.60)
        show nino c2_neutral at pj_habla(0.45)
        with disolucion_lenta

        nino "Y nadie toca la primera. La primera ya tiene dueño."

        show nino c2_neutral at pj_calla(0.45)
        show itsuki c2_sonriendo at pj_habla(0.90)
        with disolucion_lenta

        itsuki "¿Yo?"

        show itsuki c2_sonriendo at pj_calla(0.90)
        show nino c2_sonrojada at pj_habla(0.45)
        with disolucion_lenta

        nino "No."

        narrador "No me miró. Pero se había puesto roja."

    elif nino_visitada_cap2 and nino_rama_cap2 == "tibia":

        show miku c2_neutral at pj_calla(0.60)
        show nino c2_neutral at pj_habla(0.45)
        with disolucion_lenta

        nino "¿Y tú? ¿Comiste antes de venir?"

        mc "Nada. Como me pediste."

        show nino c2_sonriendo at pj_habla(0.45)
        with disolucion_lenta

        nino "Bien. Pues guarda espacio para la cena."

    scene bg_departamento_cumple
    with dissolve

    ## --- Siete personas, seis sillas ---------------------------------------------------

    show yotsuba c2_radiante at pj_habla(0.70)
    show ichika c2_sonriendo at pj_calla(0.10)
    show nino c2_neutral at pj_calla(0.30)
    show miku c2_neutral at pj_calla(0.50)
    show itsuki c2_neutral at pj_calla(0.90)
    with dissolve

    play music cena fadeout 1.5 fadein 1.5
    yotsuba "¡A sentarse! ¡Una, dos, tres, cuatro, cinco y seis!"

    narrador "Se quedó con el dedo en el aire. Volvió a contar las sillas. Después, a nosotros."

    show yotsuba c2_neutral at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "...Somos siete."

    show yotsuba c2_neutral at pj_calla(0.70)
    show nino c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    nino "¿No las contaste?"

    show nino c2_neutral at pj_calla(0.30)
    show yotsuba c2_neutral at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡Conté los globos! ¡Conté los vasos! ¡Conté las servilletas!"

    show yotsuba c2_neutral at pj_calla(0.70)
    show itsuki c2_orgullosa at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Yo conté los platos. Dos veces."

    show itsuki c2_orgullosa at pj_calla(0.90)
    show nino c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    nino "Eso no era contar. Era elegir."

    show nino c2_neutral at pj_calla(0.30)
    show miku c2_neutral at pj_habla(0.50)
    with disolucion_lenta

    miku_c2 "Te faltó contarnos a nosotros."

    mc_pensamiento "Esta chica cuenta los escalones de los parques. Y se le pasaron las sillas."

    show miku c2_neutral at pj_calla(0.50)
    show ichika c2_sonriendo at pj_habla(0.10)
    with disolucion_lenta

    ichika "En la cocina hay un banquito."

    show ichika c2_sonriendo at pj_calla(0.10)
    show nino c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    nino "Es bajísimo. Lo uso para llegar al estante de arriba."

    mc "Yo me quedo con el banquito."

    if clima_cap2 == "invitado":

        ## La tarjeta: cobra el asiento del prólogo. En «invitado» Itsuki nunca es fría.

        narrador "Di un paso hacia la cocina. Itsuki se me puso delante."

        show nino c2_neutral at pj_calla(0.30)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "No. Tú ya tienes sitio."

        scene bg_departamento_cumple
        with dissolve

        narrador "Me señaló la silla del medio. Encima del plato había una tarjeta doblada."

        narrador "La letra era de Itsuki, perfecta como siempre. Era mi nombre."

        show itsuki c2_neutral at pj_habla(0.5)
        with dissolve

        if itsuki_visitada_cap2 and itsuki_rama_cap2 == "calida":

            itsuki "Me pediste perdón por aquel asiento. Porque no tenía tu nombre."

        else:

            itsuki "El primer día me pediste que me levantara de tu asiento. ¿Te acuerdas?"

            mc "Sí. No tenía mi nombre."

        show itsuki c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Este sí lo tiene."

        narrador "Por una vez, ni Yotsuba gritó."

        show itsuki c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Dale la vuelta. Por detrás es de todas."

        scene bg_departamento_cumple
        with dissolve

        show yotsuba c2_sonriendo at pj_calla(0.70)
        show ichika c2_sonriendo at pj_calla(0.10)
        show nino c2_neutral at pj_calla(0.30)
        show miku c2_sonriendo at pj_calla(0.50)
        show itsuki c2_sonriendo at pj_calla(0.90)
        with dissolve

        narrador "Detrás había cuatro dibujos apretados y cuatro letras distintas."

        show yotsuba c2_radiante at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡El sol es mío! ¡Lo pinté verde porque se me acabó el amarillo!"

        show yotsuba c2_radiante at pj_calla(0.70)
        show miku c2_sonriendo at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "El casco es mío. Protege."

        show miku c2_sonriendo at pj_calla(0.50)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "Yo escribí «no manches el mantel». Es una regla que debes obedecer."

        show nino c2_neutral at pj_calla(0.30)
        show ichika c2_guino at pj_habla(0.10)
        with disolucion_lenta

        ichika "Y el mío lo tienes que adivinar."

        narrador "Quedaba un beso de lápiz labial. No era muy difícil."

        show ichika c2_guino at pj_calla(0.10)
        with disolucion_lenta

        mc_pensamiento "Llevaba dos meses entrando en esta casa a trabajar."

        mc_pensamiento "Hoy, por primera vez, me habían guardado un sitio."

        mc "...Gracias."

        narrador "Me salió muy bajito. Las cinco lo oyeron igual."

        show ichika c2_guino at pj_habla(0.10)
        with disolucion_lenta

        ichika "Bueno. ¿Y quién se queda con el banquito?"

        show ichika c2_guino at pj_calla(0.10)
        show yotsuba c2_radiante at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Piedra, papel o tijera!"

        narrador "Las cinco sacaron tijera. Otra vez. Las cinco, piedra. Otra vez. Las cinco, papel."

        show ichika c2_guino at pj_calla(0.30)
        show nino c2_neutral at pj_calla(0.45)
        show miku c2_sonriendo at pj_calla(0.60)
        show yotsuba c2_radiante at pj_calla(0.75)
        show itsuki c2_sonriendo at pj_calla(0.90)
        with mover

        show raiha preocupada at pj_habla(0.10)
        with dissolve

        raiha "¿Cómo hacen eso?"

        show raiha preocupada at pj_calla(0.10)
        show miku c2_neutral at pj_habla(0.60)
        with disolucion_lenta

        miku_c2 "No lo sabemos. Nunca ha ganado nadie."

        narrador "Empataron nueve veces. A la décima, Nino se cansó y fue a buscarlo."

        show miku c2_neutral at pj_calla(0.60)
        show nino c2_neutral at pj_habla(0.45)
        with disolucion_lenta

        nino "Se acabó. El banquito es mío. De todas formas voy a estar yendo a la cocina."

        show nino c2_neutral at pj_calla(0.45)
        show miku c2_neutral at pj_habla(0.60)
        with disolucion_lenta

        miku_c2 "Siempre haces lo mismo."

        show miku c2_neutral at pj_calla(0.60)
        show nino c2_neutral at pj_habla(0.45)
        with disolucion_lenta

        nino "Y siempre funciona. Siéntense."

        show nino c2_neutral at pj_calla(0.45)
        with disolucion_lenta

    else:

        ## «Amigo»: el borde lo elige él, y nadie lo deja sin plato.

        show nino c2_neutral at pj_calla(0.30)
        show yotsuba c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡No! ¡Yo me siento en el suelo! ¡La culpa es mía!"

        show yotsuba c2_neutral at pj_calla(0.70)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Yo puedo quedarme de pie. Los estandartes no se sientan."

        show miku c2_neutral at pj_calla(0.50)
        show ichika c2_guino at pj_habla(0.10)
        with disolucion_lenta

        ichika "Yo puedo echarme en el sofá. Me sacrifico."

        show ichika c2_guino at pj_calla(0.10)
        show itsuki c2_sonrojada at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Yo no me ofrezco. Estoy delante de los huevos."

        show itsuki c2_sonrojada at pj_calla(0.90)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "En mi mesa nadie come ni en el suelo ni de pie. Ni acostada, Ichika."

        mc "Es su cumpleaños. El banquito es mío y no se discute."

        narrador "Lo puse en la punta de la mesa y me senté. El plato me llegaba a la barbilla."

        ## --- CG [NUEVO] · cg_cumple_banquito (solo «amigo»): sostiene 12 líneas ---
        ## Plano POV muy bajo, desde el banquito: el borde de la mesa y un plato a la altura de los ojos.
        ## Las cinco lo miran desde arriba aguantándose la risa. Raiha, fuera de cuadro. Mientras no exista, la escena va con sprites, tal como está.

        scene bg_departamento_cumple
        with dissolve

        show raiha hablando at pj_calla(0.10)
        show yotsuba c2_neutral at pj_calla(0.75)
        show ichika c2_sonriendo at pj_calla(0.30)
        show nino c2_neutral at pj_calla(0.45)
        show miku c2_sonriendo at pj_calla(0.60)
        show itsuki c2_neutral at pj_calla(0.90)
        with dissolve

        narrador "Nadie habló durante un segundo. Se estaban aguantando la risa las seis."

        show ichika c2_sonriendo at pj_habla(0.30)
        with disolucion_lenta

        ichika "Te ves muy tierno."

        show ichika c2_sonriendo at pj_calla(0.30)
        show nino c2_sonriendo at pj_habla(0.45)
        with disolucion_lenta

        nino "Pareces el hermano pequeño de Raiha."

        show nino c2_sonriendo at pj_calla(0.45)
        show raiha regano at pj_habla(0.10)
        with disolucion_lenta

        raiha "¡Siéntate derecho, hermanito!"

        show raiha regano at pj_calla(0.10)
        show yotsuba c2_neutral at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¿Llegas a la comida?"

        mc "Llego a olerla."

        narrador "Itsuki me llenó el plato. Miku me acercó un vaso. Yotsuba me puso tres servilletas."

        show yotsuba c2_neutral at pj_calla(0.75)
        with disolucion_lenta

        narrador "Ichika me pasó su cojín. Nino me cambió el tenedor por uno más largo."

        mc "No hacía falta."

        show miku c2_sonriendo at pj_habla(0.60)
        with disolucion_lenta

        miku_c2 "Come. Desde ahí abajo no puedes protestar."

        mc_pensamiento "Yo elegí la punta. Es el peor sitio para comer."

        mc_pensamiento "Pero es el único desde donde se las ve a las cinco a la vez."

        ## --- Fin del CG · cg_cumple_banquito (solo «amigo») ---

    if escondite_cap2 == "mesa" or escondite_cap2 == "cojines":

        ## Cobra «¡Mañana te guardo sitio a mi lado!» (víspera).

        show miku c2_sonriendo at pj_calla(0.60)
        show yotsuba c2_radiante at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡Raiha! ¡Aquí! ¡Te guardé sitio a mi lado, como te prometí!"

    else:

        show miku c2_sonriendo at pj_calla(0.60)
        show yotsuba c2_radiante at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡Raiha! ¡Tú aquí, a mi lado!"

    ## «Cinco deseos», al sentarse; acaba en negro.
    call cortinilla_cap2_cumple from _call_cortinilla_cap2_cumple

    ## La tarjeta para la música; si no sale (saltando, al volver atrás), sigue la que hay.
    play music cumpleanos if_changed fadein 1.0

    ## --- CG · la mesa [NUEVO] -------------------------------------------------------------

    scene cg_cumple_mesa
    with dissolve

    narrador "Las cinco juntaron las manos. Nadie había avisado."

    yotsuba "¡Buen provecho!"

    narrador "Lo gritaron las cinco. Sonó una sola voz, solo que muy fuerte."

    raiha "...Qué miedo."

    ichika "Te acostumbras. Más o menos en un mes."

    narrador "Durante un rato solo se oyeron platos. Y a Itsuki, muy feliz, hablándole a un pincho."

    narrador "Hasta que en la fuente quedó un solo huevo relleno. Cinco manos fueron hacia él."

    itsuki "Yo lo vi primero."

    nino "Yo lo cociné."

    ichika "Yo soy la mayor."

    miku_c2 "Por unos minutos."

    ichika "Que hoy valen mucho."

    yotsuba "¡Podemos partirlo en cinco!"

    miku_c2 "¿Un huevo? ¿En cinco?"

    narrador "Se pusieron a medirlo. Itsuki pidió una regla. Y en medio de todo, Raiha estiró el brazo."

    raiha "Estaba muy rico."

    narrador "Cinco caras iguales miraron la fuente vacía."

    yotsuba "¡Es que es una invitada especial!"

    nino "Se lo ganó. Así se come en esta casa."

    narrador "Se rió una. Después, las otras cuatro. Después, yo."

    ichika "El año pasado comimos solas las cinco. ¿Se acuerdan?"

    miku_c2 "Sobraba una silla."

    nino "Y sobró comida."

    itsuki "Eso no lo recuerdo así."

    yotsuba "¡Pues este año falta una! ¡Falta una silla!"

    narrador "Estaba tan contenta que se le había olvidado que era culpa suya."

    mc_pensamiento "Faltaba una silla por culpa mía y de Raiha. Nunca me había alegrado tanto de estorbar."

    ## --- La caja del pañuelo: Itsuki la huele -------------------------------------------------

    scene bg_departamento_cumple
    with dissolve

    show raiha hablando at pj_calla(0.10)
    show yotsuba c2_sonriendo at pj_calla(0.75)
    show ichika c2_sonriendo at pj_calla(0.30)
    show nino c2_sonriendo at pj_calla(0.45)
    show miku c2_neutral at pj_calla(0.60)
    show itsuki c2_neutral at pj_calla(0.90)
    with dissolve

    if ichika_beat_cap2 == "fria":

        ## Beat frío: Ichika no se sienta (CAP2_DEFINICION §9).
        narrador "Ichika volvió de la cocina con más servilletas. Era su cuarto viaje."

        show miku c2_neutral at pj_habla(0.60)
        with disolucion_lenta

        miku_c2 "Tu plato sigue lleno."

        show miku c2_neutral at pj_calla(0.60)
        show ichika c2_guino at pj_habla(0.30)
        with disolucion_lenta

        ichika "Es que lo estoy guardando para el final."

        show ichika c2_guino at pj_calla(0.30)
        with disolucion_lenta

        mc_pensamiento "El final de la merienda era justo ese."

    narrador "Itsuki dejó de masticar. Giró la cabeza muy despacio, hasta la caja que Raiha tenía encima."

    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Raiha. Esa caja."

    show itsuki c2_neutral at pj_calla(0.90)
    show raiha preocupada at pj_habla(0.10)
    with disolucion_lenta

    raiha "¿Qué caja?"

    show raiha preocupada at pj_calla(0.10)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Bolitas de arroz. Salmón, jengibre y un poco de sésamo. Hechas sobre las 5:30."

    show itsuki c2_neutral at pj_calla(0.90)
    show raiha preocupada at pj_habla(0.10)
    with disolucion_lenta

    raiha "¡Es el almuerzo de mi hermano!"

    narrador "La nota seguía encima, bien grande: «NO ES PARA TI»."

    show raiha preocupada at pj_calla(0.10)
    show itsuki c2_sonriendo at pj_habla(0.90)
    with disolucion_lenta

    itsuki "La nota no opina lo mismo."

    show itsuki c2_sonriendo at pj_calla(0.90)
    show ichika c2_sonriendo at pj_habla(0.30)
    with disolucion_lenta

    ichika "Itsuki, tienes seis platos delante."

    show ichika c2_sonriendo at pj_calla(0.30)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Uno es el tuyo. Te lo estoy cuidando."

    if ichika_beat_cap2 != "fria":

        show itsuki c2_neutral at pj_calla(0.90)
        show ichika c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        ichika "Está vacío."

        show ichika c2_neutral at pj_calla(0.30)
        show itsuki c2_orgullosa at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Lo cuidé muy bien."

    show itsuki c2_neutral at pj_calla(0.90)
    show raiha regano at pj_habla(0.10)
    with disolucion_lenta

    raiha "¡Se abre después! ¡Cuando se abra el arroz!"

    narrador "Los ojos de Itsuki fueron de la bolsa a la caja. Nunca la había visto sufrir tanto con algo cerrado."

    show raiha regano at pj_calla(0.10)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Dámela a mí, Raiha. Yo la protejo."

    narrador "Miku se puso la caja en las piernas y no la soltó. Itsuki entendió que había perdido."

    show miku c2_neutral at pj_calla(0.60)
    show yotsuba c2_radiante at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡Ah! ¡Esperen, esperen! ¡Casi se me olvida lo más importante!"

    play sound audio.sfx_correr volume 1.5
    narrador "Yotsuba se levantó de un salto y subió la escalera de dos en dos, contando en voz alta."

    hide yotsuba
    with dissolve

    show ichika c2_guino at pj_habla(0.30)
    with disolucion_lenta

    ichika "Creo que ya sé qué fue a buscar."

    show ichika c2_guino at pj_calla(0.30)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Yo también."

    narrador "Nino dejó el tenedor en la mesa."

    show miku c2_neutral at pj_calla(0.60)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "No. Eso no."

    jump cap2_cumple_m3


################################################################################
##  MOV. 3 · EL ÁLBUM
################################################################################

label cap2_cumple_m3:

    scene bg_departamento_cumple
    with dissolve

    show ichika c2_sonriendo at pj_calla(0.10)
    show nino c2_neutral at pj_calla(0.30)
    show miku c2_neutral at pj_calla(0.50)
    show itsuki c2_neutral at pj_calla(0.90)
    with dissolve

    narrador "Yotsuba bajó con un libro enorme abrazado al pecho. Tenía pegatinas hasta en el lomo."

    show yotsuba c2_radiante at pj_habla(0.70)
    with dissolve

    yotsuba "¡El álbum de los cumpleaños!"

    show yotsuba c2_radiante at pj_calla(0.70)
    show nino c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    nino "Quedamos en que eso no salía de tu cuarto."

    show nino c2_neutral at pj_calla(0.30)
    show yotsuba c2_radiante at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡Lo votamos! ¡Fueron cuatro contra una!"

    show yotsuba c2_radiante at pj_calla(0.70)
    show ichika c2_guino at pj_habla(0.10)
    with disolucion_lenta

    ichika "Cinco contra una. Yo voté dos veces."

    show ichika c2_guino at pj_calla(0.10)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Eso no es legal."

    show itsuki c2_neutral at pj_calla(0.90)
    show miku c2_neutral at pj_habla(0.50)
    with disolucion_lenta

    miku_c2 "Nadie se quejó."

    show miku c2_neutral at pj_calla(0.50)
    show nino c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    nino "¡Me quejé yo!"

    narrador "Apartaron los platos para abrirlo. Itsuki se quedó con el suyo en la mano, por si acaso."

    ## El álbum tapa la sala: sin sprites hasta cerrarlo. Las expresiones las lleva la voz.

    call album_cumple_abrir from _call_album_cumple_abrir

    ## --- Ichika ---

    $ album_cumple_foto(1)

    yotsuba "¡Aquí está Ichika pidiendo su deseo! ¡Miren qué concentrada!"

    miku_c2 "Estaba bien dormida."

    ichika "Estaba concentrada con los ojos cerrados."

    nino "Te caíste de cara en el pastel."

    itsuki "Era de fresa. Solo se salvó la mitad."

    narrador "Habían pasado años. Itsuki todavía no lo superaba."

    mc "¿Y se cumplió el deseo?"

    ichika "Pedí dormir más. Se cumplió ahí mismo."

    raiha "¿Y no te despertaste?"

    ichika "Es la almohada más rica que he tenido."

    ## --- Miku ---

    $ album_cumple_foto(2)

    raiha "¿Y este robot quién es?"

    miku_c2 "No es un robot. Es un samurái."

    nino "Es mi papel de aluminio. El rollo entero."

    miku_c2 "Con medio rollo no se protege a nadie."

    ichika "No se podía sentar. Cenó de pie."

    miku_c2 "Y nadie me quitó mi trozo de pastel. Funcionó."

    ## --- Itsuki ---

    $ album_cumple_foto(3)

    narrador "En la siguiente foto había un plato de fresas. Una mano entraba por la esquina."

    raiha "Aquí dice «Fresas (antes)». ¿Y la foto de después?"

    ichika "No dio tiempo."

    raiha "¿Y esta mano de quién es?"

    raiha "¡Está aquí otra vez! ¡Y aquí! ¡Sale en todas!"

    itsuki "Puede ser de cualquiera. Las cinco tenemos la misma mano."

    yotsuba "¡Es verdad! ¡A ver, todas! ¡Las manos en la mesa!"

    narrador "Pusieron las cinco manos junto a la foto. Eran idénticas. Hasta las uñas."

    mc "Solo una tiene mayonesa."

    itsuki "...Eso no prueba nada."

    ## --- Nino · texto aprobado (CAP2_DEFINICION §9). El motivo se cuenta en G12, no aquí. ---

    ## La música baja con la foto de Nino y sigue hasta que Miku cierra el álbum.
    play music hogar fadeout 1.5 fadein 1.5 volume 0.6

    $ album_cumple_foto(4)

    yotsuba "¡Y esta! ¡Esta es del año pasado!"

    nino "Esa no. Sáltatela."

    narrador "Eran las cinco alrededor de un pastel. Reconocí a cuatro."

    if nino_visitada_cap2:

        ## Con la cita jugada, él ya oyó al verdulero: sabe que lo llevaba más largo, no cuánto.

        mc "¿Esta es Nino? El verdulero tenía razón. Llevabas el pelo largo."

        narrador "Cuatro cabezas giraron hacia la misma."

        nino "...Ese señor habla demasiado."

        mc "Me imaginaba por los hombros. No hasta la cintura."

        mc "¿Y te lo cortaste tú sola?"

        nino "No. Se me encogió."

    else:

        mc "¿Y esta quién es? La del pelo hasta la cintura."

        narrador "Cuatro cabezas giraron hacia la misma."

        nino "...Soy yo."

        mc "¿Te lo cortaste?"

        nino "No. Se me encogió."

    ichika "Salió así del baño y nadie se atrevió a decir nada en toda la cena."

    itsuki "Yo dije que te quedaba bien."

    nino "Mentira. Dijiste: «Por fin vas a tardar menos en el baño»."

    itsuki "Era un cumplido."

    miku_c2 "Yo te pasé la sal y no miré."

    yotsuba "¡Yo sí miré! ¡Se me cayó la sopa!"

    if nino_visitada_cap2 and nino_rama_cap2 == "calida":

        mc "Con el pelo corto se te ve mejor la cara."

        narrador "Nino quiso contestarme. Se arrepintió y se tocó un lazo."

        nino "...Pues mírala menos."

    else:

        mc "Corto también te queda bien."

        nino "Ya lo sé."

    raiha "¿Y por qué te lo cortaste, si era tan bonito?"

    nino "Pesaba."

    narrador "Contestó demasiado rápido. A sus hermanas se les cortó la risa. A las cuatro."

    narrador "Nino señaló la foto de al lado."

    $ album_cumple_foto(5)

    ## --- Yotsuba ---

    miku_c2 "Ahora la de Yotsuba."

    mc "Aquí solo hay cuatro. Cuatro y una mancha verde."

    yotsuba "¡Esa soy yo!"

    ichika "Puso el temporizador en diez segundos y salió corriendo hacia nosotras."

    yotsuba "¡Y llegué en nueve! ¡Pero me tropecé con la alfombra!"

    itsuki "La repetimos seis veces."

    miku_c2 "Y en las seis sale la mancha."

    mc_pensamiento "Les hacía falta un fotógrafo. Yo conozco a uno. Trabaja bien y habla demasiado."

    ## --- El hueco vacío: sin CG, por código ---

    $ album_cumple_hueco()

    narrador "Quedaba un solo hueco. Estaba vacío, con las esquinas para la foto ya pegadas."

    raiha "¿Y en este hueco quién sale?"

    yotsuba "Ahí va la foto de hoy."

    $ album_cumple_nombres()

    narrador "Debajo del hueco ya estaban escritos los nombres. Raiha los fue contando con el dedo."

    raiha "¡Siete! ¡Salgo yo! ¡Y mi hermano!"

    yotsuba "Los escribí hace un mes. Así no se me olvida nadie."

    itsuki "Escribiste siete nombres. Y hoy pusiste seis sillas."

    yotsuba "¡Los nombres no se sientan!"

    ichika "O sea que hoy nadie se escapa de la foto."

    nino "Y sin manchas."

    miku_c2 "Y sin manos."

    itsuki "...Haré lo que pueda."

    narrador "Busqué mi nombre. Estaba en el medio, rodeado por los de ellas."

    mc_pensamiento "En mi casa hay cientos de fotos, y casi todas son de bodas de desconocidos."

    mc_pensamiento "En esta iba a salir yo. Me la quedé mirando, aunque todavía no había nada que mirar."

    narrador "Miku cerró el álbum con cuidado y se levantó."

    call album_cumple_cerrar from _call_album_cumple_cerrar

    show ichika c2_neutral at pj_calla(0.10)
    show nino c2_neutral at pj_calla(0.30)
    show miku c2_neutral at pj_habla(0.50)
    show yotsuba c2_sonriendo at pj_calla(0.70)
    show itsuki c2_neutral at pj_calla(0.90)
    with dissolve

    play music cumpleanos fadeout 1.5 fadein 1.5

    miku_c2 "Ahora vuelvo."

    narrador "Subió la escalera muy derecha, sin mirar a nadie."

    hide miku
    with dissolve

    show ichika c2_neutral at pj_habla(0.10)
    with disolucion_lenta

    ichika "Eso fue raro."

    show ichika c2_neutral at pj_calla(0.10)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Va a su cuarto. Ahí solo hay libros."

    narrador "Nino se tapó los ojos con una mano."

    show itsuki c2_neutral at pj_calla(0.90)
    show nino c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    nino "No quiero saber nada."

    jump cap2_cumple_m4


################################################################################
##  MOV. 4 · EL PASTEL
################################################################################

label cap2_cumple_m4:

    ## Viene de Mov. 3 con cuatro en pantalla: Miku subió a su cuarto.

    narrador "Miku volvió con una bandeja tapada con un paño. Bajó la escalera como si llevara una reliquia."

    show miku c2_neutral at pj_calla(0.50)
    with dissolve

    show nino c2_neutral at pj_calla(0.30)
    show yotsuba c2_radiante at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡El pastel! ¡El que compró Miku!"

    narrador "Miku fue a aclararlo. Me buscó con los ojos y se lo calló."

    show yotsuba c2_radiante at pj_calla(0.70)
    show ichika c2_sonriendo at pj_habla(0.10)
    with disolucion_lenta

    ichika "¿Y qué hacía en tu cuarto?"

    show ichika c2_sonriendo at pj_calla(0.10)
    show miku c2_neutral at pj_habla(0.50)
    with disolucion_lenta

    miku_c2 "Reposar."

    show miku c2_neutral at pj_calla(0.50)
    show ichika c2_sonriendo at pj_habla(0.10)
    with disolucion_lenta

    ichika "Qué envidia me da ese pastel."

    show ichika c2_sonriendo at pj_calla(0.10)
    show nino c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    nino "En mi cocina hay un refrigerador enorme."

    show nino c2_neutral at pj_calla(0.30)
    show miku c2_neutral at pj_habla(0.50)
    with disolucion_lenta

    miku_c2 "En tu cocina hay preguntas."

    ## --- El paño: tres pasteles distintos (miku_beat_cap2) ---

    if miku_beat_cap2 == "calida":

        narrador "Quitó el paño. Era dorado y olía muy bien. También estaba torcido, y le faltaba un lado."

        show miku c2_neutral at pj_calla(0.50)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Le faltan dos trozos."

        show itsuki c2_neutral at pj_calla(0.90)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Venía así."

        show miku c2_neutral at pj_calla(0.50)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "¿Y pagaste el pastel entero?"

        show itsuki c2_neutral at pj_calla(0.90)
        show miku c2_escondida at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Me hicieron descuento."

        mc_pensamiento "Uno de esos trozos me lo había comido yo. Me puse a mirar los globos."

    elif miku_beat_cap2 == "tibia":

        narrador "Quitó el paño. Era blanco. Blanco por arriba, por los lados y por el plato."

        show miku c2_neutral at pj_calla(0.50)
        show yotsuba c2_radiante at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Parece nieve!"

        show yotsuba c2_radiante at pj_calla(0.70)
        show miku c2_sonriendo at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Sí. Esa era la idea."

        show miku c2_sonriendo at pj_calla(0.50)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "¿Y debajo qué hay?"

        show itsuki c2_neutral at pj_calla(0.90)
        show miku c2_sonriendo at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Pastel."

        mc_pensamiento "Pastel era una palabra muy generosa. Debajo de la nieve había un incendio."

    else:

        narrador "Quitó el paño. Era dorado, recto y brillante. Parecía sacado de una vitrina."

        show miku c2_neutral at pj_calla(0.50)
        show yotsuba c2_radiante at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Es igual que el de las fotos!"

        show yotsuba c2_radiante at pj_calla(0.70)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "Los bordes están perfectos. Quien lo hizo sabe lo que hace."

        narrador "Miku dobló el paño en cuatro. Después, en ocho."

    ## --- Las velas (común). Es la única vez que soplan: G12 y G13 no las repiten. ---

    ## --- CG [NUEVO] · cg_cumple_velas: sostiene 16 líneas ---
    ## Las cinco, muy juntas e inclinadas sobre la mesa, soplan cinco velas a la vez. Primer plano de las
    ## caras con luz cálida. El pastel, tapado por las velas o desenfocado: es distinto según el beat de
    ## Miku. Sin Raiha ni él. Mientras no exista, la escena va con sprites, tal como está.

    show ichika c2_sonriendo at pj_calla(0.30)
    show nino c2_neutral at pj_calla(0.45)
    show miku c2_neutral at pj_calla(0.60)
    show yotsuba c2_radiante at pj_calla(0.75)
    show itsuki c2_neutral at pj_calla(0.90)
    with mover

    show raiha hablando at pj_habla(0.10)
    with dissolve

    raiha "¿Solo cinco velas?"

    show raiha hablando at pj_calla(0.10)
    show yotsuba c2_radiante at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡Una para cada una!"

    show yotsuba c2_radiante at pj_calla(0.75)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "Un año pusimos las velas de todas. Eran ochenta."

    show nino c2_neutral at pj_calla(0.45)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Los bomberos fueron muy amables."

    show itsuki c2_neutral at pj_calla(0.90)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "También comieron pastel."

    show miku c2_neutral at pj_calla(0.60)
    show ichika c2_sonriendo at pj_habla(0.30)
    with disolucion_lenta

    ichika "Bueno. A la de tres, y pidan un deseo."

    show ichika c2_sonriendo at pj_calla(0.30)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "Tú, con los ojos abiertos. Y lejos del pastel."

    if miku_beat_cap2 == "tibia":

        play sound audio.sfx_soplido volume 1.0
        narrador "Soplaron. Las velas se apagaron. Y el azúcar salió volando."

        narrador "La mitad cayó encima de Nino. Parecía un muñeco de nieve con lazos."

        nino "Que nadie se ría."

        show nino c2_neutral at pj_calla(0.45)
        show ichika c2_guino at pj_habla(0.30)
        with disolucion_lenta

        ichika "Tranquila. El blanco te queda precioso."

        show ichika c2_sonriendo at pj_calla(0.30)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Tienes un poco en la nariz. ¿Te lo vas a comer?"

        show itsuki c2_neutral at pj_calla(0.90)

    else:

        play sound audio.sfx_soplido volume 1.0
        narrador "Soplaron. Las velas se apagaron."

        narrador "Las servilletas de Yotsuba también. Una llegó hasta el sofá."

    show nino c2_neutral at pj_calla(0.45)
    show raiha emocionada at pj_habla(0.10)
    with disolucion_lenta

    raiha "¿Qué pidieron?"

    show raiha emocionada at pj_calla(0.10)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Si se cuenta, no se cumple."

    show itsuki c2_neutral at pj_calla(0.90)
    show raiha hablando at pj_habla(0.10)
    with disolucion_lenta

    raiha "¿Era comida?"

    show raiha hablando at pj_calla(0.10)
    show itsuki c2_sonrojada at pj_habla(0.90)
    with disolucion_lenta

    itsuki "...Si se cuenta, no se cumple."

    ## --- Fin del CG · cg_cumple_velas ---

    hide raiha
    with dissolve

    show ichika c2_sonriendo at pj_calla(0.10)
    show nino c2_neutral at pj_calla(0.30)
    show miku c2_neutral at pj_calla(0.50)
    show yotsuba c2_radiante at pj_calla(0.70)
    show itsuki c2_sonrojada at pj_calla(0.90)
    with mover

    ## --- Lo prueban ---

    if miku_beat_cap2 == "calida":

        ## CÁLIDA: torcido y bueno. Primero lo elogian y solo después lo cuenta ella.

        narrador "Nino cortó siete trozos. Miku no tocó el suyo. Nos miraba las caras, una por una."

        show yotsuba c2_radiante at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Qué suave! ¡Es como comerse una almohada!"

        show yotsuba c2_radiante at pj_calla(0.70)
        show ichika c2_radiante at pj_habla(0.10)
        with disolucion_lenta

        ichika "Una almohada que se come. Ya no necesito nada más en la vida."

        show ichika c2_radiante at pj_calla(0.10)
        show itsuki c2_radiante at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Está buenísimo. ¿Hay más?"

        narrador "Faltaba Nino. Masticó despacio, muy seria. Miku dejó de respirar."

        show itsuki c2_radiante at pj_calla(0.90)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "Los huevos están bien batidos. Y el horno, en su punto."

        show nino c2_sonriendo at pj_habla(0.30)
        with disolucion_lenta

        nino "Es mejor que los míos. ¿Dónde lo compraste?"

        narrador "Miku me buscó con la mirada. Le hice que sí con la cabeza."

        show nino c2_sonriendo at pj_calla(0.30)
        show miku c2_escondida at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "No lo compré."

        show miku c2_sonrojada at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Lo hice yo."

        narrador "Cuatro tenedores se quedaron en el aire."

        show miku c2_sonrojada at pj_calla(0.50)
        show yotsuba c2_radiante at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¿¡TÚ!?"

        show yotsuba c2_radiante at pj_calla(0.70)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "¡Mis huevos!"

        show nino c2_neutral at pj_calla(0.30)
        show miku c2_sonrojada at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Fueron once."

        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "El primero me salió malísimo. Lo probé, y todavía me acuerdo."

        show miku c2_neutral at pj_calla(0.50)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "¿Y por qué no nos avisaste antes de probarlo?"

        show itsuki c2_neutral at pj_calla(0.90)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Porque ustedes me quieren. Si estuviera malo, me dirían que está rico."

        show miku c2_sonriendo at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Y yo quería que estuviera rico de verdad."

        narrador "Nadie supo qué contestar. Nino miró su plato vacío."

        show miku c2_sonriendo at pj_calla(0.50)
        show nino c2_sonrojada at pj_habla(0.30)
        with disolucion_lenta

        nino "...Once huevos bien gastados."

        narrador "Yotsuba fue la primera en abrazarla. Después, Ichika. Después no se veía a Miku."

        show nino c2_sonrojada at pj_calla(0.30)
        show miku c2_radiante at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "No puedo respirar."

        show miku c2_radiante at pj_calla(0.50)
        show ichika c2_radiante at pj_habla(0.10)
        with disolucion_lenta

        ichika "Un poquito más. Es tu cumpleaños."

        show ichika c2_radiante at pj_calla(0.10)
        show itsuki c2_orgullosa at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Yo quiero doble. Y esta vez, con razón."

        narrador "Miku me miró por encima de cuatro cabezas. Yo se lo había avisado, palabra por palabra."

        show itsuki c2_orgullosa at pj_calla(0.90)
        show ichika c2_guino at pj_habla(0.10)
        with disolucion_lenta

        ichika "Oye, Miku. ¿Y quién se comió los dos trozos que faltaban?"

        show ichika c2_guino at pj_calla(0.10)
        show miku c2_escondida at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Uno, yo."

        show miku c2_escondida at pj_calla(0.50)
        show ichika c2_guino at pj_habla(0.10)
        with disolucion_lenta

        ichika "¿Y el otro?"

        narrador "Nino me señaló la mejilla con el tenedor."

        show ichika c2_guino at pj_calla(0.10)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "Anteayer tenías harina justo ahí."

        show nino c2_neutral at pj_calla(0.30)
        with disolucion_lenta

        narrador "Todas se giraron hacia mí. Me metí el resto del pastel en la boca de golpe."

        mc "Mmm. Qué rico."

        narrador "Miku escondió media cara en el cuello del suéter. Se le notaba igual que se reía."

    elif miku_beat_cap2 == "tibia":

        ## TIBIA: quemado, crudo y salado. Nadie le cuenta la verdad. MJ_MIKU_CAP2 §12 cuenta con el agua.

        play music caos fadeout 1.0 fadein 1.0

        play sound audio.sfx_crujido volume 1.0
        narrador "Nino apoyó el cuchillo. No entró. Empujó con las dos manos y algo crujió."

        narrador "Repartió siete trozos. Nos los comimos a la vez. Se nos oía masticar."

        show yotsuba c2_neutral at pj_calla(0.70)
        with disolucion_lenta

        narrador "Yotsuba dejó de sonreír. Yo no sabía que eso podía pasar."

        show itsuki c2_sonrojada at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Miku. ¿Dónde lo compraste? Quiero hablar con la persona que hizo esto."

        show itsuki c2_sonrojada at pj_calla(0.90)
        show miku c2_sonriendo at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Soy yo."

        narrador "Nadie se movió. Itsuki tenía todavía la boca abierta."

        show miku c2_sonriendo at pj_calla(0.50)
        show itsuki c2_orgullosa at pj_habla(0.90)
        with disolucion_lenta

        itsuki "...Para felicitarla."

        show itsuki c2_orgullosa at pj_calla(0.90)
        show miku c2_sonriendo at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "¿Está rico?"

        show miku c2_sonriendo at pj_calla(0.50)
        show yotsuba c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Está...! ¡Está...! ¡Está muy blanco!"

        show yotsuba c2_neutral at pj_calla(0.70)
        show ichika c2_sonriendo at pj_habla(0.10)
        with disolucion_lenta

        ichika "Tiene mucha personalidad."

        show ichika c2_sonriendo at pj_calla(0.10)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "Nunca había probado nada igual. Te lo juro."

        show nino c2_neutral at pj_calla(0.30)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "¿Entonces está rico?"

        narrador "Se miraron entre las cuatro. No duró ni un segundo."

        show miku c2_neutral at pj_calla(0.50)
        show yotsuba c2_sonriendo at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Riquísimo!"

        show yotsuba c2_sonriendo at pj_calla(0.70)
        show ichika c2_sonriendo at pj_habla(0.10)
        with disolucion_lenta

        ichika "Riquísimo."

        show ichika c2_sonriendo at pj_calla(0.10)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "...Rico."

        show nino c2_neutral at pj_calla(0.30)
        show itsuki c2_orgullosa at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Yo voy a repetir."

        narrador "Itsuki acercó el plato. Le temblaba la mano. Nunca he visto a nadie querer tanto a una hermana."

        show ichika c2_sonriendo at pj_calla(0.30)
        show nino c2_neutral at pj_calla(0.45)
        show miku c2_neutral at pj_calla(0.60)
        show yotsuba c2_sonriendo at pj_calla(0.75)
        show itsuki c2_orgullosa at pj_calla(0.90)
        with mover

        show raiha preocupada at pj_habla(0.10)
        with dissolve

        raiha "Hermano. Mi pastel se mueve."

        mc "Come despacio. Y toma agua."

        narrador "No fue la única. La jarra dio la vuelta a la mesa y volvió vacía."

        show raiha preocupada at pj_calla(0.10)
        with disolucion_lenta

        narrador "Nino la llenó. Volvió vacía otra vez."

        hide raiha
        with dissolve

        show ichika c2_sonriendo at pj_calla(0.10)
        show nino c2_neutral at pj_calla(0.30)
        show miku c2_neutral at pj_calla(0.50)
        show yotsuba c2_sonriendo at pj_calla(0.70)
        show itsuki c2_orgullosa at pj_calla(0.90)
        with mover

        show miku c2_sonriendo at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Tenían mucha sed."

        show miku c2_sonriendo at pj_calla(0.50)
        show yotsuba c2_sonrojada at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Es que hace calor!"

        narrador "Miku asintió, contenta. Su trozo seguía entero en el plato. No lo había probado."

        mc_pensamiento "Anteayer me lo comí todo y me callé. Hoy éramos seis haciendo lo mismo."

    else:

        ## FRÍA: perfecto. Creen que es comprado y ella no las corrige.

        narrador "Nino cortó siete trozos iguales. No se cayó ni una miga."

        show itsuki c2_radiante at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Está perfecto. No le cambiaría nada."

        show itsuki c2_radiante at pj_calla(0.90)
        show yotsuba c2_radiante at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Es el mejor pastel que hemos tenido!"

        show yotsuba c2_radiante at pj_calla(0.70)
        show ichika c2_sonriendo at pj_habla(0.10)
        with disolucion_lenta

        ichika "Miku, qué buen gusto tienes para comprar."

        show ichika c2_sonriendo at pj_calla(0.10)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "¿En qué tienda fue?"

        show nino c2_neutral at pj_calla(0.30)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "En una que está lejos."

        show miku c2_neutral at pj_calla(0.50)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "¿Cuánto de lejos? Puedo ir en tren."

        show itsuki c2_neutral at pj_calla(0.90)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Ya cerró."

        show miku c2_neutral at pj_calla(0.50)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "¿¡Hoy!?"

        show itsuki c2_neutral at pj_calla(0.90)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Para siempre."

        narrador "Itsuki dejó el tenedor y agachó la cabeza. Guardó un momento de silencio por la tienda."

        show miku c2_neutral at pj_calla(0.50)
        with disolucion_lenta

        narrador "Iba a contarlo. Miku me vio la cara y negó con la cabeza."

        mc_pensamiento "Lo había hecho ella. Pero con mis instrucciones, una detrás de otra."

        narrador "Nino observó el pastel y después a Miku. Contó algo con los dedos, y le faltaron dedos."

        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "Qué pena que cerrara. Me habría gustado felicitar a quien lo hizo."

        show nino c2_neutral at pj_calla(0.30)
        show miku c2_escondida at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Yo le aviso."

    ## --- Lo que sigue: la bolsa de «Arroz, 20 kilos» ---

    show ichika c2_sonriendo at pj_calla(0.30)
    show nino c2_neutral at pj_calla(0.45)
    show miku c2_neutral at pj_calla(0.60)
    show yotsuba c2_radiante at pj_calla(0.75)
    show itsuki c2_neutral at pj_calla(0.90)
    with mover

    show raiha emocionada at pj_habla(0.10)
    with dissolve

    ## Vuelve de «caos» (pastel tibio); en las otras ramas no se corta.
    play music cumpleanos if_changed fadeout 1.0 fadein 1.0

    raiha "¡Ya comimos! ¡Ahora el arroz!"

    show raiha emocionada at pj_calla(0.10)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Ichika lo prometió. El arroz se abre después de comer."

    show itsuki c2_neutral at pj_calla(0.90)
    show ichika c2_guino at pj_habla(0.30)
    with disolucion_lenta

    ichika "Y una promesa es una promesa."

    play sound audio.sfx_llavero volume 0.8
    narrador "Raiha fue corriendo al sofá y volvió arrastrando la bolsa. Dentro volvió a sonar algo."

    show ichika c2_guino at pj_calla(0.30)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "El arroz sigue tintineando."

    jump cap2_cumple_m5


################################################################################
##  MOV. 5 · «¡VIVAN LOS NOVIOS!»
################################################################################

label cap2_cumple_m5:

    ## Viene de Mov. 4 con las seis en pantalla.

    play sound sfx_bolsa

    narrador "Metí la mano en la bolsa y fui sacando las cajas. Cinco."

    miku_c2 "Lo sabía. No era arroz."

    show miku c2_neutral at pj_calla(0.60)
    show ichika c2_guino at pj_habla(0.30)
    with disolucion_lenta

    ichika "Qué sorpresa tan grande."

    narrador "Las puse en fila. Cinco cajas iguales, blancas, con campanitas plateadas."

    show ichika c2_guino at pj_calla(0.30)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    play music extraneza fadeout 1.0 fadein 1.0
    nino "«¡Vivan los novios!»"

    narrador "Le dio la vuelta a una. Por detrás estaba escrito lo mismo. Por los lados, también."

    show nino c2_neutral at pj_calla(0.45)
    show ichika c2_sonriendo at pj_habla(0.30)
    with disolucion_lenta

    ichika "Muy bonito. ¿Y con quién nos casamos?"

    narrador "Cinco pares de ojos me apuntaron. De repente hacía mucho calor."

    mc "Es papel que le sobró a mi padre de un trabajo."

    show ichika c2_sonriendo at pj_calla(0.30)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Las cinco el mismo día. Al menos se ahorra en el banquete."

    ## Yotsuba ya vio el papel anoche: las cajas enteras (nada) o solo el trocito (lo demás).

    if escondite_cap2 == "nada":

        show itsuki c2_neutral at pj_calla(0.90)
        show yotsuba c2_radiante at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡Las cinco bodas de anoche! ¡Éramos nosotras!"

    else:

        show itsuki c2_neutral at pj_calla(0.90)
        show yotsuba c2_sonrojada at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡Yo no había visto ese papel nunca! ¡Nunca jamás!"

    show yotsuba c2_radiante at pj_calla(0.75)
    show raiha emocionada at pj_habla(0.10)
    with disolucion_lenta

    raiha "¡Los envolví yo! ¡El otro papel que había era de «¡Es un niño!»!"

    show raiha emocionada at pj_calla(0.10)
    show nino c2_sonrojada at pj_habla(0.45)
    with disolucion_lenta

    nino "...Este está bien."

    mc_pensamiento "Yo le contesté exactamente lo mismo."

    ## --- Iguales solo por fuera (cobra «Esto ya me pasó una vez», víspera) ---

    show nino c2_sonrojada at pj_calla(0.45)
    show ichika c2_sonriendo at pj_habla(0.30)
    with disolucion_lenta

    ichika "¿Y cuál es la mía? Son todas iguales."

    show ichika c2_sonriendo at pj_calla(0.30)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Hay algo escrito en una campanita. Es demasiado pequeño."

    narrador "No me hizo falta leerlo. Fui repartiendo las cajas, una por una, sin mirar los nombres."

    show miku c2_neutral at pj_calla(0.60)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "¿Cómo sabes cuál es la de cada una?"

    mc "Solo son iguales por fuera."

    narrador "Se quedaron las cinco calladas. Cada una miraba su caja."

    show itsuki c2_neutral at pj_calla(0.90)
    show raiha emocionada at pj_habla(0.10)
    with disolucion_lenta

    raiha "¡Se las aprendió anoche! ¡Le costó muchísimo!"

    show raiha emocionada at pj_calla(0.10)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "Con nosotras tardaste más."

    mc "Las cajas no se cambian de sitio para confundirme."

    ## --- Ichika: el antifaz de los ojos pintados ---

    show nino c2_neutral at pj_calla(0.45)
    show ichika c2_guino at pj_habla(0.30)
    with disolucion_lenta

    play music cumpleanos fadeout 1.5 fadein 1.5
    ichika "La mayor primero. Es la ley."

    show ichika c2_guino at pj_calla(0.30)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "¿Qué ley?"

    show nino c2_neutral at pj_calla(0.45)
    show ichika c2_guino at pj_habla(0.30)
    with disolucion_lenta

    ichika "La mía."

    call regalo_abrir("ichika") from _call_regalo_abrir_ichika

    narrador "Abrió la caja sin prisa y sacó un antifaz. Tenía pintados dos ojos enormes, bien abiertos."

    call regalo_cerrar from _call_regalo_cerrar_ichika

    show ichika c2_guino at pj_calla(0.30)
    show raiha emocionada at pj_habla(0.10)
    with disolucion_lenta

    raiha "¡Ese lo elegí yo! ¡Puedes dormir y parece que estás despierta!"

    if ichika_beat_cap2 == "fria":

        ## Beat frío: lleva toda la fiesta de pie (CAP2_DEFINICION §9).
        narrador "Ichika se lo puso y no volvió a moverse. Era la primera vez en toda la tarde que se quedaba quieta."

    else:

        narrador "Ichika se lo puso, cruzó las piernas y no volvió a moverse."

    show raiha emocionada at pj_calla(0.10)
    show yotsuba c2_radiante at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¿Ichika? ¿Estás despierta?"

    narrador "No contestó. Los ojos pintados miraban fijamente a Itsuki."

    show yotsuba c2_radiante at pj_calla(0.75)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Que pare, por favor."

    mc "En mis clases no se puede usar."

    show itsuki c2_neutral at pj_calla(0.90)
    show ichika c2_sonriendo at pj_habla(0.30)
    with disolucion_lenta

    ichika "¿Cómo supiste que lo iba a usar ahí?"

    if ichika_visitada_cap2 and ichika_rama_cap2 == "calida":

        show ichika c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        ichika "Lo malo es que con esto no voy a ver si la luz sigue prendida."

        mc "Sigue prendida."

        narrador "Se subió el antifaz a la frente. Los ojos de abajo, los de verdad, le brillaban mucho más."

        show ichika c2_sonrojada at pj_habla(0.30)
        with disolucion_lenta

        ichika "...Entonces voy a dormir muy bien."

    elif ichika_visitada_cap2 and ichika_rama_cap2 == "fria":

        ichika "Gracias. Es un detalle muy bonito."

        narrador "Me lo agradeció con la sonrisa de las fotos."

        mc_pensamiento "De los cuatro ojos que me miraban, los pintados eran los más sinceros."

    else:

        mc "Lo pusiste en la lista. Dormir hasta el mediodía."

        ichika "Lo puse en broma."

        narrador "Se lo quitó y lo guardó en su caja con mucho cuidado, para que no se arrugara."

        show ichika c2_sonrojada at pj_habla(0.30)
        with disolucion_lenta

        ichika "...Casi en broma."

    ## --- Nino: la piedra de afilar ---

    show ichika c2_sonriendo at pj_calla(0.30)
    show yotsuba c2_radiante at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡Viva Ichika! ¡La siguiente!"

    hide raiha
    with dissolve

    show ichika c2_sonriendo at pj_calla(0.10)
    show nino c2_neutral at pj_calla(0.30)
    show miku c2_neutral at pj_calla(0.50)
    show yotsuba c2_radiante at pj_calla(0.70)
    show itsuki c2_neutral at pj_calla(0.90)
    with mover

    play sound audio.sfx_mochila_suelo volume 1.0
    narrador "Nino levantó su caja y la volvió a dejar. La mesa hizo un ruido feo."

    show nino c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    nino "¿Cuánto pesa esto? ¿Qué me trajiste, una piedra?"

    mc "Sí."

    call regalo_abrir("nino") from _call_regalo_abrir_nino

    narrador "La abrió. Era una piedra. Me señaló a mí. Señaló la piedra. No le salió ninguna palabra."

    call regalo_cerrar from _call_regalo_cerrar_nino

    show nino c2_sonriendo at pj_habla(0.30)
    with disolucion_lenta

    nino "...Es de afilar."

    mc "Un cuchillo japonés cuesta lo que comemos en mi casa en un mes."

    mc "Con esto, el tuyo vuelve a cortar."

    show nino c2_sonriendo at pj_calla(0.30)
    show miku c2_neutral at pj_habla(0.50)
    with disolucion_lenta

    miku_c2 "Una espada sin afilar es solo un palo muy caro."

    show miku c2_neutral at pj_calla(0.50)
    show ichika c2_guino at pj_habla(0.10)
    with disolucion_lenta

    ichika "Le diste a Nino algo para afilar cuchillos. Qué valiente eres."

    show ichika c2_guino at pj_calla(0.10)
    show nino c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    nino "Te estoy oyendo, Ichika."

    if nino_visitada_cap2 and nino_rama_cap2 == "calida":

        narrador "Pasó el dedo por la piedra, muy despacio. Se le olvidó que estaba enojada."

        show nino c2_sonriendo at pj_habla(0.30)
        with disolucion_lenta

        nino "Esto se moja y se hace despacio, con paciencia. Ven un día y te enseño."

        mc "¿Qué día?"

        show nino c2_sonrojada at pj_habla(0.30)
        with disolucion_lenta

        nino "El que tú quieras. ...Y ponte esa camisa."

    elif nino_visitada_cap2 and nino_rama_cap2 == "fria":

        nino "Gracias. Hasta trae instrucciones. Muy eficiente."

        mc_pensamiento "Otra vez esa palabra. Habría preferido que me lanzara la piedra."

    else:

        nino "Es el regalo menos romántico que me han hecho en la vida."

        mc "Puedo devolverla."

        narrador "La abrazó con los dos brazos. Pesaba tanto que se inclinó hacia un lado."

        show nino c2_sonrojada at pj_habla(0.30)
        with disolucion_lenta

        nino "Ni se te ocurra."

    ## --- Miku: la lupa ---

    show nino c2_sonriendo at pj_calla(0.30)
    show yotsuba c2_radiante at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡Viva Nino! ¡La siguiente!"

    narrador "Miku fue despegando la cinta con la uña, para no romper el papel. No tenía ninguna prisa."

    show yotsuba c2_radiante at pj_calla(0.70)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "¿Te ayudo a ir más rápido?"

    show itsuki c2_neutral at pj_calla(0.90)
    show miku c2_neutral at pj_habla(0.50)
    with disolucion_lenta

    miku_c2 "No."

    call regalo_abrir("miku") from _call_regalo_abrir_miku

    narrador "Por fin la abrió, sacó la lupa y se la puso delante. Un ojo azul gigante nos miró a todos."

    call regalo_cerrar from _call_regalo_cerrar_miku

    show miku c2_neutral at pj_calla(0.50)
    show yotsuba c2_radiante at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡Qué ojo! ¡Qué ojo tan grande!"

    show yotsuba c2_radiante at pj_calla(0.70)
    show ichika c2_guino at pj_habla(0.10)
    with disolucion_lenta

    ichika "Con eso igual encuentras mis ganas de estudiar."

    show ichika c2_guino at pj_calla(0.10)
    show miku c2_neutral at pj_habla(0.50)
    with disolucion_lenta

    miku_c2 "Es una lupa. No hace milagros."

    narrador "Miku le dio la vuelta al papel y buscó la campanita que no había podido leer."

    show yotsuba c2_radiante at pj_calla(0.70)
    show miku c2_sonriendo at pj_habla(0.50)
    with disolucion_lenta

    miku_c2 "Ahora sí. Aquí está mi nombre."

    miku_c2 "El libro que pedí trae cientos de estandartes. Son así de pequeños."

    mc_pensamiento "Yo no le había explicado para qué era. No hizo falta."

    if miku_visitada_cap2 and miku_rama_cap2 == "calida":

        narrador "Se acercó y me puso la lupa delante de la cara. El ojo gigante me revisó entero."

        miku_c2 "Te pusiste rojo. Con esto se nota más."

        mc "Es el calor."

        show miku c2_sonrojada at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Hace un momento no estabas así."

    elif miku_visitada_cap2 and miku_rama_cap2 == "fria":

        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "La lupa la inventó..."

        narrador "Se detuvo. Bajó la lupa."

        miku_c2 "Seguro que ya lo sabes."

        mc "No lo sé. Cuéntamelo tú."

        narrador "Me miró un buen rato, para comprobar si era verdad."

        miku_c2 "Otro día. Quizás."

    else:

        miku_c2 "¿Sabes quién la inventó?"

        narrador "Nadie se lo había preguntado. Nos lo contó igual. Empezó hace 800 años."

        show miku c2_sonriendo at pj_calla(0.50)
        show nino c2_sonriendo at pj_habla(0.30)
        with disolucion_lenta

        nino "Miku. La fiesta termina hoy."

        show nino c2_sonriendo at pj_calla(0.30)
        show miku c2_sonriendo at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Ya casi llego a las gafas."

    ## --- Itsuki: la caja de almuerzo (vuelve Raiha) ---

    show miku c2_sonriendo at pj_calla(0.50)
    show yotsuba c2_radiante at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡Viva Miku! ¡La siguiente!"

    show ichika c2_guino at pj_calla(0.30)
    show nino c2_sonriendo at pj_calla(0.45)
    show miku c2_sonriendo at pj_calla(0.60)
    show yotsuba c2_radiante at pj_calla(0.75)
    show itsuki c2_neutral at pj_calla(0.90)
    with mover

    show raiha hablando at pj_habla(0.10)
    with dissolve

    raiha "¡Mira en la de Itsuki! ¡Ahí también hay algo!"

    show raiha hablando at pj_calla(0.10)
    show miku c2_sonriendo at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "«Itsuki». Y al lado hay dibujada una bolita de arroz."

    show miku c2_sonriendo at pj_calla(0.60)
    show itsuki c2_radiante at pj_habla(0.90)
    with disolucion_lenta

    itsuki "¿¡Una bolita de arroz!?"

    call regalo_abrir("itsuki") from _call_regalo_abrir_itsuki

    narrador "Se sentó muy derecha, quitó el papel y encontró una caja de almuerzo. Levantó la tapa."

    $ regalo_mostrar("itsuki_vacia")

    with dissolve

    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Está vacía."

    mc_pensamiento "Anoche ya me había imaginado esa cara. En persona era mucho peor."

    call regalo_cerrar from _call_regalo_cerrar_itsuki

    show itsuki c2_neutral at pj_calla(0.90)
    show ichika c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    ichika "Itsuki. Parpadea."

    show ichika c2_neutral at pj_calla(0.30)
    show raiha preocupada at pj_habla(0.10)
    with disolucion_lenta

    raiha "¡Espera! ¡Espera! ¡Miku, la caja!"

    narrador "Miku se la quitó de las piernas y se la devolvió, con el pañuelo intacto."

    show raiha preocupada at pj_calla(0.10)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Nadie pasó."

    show miku c2_neutral at pj_calla(0.60)
    show raiha emocionada at pj_habla(0.10)
    with disolucion_lenta

    raiha "¡La comida viene aparte! ¡Es para que llenes la tuya!"

    play sound audio.sfx_lapiz_raya volume 1.0
    narrador "Itsuki leyó la nota: «NO ES PARA TI». Raiha sacó un lápiz y tachó el «NO»."

    raiha "Ya está."

    show raiha emocionada at pj_calla(0.10)
    show itsuki c2_radiante at pj_habla(0.90)
    with disolucion_lenta

    itsuki "¡Gracias por la comida!"

    narrador "La idea era pasar las bolitas de una caja a la otra. Itsuki se saltó ese paso."

    show itsuki c2_radiante at pj_calla(0.90)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "Se supone que las tienes que guardar."

    show nino c2_neutral at pj_calla(0.45)
    show itsuki c2_radiante at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Las estoy guardando."

    narrador "Cuando solo quedaban tres, se acordó de su caja. Las puso dentro, en fila, y la cerró."

    narrador "Esperó tres segundos y volvió a abrirla."

    itsuki "¡Está llena!"

    show itsuki c2_radiante at pj_calla(0.90)
    show yotsuba c2_radiante at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡Magia!"

    if itsuki_visitada_cap2 and itsuki_rama_cap2 == "calida":

        narrador "Se comió dos. La última me la puso a mí en la mano."

        show yotsuba c2_radiante at pj_calla(0.75)
        show itsuki c2_sonrojada at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Esta es tuya."

        mc "¿La apunto?"

        itsuki "...Esto tampoco se apunta."

    elif itsuki_visitada_cap2 and itsuki_rama_cap2 == "fria":

        show yotsuba c2_radiante at pj_calla(0.75)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Muchas gracias. ¿Cuánto te debo?"

        narrador "Ya tenía la libreta en la mano, abierta por la página de «saldado»."

        mc "Es un regalo. ...Bueno. Cuatro bocados."

        itsuki "¿Cuatro?"

        narrador "Lo pensó, muy seria. Y lo apuntó. Era la primera línea nueva en semanas."

        show itsuki c2_neutral at pj_calla(0.90)
        with disolucion_lenta

        mc_pensamiento "Nunca me había alegrado tanto de que alguien me debiera algo."

    else:

        mc "Ya tienes tu propio almuerzo. El mío está a salvo."

        show yotsuba c2_radiante at pj_calla(0.75)
        show itsuki c2_orgullosa at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Por supuesto. Completamente a salvo."

        narrador "Volvió a mirar la caja de Raiha."

        show itsuki c2_sonrojada at pj_habla(0.90)
        with disolucion_lenta

        itsuki "...Casi completamente."

    ## --- CG [NUEVO] · cg_regalos_abiertos: sostiene las 19 líneas que siguen ---
    ## Grupo, de frente: la mesa llena de papel blanco con campanitas (sin letras). Ichika, con el
    ## antifaz de ojos pintados; Nino, con la piedra en brazos; Miku, con un ojo gigante detrás de la
    ## lupa; Itsuki, con su caja y arroz en la mejilla; Yotsuba aplaude, con su caja aún cerrada en las
    ## piernas. Sin Raiha ni él. Ropa de calle, luz de tarde. Mientras no exista, va con sprites.

    narrador "La mesa había desaparecido debajo del papel. Había campanitas hasta en la ensalada."

    show itsuki c2_sonriendo at pj_calla(0.90)
    show ichika c2_sonriendo at pj_habla(0.30)
    with disolucion_lenta

    ichika "No me hablen. Estoy durmiendo."

    narrador "Se había vuelto a poner el antifaz. Nos miraba a todos sin parpadear."

    show ichika c2_sonriendo at pj_calla(0.30)
    show nino c2_sonriendo at pj_habla(0.45)
    with disolucion_lenta

    nino "¿Alguien tiene algo que cortar?"

    show nino c2_sonriendo at pj_calla(0.45)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Mi comida, no."

    show itsuki c2_neutral at pj_calla(0.90)
    show miku c2_sonriendo at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Itsuki, tienes un grano de arroz en la cara. Dos. Tres."

    show miku c2_sonriendo at pj_calla(0.60)
    show itsuki c2_orgullosa at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Son para después."

    show itsuki c2_orgullosa at pj_calla(0.90)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "¿Y todo esto lo pagaste tú?"

    mc "Con lo que me sobró del sueldo."

    show nino c2_neutral at pj_calla(0.45)
    show ichika c2_guino at pj_habla(0.30)
    with disolucion_lenta

    ichika "El sueldo te lo paga papá."

    show ichika c2_guino at pj_calla(0.30)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Entonces, técnicamente, estos regalos son de papá."

    narrador "Las cinco se lo imaginaron en una tienda, muy serio, eligiendo un antifaz con ojos pintados."

    show itsuki c2_neutral at pj_calla(0.90)
    show miku c2_sonriendo at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Habría comprado el liso."

    narrador "Se rieron tanto que Yotsuba se cayó de la silla. Yo también me lo imaginé."

    mc_pensamiento "Y no sé por qué, a mí me dio un poco de pena. En la mesa no había ningún plato para su padre."

    show miku c2_sonriendo at pj_calla(0.60)
    show raiha emocionada at pj_habla(0.10)
    with disolucion_lenta

    raiha "¡Vivan los novios!"

    narrador "«¡Que vivan!», contestaron las cinco. Ninguna preguntó quiénes eran."

    show raiha emocionada at pj_calla(0.10)
    show yotsuba c2_radiante at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡Son los mejores regalos del mundo!"

    narrador "Yotsuba había aplaudido con cada uno. Cuatro veces. Hoy el que contaba era yo."

    ## --- Fin del CG · cg_regalos_abiertos ---

    show yotsuba c2_radiante at pj_calla(0.75)
    show raiha hablando at pj_habla(0.10)
    with disolucion_lenta

    raiha "Yotsuba. ¿Y el tuyo?"

    narrador "Tenía la última caja encima de las piernas. Todavía no la había abierto."

    jump cap2_cumple_m6


################################################################################
##  MOV. 6 · LA ÚLTIMA CAJA
################################################################################

label cap2_cumple_m6:

    ## Viene de Mov. 5 con las seis en pantalla.

    show raiha hablando at pj_calla(0.10)
    show yotsuba c2_sonrojada at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡Ah! Es que me gustaba más mirar los suyos."

    show yotsuba c2_sonrojada at pj_calla(0.75)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Tú aplaudiste cuatro veces. Ahora nos toca a nosotras."

    show miku c2_neutral at pj_calla(0.60)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "Ábrelo, Yotsuba."

    narrador "Le salió muy suave. Las cuatro habían dejado sus regalos en la mesa para mirarla."

    ## --- La caja, según el escondite de la víspera ---

    if escondite_cap2 == "refrigerador":

        show nino c2_neutral at pj_calla(0.45)
        show yotsuba c2_neutral at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡Voy! ...¿Por qué huele a nabo?"

        mc "Pasó un rato en el refrigerador."

        show yotsuba c2_radiante at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¿¡Anoche!? ¡Pero si le di las buenas noches al señor refrigerador!"

        show yotsuba c2_radiante at pj_calla(0.75)
        show ichika c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        ichika "¿Le diste las buenas noches a un refrigerador?"

        show ichika c2_neutral at pj_calla(0.30)
        show yotsuba c2_radiante at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡Fui muy educada!"

    elif escondite_cap2 == "mesa":

        show nino c2_neutral at pj_calla(0.45)
        show yotsuba c2_neutral at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡Voy! ...Tiene la marca de un pie."

        narrador "Puso su pie al lado. Era exactamente del mismo tamaño."

        show yotsuba c2_radiante at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¿¡El pie de Raiha era mi regalo!?"

        show yotsuba c2_radiante at pj_calla(0.75)
        show raiha emocionada at pj_habla(0.10)
        with disolucion_lenta

        raiha "¡Te dije que me lo había dejado ahí!"

        show raiha emocionada at pj_calla(0.10)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "No voy a preguntar."

        show itsuki c2_neutral at pj_calla(0.90)
        show yotsuba c2_radiante at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡Le pegué una patada a mi propio regalo!"

    elif escondite_cap2 == "cojines":

        show nino c2_neutral at pj_calla(0.45)
        show yotsuba c2_neutral at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡Voy! ...Pobrecita. ¿Quién se le sentó encima?"

        narrador "Raiha miró al techo. Yo me froté la rodilla."

        show yotsuba c2_radiante at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¿¡Tu rodilla era mi regalo!?"

        mc "Mi rodilla está perfectamente."

        show yotsuba c2_radiante at pj_calla(0.75)
        show nino c2_neutral at pj_habla(0.45)
        with disolucion_lenta

        nino "No entiendo nada. Y no quiero que me lo expliquen."

        show nino c2_neutral at pj_calla(0.45)
        show yotsuba c2_radiante at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡Me senté en mi propio regalo!"

    else:

        show nino c2_neutral at pj_calla(0.45)
        show yotsuba c2_radiante at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡Voy! ...¡Esta la conozco! ¡Es la que tintineaba!"

        mc "Anoche la sacudiste. Sonaba a que iban a ser muy felices."

        narrador "Yotsuba fue a contestar. Se quedó con la mano en la tapa."

        show yotsuba c2_sonrojada at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "...¿Esa felicidad era la mía?"

    ## --- El llavero ---

    play music yotsuba fadeout 1.5 fadein 1.5

    call regalo_abrir("yotsuba") from _call_regalo_abrir_yotsuba

    narrador "Levantó la tapa muy despacio. Dentro había un llavero del tiburón ballena."

    call regalo_cerrar from _call_regalo_cerrar_yotsuba

    narrador "No gritó. No saltó. Lo sostuvo con las dos manos, como si estuviera vivo."

    yotsuba "...Pero si era el último."

    show yotsuba c2_neutral at pj_calla(0.75)
    show raiha emocionada at pj_habla(0.10)
    with disolucion_lenta

    raiha "¡Trajeron más! ¡Mi hermano llamó a la tienda todas las semanas!"

    mc "Raiha."

    raiha "¡Y pagó una entrada del acuario solo para comprarlo! ¡Ni miró los peces!"

    mc "Miré uno."

    show raiha emocionada at pj_calla(0.10)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Una entrada entera. Por un llavero."

    show itsuki c2_neutral at pj_calla(0.90)
    show ichika c2_guino at pj_habla(0.30)
    with disolucion_lenta

    ichika "Con lo tacaño que eres. Hoy no te salen las cuentas."

    mc "Me salen perfectas."

    show ichika c2_guino at pj_calla(0.30)
    with disolucion_lenta

    narrador "Yotsuba no se estaba riendo. Seguía mirando el llavero."

    mc "El último tenía que ser para quien más lo quisiera. Esa regla es tuya."

    mc "Este también la cumple."

    narrador "Se lo pegó al pecho y agachó la cabeza. Las orejas del lazo le temblaban."

    show yotsuba c2_sonrojada at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡Eso no se vale! ¡Se me fue la voz!"

    play sound audio.sfx_aplausos volume 0.8
    narrador "Se le había ido de verdad. Sus hermanas aplaudieron por ella. Las cuatro, y sin parar."

    show yotsuba c2_sonrojada at pj_calla(0.75)
    show itsuki c2_sonriendo at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Lleva un minuto con él y no ha intentado regalárselo a nadie."

    show itsuki c2_sonriendo at pj_calla(0.90)
    show nino c2_sonriendo at pj_habla(0.45)
    with disolucion_lenta

    nino "Es un récord."

    show nino c2_sonriendo at pj_calla(0.45)

    ## --- Raiha recupera el suyo: «me lo devuelves cuando sepas qué quieres tú» (acuario) ---

    show yotsuba c2_sonrojada at pj_calla(0.75)
    show raiha hablando at pj_habla(0.10)
    with disolucion_lenta

    raiha "Entonces... ¿ya sabes qué quieres?"

    if yotsuba_visitada_cap2 and yotsuba_rama_cap2 == "calida":

        show raiha hablando at pj_calla(0.10)
        show yotsuba c2_sonriendo at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "Sí. Dos cosas."

        show yotsuba c2_sonriendo at pj_calla(0.75)
        show raiha emocionada at pj_habla(0.10)
        with disolucion_lenta

        raiha "¡Anoche era solo una!"

        show raiha emocionada at pj_calla(0.10)
        show yotsuba c2_radiante at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "Una cosa sola no es una lista. Dos, sí."

        show yotsuba c2_radiante at pj_calla(0.75)
        show raiha emocionada at pj_habla(0.10)
        with disolucion_lenta

        raiha "¿Cuáles? ¿Cuáles?"

        show raiha emocionada at pj_calla(0.10)
        show yotsuba c2_radiante at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡El llavero! Ese es el segundo."

        show yotsuba c2_radiante at pj_calla(0.75)
        show raiha hablando at pj_habla(0.10)
        with disolucion_lenta

        raiha "¿Y el primero?"

        show raiha hablando at pj_calla(0.10)
        show yotsuba c2_sonrojada at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "Es lo que más quiero de todo. Y no se puede envolver."

        narrador "Se le escaparon los ojos hacia mi muñeca. La del corazón."

        narrador "Ya no quedaba nada dibujado. Yo me la tapé igual."

        show yotsuba c2_sonrojada at pj_calla(0.75)
        show raiha emocionada at pj_habla(0.10)
        with disolucion_lenta

        raiha "...¿Es mi hermano?"

        narrador "No se oyó ni un tenedor."

        show raiha emocionada at pj_calla(0.10)
        show yotsuba c2_sonrojada at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡Es...! ¡Es una lista privada!"

        show yotsuba c2_sonrojada at pj_calla(0.75)
        show ichika c2_guino at pj_habla(0.30)
        with disolucion_lenta

        ichika "Eso no fue un no."

        narrador "Yotsuba se tapó la cara con el llavero. Era muy pequeño. No tapaba nada."

        show ichika c2_guino at pj_calla(0.30)
        with disolucion_lenta

        mc_pensamiento "Yo sabía desde la rueda de la fortuna qué había en esa lista."

        mc_pensamiento "Lo que no sabía era que iba primero."

    elif yotsuba_visitada_cap2 and yotsuba_rama_cap2 == "tibia":

        show raiha hablando at pj_calla(0.10)
        show yotsuba c2_sonriendo at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡Casi!"

        show yotsuba c2_sonriendo at pj_calla(0.75)
        show raiha emocionada at pj_habla(0.10)
        with disolucion_lenta

        raiha "¿¡Otra vez casi!?"

        show raiha emocionada at pj_calla(0.10)
        show yotsuba c2_radiante at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡No, no! ¡Esta vez termino la frase!"

        narrador "Respiró hondo. Como antes de una carrera."

        show yotsuba c2_neutral at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "Casi siempre digo que me da igual. Y casi nunca es verdad."

        show yotsuba c2_sonriendo at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "Este lo quería. Desde el primer día."

        show yotsuba c2_sonriendo at pj_calla(0.75)
        show raiha emocionada at pj_habla(0.10)
        with disolucion_lenta

        raiha "¡Lo sabía!"

        show raiha emocionada at pj_calla(0.10)
        show yotsuba c2_sonrojada at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "Y hay otra cosa. Esa se la debo a él, de un día en el parque."

        narrador "Sacó el rotulador, me miró la muñeca y lo volvió a guardar. Había demasiado público."

        mc "Cuando quieras."

        show yotsuba c2_sonrojada at pj_calla(0.75)
        with disolucion_lenta

        mc_pensamiento "Yo ya me había subido la manga."

    else:

        show raiha hablando at pj_calla(0.10)
        show yotsuba c2_sonriendo at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡Es que es una pregunta muy difícil!"

        show yotsuba c2_sonriendo at pj_calla(0.75)
        show raiha hablando at pj_habla(0.10)
        with disolucion_lenta

        raiha "En el acuario te pregunté si lo querías. Contestaste que te daba igual."

        show raiha hablando at pj_calla(0.10)
        show yotsuba c2_neutral at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "...Sí."

        show yotsuba c2_neutral at pj_calla(0.75)
        show raiha regano at pj_habla(0.10)
        with disolucion_lenta

        raiha "Te vi la cara. No te daba igual."

        narrador "Yotsuba apretó el llavero y buscó a sus hermanas, una por una, como pidiendo permiso."

        show raiha regano at pj_calla(0.10)
        show yotsuba c2_neutral at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "No. No me daba igual."

        narrador "Le salió bajito, como si confesara algo grave. Y no se cayó el techo."

        show yotsuba c2_neutral at pj_calla(0.75)
        show raiha emocionada at pj_habla(0.10)
        with disolucion_lenta

        raiha "¿Ves? Era facilísimo."

        show raiha emocionada at pj_calla(0.10)
        show yotsuba c2_radiante at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡Contigo todo es facilísimo!"

    ## --- El contrato, cumplido (común) ---

    ## --- CG [NUEVO] · cg_cumple_llaveros: sostiene 11 líneas ---
    ## Yotsuba y Raiha frente a frente, cada una con su tiburón ballena en alto, iguales, riéndose. Eco de
    ## cg_yotsuba_raiha. Mientras no exista, la escena va con sprites, tal como está.

    narrador "Yotsuba se descolgó el llavero viejo y se lo puso a Raiha en la mano. Muy formal."

    show yotsuba c2_sonriendo at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "Contrato cumplido."

    narrador "Se dieron la mano, igual de serias que aquel día. La seriedad les duró dos segundos."

    show yotsuba c2_sonriendo at pj_calla(0.75)
    show raiha emocionada at pj_habla(0.10)
    with disolucion_lenta

    raiha "¡Ahora tenemos uno cada una!"

    raiha "¡Y en este equipo nadie dice «me da igual»!"

    show raiha emocionada at pj_calla(0.10)
    show yotsuba c2_radiante at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡Esa regla la inventé yo!"

    show yotsuba c2_radiante at pj_calla(0.75)
    show raiha hablando at pj_habla(0.10)
    with disolucion_lenta

    raiha "Por eso te la recuerdo."

    show raiha hablando at pj_calla(0.10)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Son idénticos. Se los van a confundir."

    if escondite_cap2 == "refrigerador":

        show miku c2_neutral at pj_calla(0.60)
        show yotsuba c2_radiante at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡Imposible! ¡El mío huele a nabo!"

    else:

        show miku c2_neutral at pj_calla(0.60)
        show yotsuba c2_radiante at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡Imposible! ¡El mío es este! ¡Mírale la cara!"

    mc_pensamiento "Los tiburones eran iguales. Pero ella tenía razón. Eso siempre se nota."

    ## --- Fin del CG · cg_cumple_llaveros ---

    ## --- La campanita que se guardó anoche: solo con su marca cálida ---

    if marca_beat("yotsuba") == "calida":

        narrador "Abrió el bolsillo para guardar el suyo. Se le cayó un papelito doblado por la mitad."

        show yotsuba c2_radiante at pj_calla(0.75)
        with disolucion_lenta

        narrador "Miku llegó primero. Con la lupa."

        show miku c2_neutral at pj_habla(0.60)
        with disolucion_lenta

        miku_c2 "Es una campanita. Del mismo papel que los regalos."

        show miku c2_neutral at pj_calla(0.60)
        show nino c2_neutral at pj_habla(0.45)
        with disolucion_lenta

        nino "¿Y qué hacía en tu bolsillo?"

        show nino c2_neutral at pj_calla(0.45)
        show yotsuba c2_sonrojada at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡Se... se habrá caído ahí! ¡Ahora mismo!"

        show yotsuba c2_sonrojada at pj_calla(0.75)
        show miku c2_neutral at pj_habla(0.60)
        with disolucion_lenta

        miku_c2 "Está muy doblada. Alguien la ha abierto y cerrado muchas veces."

        show miku c2_neutral at pj_calla(0.60)
        show ichika c2_guino at pj_habla(0.30)
        with disolucion_lenta

        ichika "Yotsuba. ¿Quién se casa?"

        show ichika c2_guino at pj_calla(0.30)
        show yotsuba c2_sonrojada at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡Nadie!"

        narrador "Recuperó la campanita, la dobló con mucho cuidado y se la guardó otra vez."

        yotsuba "...Todavía nadie."

    ## --- Hacia el Mov. 7 ---

    narrador "Se colgó el llavero del overol. Lo tocó dos veces, para comprobar que seguía ahí."

    show yotsuba c2_radiante at pj_habla(0.75)
    with disolucion_lenta

    play music cumpleanos fadeout 1.5 fadein 1.5

    yotsuba "¡Ah! ¡Falta una cosa! ¡Lo más importante!"

    narrador "Destapó el rotulador y se subió la manga. Y esta vez me miró a mí."

    show yotsuba c2_sonriendo at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¿Cuándo es tu cumpleaños?"

    jump cap2_cumple_m7


################################################################################
##  MOV. 7 · DIECIOCHO
################################################################################

label cap2_cumple_m7:

    ## Viene de Mov. 6 con las seis en pantalla. Edades: CAP2_DEFINICION §1. Él cumplió 18 el 15 de

    ## abril; ellas, hoy. Es la única vez que el juego lo cuenta: G12 y G13 no lo repiten.

    mc "Ya pasó."

    narrador "El rotulador se quedó quieto en el aire."

    show yotsuba c2_neutral at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¿Cómo que ya pasó? ¿Qué día era?"

    mc "El 15 de abril."

    narrador "Las cinco se pusieron a contar con los dedos. Ganó Yotsuba."

    yotsuba "¡Hace 20 días!"

    show yotsuba c2_neutral at pj_calla(0.75)
    show raiha emocionada at pj_habla(0.10)
    with disolucion_lenta

    raiha "¡Cumplió 18! ¡Le hice un huevo frito y le escribí un 18 con kétchup!"

    mc "El 8 se corrió un poco. Parecía que cumplía 13."

    raiha "¡Pero te lo comiste entero!"

    ## Siembra de G12: la hamburguesa con huevo frito.
    show raiha emocionada at pj_calla(0.10)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "¿Un huevo? ¿Esa fue toda la cena?"

    show nino c2_neutral at pj_calla(0.45)
    show raiha emocionada at pj_habla(0.10)
    with disolucion_lenta

    raiha "¡Con kétchup!"

    narrador "Nino no protestó. Cuando Nino no protesta, es que está planeando algo."

    show raiha emocionada at pj_calla(0.10)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Ese día viniste a darnos clase."

    mc "Como siempre."

    show itsuki c2_neutral at pj_calla(0.90)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "¿Y no nos avisaste en toda la tarde?"

    mc "Les avisé de que el ejercicio 4 estaba mal."

    show miku c2_neutral at pj_calla(0.60)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "¡Idiota! ¡Un cumpleaños se avisa!"

    if nino_visitada_cap2 and nino_rama_cap2 == "fria":

        ## Cobra «Nunca pensé que iba a extrañar que me llamara idiota» (Mov. 1).

        mc_pensamiento "Idiota. Por fin. No sabía cuánto lo había extrañado."

    mc "No era importante. Ustedes estaban con la cuenta atrás."

    ## --- La cuenta atrás de aquel día: quién puso el 20 (yotsuba_beat_cap2) ---

    show nino c2_neutral at pj_calla(0.45)
    with disolucion_lenta

    narrador "A Yotsuba se le cayó la tapa del rotulador. No la recogió."

    show yotsuba c2_neutral at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "El 15 de abril... Ese día, en el calendario, tocaba el 20."

    if yotsuba_beat_cap2 == "calida":

        ## Este año los números los escribió él.

        show yotsuba c2_sonrojada at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡Ese número lo escribiste tú!"

        mc "Me quedó bastante recto."

        yotsuba "¡Era tu cumpleaños! ¡Y tú estabas contando los días para el mío!"

    else:

        show yotsuba c2_sonrojada at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡Te abrí la puerta gritando que faltaban 20 para el nuestro!"

        mc "Y faltaban 20. Contaste muy bien."

        yotsuba "¡Era tu cumpleaños! ¡Y yo te grité el mío!"

    narrador "Lo de gritar se le pasó enseguida. Se miró la muñeca, todavía en blanco."

    yotsuba "Yo cuento para que nadie se quede sin cumpleaños. Y tú te quedaste sin el tuyo."

    ## Siembra del CG 46 (G12): los pudines del beat de Yotsuba. Aquí no se nombran.
    show yotsuba c2_neutral at pj_calla(0.75)
    with disolucion_lenta

    mc_pensamiento "Sus hermanas creyeron que exageraba. Yo sabía de dónde venía esa frase."

    mc "No me quedé sin nada. Tuve un huevo frito."

    mc_pensamiento "Quería hacerla reír. No se rió ninguna de las cinco."

    ## --- «Yo soy la mayor» ---

    show ichika c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    ichika "Un momento. ¿18? ¿Hace 20 días?"

    show ichika c2_neutral at pj_calla(0.30)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Nosotras los cumplimos hoy. La resta es sencilla."

    show itsuki c2_neutral at pj_calla(0.90)
    show miku c2_sonriendo at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Es mayor que tú, Ichika."

    show miku c2_sonriendo at pj_calla(0.60)
    show ichika c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    ichika "No."

    show ichika c2_neutral at pj_calla(0.30)
    show miku c2_sonriendo at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Por 20 días."

    narrador "Ichika me miró como si le hubiera quitado la almohada."

    show miku c2_sonriendo at pj_calla(0.60)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Entonces los sándwiches de la mayor le tocaban a él."

    show itsuki c2_neutral at pj_calla(0.90)
    show ichika c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    if ichika_beat_cap2 == "fria":

        ## Beat frío: no llegó a comer (Mov. 2, «Tu plato sigue lleno»).
        ichika "Todavía están en mi plato. Que venga a buscarlos."

    else:

        ichika "Ya me los comí. No se devuelven."

    show ichika c2_neutral at pj_calla(0.30)
    show nino c2_sonriendo at pj_habla(0.45)
    with disolucion_lenta

    nino "La mayor primero. Es la ley."

    show nino c2_sonriendo at pj_calla(0.45)
    show ichika c2_sonrojada at pj_habla(0.30)
    with disolucion_lenta

    ichika "Esa ley era mía. Y era para ganar."

    show ichika c2_sonrojada at pj_calla(0.30)
    show raiha emocionada at pj_habla(0.10)
    with disolucion_lenta

    raiha "¡Entonces ahora el primero es mi hermano!"

    ## --- Hoy cumplen seis ---

    narrador "Se miraron las cinco. Esa mirada ya la conocía: había una votación y yo no votaba."

    show raiha emocionada at pj_calla(0.10)
    show yotsuba c2_radiante at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡Hoy cumplimos seis!"

    mc "No hace falta que..."

    show yotsuba c2_radiante at pj_calla(0.75)
    show nino c2_sonriendo at pj_habla(0.45)
    with disolucion_lenta

    nino "Cinco votos contra uno. Perdiste."

    show nino c2_sonriendo at pj_calla(0.45)
    show ichika c2_guino at pj_habla(0.30)
    with disolucion_lenta

    ichika "Seis contra uno. Yo voté dos veces."

    show ichika c2_guino at pj_calla(0.30)
    show itsuki c2_orgullosa at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Esta vez me parece legal."

    play sound audio.sfx_rotulador volume 0.8
    narrador "Yotsuba se escribió la fecha en la muñeca, bien grande. Después, por si acaso, en la otra."

    show itsuki c2_orgullosa at pj_calla(0.90)
    show yotsuba c2_radiante at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡Ya está! ¡El año que viene la cuenta atrás empieza el 16 de marzo!"

    show yotsuba c2_radiante at pj_calla(0.75)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Pero hoy no tenemos ningún regalo para él."

    narrador "Hubo un silencio muy corto. Las cinco lo aprovecharon para tener la misma idea."

    ## Puente a G12: cada una le debe un rato con ella.

    show miku c2_neutral at pj_calla(0.60)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Nos trajiste cinco. Lo correcto es devolverte cinco."

    show itsuki c2_neutral at pj_calla(0.90)
    show ichika c2_sonriendo at pj_habla(0.30)
    with disolucion_lenta

    ichika "Uno cada una. Antes de que se acabe el día."

    show ichika c2_sonriendo at pj_calla(0.30)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "Y ni se te ocurra ayudar."

    ## Raiha queda de árbitro para los cinco momentos de G12.
    show nino c2_neutral at pj_calla(0.45)
    show raiha regano at pj_habla(0.10)
    with disolucion_lenta

    raiha "¡Yo vigilo! ¡Si ayuda, le pito falta!"

    narrador "Yotsuba le colgó al cuello el silbato del club de atletismo. Fue un error."

    play sound audio.sfx_silbato volume 0.6
    narrador "Raiha lo probó tres veces seguidas. Miku se puso los audífonos."

    show raiha regano at pj_calla(0.10)
    with disolucion_lenta

    narrador "Eran casi las 4. Raiha ya estaba buscando en la bolsa de arroz algo para envolverme a mí."

    mc_pensamiento "Había venido a cinco cumpleaños."

    mc_pensamiento "Me iba a ir de seis."

    jump cap2_cumple_g12


################################################################################
##  G12 · CUMPLEAÑOS 2: UN REGALO DE CADA UNA (movimientos 8 a 13)
##
##  Mov. 8  cap2_cumple_g12   Media hora sin hacer nada (Ichika). Minijuego i2, cita cálida.
##  Mov. 9  cap2_cumple_m9    Las piezas no se tiran (Miku). Minijuego m4, cita cálida.
##  Mov. 10 cap2_cumple_m10   El renglón (Yotsuba). Minijuego y3, cita cálida.
##  Mov. 11 cap2_cumple_m11   La primera (Nino). Minijuego n2, cita cálida.
##  Mov. 12 cap2_cumple_m12   Esto es una emergencia (Itsuki). Minijuego it2, cita cálida.
##  Mov. 13 cap2_cumple_m13   El sexto (las cinco). CG 46 con 2 o 3 beats cálidos; si no, lo envuelven a él.
##
##  Cada momento: entrada, el minijuego si su cita fue cálida, el regalo, un eco (el gesto de su
##  cita; sin cita, la ropa) y un tramo propio para cálida, tibia, fría y sin cita.
##  Auxiliares, solo de estas escenas: las cumple_* de aquí abajo.
################################################################################

default cumple_res = {}          # cumple_mj[h], o vacío si no se jugó
default cumple_datos = {}        # sus datos; leerlos con .get()
default cumple_ganado = False    # ganó el minijuego
default cumple_limpio = False    # ... sin ningún error
default cumple_hueco = None      # Ichika: ichika / dos / vacio
default cumple_cartel = None     # Miku: miku / dos / tocar; None si no se jugó
default cumple_ultima = None     # Nino: itsuki / nino / medias; None si no se jugó
default cumple_libreta = None    # Itsuki: nada / plan / mia; None si no se jugó
default cumple_eco = "ropa"      # el eco que toca en cada momento


################################################################################
##  MOV. 8 · MEDIA HORA SIN HACER NADA (Ichika)
################################################################################

label cap2_cumple_g12:

    $ punto_control()

    ## Viene del Mov. 7. Las horas: el horario va de 4:00 a 6:00.

    $ cumple_hueco = None

    scene bg_departamento_cumple
    with dissolve

    play music caos fadeout 1.0 fadein 1.0

    play sound audio.sfx_silbato volume 0.6
    narrador "A las 4 en punto, Raiha pitó. Itsuki se levantó. Creía que era la hora de comer."


    show raiha emocionada at pj_habla(0.10)
    show ichika c2_neutral at pj_calla(0.30)
    show nino c2_neutral at pj_calla(0.45)
    show miku c2_neutral at pj_calla(0.60)
    show yotsuba c2_neutral at pj_calla(0.75)
    show itsuki c2_neutral at pj_calla(0.90)
    with dissolve

    raiha "¡Empieza la segunda parte de la fiesta!"

    show raiha emocionada at pj_calla(0.10)
    show yotsuba c2_sonriendo at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡Con horario y todo! ¡Aquí está!"

    show yotsuba c2_sonriendo at pj_calla(0.75)
    show nino c2_arreglandose at pj_habla(0.45)
    with disolucion_lenta

    nino "Ese no vale. El bueno es el mío."

    show nino c2_arreglandose at pj_calla(0.45)
    show itsuki c2_orgullosa at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Disculpen. El horario es este."

    narrador "En la mesa acabaron cinco papeles. Cinco horarios distintos. Y todos empezaban a las 4."

    show itsuki c2_orgullosa at pj_calla(0.90)
    show ichika c2_sonriendo at pj_habla(0.30)
    with disolucion_lenta

    ichika "Qué trabajadoras. Yo el mío lo hice en dos segundos."

    show ichika c2_sonriendo at pj_calla(0.30)
    show yotsuba c2_sonriendo at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡El mío tiene 43 actividades! ¡Casi una cada tres minutos!"

    show yotsuba c2_sonriendo at pj_calla(0.75)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "El mío tiene una. Trivia de samuráis. Dos horas."

    show miku c2_neutral at pj_calla(0.60)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "En el mío nadie pisa mi cocina. También son dos horas."

    show nino c2_neutral at pj_calla(0.45)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "4:00, merienda. 4:30, merienda. 5:00, descanso. 5:30, merienda."

    mc "¿Para qué es el descanso?"

    show itsuki c2_orgullosa at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Para llegar con hambre a las 5:30."

    if ichika_beat_cap2 == "fria":

        show itsuki c2_orgullosa at pj_calla(0.90)
        show raiha preocupada at pj_habla(0.10)
        with disolucion_lenta

        raiha "En el de Ichika solo pone «platos»."

        show raiha preocupada at pj_calla(0.10)
        show ichika c2_sonriendo at pj_habla(0.30)
        with disolucion_lenta

        ichika "Alguien tiene que recogerlos."

    else:

        show itsuki c2_orgullosa at pj_calla(0.90)
        show raiha hablando at pj_habla(0.10)
        with disolucion_lenta

        raiha "¡Este está en blanco!"

        show raiha hablando at pj_calla(0.10)
        show ichika c2_guino at pj_habla(0.30)
        with disolucion_lenta

        ichika "Es el mío. Es una siesta."

    show raiha preocupada at pj_calla(0.10)
    show ichika c2_sonriendo at pj_calla(0.30)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "A las 4 yo ya estoy cocinando."

    show nino c2_neutral at pj_calla(0.45)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Y yo, a las 4, ya estoy probando."

    show itsuki c2_neutral at pj_calla(0.90)
    show yotsuba c2_saludando at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡A las 4, karaoke! ¡Y a las 4 y 3 minutos, limbo!"

    show yotsuba c2_saludando at pj_calla(0.75)
    show ichika c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    ichika "¿Tres minutos de karaoke? Yo tardo más en bostezar."

    show ichika c2_neutral at pj_calla(0.30)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "A las 4 estoy haciendo la primera pregunta. Se pide silencio."

    play sound audio.sfx_silbato volume 0.6
    narrador "Raiha pitó. Discutieron más alto. Raiha volvió a pitar."

    show miku c2_neutral at pj_calla(0.60)
    show raiha regano at pj_habla(0.10)
    with disolucion_lenta

    raiha "¡Falta! ¡Falta para todas!"

    ## --- Cita cálida: el horario lo cuadra él ---

    if ichika_visitada_cap2 and ichika_rama_cap2 == "calida":

        hide raiha
        with dissolve

        show ichika c2_sonriendo at pj_calla(0.10)
        show nino c2_neutral at pj_calla(0.30)
        show miku c2_neutral at pj_calla(0.50)
        show yotsuba c2_saludando at pj_calla(0.70)
        with mover

        play music cita_ichika fadeout 1.5 fadein 1.5

        narrador "Ichika juntó los cinco papeles, se apoyó en el brazo del sofá y me llamó con un dedo."

        scene bg_departamento_cumple
        with dissolve

        ## --- CG [NUEVO] · cg_ichika_cumple (A31, sección de Ichika). Solo cita cálida: sostiene 21 líneas ---
        ## Plano POV. Ichika sola, apoyada (no sentada: vale también para el beat frío) en el brazo del sofá del
        ## departamento decorado. El antifaz de ojos pintados, subido a la frente. Le tiende a la cámara un
        ## bolígrafo con la punta mordida; en la otra mano, unos papeles sin letras legibles. Ropa de calle,
        ## suéter caído del hombro izquierdo. Sonrisa pequeña. Luz de tarde y globos detrás. Sin el protagonista.
        ## Mientras no exista, la escena va con sprites, tal como está. Raiha, fuera de cuadro.

        show ichika c2_sonriendo at pj_habla(0.5)
        with dissolve

        ichika "Ven. Necesito un director."

        mc "La que dirige eres tú."

        show ichika c2_guino at pj_habla(0.5)
        with disolucion_lenta

        ichika "Es mi cumpleaños. Hoy mandas tú y yo me quejo."

        show ichika c2_guino at pj_calla(0.5)
        with disolucion_lenta

        narrador "Llevaba el antifaz en la frente. Me miraban cuatro ojos, y los cuatro esperaban algo."

        narrador "Sacó un bolígrafo. El de la punta mordida."

        if ichika_beat_cap2 == "calida":

            mc_pensamiento "En el restaurante tuve que pedírselo. Hoy me lo daba ella."

        elif ichika_beat_cap2 == "tibia":

            mc_pensamiento "En el restaurante no lo soltó ni para el postre. Hoy me lo daba ella."

        else:

            mc_pensamiento "Nunca la había visto prestarlo. Ni a sus hermanas."

        show ichika c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        ichika "Este horario lo cuadras tú. Yo solo te aviso si alguien choca."

        mc "Nino me prohibió ayudar."

        show ichika c2_guino at pj_habla(0.5)
        with disolucion_lenta

        ichika "Esto no es ayudar. Es un ensayo."

        raiha "¿Los ensayos cuentan?"

        show ichika c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        ichika "Nunca. Tu hermano ensayó seis veces cómo entrar por una puerta. No contó ninguna."

        raiha "...Bueno. ¡Pero los estoy viendo!"

        narrador "Fui a tomar el bolígrafo. Ichika no lo soltó. Nos quedamos los dos agarrados a él."

        show ichika c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        ichika "Imagínate un escenario. Todo oscuro y un solo foco."

        narrador "Bajó la voz. Para oírla tuve que acercarme. Creo que lo hizo por eso."

        ichika "De un lado, la sala. Del otro, la cocina. Y cinco hermanas que quieren entrar ya."

        mc "¿Y tú por dónde entras?"

        narrador "Ichika siempre tiene la respuesta lista. Esta vez tardó."

        show ichika c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        ichika "Por donde me pongas tú."

        mc_pensamiento "Hablaba del horario. Pero se había puesto roja, y los horarios no dan vergüenza."

        narrador "Por fin soltó el bolígrafo. Estaba tibio."

        ## --- Fin del CG · cg_ichika_cumple ---
        ## --- El minijuego: i2 (M06). Mientras no esté en CUMPLE_MJ_JUEGO, sigue como «saltado». ---

        if "ichika" in CUMPLE_MJ_JUEGO:

            play music ichika fadeout 1.5 fadein 1.0

            call mj_ejecutar(CUMPLE_MJ_JUEGO["ichika"], "ichika") from _call_mj_ejecutar_cumple_ichika

        ## Siempre con .get(): si se salta, los datos vienen vacíos.

        $ cumple_res = cumple_mj.get("ichika") or {}

        $ cumple_datos = cumple_res.get("datos") or {}

        $ cumple_ganado = cumple_res.get("resultado") == "ganado"

        $ cumple_limpio = cumple_res.get("fallos", 0) == 0 and cumple_datos.get("errores", 0) == 0

        if cumple_ganado:

            $ cumple_hueco = cumple_datos.get("hueco")

        scene bg_departamento_cumple
        with dissolve

        play music cita_ichika fadeout 1.5 fadein 1.5

        show ichika c2_neutral at pj_calla(0.10)
        show nino c2_neutral at pj_calla(0.30)
        show miku c2_neutral at pj_calla(0.50)
        show yotsuba c2_neutral at pj_calla(0.70)
        show itsuki c2_neutral at pj_calla(0.90)
        with dissolve

        if cumple_ganado and cumple_limpio:

            narrador "Dejé el horario en la mesa. Cuatro hermanas buscaron el fallo. No había."

            show ichika c2_radiante at pj_habla(0.10)
            with disolucion_lenta

            ichika "Ni un choque. Te robo para el club."

            show ichika c2_radiante at pj_calla(0.10)
            show nino c2_neutral at pj_habla(0.30)
            with disolucion_lenta

            nino "¿Lo hizo él? ¿Solo?"

            show nino c2_neutral at pj_calla(0.30)
            show ichika c2_guino at pj_habla(0.10)
            with disolucion_lenta

            ichika "Yo sostuve el foco."

        elif cumple_ganado:

            narrador "Al final cuadró. Los intentos de antes los doblé y me los guardé en el bolsillo."

            show ichika c2_radiante at pj_habla(0.10)
            with disolucion_lenta

            ichika "Hubo un momento en que a esta fiesta le faltaba una hermana y le sobraban dos."

            show ichika c2_radiante at pj_calla(0.10)
            show itsuki c2_neutral at pj_habla(0.90)
            with disolucion_lenta

            itsuki "Si yo estaba en dos sitios, me tocaba merendar en los dos."

            mc "Por eso lo corregí."

        else:

            narrador "Fui a buscar una hoja limpia para empezar. Cuando volví, el horario estaba hecho."

            mc "¿Y esto?"

            show ichika c2_guino at pj_habla(0.10)
            with disolucion_lenta

            ichika "Se cuadró solo. Es un bolígrafo buenísimo."

        ## --- La casilla vacía: datos["hueco"] ---

        show ichika c2_guino at pj_calla(0.10)
        show itsuki c2_neutral at pj_calla(0.90)
        show yotsuba c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Aquí hay media hora vacía! ¿Quién va ahí?"

        if cumple_hueco == "ichika":

            mc "Es de Ichika."

            show yotsuba c2_neutral at pj_calla(0.70)
            show ichika c2_sonriendo at pj_habla(0.10)
            with disolucion_lenta

            ichika "Y como es mío, lo puedo regalar. Toma."

        elif cumple_hueco == "dos":

            mc "Ichika y yo."

            narrador "A Raiha se le cayó el silbato de la boca."

            show yotsuba c2_neutral at pj_calla(0.70)
            show ichika c2_sonrojada at pj_habla(0.10)
            with disolucion_lenta

            ichika "...Es mi regalo. No pongan esa cara."

        elif cumple_hueco == "vacio":

            mc "Nadie. Se queda vacía."

            show yotsuba c2_neutral at pj_calla(0.70)
            show ichika c2_sonriendo at pj_habla(0.10)
            with disolucion_lenta

            ichika "Vacía. Justo lo que te iba a regalar."

        else:

            show yotsuba c2_neutral at pj_calla(0.70)
            show ichika c2_sonriendo at pj_habla(0.10)
            with disolucion_lenta

            ichika "Él. Es mi regalo."

    ## --- Sin cita cálida: lo junta Ichika, y lo tapa con un chiste ---

    else:

        hide raiha
        with dissolve

        show ichika c2_sonriendo at pj_calla(0.10)
        show nino c2_neutral at pj_calla(0.30)
        show miku c2_neutral at pj_calla(0.50)
        show yotsuba c2_saludando at pj_calla(0.70)
        with mover

        narrador "Ichika juntó los cinco papeles y los fue pasando mientras bostezaba. Le bastó un bostezo."

        show ichika c2_sonriendo at pj_habla(0.10)
        with disolucion_lenta

        ichika "Primero, karaoke: Yotsuba y yo. Mientras tanto, Nino y Miku friegan los platos."

        ichika "La trivia va justo después, cuando Yotsuba ya no tenga voz."

        show ichika c2_sonriendo at pj_calla(0.10)
        show miku c2_sonriendo at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Es una buena estrategia."

        show miku c2_sonriendo at pj_calla(0.50)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "¿Y mi cocina?"

        show nino c2_neutral at pj_calla(0.30)
        show ichika c2_sonriendo at pj_habla(0.10)
        with disolucion_lenta

        ichika "Tuya desde las 6. Itsuki merienda a las 5 y así llega viva a la cena."

        show ichika c2_sonriendo at pj_calla(0.10)
        show itsuki c2_orgullosa at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Acepto las condiciones."

        narrador "Lo escribió de corrido por detrás de su hoja. Cinco horarios en uno, y ninguna protestó."

        show itsuki c2_orgullosa at pj_calla(0.90)
        show yotsuba c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¿Cómo lo hiciste tan rápido?"

        show yotsuba c2_neutral at pj_calla(0.70)
        show ichika c2_guino at pj_habla(0.10)
        with disolucion_lenta

        ichika "Lo soñé esta mañana. Tú salías cantando. Fue una pesadilla."

        show ichika c2_guino at pj_calla(0.10)
        show yotsuba c2_radiante at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Salgo en sus sueños!"

        mc_pensamiento "Siempre le pone un chiste encima. Y nadie mira qué hay debajo."

        play music extraneza fadeout 1.5 fadein 1.5

        narrador "Quedaba una casilla vacía. Nino le puso el dedo encima."

        show yotsuba c2_radiante at pj_calla(0.70)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "Aquí te falta algo."

        show nino c2_neutral at pj_calla(0.30)
        show ichika c2_sonriendo at pj_habla(0.10)
        with disolucion_lenta

        ichika "No falta nada. Eso es mi regalo para él."

    ## --- El regalo de Ichika (común): media hora sin hacer nada ---

    show miku c2_neutral at pj_calla(0.50)
    show yotsuba c2_neutral at pj_calla(0.70)
    show itsuki c2_neutral at pj_calla(0.90)
    show ichika c2_sonriendo at pj_habla(0.10)
    with disolucion_lenta

    ichika "Media hora sin hacer nada. Ni clases, ni cuentas, ni levantarte a ayudar."

    mc "¿Nada de nada?"

    if ichika_beat_cap2 == "fria":

        ichika "Es facilísimo. Se lo he visto hacer a mucha gente."

    else:

        show ichika c2_guino at pj_habla(0.10)
        with disolucion_lenta

        ichika "Es mi especialidad. No se la enseño a cualquiera."

    show ichika c2_neutral at pj_calla(0.10)
    show yotsuba c2_neutral at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¿Y no puede ni saltar?"

    show yotsuba c2_neutral at pj_calla(0.70)
    show ichika c2_sonriendo at pj_habla(0.10)
    with disolucion_lenta

    ichika "Ni saltar."

    mc "¿Y si me aburro?"

    show ichika c2_guino at pj_habla(0.10)
    with disolucion_lenta

    ichika "Eso es que lo estás haciendo bien."

    ## --- La media hora: Raiha pita ---

    scene bg_departamento_cumple
    with dissolve

    narrador "Cuando llegó la hora, me sentaron en el sofá con un cojín detrás y otro encima."

    narrador "Aguanté un minuto. En la mesa había un vaso, justo en el borde."

    show raiha regano at pj_habla(0.30)
    show itsuki c2_neutral at pj_calla(0.70)
    with dissolve

    raiha "¡Falta! ¡Ibas a recoger el vaso!"

    mc "Solo lo estaba mirando."

    raiha "¡Lo mirabas para recogerlo!"

    mc "Es que se va a caer."

    narrador "Itsuki se bebió el vaso entero y lo dejó en el mismo sitio."

    show raiha regano at pj_calla(0.30)
    show itsuki c2_orgullosa at pj_habla(0.70)
    with disolucion_lenta

    itsuki "Ya no hay peligro."

    play sound audio.sfx_silbato volume 0.6
    narrador "Moví un pie. Sonó el silbato."

    show itsuki c2_orgullosa at pj_calla(0.70)
    show raiha regano at pj_habla(0.30)
    with disolucion_lenta

    raiha "¡Ese pie iba para la cocina!"

    mc_pensamiento "Era verdad. Y yo que pensaba que lo difícil era el examen nacional."

    ## --- Eco: el gesto de su cita; sin cita, la ropa ---

    $ cumple_eco = "ropa"

    if ichika_visitada_cap2:

        $ cumple_eco = gesto_cap2.get("ichika", "ropa")

    ## El minijuego ya cobra «apunte» en su intro: en la cálida sale la ropa.

    if ichika_visitada_cap2 and ichika_rama_cap2 == "calida" and cumple_eco == "apunte":

        $ cumple_eco = "ropa"

    scene bg_departamento_cumple
    with dissolve

    show ichika c2_sonriendo at pj_habla(0.5)
    with dissolve

    ichika "¿Cómo vas?"

    mc "Dos faltas en dos minutos."

    show ichika c2_guino at pj_habla(0.5)
    with disolucion_lenta

    ichika "Es el récord de la casa. Y eso que aquí vive Yotsuba."

    if cumple_eco == "luz":

        narrador "Ichika corrió las cortinas y dejó prendida solo la lámpara del sofá."

        mc "Esa idea era mía."

        ichika "Te avisé de que te la iba a robar."

    elif cumple_eco == "publico":

        narrador "Ichika se me puso delante, con los brazos cruzados, y se quedó mirándome."

        mc "¿Qué haces?"

        show ichika c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        ichika "De público. Tú me viste una escena entera. Ahora me toca a mí."

        mc "No estoy haciendo nada."

        show ichika c2_guino at pj_habla(0.5)
        with disolucion_lenta

        ichika "Y te está saliendo de maravilla."

    elif cumple_eco == "apunte":

        narrador "Ichika escribió algo en el borde del horario y le dobló la esquina."

        mc "¿Qué pusiste?"

        show ichika c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        ichika "«Toma 1.» Cuando te salga la buena, te la apunto. Se hace así, ¿no?"

    elif cumple_eco == "ropa" and atuendo_cap2.get("ichika") == "detalle":

        show ichika c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        ichika "Hoy tampoco estoy haciendo de nadie, por si te lo preguntabas."

        mc "Ya lo sé. Esa ropa es tuya."

        narrador "Se subió el suéter al hombro. Se le volvió a caer. Lo dejó así."

    elif cumple_eco == "ropa" and atuendo_cap2.get("ichika") == "bonito":

        show ichika c2_guino at pj_calla(0.30)
        with mover

        show nino c2_neutral at pj_calla(0.70)
        with dissolve

        show ichika c2_guino at pj_habla(0.30)
        with disolucion_lenta

        ichika "¿Hoy no me dices nada de la ropa? En el acuario fuiste más amable."

        mc "Te queda muy bien."

        ichika "Más alto. Que Nino está cerca."

        show ichika c2_guino at pj_calla(0.30)
        show nino c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        nino "Te oí las dos veces, Ichika."

        hide nino
        with dissolve

        show ichika c2_guino at pj_calla(0.5)
        with mover

    elif cumple_eco == "ropa" and atuendo_cap2.get("ichika") == "practico":

        show ichika c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        ichika "Tenías razón con mi ropa. Es cómoda."

        if ichika_beat_cap2 == "fria":

            mc "¿Para descansar?"

            show ichika c2_guino at pj_habla(0.5)
            with disolucion_lenta

            ichika "Para ir y volver de la cocina. Llevo quince viajes."

        else:

            mc "¿La pusiste a prueba?"

            show ichika c2_guino at pj_habla(0.5)
            with disolucion_lenta

            ichika "Tres siestas. Las pasó todas."

    ## --- Según su cita ---

    if ichika_visitada_cap2 and ichika_rama_cap2 == "calida":

        if ichika_beat_cap2 == "fria":

            narrador "Ichika se apoyó detrás de mí, en el respaldo. Llevaba una bandeja en la mano."

        else:

            narrador "Ichika se dejó caer a mi lado. En el sofá sobraba sitio. No lo usó."

        show ichika c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        ichika "Espalda recta y manos en las rodillas. Así te sentaste en mi escenario el primer día."

        mc "Es mi postura de no hacer nada."

        show ichika c2_guino at pj_habla(0.5)
        with disolucion_lenta

        ichika "Es tu postura de esperar al dentista."

        narrador "Me empujó la frente con un dedo hasta que apoyé la cabeza."

        show ichika c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        ichika "Ahora cierra los ojos."

        mc "¿Y si me duermo?"

        show ichika c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        ichika "Duérmete. Yo te dejo la luz prendida."

        narrador "No supe qué cara poner. Por suerte, ya tenía los ojos cerrados."

        scene bg_departamento_cumple
        with dissolve

    elif ichika_visitada_cap2 and ichika_rama_cap2 == "tibia":

        show ichika c2_guino at pj_habla(0.5)
        with disolucion_lenta

        ichika "Lo haces fatal. A ver, te ayudo con el papel."

        ichika "Escena uno: un chico descansa en un sofá. ¡Acción!"

        narrador "Descansé lo mejor que pude."

        show ichika c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        ichika "Corten. ¿Por qué respiras así?"

        mc "¿Así cómo?"

        show ichika c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        ichika "Como si te cobraran el aire."

        show ichika c2_sonriendo at pj_calla(0.70)
        with mover

        show raiha hablando at pj_habla(0.30)
        with dissolve

        raiha "¿Eso no es trabajar?"

        show raiha hablando at pj_calla(0.30)
        show ichika c2_guino at pj_habla(0.70)
        with disolucion_lenta

        ichika "No, Raiha. Es actuar."

        show ichika c2_guino at pj_calla(0.70)
        show raiha hablando at pj_habla(0.30)
        with disolucion_lenta

        raiha "¿Y le pagas?"

        show raiha hablando at pj_calla(0.30)
        show ichika c2_sonriendo at pj_habla(0.70)
        with disolucion_lenta

        ichika "No."

        show ichika c2_sonriendo at pj_calla(0.70)
        show raiha regano at pj_habla(0.30)
        with disolucion_lenta

        raiha "¡Entonces es ayudar!"

        hide raiha
        with dissolve

        show ichika c2_sonriendo at pj_habla(0.5)
        with mover

        narrador "A la sexta toma se me fue la cabeza para atrás. Ichika no gritó «corten»."

        narrador "Abrí un ojo. Se había agachado para verme de cerca."

        show ichika c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        ichika "Oye. Lo que te iba a contar aquel día, a la salida..."

        play sound audio.sfx_silbato volume 0.6
        narrador "Sonó el silbato."

        show ichika c2_sonrojada at pj_calla(0.70)
        with mover

        show raiha emocionada at pj_habla(0.30)
        with dissolve

        raiha "¡Abrió un ojo! ¡Falta!"

        show raiha emocionada at pj_calla(0.30)
        show ichika c2_sonriendo at pj_habla(0.70)
        with disolucion_lenta

        ichika "...Nada. Que ya te sale."

        hide raiha
        with dissolve

        show ichika c2_sonriendo at pj_calla(0.5)
        with mover

        mc_pensamiento "Con este ya iban dos «nada». Los dos sonaban a otra cosa."

        scene bg_departamento_cumple
        with dissolve

    elif ichika_visitada_cap2 and ichika_rama_cap2 == "fria":

        narrador "Ichika me trajo un té, me acomodó el cojín y puso un cronómetro en la mesa."

        show ichika c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        ichika "Treinta minutos. Si necesitas algo, me avisas."

        mc_pensamiento "Me sentí en un hotel. Uno bueno, de los que no puedo pagar."

        mc "¿Y si necesito que te sientes un rato?"

        ichika "Eso no lo tenemos en la carta."

        show ichika c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        ichika "¿Me sostienes la bandeja un segundo? No es ayudar. Es decorar."

        narrador "Se la sostuve. Raiha dio una vuelta entera a mi alrededor, muy seria."

        show ichika c2_neutral at pj_calla(0.70)
        with mover

        show raiha regano at pj_habla(0.30)
        with dissolve

        raiha "Decora poco. ¡Falta!"

        hide raiha
        with dissolve

        show ichika c2_radiante at pj_habla(0.5)
        with mover

        narrador "A Ichika se le escapó la risa. La de verdad. Se tapó la boca enseguida."

        show ichika c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        ichika "Perdón. La anfitriona no se ríe de los invitados."

        mc "Por mí, que se ría."

        narrador "No me contestó. Pero al cronómetro le puso cinco minutos más."

        scene bg_departamento_cumple
        with dissolve

    else:

        scene bg_departamento_cumple
        with dissolve

        show ichika c2_neutral at pj_calla(0.10)
        show nino c2_neutral at pj_calla(0.30)
        show miku c2_neutral at pj_calla(0.50)
        show yotsuba c2_neutral at pj_calla(0.70)
        show itsuki c2_neutral at pj_calla(0.90)
        with dissolve

        narrador "Nino e Itsuki se pararon delante del sofá a mirarme."

        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "Cinco minutos. Más no aguanta."

        show nino c2_neutral at pj_calla(0.30)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Yo digo ocho. Es una persona disciplinada."

        mc "Las estoy oyendo."

        show itsuki c2_neutral at pj_calla(0.90)
        show ichika c2_guino at pj_habla(0.10)
        with disolucion_lenta

        ichika "Tú no oyes nada. Estás descansando."

        show ichika c2_guino at pj_calla(0.10)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Está moviendo un ojo."

        show miku c2_neutral at pj_calla(0.50)
        show ichika c2_sonriendo at pj_habla(0.10)
        with disolucion_lenta

        ichika "Eso es cosa del ojo. Él no tiene la culpa."

        narrador "Al cuarto minuto, el globo que había colgado Ichika se despegó y cayó a mis pies."

        play sound audio.sfx_silbato volume 0.6
        narrador "Lo recogí. Fue un reflejo. Sonó el silbato."

        show ichika c2_sonriendo at pj_calla(0.30)
        show nino c2_neutral at pj_calla(0.45)
        show miku c2_neutral at pj_calla(0.60)
        show yotsuba c2_neutral at pj_calla(0.75)
        with mover

        show raiha emocionada at pj_habla(0.10)
        with dissolve

        raiha "¡Falta! ¡Cuatro minutos!"

        show raiha emocionada at pj_calla(0.10)
        show ichika c2_sonriendo at pj_habla(0.30)
        with disolucion_lenta

        ichika "No fue ayudar, Raiha. El globo quería descansar y él le hizo sitio."

        show ichika c2_sonriendo at pj_calla(0.30)
        show raiha regano at pj_habla(0.10)
        with disolucion_lenta

        raiha "¡Con las manos!"

        show raiha regano at pj_calla(0.10)
        show nino c2_sonriendo at pj_habla(0.45)
        with disolucion_lenta

        nino "Gané yo. ¿Qué nos apostamos?"

        show nino c2_sonriendo at pj_calla(0.45)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Nada. No me dejaste elegir la comida."

        scene bg_departamento_cumple
        with dissolve

    ## --- El final, según su beat. Cálido: se duerme y sus hermanas la tapan ---

    if ichika_beat_cap2 == "calida":

        ## Ichika, dormida: sin sprite.

        play music tregua fadeout 2.0 fadein 2.0

        narrador "Al rato, Ichika dejó de hacer chistes. Eso no pasa nunca."

        if ichika_visitada_cap2 and ichika_rama_cap2 == "calida":

            narrador "Seguía a mi lado, con el antifaz puesto. Me había agarrado un dedo para que no me fuera."

        else:

            narrador "Estaba en la otra punta del sofá, con el antifaz puesto y los ojos pintados abiertos."

        show nino c2_neutral at pj_habla(0.30)
        show miku c2_neutral at pj_calla(0.50)
        show yotsuba c2_neutral at pj_calla(0.70)
        show itsuki c2_neutral at pj_calla(0.90)
        with dissolve

        nino "Ichika, ese chiste ya lo hiciste."

        narrador "Ichika no contestó. El antifaz tampoco."

        show nino c2_neutral at pj_calla(0.30)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Creo que esta vez es de verdad."

        show miku c2_neutral at pj_calla(0.50)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Hay que comprobarlo. Ichika, te toca lavar los platos."

        narrador "No se movió."

        itsuki "No sirve. Despierta habría hecho lo mismo."

        narrador "Yotsuba le acercó la oreja a la boca y esperó."

        show itsuki c2_neutral at pj_calla(0.90)
        show yotsuba c2_radiante at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "Está roncando. Bajito y bonito."

        narrador "Raiha fue a pitar el final de la media hora. Nino le tapó el silbato con el dedo."

        show yotsuba c2_radiante at pj_calla(0.70)
        show nino c2_sonrojada at pj_habla(0.30)
        with disolucion_lenta

        nino "Si la despiertas, te quedas sin hamburguesa."

        show nino c2_sonrojada at pj_calla(0.30)
        with disolucion_lenta

        narrador "Nino trajo una manta y la tapó hasta la barbilla. Protestando, pero en voz baja."

        narrador "Yotsuba le puso otra encima. Itsuki, un sándwich al lado, por si se despertaba con hambre."

        narrador "Miku le giró un poco la cabeza, con mucho cuidado."

        show miku c2_sonriendo at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Así mira a la pared. Da menos miedo."

        if cumple_hueco == "ichika":

            mc_pensamiento "El hueco era suyo. Lo estaba usando hasta el último minuto."

        elif cumple_hueco == "dos":

            mc_pensamiento "El hueco era de los dos. Mi mitad la pasé sin mover ni el dedo."

        elif cumple_hueco == "vacio":

            mc_pensamiento "El hueco se quedó vacío. Y nadie vino a preguntarle qué hacía en él."

        mc_pensamiento "Una tarde libre al año, me contó una vez. Con esta ya llevaba dos."

        narrador "La media hora se terminó hacía rato. No avisó nadie."

        scene bg_departamento_cumple
        with dissolve

    ## Tibio: llena el hueco con otra cosa.

    elif ichika_beat_cap2 == "tibia":

        show ichika c2_neutral at pj_calla(0.10)
        show nino c2_neutral at pj_calla(0.30)
        show miku c2_neutral at pj_calla(0.50)
        show yotsuba c2_neutral at pj_calla(0.70)
        show itsuki c2_neutral at pj_calla(0.90)
        with dissolve

        narrador "Ichika aguantó más que yo. Siete minutos. Después alargó la mano hacia el bolígrafo."

        narrador "En la casilla vacía escribió «Nada»." 
        
        narrador "Debajo: «1. Sentarse. 2. No pensar. 3. Cambiar de cojín»."

        mc "Eso es un plan."

        show ichika c2_sonriendo at pj_habla(0.10)
        with disolucion_lenta

        ichika "Es un plan para no hacer nada."

        show ichika c2_sonriendo at pj_calla(0.10)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Le pusiste horario a descansar."

        show miku c2_neutral at pj_calla(0.50)
        show ichika c2_guino at pj_habla(0.10)
        with disolucion_lenta

        ichika "¡Con descansos!"

        show ichika c2_guino at pj_calla(0.10)
        show yotsuba c2_saludando at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¿¡Puedo no hacer nada con ustedes!?"

        show yotsuba c2_saludando at pj_calla(0.70)
        show ichika c2_sonriendo at pj_habla(0.10)
        with disolucion_lenta

        ichika "Claro. Entras en el segundo turno. Itsuki, tú traes los cojines."

        if cumple_hueco == "ichika":

            mc "Ese hueco era para ti."

            show ichika c2_guino at pj_habla(0.10)
            with disolucion_lenta

            ichika "Por eso puedo poner lo que quiera."

        elif cumple_hueco == "dos":

            show ichika c2_guino at pj_habla(0.10)
            with disolucion_lenta

            ichika "Tú vas en el primero. Yo dirijo. Así seguimos siendo dos."

        elif cumple_hueco == "vacio":

            mc "Lo había dejado vacío."

            ichika "Y pone «Nada». Casi no lo toqué."

        show ichika c2_guino at pj_calla(0.10)
        with disolucion_lenta

        narrador "Diez minutos después descansábamos por turnos. Raiha pitaba los relevos."

        narrador "El sofá estaba lleno. Ichika dirigía, de pie, con el papel en la mano."

        mc_pensamiento "Había turno para todos. Miré la lista dos veces. El suyo no estaba."

        scene bg_departamento_cumple
        with dissolve

    ## Frío: de pie, repartiendo.

    else:

        show ichika c2_sonriendo at pj_calla(0.10)
        show nino c2_neutral at pj_calla(0.30)
        show miku c2_neutral at pj_calla(0.50)
        show yotsuba c2_neutral at pj_calla(0.70)
        show itsuki c2_neutral at pj_calla(0.90)
        with dissolve

        narrador "Ichika pasó seis veces por delante del sofá. Las conté. No tenía otra cosa que hacer."

        narrador "Trajo té. Trajo servilletas. Se llevó el té. Trajo otro té."

        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "Ichika. Siéntate."

        show nino c2_neutral at pj_calla(0.30)
        show ichika c2_guino at pj_habla(0.10)
        with disolucion_lenta

        ichika "Enseguida."

        show ichika c2_guino at pj_calla(0.10)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Ese «enseguida» ya cumplió dos horas."

        mc "Aquí hay sitio."

        show itsuki c2_neutral at pj_calla(0.90)
        show ichika c2_sonriendo at pj_habla(0.10)
        with disolucion_lenta

        ichika "Es tu media hora. Si me siento, te la gasto."

        if ichika_visitada_cap2 and ichika_rama_cap2 == "calida":

            scene bg_departamento_cumple
            with dissolve

            show ichika c2_neutral at pj_calla(0.5)
            with dissolve

            narrador "A la séptima vuelta dejó la bandeja en la mesa. Por primera vez en todo el día."

            if cumple_hueco == "ichika":

                show ichika c2_neutral at pj_habla(0.5)
                with disolucion_lenta

                ichika "Este hueco era mío, ¿no? Me quedo un minuto."

            elif cumple_hueco == "dos":

                show ichika c2_neutral at pj_habla(0.5)
                with disolucion_lenta

                ichika "Vengo a gastar mi mitad. Un minuto."

            else:

                show ichika c2_neutral at pj_habla(0.5)
                with disolucion_lenta

                ichika "Un minuto. Y que conste que no estoy haciendo nada."

            narrador "Se quedó de pie a mi lado, con las manos vacías. No sabía dónde ponerlas."

            narrador "Fue un minuto exacto. Después volvió a levantar la bandeja."

            scene bg_departamento_cumple
            with dissolve

        else:

            narrador "Y se fue a llevarle algo a Miku, que no había pedido nada."

            scene bg_departamento_cumple
            with dissolve

        mc_pensamiento "Me había regalado justo lo que ella no se toma nunca."

    ## --- Puente al Mov. 9 ---

    narrador "Raiha pegó el horario en la pared con medio rollo de cinta."

    show nino c2_neutral at pj_calla(0.30)
    show itsuki c2_neutral at pj_habla(0.70)
    with dissolve

    itsuki "El siguiente regalo es el de Miku. ¿Alguien la ha visto?"

    narrador "De la cocina venía un olor dulce. Nino lo olió, y se le cambió la cara."

    show itsuki c2_neutral at pj_calla(0.70)
    show nino c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    nino "Mi horno."

    jump cap2_cumple_m9


################################################################################
##  MOV. 9 · LAS PIEZAS NO SE TIRAN (Miku)
################################################################################

label cap2_cumple_m9:

    $ cumple_cartel = None

    ## Viene del Mov. 8. El horno estaba a 230 por las papas de Nino: el minijuego lo nombra.

    scene bg_cocina
    with dissolve

    if miku_beat_cap2 == "tibia":

        play music incomodo fadeout 1.5 fadein 1.5

    elif miku_visitada_cap2 and miku_rama_cap2 == "calida":

        play music cita_miku fadeout 1.5 fadein 1.5

    else:

        play music miku fadeout 1.5 fadein 1.5

    narrador "Miku estaba sentada en el suelo, delante del horno. Lo vigilaba con la lupa."

    show ichika c2_neutral at pj_calla(0.10)
    show nino c2_neutral at pj_habla(0.30)
    show miku c2_neutral at pj_calla(0.50)
    show yotsuba c2_neutral at pj_calla(0.70)
    show itsuki c2_neutral at pj_calla(0.90)
    with dissolve

    nino "Miku. Ese horno estaba a 230. Con mis papas dentro."

    show nino c2_neutral at pj_calla(0.30)
    show miku c2_neutral at pj_habla(0.50)
    with disolucion_lenta

    miku_c2 "Las saqué. Están descansando en la mesa."

    show miku c2_neutral at pj_calla(0.50)
    show itsuki c2_orgullosa at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Las papas están en buenas manos."

    narrador "Itsuki tenía una en cada mano. Nino contó la bandeja y prefirió no enterarse."

    if ichika_beat_cap2 == "calida":

        ## Viene dormida del Mov. 8, con las dos mantas.

        narrador "Hasta Ichika se había despertado con el olor. Llevaba una manta de capa y otra arrastrando."

        show itsuki c2_orgullosa at pj_calla(0.90)
        show ichika c2_neutral at pj_habla(0.10)
        with disolucion_lenta

        ichika "Estaba soñando con una castella. Abrí los ojos y seguía oliendo."

    show ichika c2_neutral at pj_calla(0.10)
    show itsuki c2_orgullosa at pj_calla(0.90)
    show yotsuba c2_neutral at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¿Y esto qué es?"

    narrador "Al lado de las papas había tres castellas pequeñas, en fila. Las tres habían salido mal."

    show yotsuba c2_neutral at pj_calla(0.70)
    show ichika c2_neutral at pj_habla(0.10)
    with disolucion_lenta

    ichika "¿Tres? ¿De dónde sacaste el tiempo?"

    show ichika c2_neutral at pj_calla(0.10)
    show miku c2_neutral at pj_habla(0.50)
    with disolucion_lenta

    miku_c2 "De la trivia. No vino nadie."

    show miku c2_neutral at pj_calla(0.50)
    show ichika c2_guino at pj_habla(0.10)
    with disolucion_lenta

    ichika "Qué pena. Yo justo estaba ocupada."

    show ichika c2_guino at pj_calla(0.10)
    show yotsuba c2_neutral at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¿¡Ya era la hora de la trivia!?"

    ## --- Por qué hace otra, según su beat ---

    if miku_beat_cap2 == "calida":

        show yotsuba c2_neutral at pj_calla(0.70)
        show miku c2_sonriendo at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "La de la merienda se acabó en seis minutos. Quiero ver si me sale otra vez."

        show miku c2_sonriendo at pj_calla(0.50)
        show itsuki c2_radiante at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Apoyo la investigación."

        show itsuki c2_radiante at pj_calla(0.90)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "¿Y con qué huevos? Porque los míos los conté esta mañana."

        show nino c2_neutral at pj_calla(0.30)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Los compré yo. Once. Te los debía."

        show miku c2_neutral at pj_calla(0.50)
        show nino c2_sonrojada at pj_habla(0.30)
        with disolucion_lenta

        nino "...No hacía falta."

        show nino c2_sonrojada at pj_calla(0.30)
        show miku c2_escondida at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Ya usé la mayoría."

        show miku c2_escondida at pj_calla(0.50)
        show ichika c2_guino at pj_habla(0.10)
        with disolucion_lenta

        ichika "Fue un gesto precioso. Mientras duró."

        narrador "Me agaché a mirar el horno. Miku me apartó la mano de la rueda."

        show ichika c2_guino at pj_calla(0.10)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Esta vez no me ayudes con el horno."

        mc_pensamiento "Anteayer me pidió que no la dejara ponerlo a 230. Ya no me necesitaba."

    elif miku_beat_cap2 == "tibia":

        ## Se entera de lo de la sal. Su trozo quedó entero en G11, Mov. 4.

        show yotsuba c2_neutral at pj_calla(0.70)
        show miku c2_sonriendo at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Estoy haciendo más. Como la de antes les gustó tanto."

        narrador "Cuatro hermanas dieron un paso atrás. Raiha dio dos."

        show miku c2_sonriendo at pj_calla(0.50)
        show yotsuba c2_sonrojada at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡No hace falta! ¡De verdad!"

        show yotsuba c2_sonrojada at pj_calla(0.70)
        show ichika c2_sonriendo at pj_habla(0.10)
        with disolucion_lenta

        ichika "Yo me iba a dormir."

        show ichika c2_sonriendo at pj_calla(0.10)
        show itsuki c2_sonrojada at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Y yo estoy llena."

        narrador "Se quedaron todas quietas. Itsuki, la primera. Se había oído."

        show itsuki c2_sonrojada at pj_calla(0.90)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Tú nunca dices eso."

        show miku c2_neutral at pj_calla(0.50)
        show itsuki c2_sonrojada at pj_habla(0.90)
        with disolucion_lenta

        itsuki "..."

        show itsuki c2_sonrojada at pj_calla(0.90)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Y se acabaron dos jarras de agua."

        narrador "Su trozo de la merienda seguía en un plato, entero. Miku se levantó y agarró un tenedor."

        show ichika c2_sonriendo at pj_calla(0.30)
        show nino c2_neutral at pj_calla(0.45)
        show miku c2_neutral at pj_calla(0.60)
        show yotsuba c2_sonrojada at pj_calla(0.75)
        with mover

        show raiha preocupada at pj_habla(0.10)
        with dissolve

        raiha "¡Falta! ¡Falta! ¡Eso no se puede comer!"

        narrador "Nunca había pitado con tanto cariño."

        hide raiha
        with dissolve

        show ichika c2_sonriendo at pj_calla(0.10)
        show nino c2_neutral at pj_calla(0.30)
        show miku c2_neutral at pj_calla(0.50)
        show yotsuba c2_sonrojada at pj_calla(0.70)
        with mover

        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "¿Está malo?"

        show miku c2_neutral at pj_calla(0.50)
        with disolucion_lenta

        narrador "Me lo preguntó a mí. Anteayer esperaba la misma respuesta, y me callé."

        mc "Pruébalo tú. Es lo que debí contestarte."

        narrador "Crujió. Miku masticó despacio, con la vista fija en la pared."

        show miku c2_escondida at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Está salado."

        miku_c2 "Y quemado. Y crudo."

        narrador "Giró la cabeza hacia los dos frascos blancos de Nino. Idénticos, sin etiqueta."

        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Era el otro frasco."

        show miku c2_neutral at pj_calla(0.50)
        show nino c2_sonrojada at pj_habla(0.30)
        with disolucion_lenta

        nino "Mañana les pongo nombre."

        show nino c2_sonrojada at pj_calla(0.30)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Las tres cosas en el mismo pastel. Técnicamente, tiene mérito."

        show itsuki c2_neutral at pj_calla(0.90)
        show miku c2_escondida at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "¿Y se lo comieron todo? ¿Por qué?"

        narrador "Ninguna quería ser la primera en contestar. Fue Nino. Se lo explicó a las papas."

        show miku c2_escondida at pj_calla(0.50)
        show nino c2_sonrojada at pj_habla(0.30)
        with disolucion_lenta

        nino "Porque lo hiciste tú, tonta."

        narrador "Miku se tapó la cara con las dos manos. Le temblaban los hombros."

        show nino c2_sonrojada at pj_calla(0.30)
        show yotsuba c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡No llores! ¡Me como otro! ¡Me como dos!"

        show yotsuba c2_neutral at pj_calla(0.70)
        show miku c2_radiante at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Itsuki repitió."

        narrador "No lloraba. Se reía tanto que casi no se le entendió."

        show miku c2_radiante at pj_calla(0.50)
        show itsuki c2_orgullosa at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Fue un honor. Y fue horrible."

        show itsuki c2_orgullosa at pj_calla(0.90)
        show miku c2_sonriendo at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Entonces hago otra. Rica de verdad. Y esta la pruebo yo primero."

    else:

        ## Se destapa lo de la tienda (G11, Mov. 4).

        show yotsuba c2_neutral at pj_calla(0.70)
        show itsuki c2_radiante at pj_habla(0.90)
        with disolucion_lenta

        itsuki "¡Una castella! ¿¡Volvió a abrir la tienda!?"

        show itsuki c2_radiante at pj_calla(0.90)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "No hay tienda. La tienda era yo."

        narrador "A Itsuki se le cayó una papa. No la recogió. Así de grave era."

        show miku c2_neutral at pj_calla(0.50)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Le guardé un minuto de silencio."

        show itsuki c2_neutral at pj_calla(0.90)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Lo vi. Me gustó."

        show miku c2_neutral at pj_calla(0.50)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "Once huevos. Lo sabía."

        show nino c2_neutral at pj_calla(0.30)
        show ichika c2_sonriendo at pj_habla(0.10)
        with disolucion_lenta

        ichika "¿Hiciste un pastel perfecto y no presumiste? Yo habría dado entrevistas."

        show ichika c2_sonriendo at pj_calla(0.10)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Lo hice con instrucciones. Una detrás de otra. No parecía mío."

        mc_pensamiento "Las instrucciones eran mías. Nunca me habían dado tanta vergüenza."

        mc "¿Quieres que...?"

        miku_c2 "No. Esta quiero hacerla mal yo sola."

        show miku c2_sonriendo at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Hasta que salga bien."

    ## --- Las piezas no se tiran (común) ---

    if miku_beat_cap2 == "tibia":

        if miku_visitada_cap2 and miku_rama_cap2 == "calida":

            play music cita_miku fadeout 1.5 fadein 1.5

        else:

            play music miku fadeout 1.5 fadein 1.5

    narrador "Nino fue a tirar las tres castellas. Miku se puso delante con los brazos abiertos."

    show ichika c2_neutral at pj_calla(0.10)
    show nino c2_neutral at pj_calla(0.30)
    show itsuki c2_neutral at pj_calla(0.90)
    show miku c2_neutral at pj_habla(0.50)
    with disolucion_lenta

    miku_c2 "Las piezas no se tiran. Se examinan."

    show miku c2_neutral at pj_calla(0.50)
    show nino c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    nino "Esto no es un museo, Miku. Es mi cocina."

    show nino c2_neutral at pj_calla(0.30)
    show miku c2_neutral at pj_habla(0.50)
    with disolucion_lenta

    miku_c2 "Hoy es las dos cosas. Él se queda conmigo."

    show miku c2_neutral at pj_calla(0.50)
    show ichika c2_guino at pj_habla(0.10)
    with disolucion_lenta

    ichika "¿Él sí y nosotras no?"

    show ichika c2_guino at pj_calla(0.10)
    show miku c2_neutral at pj_habla(0.50)
    with disolucion_lenta

    miku_c2 "Ustedes se comen las piezas."

    ## --- La excusa: las leyes de Takeda ---

    show ichika c2_guino at pj_calla(0.30)
    show nino c2_neutral at pj_calla(0.45)
    show miku c2_neutral at pj_calla(0.60)
    show yotsuba c2_neutral at pj_calla(0.75)
    with mover

    show raiha regano at pj_habla(0.10)
    with dissolve

    raiha "¡Alto! ¡Él no puede ayudar!"

    show raiha regano at pj_calla(0.10)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Solo va a mirar."

    show miku c2_neutral at pj_calla(0.60)
    show raiha regano at pj_habla(0.10)
    with disolucion_lenta

    raiha "¡Mirar también cuenta! ¡Con el vaso contó!"

    show raiha regano at pj_calla(0.10)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Takeda escribió 57 leyes. Ninguna prohíbe mirar castellas."

    show miku c2_neutral at pj_calla(0.60)
    show raiha hablando at pj_habla(0.10)
    with disolucion_lenta

    raiha "A ver el libro."

    narrador "Miku subió a su cuarto y bajó con el libro. Raiha le pidió también la lupa."

    narrador "Lo revisó página por página, con el ojo gigante pegado al papel."

    show raiha preocupada at pj_habla(0.10)
    with disolucion_lenta

    raiha "No entiendo nada."

    show raiha preocupada at pj_calla(0.10)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Es japonés antiguo."

    show miku c2_neutral at pj_calla(0.60)
    show raiha hablando at pj_habla(0.10)
    with disolucion_lenta

    raiha "¿Y habla de ayudar?"

    show raiha hablando at pj_calla(0.10)
    show miku c2_sonriendo at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Habla de mandar. Si quien manda rompe una ley, cualquiera puede reclamarle."

    show miku c2_sonriendo at pj_calla(0.60)
    show raiha hablando at pj_habla(0.10)
    with disolucion_lenta

    raiha "¿Y quién manda aquí?"

    show raiha hablando at pj_calla(0.10)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Tú tienes el silbato."

    narrador "Raiha se puso derecha. Creció dos centímetros de golpe."

    show miku c2_neutral at pj_calla(0.60)
    show raiha emocionada at pj_habla(0.10)
    with disolucion_lenta

    raiha "¡Se queda! ¡Las demás, fuera!"

    narrador "Nino fue la última en salir. Era su cocina, y la acababan de echar."

    ## --- Según su cita: lo que pasa mientras se hornea ---

    if miku_visitada_cap2 and miku_rama_cap2 == "calida":

        scene bg_cocina
        with dissolve

        ## --- CG [NUEVO] · cg_miku_cumple (A31, sección de Miku). Solo cita cálida: sostiene unas 20 líneas ---
        ## Miku sola, en la cocina, de cerca: sostiene con las dos manos, a la altura del pecho, una castella
        ## pequeña y hundida, como si fuera una pieza de museo. Mira a la cámara, tranquila y un poco roja, con
        ## harina en una mejilla. Ropa de calle, audífonos al cuello. Detrás, desenfocadas, otras dos castellas
        ## en la mesa y la luz de tarde en la ventana. Sin el protagonista.
        ## Mientras no exista, la escena va con sprites, tal como está.

        show miku c2_neutral at pj_habla(0.5)
        with dissolve

        narrador "Miku levantó la castella más hundida con las dos manos, como si fuera de porcelana."

        miku_c2 "Siglo XXI. Autora desconocida."

        mc "La autora tiene harina en la mejilla."

        show miku c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        miku_c2 "Déjala. Es parte de la pieza."

        if miku_beat_cap2 == "calida":

            mc_pensamiento "Anteayer la harina la llevaba yo. Tampoco me la quité."

        mc "¿Y en los museos ponen cosas rotas?"

        show miku c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        miku_c2 "Sí. Nadie se ríe de un casco abollado. Quieren saber qué le pasó."

        mc "¿Por eso me quedo yo? ¿Para averiguar qué le pasó?"

        miku_c2 "Eso es lo que le conté a Raiha."

        mc "¿Y lo que no le contaste?"

        narrador "Apretó un poco la castella. Cayeron tres migas."

        show miku c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        miku_c2 "Que quería la cocina para los dos."

        mc_pensamiento "57 leyes y un libro entero. Y era eso."

        narrador "Me acerqué para verla mejor. Ella no se movió."

        miku_c2 "No estás mirando la castella."

        mc "Estoy examinando la harina."

        miku_c2 "¿Y?"

        mc "Está justo donde tiene que estar."

        narrador "Le temblaron las manos, y a la castella se le hundió otro poco."

        show miku c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        miku_c2 "Eso último fue culpa tuya. Lo demás hay que averiguarlo."

        ## --- Fin del CG · cg_miku_cumple ---
        ## --- El minijuego: m4 (M07) ---

        if "miku" in CUMPLE_MJ_JUEGO:

            play music miku fadeout 1.5 fadein 1.0

            call mj_ejecutar(CUMPLE_MJ_JUEGO["miku"], "miku") from _call_mj_ejecutar_cumple_miku

        $ cumple_res = cumple_mj.get("miku") or {}

        $ cumple_datos = cumple_res.get("datos") or {}

        $ cumple_ganado = cumple_res.get("resultado") == "ganado"

        $ cumple_limpio = cumple_res.get("fallos", 0) == 0 and cumple_datos.get("errores", 0) == 0

        if cumple_ganado:

            $ cumple_cartel = cumple_datos.get("cartel")

        scene bg_cocina
        with dissolve

        play music cita_miku fadeout 1.5 fadein 1.5

        show miku c2_neutral at pj_calla(0.5)
        with dissolve

        if cumple_ganado and cumple_limpio:

            show miku c2_radiante at pj_habla(0.5)
            with disolucion_lenta

            miku_c2 "Acertaste todas. Debiste venir con cartel."

            mc "¿De tres líneas?"

            show miku c2_sonriendo at pj_habla(0.5)
            with disolucion_lenta

            miku_c2 "De diez."

        elif cumple_ganado:

            narrador "Miku eligió la peor de las tres y la envolvió en una servilleta."

            mc "¿Para qué la guardas?"

            show miku c2_sonriendo at pj_habla(0.5)
            with disolucion_lenta

            miku_c2 "Para la colección."

            mc "¿Qué colección?"

            show miku c2_sonrojada at pj_habla(0.5)
            with disolucion_lenta

            miku_c2 "La empecé hoy. Contigo."

        else:

            narrador "Miku las examinó ella sola, en voz baja y hasta el final. Yo le sostuve la lupa."

            show miku c2_neutral at pj_habla(0.5)
            with disolucion_lenta

            miku_c2 "Ya sé qué pasó."

            mc "¿Qué fue?"

            show miku c2_sonriendo at pj_habla(0.5)
            with disolucion_lenta

            miku_c2 "Todo."

            narrador "Hizo otra. Salió dorada a la primera."

        scene bg_cocina
        with dissolve

    elif miku_visitada_cap2 and miku_rama_cap2 == "tibia":

        ## Cobra «Luego. Cuando haya menos ruido.» (G11, Mov. 1) y deja otro «casi»: ella termina la frase, pero la tapa la música.

        scene bg_cocina
        with dissolve

        show miku c2_neutral at pj_habla(0.5)
        with dissolve

        narrador "Metió una castella nueva en el horno y se sentó en el suelo. Me hizo sitio a su lado."

        miku_c2 "Ahora sí hay menos ruido."

        show miku c2_neutral at pj_calla(0.5)
        with disolucion_lenta

        narrador "Se descolgó los audífonos, me puso un lado y se quedó con el otro."

        narrador "Volvieron los tambores de antes. Esta vez nadie gritaba por encima."

        mc "¿Qué es?"

        show miku c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        miku_c2 "La música de una serie de samuráis. Es para sentir que vas a caballo."

        mc "¿Y funciona?"

        show miku c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        miku_c2 "Cierra los ojos."

        narrador "Los cerré. Olía a azúcar, el horno daba calor y en algún sitio galopaba alguien."

        mc "Funciona."

        miku_c2 "Me la pongo cuando no quiero que nadie me hable."

        show miku c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        miku_c2 "Pero contigo—"

        show miku c2_sonrojada at pj_calla(0.5)
        with disolucion_lenta

        narrador "Entró la orquesta. Entera. El resto de la frase se quedó debajo de los violines."

        narrador "Abrí los ojos. Miku todavía movía los labios. Terminó y se me quedó mirando."

        mc "No te oí. ¿Qué era?"

        show miku c2_escondida at pj_habla(0.5)
        with disolucion_lenta

        miku_c2 "Que ya casi está."

        mc_pensamiento "No supe si hablaba de la castella."

        mc_pensamiento "Esperó toda la tarde a que hubiera menos ruido. Y la música la había puesto ella."

        scene bg_cocina
        with dissolve

    elif miku_visitada_cap2 and miku_rama_cap2 == "fria":

        ## Cobra «Con tres líneas basta» (cita) y «Otro día. Quizás.» (G11, Mov. 5).

        scene bg_cocina
        with dissolve

        show miku c2_neutral at pj_calla(0.5)
        with dissolve

        narrador "Mientras se horneaba la siguiente, Miku recortó un cartón y escribió un cartel."

        narrador "«Castella. Harina, azúcar y huevos. Siglo XVI.»"

        mc "Son tres líneas."

        show miku c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        miku_c2 "Con tres líneas basta."

        mc "¿Y la cuarta?"

        miku_c2 "Ya te la sabes. Es la del barco."

        mc "Se me olvidó."

        narrador "Era mentira. Miku levantó la lupa y me examinó la cara. Creo que lo notó."

        miku_c2 "Vino en un barco portugués."

        mc "¿Y qué más?"

        show miku c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        miku_c2 "Tardaban casi dos años en llegar. Imagínate el hambre."

        show miku c2_sonriendo at pj_calla(0.5)
        with disolucion_lenta

        narrador "Y siguió. La quinta línea. La sexta. Se le olvidó que tenía el lápiz en la mano."

        narrador "Yo me sabía dos fechas de las que contó. Me las guardé."

        mc_pensamiento "En el museo la dejé en tres líneas. Hoy pasó de la décima."

        scene bg_cocina
        with dissolve

    else:

        scene bg_cocina
        with dissolve

        show ichika c2_neutral at pj_calla(0.10)
        show nino c2_neutral at pj_calla(0.30)
        show miku c2_neutral at pj_calla(0.50)
        show yotsuba c2_neutral at pj_calla(0.70)
        show itsuki c2_neutral at pj_calla(0.90)
        with dissolve

        narrador "La echaron, pero Nino volvió. Y detrás volvieron las demás."

        narrador "Itsuki y Yotsuba se sentaron delante del horno. Ninguna parpadeaba."

        show yotsuba c2_sonriendo at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Está subiendo!"

        show yotsuba c2_sonriendo at pj_calla(0.70)
        show itsuki c2_radiante at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Lo veo. Es precioso."

        show itsuki c2_radiante at pj_calla(0.90)
        show yotsuba c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¿Y si lo abrimos un poquito?"

        show yotsuba c2_neutral at pj_calla(0.70)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Se hunde."

        show miku c2_neutral at pj_calla(0.50)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "¿Y un poquito menos?"

        show itsuki c2_neutral at pj_calla(0.90)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Se hunde un poquito menos."

        if miku_beat_cap2 == "calida":

            mc_pensamiento "Esa pregunta era suya. Ahora defendía el horno como un castillo."

        show miku c2_neutral at pj_calla(0.50)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Pido una rebanada."

        show itsuki c2_neutral at pj_calla(0.90)
        show yotsuba c2_saludando at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Yo otra!"

        show yotsuba c2_saludando at pj_calla(0.70)
        show ichika c2_guino at pj_habla(0.10)
        with disolucion_lenta

        ichika "A la mayor le tocan dos."

        show ichika c2_guino at pj_calla(0.10)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "El horno es mío. Las rebanadas también."

        show nino c2_neutral at pj_calla(0.30)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Las cuatro ya tienen dueño."

        narrador "Se miraron entre ellas. No era ninguna."

        ## La víspera: quería oírla contar lo del barco.

        mc "¿Y es verdad que llegó en un barco portugués?"

        show miku c2_sonriendo at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "¿Quieres que te lo cuente?"

        mc "Desde anoche."

        narrador "Me lo contó entero, con piratas. El horno avisó dos veces y no lo oímos. Nino, sí."

        scene bg_cocina
        with dissolve

    ## --- El regalo de Miku (común): una castella solo para él ---

    show ichika c2_neutral at pj_calla(0.10)
    show nino c2_neutral at pj_calla(0.30)
    show miku c2_neutral at pj_calla(0.50)
    show yotsuba c2_neutral at pj_calla(0.70)
    show itsuki c2_neutral at pj_calla(0.90)
    with dissolve

    if cumple_cartel == "miku":

        narrador "Miku llevó la castella a la mesa con su cartel delante."

        show yotsuba c2_sonriendo at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡¡«Hecha por Miku»!!"

        show yotsuba c2_sonriendo at pj_calla(0.70)
        show miku c2_escondida at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Más bajo."

        show miku c2_escondida at pj_calla(0.50)
        show yotsuba c2_saludando at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡¡PERO SI ES VERDAD!!"

        narrador "Miku se escondió en el cuello del suéter. El cartel lo dejó donde estaba."

    elif cumple_cartel == "dos":

        narrador "Miku llevó la castella a la mesa con su cartel delante."

        show ichika c2_guino at pj_habla(0.10)
        with disolucion_lenta

        ichika "«Hecha por los dos.» ¿Y quién es el otro?"

        narrador "Miku se puso a contar las ventanas. Yo me limpié la harina de la nariz. Tarde."

        show ichika c2_guino at pj_calla(0.30)
        show nino c2_neutral at pj_calla(0.45)
        show miku c2_neutral at pj_calla(0.60)
        show yotsuba c2_neutral at pj_calla(0.75)
        with mover

        show raiha regano at pj_habla(0.10)
        with dissolve

        raiha "¡Falta! ¡Eso es ayudar! ¡Y además lo firmaron!"

        show raiha regano at pj_calla(0.10)
        show miku c2_sonrojada at pj_habla(0.60)
        with disolucion_lenta

        miku_c2 "Takeda tampoco prohíbe firmar."

        hide raiha
        with dissolve

        show ichika c2_guino at pj_calla(0.10)
        show nino c2_neutral at pj_calla(0.30)
        show miku c2_sonrojada at pj_calla(0.50)
        show yotsuba c2_neutral at pj_calla(0.70)
        with mover

    elif cumple_cartel == "tocar":

        narrador "Miku llevó la castella a la mesa con su cartel delante: «Se ruega tocar»."

        show yotsuba c2_sonriendo at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Ya la toqué!"

        show yotsuba c2_sonriendo at pj_calla(0.70)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "¿Cuándo?"

        show nino c2_neutral at pj_calla(0.30)
        show yotsuba c2_sonrojada at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Antes del cartel! ¡Dos veces!"

        show yotsuba c2_sonrojada at pj_calla(0.70)
        show miku c2_sonriendo at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Para eso es el cartel."

    else:

        narrador "Miku puso la castella en la mesa. Era pequeña, dorada y estaba un poco torcida."

    show ichika c2_neutral at pj_calla(0.10)
    show yotsuba c2_neutral at pj_calla(0.70)
    show miku c2_neutral at pj_habla(0.50)
    with disolucion_lenta

    miku_c2 "Es para él. Entera."

    show miku c2_neutral at pj_calla(0.50)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "¿Entera?"

    show itsuki c2_neutral at pj_calla(0.90)
    show miku c2_neutral at pj_habla(0.50)
    with disolucion_lenta

    miku_c2 "Entera."

    narrador "Itsuki se sentó. Necesitaba un momento."

    show miku c2_neutral at pj_calla(0.50)
    show ichika c2_sonriendo at pj_habla(0.10)
    with disolucion_lenta

    ichika "¿Y para nosotras qué hay?"

    show ichika c2_sonriendo at pj_calla(0.10)
    show miku c2_neutral at pj_habla(0.50)
    with disolucion_lenta

    miku_c2 "Papas."

    show miku c2_neutral at pj_calla(0.50)
    show itsuki c2_sonrojada at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Sobre las papas..."

    ## --- La prueba, según su beat ---

    if miku_beat_cap2 == "calida":

        show itsuki c2_sonrojada at pj_calla(0.90)
        show miku c2_sonrojada at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "La primera que me salió la compartí con todas. Esta no."

        narrador "La probé. Miku no me preguntó nada. Me vio la cara y le bastó."

        show miku c2_radiante at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Es mejor que la otra."

        mc "Todavía estoy masticando."

        show miku c2_sonriendo at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Se te nota."

    elif miku_beat_cap2 == "tibia":

        show itsuki c2_sonrojada at pj_calla(0.90)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Espera. Primero yo."

        narrador "Cortó un trocito y se lo comió. Sus cuatro hermanas buscaron dónde estaba el agua."

        show miku c2_radiante at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Está dulce."

        show miku c2_radiante at pj_calla(0.50)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "¿Dulce de verdad?"

        show itsuki c2_neutral at pj_calla(0.90)
        show miku c2_sonriendo at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Dulce de azúcar."

        narrador "Era cierto. Y estaba tan buena que casi le perdoné la otra."

    else:

        narrador "Tenía un lado más tostado que el otro. La probé. Miku esperaba con las manos juntas."

        mc "Está riquísima."

        show itsuki c2_sonrojada at pj_calla(0.90)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "¿Pero?"

        mc "No hay pero."

        narrador "No me creyó. Yo tampoco me lo creía: busqué algo que corregirle y no encontré nada."

        if cumple_cartel == "dos":

            show miku c2_sonriendo at pj_habla(0.50)
            with disolucion_lenta

            miku_c2 "Entonces esta sí es mía. Y un poco tuya."

        else:

            show miku c2_sonriendo at pj_habla(0.50)
            with disolucion_lenta

            miku_c2 "Entonces esta sí es mía."

    narrador "Se cayó una miga en la mesa. Desapareció antes de que nadie pudiera parpadear."

    show miku c2_sonriendo at pj_calla(0.50)
    show itsuki c2_orgullosa at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Se cayó sola. No cuenta como suya."

    ## --- Eco: el gesto de su cita; sin cita, la ropa ---

    $ cumple_eco = "ropa"

    if miku_visitada_cap2:

        $ cumple_eco = gesto_cap2.get("miku", "ropa")

    ## El minijuego ya cobra «mapa» en su intro: en la cálida sale la ropa.

    if miku_visitada_cap2 and miku_rama_cap2 == "calida" and cumple_eco == "mapa":

        $ cumple_eco = "ropa"

    scene bg_cocina
    with dissolve

    show miku c2_neutral at pj_calla(0.5)
    with dissolve

    if cumple_eco == "silencio":

        narrador "Miku se sentó a mi lado mientras yo comía. No sacó ningún tema."

        mc "¿No me vas a contar nada?"

        show miku c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        miku_c2 "No. Aquí se siente bien."

        mc_pensamiento "Eso se lo contesté yo, delante de una carta de hace 400 años."

    elif cumple_eco == "mapa":

        narrador "Al lado del plato había un dibujo de la castella con las cuatro esquinas numeradas."

        mc "¿Hay un orden?"

        show miku c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        miku_c2 "Siempre hay un orden. Tú numeraste mi museo. Yo, tu castella."

    elif cumple_eco == "foto":

        play audio audio.sfx_camara volume 1.0

        narrador "Sonó una cámara. Miku me apuntaba con el celular."

        mc "Bórrala. Tengo la boca llena."

        show miku c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        miku_c2 "Por eso salió bien."

        mc_pensamiento "En el museo le contesté lo mismo. No tenía cómo defenderme."

    elif cumple_eco == "ropa" and atuendo_cap2.get("miku") == "bonito":

        show miku c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        miku_c2 "Te queda bien."

        mc "¿El qué?"

        show miku c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        miku_c2 "El azúcar. En la nariz."

        mc_pensamiento "Lo mismo le contesté yo en el acuario. Sin azúcar."

    elif cumple_eco == "ropa" and atuendo_cap2.get("miku") == "detalle":

        mc "Tiene el tamaño justo."

        show miku c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        miku_c2 "Es que la hice así. Pensando en ti."

        mc_pensamiento "La ropa la había elegido pensando en los audífonos. Yo iba subiendo de categoría."

    elif cumple_eco == "ropa" and atuendo_cap2.get("miku") == "practico":

        show miku c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        miku_c2 "Hoy no tengo frío."

        mc "Estás pegada a un horno."

        show miku c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        miku_c2 "Por si me lo ibas a preguntar."

    scene bg_cocina
    with dissolve

    ## --- Puente al Mov. 10 ---

    show nino c2_neutral at pj_calla(0.30)
    show yotsuba c2_neutral at pj_calla(0.70)
    with dissolve

    narrador "Nino recuperó su horno, lo puso a 230 y volvió a meter las papas. Las que quedaban."

    show nino c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    nino "Se acabó el museo. Todos fuera."

    show nino c2_neutral at pj_calla(0.30)
    show yotsuba c2_saludando at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡Eso! ¡Fuera! ¡Que ahora me toca a mí!"

    narrador "Yotsuba escondía algo detrás de la espalda. Era la única que creía que no se veía."

    jump cap2_cumple_m10


################################################################################
##  MOV. 10 · EL RENGLÓN (Yotsuba)
################################################################################

label cap2_cumple_m10:

    ## Viene del Mov. 9, en la cocina. Lo que Yotsuba esconde es la lista de regalos.

    scene bg_departamento_cumple
    with dissolve

    play music cumpleanos fadeout 1.5 fadein 1.5

    narrador "Yotsuba nos puso en fila delante del sofá, por estatura. Con sus hermanas tardó un buen rato."

    show raiha hablando at pj_calla(0.10)
    show ichika c2_neutral at pj_calla(0.30)
    show nino c2_neutral at pj_calla(0.45)
    show miku c2_neutral at pj_calla(0.60)
    show yotsuba c2_neutral at pj_habla(0.75)
    show itsuki c2_neutral at pj_calla(0.90)
    with dissolve

    yotsuba "¿Por qué medimos todas lo mismo?"

    show yotsuba c2_neutral at pj_calla(0.75)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Yo gano por un centímetro. Con los audífonos puestos."

    show miku c2_neutral at pj_calla(0.60)
    show ichika c2_sonriendo at pj_habla(0.30)
    with disolucion_lenta

    ichika "Yo soy la mayor. Me toca ir delante."

    show ichika c2_sonriendo at pj_calla(0.30)
    show yotsuba c2_sonriendo at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡Mi regalo es el mejor de todos! ¡Pero primero tienes que ganártelo!"

    show yotsuba c2_sonriendo at pj_calla(0.75)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Se te ve por los dos lados."

    narrador "Yotsuba se dio la vuelta para esconderlo mejor. Ahora lo veíamos entero."

    show miku c2_neutral at pj_calla(0.60)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "¿Se come?"

    show itsuki c2_neutral at pj_calla(0.90)
    show yotsuba c2_neutral at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡No!"

    show yotsuba c2_neutral at pj_calla(0.75)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Entonces puedo esperar."

    ## --- La excusa: no se le ocurre ninguna y se la sopla la árbitra ---

    show itsuki c2_neutral at pj_calla(0.90)
    show yotsuba c2_saludando at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡Bueno! ¡Necesito que me ayudes con...!"

    show yotsuba c2_saludando at pj_calla(0.75)
    show raiha regano at pj_habla(0.10)
    with disolucion_lenta

    raiha "¡Falta! ¡Dijo «ayudes»! ¡La oí!"

    show raiha regano at pj_calla(0.10)
    show yotsuba c2_sonrojada at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡No, no! ¡Esto no es ayudar! ¡Esto es... es...!"

    narrador "Ichika siempre tiene una excusa a mano. Miku trajo 57 leyes. Yotsuba no traía nada."

    show yotsuba c2_neutral at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "...No se me ocurre nada."

    narrador "Raiha miró a los dos lados, se quitó el silbato de la boca y se le acercó a la oreja."

    show yotsuba c2_neutral at pj_calla(0.75)
    show raiha hablando at pj_habla(0.10)
    with disolucion_lenta

    raiha "Di que es un juego."

    show raiha hablando at pj_calla(0.10)
    show yotsuba c2_saludando at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡Es un juego!"

    show yotsuba c2_saludando at pj_calla(0.75)
    show raiha emocionada at pj_habla(0.10)
    with disolucion_lenta

    raiha "¡Permitido!"

    show raiha emocionada at pj_calla(0.10)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "¿La árbitra le acaba de soplar la respuesta?"

    show nino c2_neutral at pj_calla(0.45)
    show ichika c2_guino at pj_habla(0.30)
    with disolucion_lenta

    ichika "Este partido está comprado."

    show ichika c2_guino at pj_calla(0.30)
    show raiha regano at pj_habla(0.10)
    with disolucion_lenta

    raiha "¡Falta para las dos! ¡Por protestar!"

    scene bg_departamento_cumple
    with dissolve

    ## --- El juego de las cinco. Con cita cálida, el minijuego; en lo demás, a ciegas y con las manos ---

    if yotsuba_visitada_cap2 and yotsuba_rama_cap2 == "calida":

        play music cita_yotsuba fadeout 1.5 fadein 1.5

        ## --- CG [NUEVO] · cg_yotsuba_cumple (A31, sección de Yotsuba). Solo cita cálida: sostiene unas 22 líneas ---
        ## Plano POV, de cerca. Yotsuba sola, de frente, en la sala decorada: se tapa la cara con un abanico de
        ## fotos que sostiene con las dos manos, y solo se le ven los ojos, brillantes y sonriendo, el flequillo
        ## y el lazo verde. Las orejas, rojas. Las fotos, vistas por detrás (blancas, sin imagen ni letras).
        ## Overol y camiseta remangada. Luz de tarde y globos desenfocados. Sin el protagonista.
        ## Mientras no exista, la escena va con sprites, tal como está. Raiha, fuera de cuadro.

        show yotsuba c2_neutral at pj_habla(0.5)
        with dissolve

        narrador "Yotsuba abrió un abanico de fotos y se tapó la cara. Solo se le veían los ojos y el lazo."

        show yotsuba c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "¡El juego de las cinco! ¡Te enseño una foto y me dices de quién es!"

        mc "Parece fácil."

        yotsuba "¡Las saqué de muy cerca! ¡Y nos parecemos muchísimo!"

        mc "¿Y cuándo las sacaste?"

        yotsuba "¡Toda la semana! ¡A Ichika, dormida! ¡Y a Itsuki, comiendo!"

        mc_pensamiento "Con esas dos no tuvo que esperar mucho."

        raiha "¿Yo salgo?"

        yotsuba "¡Es sorpresa!"

        mc "¿Y tú por qué te escondes?"

        yotsuba "¡Para que no me adivines a mí!"

        mc "A ti te adivino igual."

        show yotsuba c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "¿Con la cara tapada?"

        mc "El acuario estaba lleno de gente. Te vi a ti primero."

        narrador "Yotsuba se quedó quieta. En las fotos siempre sale movida. En esa habría salido perfecta."

        show yotsuba c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "...Es que estaba saludando con los dos brazos."

        mc "No fue por los brazos."

        narrador "Las fotos le tapaban la cara, pero no las orejas. Las tenía rojísimas."

        yotsuba "Hay una que es solo mía. La dejé para el final."

        narrador "Lo susurró, para que no la oyeran desde el sofá."

        yotsuba "Esa no la falles, ¿sí?"

        mc "Esa no."

        ## --- Fin del CG · cg_yotsuba_cumple ---
        ## --- El minijuego: y3 (M03) ---

        if "yotsuba" in CUMPLE_MJ_JUEGO:

            play music yotsuba fadeout 1.5 fadein 1.0

            call mj_ejecutar(CUMPLE_MJ_JUEGO["yotsuba"], "yotsuba") from _call_mj_ejecutar_cumple_yotsuba

        $ cumple_res = cumple_mj.get("yotsuba") or {}

        $ cumple_datos = cumple_res.get("datos") or {}

        $ cumple_ganado = cumple_res.get("resultado") == "ganado"

        $ cumple_limpio = cumple_res.get("fallos", 0) == 0 and cumple_datos.get("errores", 0) == 0

        scene bg_departamento_cumple
        with dissolve

        play music cita_yotsuba fadeout 1.5 fadein 1.5

        ## El juego acaba en el corazón de la muñeca: aquí no se repite.

        if cumple_ganado and cumple_limpio:

            show ichika c2_neutral at pj_calla(0.10)
            show nino c2_neutral at pj_calla(0.30)
            show miku c2_neutral at pj_calla(0.50)
            show yotsuba c2_radiante at pj_habla(0.70)
            show itsuki c2_neutral at pj_calla(0.90)
            with dissolve

            yotsuba "¡Nos conoces a todas!"

            show yotsuba c2_radiante at pj_calla(0.70)
            show itsuki c2_neutral at pj_habla(0.90)
            with disolucion_lenta

            itsuki "¿En qué nos distingues?"

            mc "En lo que llevan. Y en cómo lo llevan."

            narrador "Las cinco se revisaron la ropa. Cada una, un sitio distinto."

            show itsuki c2_neutral at pj_calla(0.90)
            show nino c2_sonrojada at pj_habla(0.30)
            with disolucion_lenta

            nino "...Con lo primero bastaba."

        elif cumple_ganado:

            show ichika c2_neutral at pj_calla(0.10)
            show nino c2_neutral at pj_calla(0.30)
            show miku c2_neutral at pj_calla(0.50)
            show yotsuba c2_neutral at pj_calla(0.70)
            show itsuki c2_neutral at pj_calla(0.90)
            with dissolve

            narrador "Yotsuba se reía tanto que no podía ni señalar la foto en la que me equivoqué."

            mc "Es que se parecen."

            narrador "Cinco caras iguales se ofendieron. Las cinco, de la misma forma."

            show ichika c2_sonriendo at pj_habla(0.10)
            with disolucion_lenta

            ichika "Tranquilo. En primaria nos confundía hasta la directora."

            show ichika c2_sonriendo at pj_calla(0.10)
            show nino c2_neutral at pj_habla(0.30)
            with disolucion_lenta

            nino "A propósito. Así no sabía a quién castigar."

        else:

            show ichika c2_neutral at pj_calla(0.10)
            show nino c2_neutral at pj_calla(0.30)
            show miku c2_neutral at pj_calla(0.50)
            show yotsuba c2_neutral at pj_calla(0.70)
            show itsuki c2_neutral at pj_calla(0.90)
            with dissolve

            narrador "No me dio tiempo ni a mirar. Yotsuba fue pasando las fotos y las contestó ella sola."

            show yotsuba c2_sonriendo at pj_habla(0.70)
            with disolucion_lenta

            yotsuba "¡Nino! ¡Itsuki! ¡Miku! ¡Ichika! ¡Itsuki otra vez!"

            show yotsuba c2_sonriendo at pj_calla(0.70)
            show miku c2_neutral at pj_habla(0.50)
            with disolucion_lenta

            miku_c2 "Era un juego para él."

            show miku c2_neutral at pj_calla(0.50)
            show yotsuba c2_sonrojada at pj_habla(0.70)
            with disolucion_lenta

            yotsuba "¡Es que me las sabía todas!"

            narrador "Le quedaba una en la mano. Esa no la enseñó. Se la guardó en el bolsillo, muy rápido."

        scene bg_departamento_cumple
        with dissolve

        if cumple_ganado and cumple_datos.get("raiha", 0) > 0:

            show raiha emocionada at pj_habla(0.10)
            show ichika c2_neutral at pj_calla(0.30)
            show nino c2_neutral at pj_calla(0.45)
            show miku c2_neutral at pj_calla(0.60)
            show yotsuba c2_neutral at pj_calla(0.75)
            show itsuki c2_neutral at pj_calla(0.90)
            with dissolve

            raiha "¡Me elegiste a mí! ¡Y yo no era!"

            mc "Los llaveros son idénticos."

            show raiha emocionada at pj_calla(0.10)
            show miku c2_neutral at pj_habla(0.60)
            with disolucion_lenta

            miku_c2 "Lo avisé."

            scene bg_departamento_cumple
            with dissolve

    else:

        show ichika c2_neutral at pj_calla(0.10)
        show nino c2_neutral at pj_calla(0.30)
        show miku c2_neutral at pj_calla(0.50)
        show yotsuba c2_sonriendo at pj_habla(0.70)
        show itsuki c2_neutral at pj_calla(0.90)
        with dissolve

        yotsuba "¡El juego de las cinco! ¡Te tapas los ojos, te damos la mano y adivinas de quién es!"

        show yotsuba c2_sonriendo at pj_calla(0.70)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Las cinco tenemos la misma mano."

        show miku c2_neutral at pj_calla(0.50)
        show yotsuba c2_sonriendo at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Por eso es difícil!"

        narrador "Ichika me prestó el antifaz. Por fuera, dos ojos enormes. Por dentro no se veía nada."

        show yotsuba c2_sonriendo at pj_calla(0.70)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Nos está mirando."

        show itsuki c2_neutral at pj_calla(0.90)
        show ichika c2_sonriendo at pj_habla(0.10)
        with disolucion_lenta

        ichika "Te acostumbras."

        ## A ciegas: fondo negro y solo las voces.

        scene bg_negro
        with dissolve

        narrador "La primera mano estaba tibia y olía a papa."

        mc "Itsuki."

        itsuki "¿Cómo lo supiste?"

        nino "¿De verdad lo preguntas?"

        narrador "La segunda me agarró la mía, le dio la vuelta y me revisó las uñas."

        mc "Nino."

        nino "Están limpias. Por esta vez."

        narrador "La tercera tenía harina entre los dedos y no se movía ni un milímetro."

        mc "Miku."

        miku_c2 "Yo no hablé."

        mc "Por eso."

        if ichika_beat_cap2 == "fria":

            narrador "La cuarta me puso una taza de té entre los dedos."

            mc "Ichika."

            ichika "Pensé que tendrías sed."

        else:

            narrador "La cuarta se quedó apoyada en la mía. Cada vez pesaba más."

            mc "Ichika. Y se está durmiendo."

            ichika "Es que tienes la mano muy cómoda."

        narrador "La quinta no paraba quieta. Me estaba contando los dedos."

        mc "Yotsuba."

        yotsuba "¡Cinco! ¡Están todos!"

        mc_pensamiento "Las cinco manos eran iguales. Lo que hacían con la mía, no."

        if yotsuba_visitada_cap2 and yotsuba_rama_cap2 == "tibia":

            ## Cobra «Mejor otro día» (cita) y «Se la debo a él» (G11, Mov. 6). Esta vez termina de escribir.

            narrador "Las demás se pusieron a discutir quién tenía las manos más frías. La quinta no me soltó."

            play sound audio.sfx_rotulador volume 0.8
            narrador "Sentí algo húmedo en la muñeca. Era la punta de un rotulador."

            mc "¿Qué escribes?"

            yotsuba "¡No mires!"

            play sound audio.sfx_celular volume 1.0

            narrador "Le vibró el celular en el bolsillo. Paró. Volvió a vibrar."

            mc "Te están llamando."

            yotsuba "Ya lo sé."

            narrador "El rotulador no se movió de mi muñeca hasta que terminó."

            scene bg_departamento_cumple
            with dissolve

            show yotsuba c2_sonrojada at pj_habla(0.5)
            with dissolve

            narrador "Me quité el antifaz. En la muñeca decía: «Vale por una rueda»."

            yotsuba "La de la fortuna. Te la debo desde aquel día."

            mc "¿Hasta cuándo es válido?"

            show yotsuba c2_sonriendo at pj_habla(0.5)
            with disolucion_lenta

            yotsuba "¡No caduca nunca!"

            show yotsuba c2_sonrojada at pj_habla(0.5)
            with disolucion_lenta

            yotsuba "...Pero que sea pronto."

            mc_pensamiento "El celular seguía en su bolsillo. Esta vez ni lo sacó."

            scene bg_departamento_cumple
            with dissolve

        elif yotsuba_visitada_cap2 and yotsuba_rama_cap2 == "fria":

            scene bg_departamento_cumple
            with dissolve

            show ichika c2_neutral at pj_calla(0.10)
            show nino c2_neutral at pj_calla(0.30)
            show miku c2_neutral at pj_calla(0.50)
            show yotsuba c2_saludando at pj_habla(0.70)
            show itsuki c2_neutral at pj_calla(0.90)
            with dissolve

            yotsuba "¡Cinco de cinco! ¡Muy bien, tutor!"

            show yotsuba c2_saludando at pj_calla(0.70)
            show itsuki c2_orgullosa at pj_habla(0.90)
            with disolucion_lenta

            itsuki "Aprobado. Y sin apuntes."

            mc_pensamiento "Siempre le corrijo yo las sumas. Hoy la nota me la ponía ella."

            scene bg_departamento_cumple
            with dissolve

        else:

            narrador "Entonces llegó una sexta mano. Era pequeñita."

            mc "Raiha."

            raiha "¡No! ¡Soy Nino! ¡Lávate las manos, idiota!"

            nino "Yo no hablo así."

            narrador "Se hizo un silencio larguísimo. Nadie se atrevió a llevarle la contraria."

            yotsuba "¡Sí es Nino! ¡Lo que pasa es que se le encogió la mano!"

            scene bg_departamento_cumple
            with dissolve

            show raiha hablando at pj_calla(0.10)
            show ichika c2_neutral at pj_calla(0.30)
            show nino c2_neutral at pj_calla(0.45)
            show miku c2_neutral at pj_calla(0.60)
            show yotsuba c2_neutral at pj_calla(0.75)
            show itsuki c2_neutral at pj_calla(0.90)
            with dissolve

            narrador "Me quité el antifaz. Raiha y Yotsuba se tapaban la boca la una a la otra."

            show itsuki c2_neutral at pj_habla(0.90)
            with disolucion_lenta

            itsuki "¿Y a la árbitra quién le pita?"

            narrador "Raiha lo pensó. Era una pregunta difícil. Se pitó a sí misma."

            show itsuki c2_neutral at pj_calla(0.90)
            show raiha regano at pj_habla(0.10)
            with disolucion_lenta

            raiha "¡Falta para mí!"

            scene bg_departamento_cumple
            with dissolve

    ## --- El regalo de Yotsuba (común): un renglón en la lista, con su nombre ---

    show ichika c2_neutral at pj_calla(0.10)
    show nino c2_neutral at pj_calla(0.30)
    show miku c2_neutral at pj_calla(0.50)
    show yotsuba c2_saludando at pj_habla(0.70)
    show itsuki c2_neutral at pj_calla(0.90)
    with dissolve

    yotsuba "¡Y ahora, el premio!"

    narrador "Por fin sacó lo que escondía. Era una hoja doblada en cuatro, arrancada de mi cuaderno."

    mc "Es la lista de los regalos."

    show yotsuba c2_sonriendo at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡Sí! ¡Y faltabas tú!"

    play sound audio.sfx_rotulador volume 0.8
    narrador "Se arrodilló en el suelo, destapó el rotulador y escribió debajo del último nombre."

    if yotsuba_visitada_cap2 and yotsuba_rama_cap2 == "fria":

        ## Cita fría: la palabra que usa con él desde el Cap. 1.

        narrador "Puso «Tutor». Se quedó un momento mirando la palabra. Y la tachó."

        show yotsuba c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "No. Aquí van nombres."

        narrador "Al lado escribió: «[mc]»."

        mc_pensamiento "Llevaba dos meses siendo un puesto de trabajo. Me lo acababan de tachar."

    else:

        narrador "Puso «[mc]». Le salió enorme y un poco torcido."

    show yotsuba c2_radiante at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡Ya está! ¡Si estás en la lista, nadie se puede olvidar de ti!"

    show yotsuba c2_sonriendo at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¿Y al lado qué pongo? ¿Qué quieres para tu cumpleaños?"

    narrador "No supe qué contestar. Las demás sí."

    show yotsuba c2_sonriendo at pj_calla(0.70)
    show itsuki c2_orgullosa at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Un pastel."

    show itsuki c2_orgullosa at pj_calla(0.90)
    show nino c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    nino "Es para él, Itsuki."

    show nino c2_neutral at pj_calla(0.30)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Él lo comparte."

    show itsuki c2_neutral at pj_calla(0.90)
    show miku c2_neutral at pj_habla(0.50)
    with disolucion_lenta

    miku_c2 "Un casco."

    show miku c2_neutral at pj_calla(0.50)
    show ichika c2_guino at pj_habla(0.10)
    with disolucion_lenta

    ichika "Que la mayor vuelva a ser yo."

    show ichika c2_guino at pj_calla(0.10)
    show miku c2_neutral at pj_habla(0.50)
    with disolucion_lenta

    miku_c2 "Eso es para ti."

    show miku c2_neutral at pj_calla(0.50)
    show yotsuba c2_sonriendo at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡Una bicicleta! ¡Un perro! ¡Un abrazo!"

    show yotsuba c2_sonriendo at pj_calla(0.70)
    show ichika c2_sonriendo at pj_habla(0.10)
    with disolucion_lenta

    ichika "Va a elegir lo último. Es gratis."

    mc "Todavía no lo sé."

    show ichika c2_sonriendo at pj_calla(0.10)
    show yotsuba c2_saludando at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡Pues tienes tiempo de sobra! ¡Faltan 345 días!"

    show yotsuba c2_saludando at pj_calla(0.70)
    with disolucion_lenta

    narrador "Ni siquiera había movido los labios. Ya lo traía contado."

    ## --- La lista, según su beat ---

    if yotsuba_beat_cap2 == "calida":

        ## El quinto renglón: «Esto es cosa nuestra». Sin nombrar los pudines delante de ellas.

        play music descubrimiento fadeout 1.5 fadein 1.5

        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "Yotsuba. Estás contando."

        show nino c2_neutral at pj_calla(0.30)
        show yotsuba c2_sonrojada at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Se cuentan solos!"

        show yotsuba c2_sonrojada at pj_calla(0.70)
        show ichika c2_sonriendo at pj_habla(0.10)
        with disolucion_lenta

        ichika "Lee el renglón de arriba. El tuyo."

        narrador "Con las prisas no se había fijado. Donde decía «Esto es cosa nuestra» había una línea nueva."

        narrador "La habían escrito entre las cuatro: «El año que viene contamos nosotras»."

        show ichika c2_sonriendo at pj_calla(0.10)
        show yotsuba c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¿Los 30 días?"

        show yotsuba c2_neutral at pj_calla(0.70)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Los 30. En voz alta."

        show miku c2_neutral at pj_calla(0.50)
        show itsuki c2_orgullosa at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Los turnos están detrás. Son justos."

        narrador "Yotsuba le dio la vuelta a la hoja. Había un cuadro con 30 casillas y cuatro letras distintas."

        show itsuki c2_orgullosa at pj_calla(0.90)
        show ichika c2_guino at pj_habla(0.10)
        with disolucion_lenta

        ichika "Yo me pedí los días que pienso dormir."

        show ichika c2_guino at pj_calla(0.10)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "Por eso esos días los cuento yo."

        show nino c2_neutral at pj_calla(0.30)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "30 entre cuatro no da exacto. Sobran dos."

        show itsuki c2_neutral at pj_calla(0.90)
        show yotsuba c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "Entre cinco sí. Seis cada una."

        show yotsuba c2_neutral at pj_calla(0.70)
        show nino c2_sonrojada at pj_habla(0.30)
        with disolucion_lenta

        nino "La quinta no cuenta. Ese es el regalo."

        narrador "Yotsuba dejó de sonreír. Volvió a leer su renglón, muy despacio."

        show nino c2_sonrojada at pj_calla(0.30)
        show yotsuba c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¿Y si se les olvida?"

        show yotsuba c2_neutral at pj_calla(0.70)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "Llevas años gritando el número por toda la casa. ¿A quién se le va a olvidar?"

        show nino c2_neutral at pj_calla(0.30)
        show yotsuba c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¿Y yo qué hago esos días?"

        show yotsuba c2_neutral at pj_calla(0.70)
        show ichika c2_sonriendo at pj_habla(0.10)
        with disolucion_lenta

        ichika "Esperar tu cumpleaños. Como todo el mundo."

        narrador "Abrazó la hoja contra el pecho. Su nombre y el mío se arrugaron juntos."

        show ichika c2_sonriendo at pj_calla(0.10)
        show yotsuba c2_sonrojada at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "...Bueno. Pero tienen que gritar fuerte."

        show yotsuba c2_sonrojada at pj_calla(0.70)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "30."

        show miku c2_neutral at pj_calla(0.50)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "Más fuerte, Miku."

        show nino c2_neutral at pj_calla(0.30)
        show miku c2_sonriendo at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "30."

        narrador "Sonó exactamente igual. A Yotsuba se le escaparon la risa y dos lágrimas."

        show ichika c2_sonriendo at pj_calla(0.30)
        show nino c2_neutral at pj_calla(0.45)
        show miku c2_sonriendo at pj_calla(0.60)
        show yotsuba c2_sonrojada at pj_calla(0.75)
        with mover

        show raiha emocionada at pj_habla(0.10)
        with dissolve

        raiha "¿Y los dos que sobran? ¡Yo quiero uno!"

        show raiha emocionada at pj_calla(0.10)
        show itsuki c2_sonriendo at pj_habla(0.90)
        with disolucion_lenta

        itsuki "El 30 es tuyo. El otro ya tiene dueño."

        narrador "Busqué el 29. En la casilla ya estaba mi nombre."

        scene bg_departamento_cumple
        with dissolve

        show ichika c2_sonriendo at pj_calla(0.5)
        with dissolve

        narrador "Ichika pasó por detrás de mí y se llevó un dedo a los labios. Solo la vi yo."

        mc_pensamiento "Ninguna preguntó por qué cuenta. Y yo cumplí: el secreto no salió de mí."

        mc_pensamiento "La lista ya tenía seis renglones. El quinto era el suyo. El sexto, el mío."

        scene bg_departamento_cumple
        with dissolve

    elif yotsuba_beat_cap2 == "tibia":

        ## Se nota y no se arregla: la lista tiene cuatro, y él es el quinto.

        narrador "Leí la hoja de arriba abajo. Ichika. Nino. Miku. Itsuki. Y yo."

        mc "Aquí falta alguien."

        show yotsuba c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¿Quién?"

        mc "Tú."

        show yotsuba c2_radiante at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Ah! ¡Yo voy en el calendario!"

        show yotsuba c2_radiante at pj_calla(0.70)
        with disolucion_lenta

        narrador "Me contestó lo mismo que hace un mes. Igual de contenta e igual de rápido."

        narrador "Nino levantó la vista de la hoja. Iba a preguntar algo, pero Yotsuba ya la estaba doblando."

        mc_pensamiento "Los días los repartimos entre los dos. La lista, no se me ocurrió."

        scene bg_departamento_cumple
        with dissolve

    else:

        ## Lo ve y se calla, como en el beat.

        narrador "Leí la hoja de arriba abajo. Ichika. Nino. Miku. Itsuki. Y yo."

        narrador "Por detrás seguían mis cuentas de hace un mes. Todo dividido entre cuatro."

        mc_pensamiento "Cinco nombres. El quinto tenía que ser el suyo."

        show yotsuba c2_sonriendo at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¿Te gusta?"

        mc "Mucho."

        narrador "Dobló la hoja y se la guardó, feliz. No le señalé lo que faltaba."

        scene bg_departamento_cumple
        with dissolve

    if yotsuba_visitada_cap2 and yotsuba_rama_cap2 == "calida":

        play music cita_yotsuba if_changed fadeout 1.5 fadein 1.5

    else:

        play music cumpleanos if_changed fadeout 1.5 fadein 1.5

    ## --- Eco: el gesto de su cita; sin cita, la ropa ---

    $ cumple_eco = "ropa"

    if yotsuba_visitada_cap2:

        $ cumple_eco = gesto_cap2.get("yotsuba", "ropa")

    show yotsuba c2_neutral at pj_calla(0.5)
    with dissolve

    if cumple_eco == "aire":

        narrador "Yotsuba se sentó a mi lado y empezó a echarme aire con la mano."

        mc "Hoy no estoy mareado."

        show yotsuba c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "¡No importa! ¡Vamos por turnos y me tocaba a mí!"

        mc_pensamiento "El último turno fue el mío, en el parque. Yotsuba no se queda debiendo nada."

    elif cumple_eco == "boleto":

        mc "Lo de los 345 días te lo apunto."

        show yotsuba c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "¿¡En el boleto!?"

        mc "Todavía cabe una rayita."

        show yotsuba c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "¡Pero avísame antes de dibujarla! ¡Quedamos en eso!"

    elif cumple_eco == "reloj":

        narrador "Fui a mirar la hora. Yotsuba me tapó el reloj con la mano."

        show yotsuba c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "¡No! ¡De la hora te aviso yo!"

        mc "¿Y qué hora es?"

        show yotsuba c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "...Temprano. Es muy temprano."

    elif cumple_eco == "ropa" and atuendo_cap2.get("yotsuba") == "bonito":

        show yotsuba c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "En el acuario me dijiste que me veía muy bien. Y yo le di el mérito a Ichika."

        mc "Me acuerdo."

        show yotsuba c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "¡Pues ya no se lo doy! ¡Me lo quedo yo!"

    elif cumple_eco == "ropa" and atuendo_cap2.get("yotsuba") == "detalle":

        mc "El llavero te queda bien con el overol."

        show yotsuba c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "¡Y este no lo eligió Ichika! ¡Lo elegiste tú!"

        mc "Entonces el mérito es mío."

        show yotsuba c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "¡Eso es trampa! ...Pero gracias."

    elif cumple_eco == "ropa" and atuendo_cap2.get("yotsuba") == "practico":

        show yotsuba c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "¡Tenías razón con la ropa! ¡Hoy le di diez vueltas a la casa!"

        mc "¿Las contaste?"

        show yotsuba c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "...Puede ser."

    scene bg_departamento_cumple
    with dissolve

    ## --- Puente al Mov. 11 ---

    narrador "En la cocina se cerró un armario. Después, otro. Después, todos."

    show raiha hablando at pj_habla(0.30)
    show itsuki c2_neutral at pj_calla(0.70)
    with dissolve

    raiha "¿Y Nino?"

    show raiha hablando at pj_calla(0.30)
    show itsuki c2_radiante at pj_habla(0.70)
    with disolucion_lenta

    itsuki "En la cocina. Por fin."

    narrador "Itsuki ya tenía el plato en la mano. No lo había soltado desde la merienda."

    jump cap2_cumple_m11


################################################################################
##  MOV. 11 · LA PRIMERA (Nino)
################################################################################

label cap2_cumple_m11:

    $ cumple_ultima = None

    ## Viene del Mov. 10. Con cita cálida, la calle a las 6:30 y la cena a las 7; en lo demás, todo en la cocina.

    scene bg_cocina
    with dissolve

    if nino_visitada_cap2 and nino_rama_cap2 == "calida":

        play music cita_nino fadeout 1.5 fadein 1.5

    else:

        play music nino fadeout 1.5 fadein 1.5

    narrador "Nino había vaciado todos los armarios. En la mesa no cabía ni una cuchara más."

    show ichika c2_neutral at pj_calla(0.10)
    show nino c2_neutral at pj_calla(0.30)
    show miku c2_neutral at pj_calla(0.50)
    show yotsuba c2_neutral at pj_calla(0.70)
    show itsuki c2_orgullosa at pj_habla(0.90)
    with dissolve

    itsuki "Vengo a ofrecerme para probarlo todo."

    show itsuki c2_orgullosa at pj_calla(0.90)
    show nino c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    nino "Nadie prueba nada. Hoy cocino yo sola."

    show nino c2_neutral at pj_calla(0.30)
    show ichika c2_sonriendo at pj_habla(0.10)
    with disolucion_lenta

    ichika "Hoy. Y ayer. Y todos los días."

    show ichika c2_sonriendo at pj_calla(0.10)
    show yotsuba c2_sonriendo at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡Ya huele riquísimo!"

    show yotsuba c2_sonriendo at pj_calla(0.70)
    show ichika c2_neutral at pj_habla(0.10)
    with disolucion_lenta

    ichika "Yotsuba, todavía no hay nada en el fuego."

    narrador "Itsuki destapó la bandeja de las papas. Nino la volvió a tapar sin darse la vuelta."

    if nino_visitada_cap2 and nino_rama_cap2 == "calida":

        ## --- Cita cálida: se acabó la miel ---

        show ichika c2_neutral at pj_calla(0.10)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "¿Quién tocó mi miel?"

        show nino c2_neutral at pj_calla(0.30)
        show itsuki c2_sonrojada at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Por una vez, yo no."

        show itsuki c2_sonrojada at pj_calla(0.90)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Yo usé azúcar. Lo comprobé."

        narrador "El frasco estaba en la mesa, vacío. Al lado había catorce cucharas sucias."

        show miku c2_neutral at pj_calla(0.50)
        show nino c2_sonrojada at pj_habla(0.30)
        with disolucion_lenta

        nino "...Fui yo. La primera tiene que salir bien."

        narrador "Se le fueron los ojos hacia mí. Sus hermanas hicieron como que no se daban cuenta."

        show nino c2_arreglandose at pj_habla(0.30)
        with disolucion_lenta

        nino "Hay tiempo. Voy y vuelvo. Y tú vienes a llevarme las bolsas."

        ## --- La excusa: la peor de las cinco ---

        show ichika c2_neutral at pj_calla(0.30)
        show nino c2_arreglandose at pj_calla(0.45)
        show miku c2_neutral at pj_calla(0.60)
        show yotsuba c2_sonriendo at pj_calla(0.75)
        with mover

        show raiha regano at pj_habla(0.10)
        with dissolve

        raiha "¡Alto! ¡Eso es ayudar!"

        show raiha regano at pj_calla(0.10)
        show nino c2_neutral at pj_habla(0.45)
        with disolucion_lenta

        nino "No. Las bolsas se sostienen solas. Él solo pasa por debajo."

        narrador "Nadie habló. Yo creo que hasta el refrigerador dejó de hacer ruido."

        show nino c2_neutral at pj_calla(0.45)
        show ichika c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        ichika "Es la peor excusa que he oído en mi vida. Y yo me invento una cada mañana."

        show ichika c2_neutral at pj_calla(0.30)
        show raiha preocupada at pj_habla(0.10)
        with disolucion_lenta

        narrador "Raiha no supo ni qué pitar. Se quitó el silbato y me lo colgó a mí."

        show raiha regano at pj_habla(0.10)
        with disolucion_lenta

        raiha "Yo me quedo vigilando las papas. ¡Y si ayudas, te pitas tú!"

        show raiha regano at pj_calla(0.10)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "¿Y por qué hay que vigilar las papas?"

        narrador "Ya tenía una en la mano."

        ## --- La calle ---

        scene bg_calle_comercial_tarde
        with dissolve

        show nino c2_neutral at pj_habla(0.5)
        with dissolve

        narrador "En la calle comercial ya estaban recogiendo. Nino se acordó de tres cosas más por el camino."

        play sound audio.sfx_silbato volume 0.6
        narrador "Me colgó una bolsa del brazo. Pité."

        nino "¿Qué haces?"

        mc "Estaba ayudando."

        nino "Estabas pasando por debajo."

        narrador "Me colgó otra. Volví a pitar. Un señor en bicicleta frenó en seco."

        show nino c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        nino "¡Deja de pitar! ¡Nos mira toda la calle!"

        show nino c2_sonrojada at pj_calla(0.5)
        with disolucion_lenta

        narrador "El verdulero nos vio venir y bajó la persiana hasta la mitad. Por si acaso."

        narrador "En la tiendita de importados quedaba un solo frasco de miel. Nino lo pagó sin regatear. Ni un yen."

        ## --- CG [NUEVO] · cg_nino_cumple (A31, sección de Nino). Solo cita cálida: sostiene unas 20 líneas ---
        ## Plano POV, de cerca. Nino sola, bajo el toldo de una tiendita de la calle comercial, al final de la tarde:
        ## levanta un frasco de miel con una mano, a la altura de los ojos, y lo pone contra el sol bajo. La luz
        ## atraviesa la miel y le da en la cara un reflejo dorado. Mira a la cámara a través del frasco, un poco
        ## roja. Pelo corto, lazos, ropa de calle. La etiqueta del frasco, sin letras. Sin el protagonista.
        ## Mientras no exista, la escena va con sprites, tal como está.

        narrador "Al salir se paró debajo del toldo y levantó el frasco para verlo contra el sol."

        narrador "La luz atravesó la miel y le pintó la cara de dorado."

        show nino c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        nino "Así brillaba. Esta es la buena."

        mc "¿Y las catorce cucharadas de antes? ¿Salieron mal?"

        show nino c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        nino "Salieron bien. Pero las probé yo."

        mc "¿Y qué tiene de malo?"

        show nino c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        nino "Que la primera no es para mí."

        narrador "No bajó el frasco. Me hablaba con la miel en medio, como si así no la viera."

        show nino c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        nino "¿Y si no te gusta?"

        mc "Te lo digo."

        show nino c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        nino "¡Idiota! ¡La respuesta era «te va a quedar bien»!"

        mc "Te va a quedar bien."

        nino "Ahora ya no vale."

        narrador "El sol estaba a punto de esconderse. Ninguno de los dos se movió del toldo."

        nino "¿Qué miras tanto?"

        mc "Cómo brilla."

        nino "El frasco está aquí arriba."

        mc "Ya lo sé."

        narrador "Casi se le cayó. Lo agarró en el aire con las dos manos."

        nino "V-vámonos. Se hace tarde. Y no pites."

        ## --- Fin del CG · cg_nino_cumple ---
        ## --- El minijuego: n2 (M05). La intro va sobre esta calle y él solo funde a la cocina: no cortar antes ---

        if "nino" in CUMPLE_MJ_JUEGO:

            play music nino fadeout 1.5 fadein 1.0

            call mj_ejecutar(CUMPLE_MJ_JUEGO["nino"], "nino") from _call_mj_ejecutar_cumple_nino

        $ cumple_res = cumple_mj.get("nino") or {}

        $ cumple_datos = cumple_res.get("datos") or {}

        $ cumple_ganado = cumple_res.get("resultado") == "ganado"

        ## n2 no apunta «errores», sino «quemados».

        $ cumple_limpio = cumple_res.get("fallos", 0) == 0 and cumple_datos.get("quemados", 0) == 0

        if cumple_ganado:

            $ cumple_ultima = cumple_datos.get("ultima")

        scene bg_cocina
        with dissolve

        play music cita_nino fadeout 1.5 fadein 1.5

        show nino c2_neutral at pj_calla(0.5)
        with dissolve

        if cumple_ganado and cumple_limpio:

            show nino c2_radiante at pj_habla(0.5)
            with disolucion_lenta

            nino "Ni una quemada. Repítelo."

            mc "Ni una quemada."

            mc_pensamiento "Era la misma cara que puso cuando le ganó 70 yenes al verdulero."

        elif cumple_ganado:

            narrador "Una había salido negra por un lado. Nino la apartó y me la puso en el plato."

            mc "¿No era mía la primera?"

            show nino c2_neutral at pj_habla(0.5)
            with disolucion_lenta

            nino "La primera y la quemada. Se quemó por tu culpa."

            mc "Si yo no hice nada."

            show nino c2_sonriendo at pj_habla(0.5)
            with disolucion_lenta

            nino "Por eso. Nadie me avisó."

        else:

            narrador "Al llegar, Nino me sentó en el banquito y las hizo ella sola, de un tirón."

            show nino c2_neutral at pj_habla(0.5)
            with disolucion_lenta

            nino "Listo. ¿Viste cómo se hace?"

            mc "No me dio tiempo."

            show nino c2_sonriendo at pj_habla(0.5)
            with disolucion_lenta

            nino "Entonces vas a tener que volver otro día."

        ## --- «El 5, la primera hamburguesa es tuya» (cita, Mov. 6) ---

        narrador "Cerró la puerta de la cocina y me puso delante un plato con una sola hamburguesa."

        show nino c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        nino "La primera. Lo prometido."

        mc "¿Y tus hermanas?"

        nino "Que esperen un minuto."

        show nino c2_neutral at pj_calla(0.5)
        with disolucion_lenta

        narrador "Algo arañó la puerta por el otro lado. Itsuki, seguro."

        narrador "La probé. Nino se cruzó de brazos y dejó de respirar."

        mc "Es dulce."

        show nino c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        nino "Al final. Espera."

        narrador "Esperé. Y ahí estaba."

        mc "Es la mejor que he comido."

        show nino c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        nino "¿De verdad? ¿O porque te lo pedí?"

        mc "De verdad. No pienso darle ni un trozo a Itsuki."

        show nino c2_radiante at pj_habla(0.5)
        with disolucion_lenta

        nino "...Eso sí me lo creo."

        ## --- El pelo de Nino: texto aprobado (CAP2_DEFINICION §9) ---

        play music hogar fadeout 1.5 fadein 1.5 volume 0.6

        narrador "Se le había soltado un lazo con el calor. Se lo ató otra vez, delante de la tapa de una olla."

        mc "Antes, con el álbum, le contestaste a Raiha que el pelo te pesaba."

        show nino c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        nino "¿Y?"

        mc "Contestaste demasiado rápido."

        narrador "Esta vez tardó. Bajó el fuego del quemador hasta que dejó de hacer ruido."

        nino "De niñas, las cinco llevábamos el pelo largo, igual que mi madre."

        nino "Mis hermanas se lo fueron cambiando. Yo no quise. Sentía que era algo suyo."

        mc "¿Y por qué te lo cortaste?"

        nino "Porque me miraba al espejo y me acordaba de ella. Pensé que así dolería menos."

        mc "¿Y dolió menos?"

        nino "...No."

        show nino c2_arreglandose at pj_habla(0.5)
        with disolucion_lenta

        narrador "Se tocó uno de los lazos."

        show nino c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        nino "Estos los usaba cuando tenía el pelo largo. No fui capaz de guardarlos."

        mc "Entonces no lo cortaste todo."

        narrador "Iba a contestarme. Le tembló la barbilla y se puso a picar cebolla. Ya no hacía falta cebolla."

        show nino c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        nino "Es la cebolla."

        mc "Pica mucho."

        nino "...Muchísimo."

        narrador "Me puse a su lado y piqué yo también. Lloramos los dos un rato, por la cebolla."

        scene bg_cocina
        with dissolve

        ## --- Entran las demás ---

        play music cena fadeout 1.5 fadein 1.5

        narrador "La puerta se abrió de golpe. Las cuatro estaban apoyadas en ella y cayeron una encima de otra."

        show raiha emocionada at pj_habla(0.10)
        show ichika c2_neutral at pj_calla(0.30)
        show nino c2_neutral at pj_calla(0.45)
        show miku c2_neutral at pj_calla(0.60)
        show yotsuba c2_neutral at pj_calla(0.75)
        show itsuki c2_neutral at pj_calla(0.90)
        with dissolve

        raiha "¡Mi silbato! ¿Cuántas veces te pitaste?"

        mc "Once."

        show raiha emocionada at pj_calla(0.10)
        show nino c2_neutral at pj_habla(0.45)
        with disolucion_lenta

        nino "Fue insoportable."

        mc "¿Y las papas?"

        show nino c2_neutral at pj_calla(0.45)
        show raiha preocupada at pj_habla(0.10)
        with disolucion_lenta

        raiha "Quedan tres. Parpadeé."

        hide raiha
        with dissolve

        show ichika c2_neutral at pj_calla(0.10)
        show nino c2_neutral at pj_calla(0.30)
        show miku c2_neutral at pj_calla(0.50)
        show yotsuba c2_neutral at pj_calla(0.70)
        with mover

        show ichika c2_neutral at pj_habla(0.10)
        with disolucion_lenta

        ichika "Tienen los ojos rojos. Los dos."

        show ichika c2_neutral at pj_calla(0.10)
        show nino c2_sonrojada at pj_habla(0.30)
        with disolucion_lenta

        nino "Es la cebolla."

        show nino c2_sonrojada at pj_calla(0.30)
        show ichika c2_sonriendo at pj_habla(0.10)
        with disolucion_lenta

        ichika "Sí. La cebolla es terrible."

    else:

        ## --- Sin cita cálida: él hace de mesa ---

        show ichika c2_neutral at pj_calla(0.10)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "Tú. Los brazos."

        mc "¿Para qué?"

        narrador "Me puso dos platos en cada brazo, uno en cada mano y la mostaza debajo de la barbilla."

        ## --- La excusa: la peor de las cinco ---

        show ichika c2_neutral at pj_calla(0.30)
        show nino c2_neutral at pj_calla(0.45)
        show miku c2_neutral at pj_calla(0.60)
        show yotsuba c2_sonriendo at pj_calla(0.75)
        with mover

        show raiha regano at pj_habla(0.10)
        with dissolve

        raiha "¡Alto! ¡Eso es ayudar!"

        show raiha regano at pj_calla(0.10)
        show nino c2_neutral at pj_habla(0.45)
        with disolucion_lenta

        nino "No. Los platos se sostienen solos. Él pasaba por debajo."

        narrador "Nadie habló. Yo creo que hasta el refrigerador dejó de hacer ruido."

        show nino c2_neutral at pj_calla(0.45)
        show ichika c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        ichika "Es la peor excusa que he oído en mi vida. Y yo me invento una cada mañana."

        show ichika c2_neutral at pj_calla(0.30)
        show raiha preocupada at pj_habla(0.10)
        with disolucion_lenta

        raiha "No sé ni qué pitar."

        show raiha preocupada at pj_calla(0.10)
        show miku c2_neutral at pj_habla(0.60)
        with disolucion_lenta

        miku_c2 "Tiene platos encima y no se mueve. Es una mesa."

        show miku c2_neutral at pj_calla(0.60)
        show itsuki c2_orgullosa at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Y las mesas no ayudan. Las mesas están."

        show itsuki c2_orgullosa at pj_calla(0.90)
        show raiha hablando at pj_habla(0.10)
        with disolucion_lenta

        raiha "...Eso es verdad."

        show raiha emocionada at pj_habla(0.10)
        with disolucion_lenta

        raiha "¡Mesa aprobada! ¡Pero si habla, le pito!"

        show raiha emocionada at pj_calla(0.10)
        show yotsuba c2_sonriendo at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡Qué mesa tan alta!"

        mc_pensamiento "Quise protestar. Las mesas no protestan."

        show yotsuba c2_sonriendo at pj_calla(0.75)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Esta mesa respira."

        show itsuki c2_neutral at pj_calla(0.90)
        show miku c2_neutral at pj_habla(0.60)
        with disolucion_lenta

        miku_c2 "Es un modelo antiguo."

        show miku c2_neutral at pj_calla(0.60)
        show ichika c2_guino at pj_habla(0.30)
        with disolucion_lenta

        ichika "¿Me guardas esto, mesa?"

        narrador "Me puso un vaso encima de la cabeza. Raiha daba vueltas alrededor, con el silbato listo."

        show ichika c2_guino at pj_calla(0.30)
        show raiha regano at pj_habla(0.10)
        with disolucion_lenta

        raiha "¡Se movió!"

        show raiha regano at pj_calla(0.10)
        show yotsuba c2_sonrojada at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡Fue un temblor! ¡Aquí hay muchos!"

        narrador "Entonces me picó la nariz. Las mesas no tienen nariz. Aguanté todo lo que pude."

        narrador "Estornudé. Nino agarró tres platos en el aire. Itsuki, solo el que tenía comida."

        show yotsuba c2_sonrojada at pj_calla(0.75)
        show nino c2_neutral at pj_habla(0.45)
        with disolucion_lenta

        nino "¿Quién le pone tanto peso a una mesa coja?"

        show nino c2_neutral at pj_calla(0.45)
        show ichika c2_sonriendo at pj_habla(0.30)
        with disolucion_lenta

        ichika "Tú."

        show ichika c2_sonriendo at pj_calla(0.30)
        show nino c2_sonrojada at pj_habla(0.45)
        with disolucion_lenta

        nino "...Era una pregunta para las demás."

        hide raiha
        with dissolve

        show ichika c2_sonriendo at pj_calla(0.10)
        show nino c2_sonrojada at pj_calla(0.30)
        show miku c2_neutral at pj_calla(0.50)
        show yotsuba c2_sonrojada at pj_calla(0.70)
        with mover


        ## La piedra de afilar de G11, Mov. 5.

        narrador "Nino había estrenado la piedra de afilar. Partió un tomate en dos y el cuchillo ni sonó."

        show nino c2_sonriendo at pj_habla(0.30)
        with disolucion_lenta

        nino "...Corta."

        narrador "Partió otro. Y otro más. No hacía falta tanto tomate."

        show nino c2_sonriendo at pj_calla(0.30)
        show ichika c2_sonriendo at pj_habla(0.10)
        with disolucion_lenta

        ichika "Nino. Las hamburguesas."

        show ichika c2_sonriendo at pj_calla(0.10)
        show nino c2_sonrojada at pj_habla(0.30)
        with disolucion_lenta

        nino "¡Ya voy!"

        play music cena fadeout 1.5 fadein 1.5
        narrador "Las fue sacando de dos en dos. Se las comían de pie, según salían del fuego."

    ## --- La cena (común) ---

    show ichika c2_sonriendo at pj_calla(0.10)
    show nino c2_sonrojada at pj_calla(0.30)
    show yotsuba c2_neutral at pj_calla(0.70)
    show itsuki c2_radiante at pj_habla(0.90)
    with disolucion_lenta

    itsuki "¿Cuáles son las mías?"

    show itsuki c2_radiante at pj_calla(0.90)
    show nino c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    nino "Las cinco de la derecha."

    show nino c2_neutral at pj_calla(0.30)
    show yotsuba c2_neutral at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡Las cinco! ¿Y nosotras?"

    show yotsuba c2_neutral at pj_calla(0.70)
    show nino c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    nino "Las otras. Por eso las separé."

    show nino c2_neutral at pj_calla(0.30)
    show miku c2_neutral at pj_habla(0.50)
    with disolucion_lenta

    miku_c2 "La mía tiene forma de casco."

    show miku c2_neutral at pj_calla(0.50)
    show ichika c2_sonriendo at pj_habla(0.10)
    with disolucion_lenta

    ichika "Miku, todas tienen forma de casco."

    show ichika c2_sonriendo at pj_calla(0.10)
    show yotsuba c2_sonriendo at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡La mía es un sol!"

    show ichika c2_sonriendo at pj_calla(0.30)
    show nino c2_neutral at pj_calla(0.45)
    show miku c2_neutral at pj_calla(0.60)
    show yotsuba c2_sonriendo at pj_calla(0.75)
    with mover

    show raiha emocionada at pj_habla(0.10)
    with dissolve

    raiha "¡La invitación decía la verdad! ¡Hamburguesas!"

    narrador "La llevaba en la mano, para comparar. Ya tenía salsa por los dos lados."

    show raiha hablando at pj_habla(0.10)
    with disolucion_lenta

    raiha "¿Me enseñas a hacerlas?"

    show raiha hablando at pj_calla(0.10)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "Cuando llegues a la sartén."

    show nino c2_neutral at pj_calla(0.45)
    show raiha emocionada at pj_habla(0.10)
    with disolucion_lenta

    raiha "¡Ya llego! ¡Con banquito!"

    narrador "Nino se la quedó mirando. Ella también usa el banquito."

    show raiha emocionada at pj_calla(0.10)
    show nino c2_sonriendo at pj_habla(0.45)
    with disolucion_lenta

    nino "...Entonces ven cuando quieras."

    hide raiha
    with dissolve

    show ichika c2_sonriendo at pj_calla(0.10)
    show nino c2_sonriendo at pj_calla(0.30)
    show miku c2_neutral at pj_calla(0.50)
    show yotsuba c2_sonriendo at pj_calla(0.70)
    with mover

    if nino_visitada_cap2 and nino_rama_cap2 == "calida":

        narrador "Dieron el primer mordisco. Y se quedaron calladas las cuatro."

        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "¿Qué pasa? ¿Están malas?"

        show nino c2_neutral at pj_calla(0.30)
        show ichika c2_neutral at pj_habla(0.10)
        with disolucion_lenta

        ichika "Es dulce."

        show ichika c2_neutral at pj_calla(0.10)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Al final."

        show miku c2_neutral at pj_calla(0.50)
        show yotsuba c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "Yo... ya sé a qué sabe."

        narrador "Ninguna lo explicó. Nino se dio la vuelta y removió una olla vacía."

        show yotsuba c2_neutral at pj_calla(0.70)
        show nino c2_sonrojada at pj_habla(0.30)
        with disolucion_lenta

        nino "Pues coman. Que se enfría."

        if yotsuba_beat_cap2 == "calida":

            ## Lo que Nino recordó en la cita (Mov. 4): «Yotsuba se manchaba la cara entera».

            narrador "Dos minutos después, Yotsuba tenía salsa hasta en la frente. Itsuki iba por la cuarta."

            show nino c2_sonriendo at pj_habla(0.30)
            with disolucion_lenta

            nino "Igual que siempre."

        ## --- La última: datos["ultima"] ---

        if cumple_ultima == "itsuki":

            narrador "Quedaba una en el plato. Nino se la puso delante a Itsuki."

            show nino c2_neutral at pj_habla(0.30)
            with disolucion_lenta

            nino "Según él, tú siempre repites."

            show nino c2_neutral at pj_calla(0.30)
            show itsuki c2_orgullosa at pj_habla(0.90)
            with disolucion_lenta

            itsuki "Esto no es repetir. Es terminar lo que empecé."

        elif cumple_ultima == "nino":

            narrador "Quedaba una. Ichika le puso el banquito detrás a Nino y Miku le quitó la espátula."

            show nino c2_neutral at pj_habla(0.30)
            with disolucion_lenta

            nino "¿Qué hacen?"

            show nino c2_neutral at pj_calla(0.30)
            show yotsuba c2_saludando at pj_habla(0.70)
            with disolucion_lenta

            yotsuba "¡Es la tuya! ¡Siéntate!"

            narrador "Llevaba de pie desde las 8 de la mañana. Se sentó y se comió todo, sin una sola queja."

        elif cumple_ultima == "medias":

            narrador "Quedaba media hamburguesa en el plato. La otra media la tenía yo en la mano."

            show nino c2_neutral at pj_calla(0.30)
            show ichika c2_guino at pj_habla(0.10)
            with disolucion_lenta

            ichika "¿Y esa por qué está partida?"

            show ichika c2_guino at pj_calla(0.10)
            show nino c2_sonrojada at pj_habla(0.30)
            with disolucion_lenta

            nino "Se rompió sola."

            show nino c2_sonrojada at pj_calla(0.30)
            show miku c2_neutral at pj_habla(0.50)
            with disolucion_lenta

            miku_c2 "Está cortada con cuchillo."

            show miku c2_neutral at pj_calla(0.50)
            show nino c2_sonrojada at pj_habla(0.30)
            with disolucion_lenta

            nino "¡Es que ahora corta!"

        else:

            narrador "Nadie vio quién se comió la última. Itsuki se limpió la boca."

        scene bg_cocina
        with dissolve

    else:

        ## Tibia: la cucharada rasa. Fría: el sobre. Sin cita: él no sabe qué receta es.

        if nino_visitada_cap2 and nino_rama_cap2 == "tibia":

            show yotsuba c2_sonriendo at pj_habla(0.70)
            with disolucion_lenta

            yotsuba "¡Saben igual! ¡Igual, igual que antes!"

            show yotsuba c2_sonriendo at pj_calla(0.70)
            show nino c2_sonriendo at pj_habla(0.30)
            with disolucion_lenta

            nino "Exactamente igual. Es la medida."

            narrador "Sonrió. Pero se quedó con la cuchara en la mano, como si le faltara algo por hacer."

        elif nino_visitada_cap2 and nino_rama_cap2 == "fria":

            show itsuki c2_sonriendo at pj_habla(0.90)
            with disolucion_lenta

            itsuki "Están ricas."

            show itsuki c2_sonriendo at pj_calla(0.90)
            show nino c2_neutral at pj_habla(0.30)
            with disolucion_lenta

            nino "¿Y?"

            show nino c2_neutral at pj_calla(0.30)
            show itsuki c2_neutral at pj_habla(0.90)
            with disolucion_lenta

            itsuki "Y voy por la tercera."

            narrador "Nino esperó un poco más, por si alguna decía otra cosa. Después volvió a la sartén."

        else:

            show itsuki c2_neutral at pj_habla(0.90)
            with disolucion_lenta

            itsuki "Les falta algo."

            narrador "Se hizo el silencio. Nino bajó la espátula, muy despacio."

            show itsuki c2_neutral at pj_calla(0.90)
            show nino c2_neutral at pj_habla(0.30)
            with disolucion_lenta

            nino "¿El qué?"

            show nino c2_neutral at pj_calla(0.30)
            show itsuki c2_radiante at pj_habla(0.90)
            with disolucion_lenta

            itsuki "Otra al lado."

            show itsuki c2_radiante at pj_calla(0.90)
            show nino c2_sonrojada at pj_habla(0.30)
            with disolucion_lenta

            nino "¡Casi me da algo, Itsuki!"

        ## --- El regalo de Nino: la hamburguesa con huevo frito (G11, Mov. 7) ---

        narrador "Yo seguía siendo una mesa. Nino me quitó los platos de encima, uno por uno, y me dio otro."

        narrador "Era una hamburguesa con un huevo frito encima."

        show itsuki c2_neutral at pj_calla(0.90)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "El 15 de abril cenaste un huevo solo. Este viene acompañado."

        mc "Nino..."

        show nino c2_sonrojada at pj_habla(0.30)
        with disolucion_lenta

        nino "No es que me diera pena. Sobraba un huevo."

        show nino c2_sonrojada at pj_calla(0.30)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "No sobraba ninguno. Los conté."

        show miku c2_neutral at pj_calla(0.50)
        show nino c2_sonrojada at pj_habla(0.30)
        with disolucion_lenta

        nino "¡Miku!"

        if nino_visitada_cap2 and nino_rama_cap2 == "tibia":

            ## Cobra «Cuando ella las hacía, nosotras siempre...» (cita) y «Mañana se lo pregunto» (víspera).

            scene bg_cocina
            with dissolve

            narrador "Esperé a que las demás se fueran con sus platos. Nino fregaba la olla de la salsa."

            show nino c2_neutral at pj_habla(0.5)
            with dissolve

            mc "El otro día, en la calle comercial, dejaste una frase a la mitad."

            nino "Te pedí que la olvidaras."

            mc "Lo intenté. «Nosotras siempre...»"

            narrador "Cerró el grifo. Pensé que me iba a echar."

            show nino c2_sonriendo at pj_habla(0.5)
            with disolucion_lenta

            nino "...Metíamos el dedo en la salsa. Las cinco."

            nino "Siempre. Cuando llegaba a la mesa, ya no quedaba ni la mitad."

            narrador "Todavía había salsa en el fondo de la olla. Me la puso delante."

            show nino c2_neutral at pj_habla(0.5)
            with disolucion_lenta

            nino "¿Qué esperas? Llevas años de retraso."

            narrador "Metí el dedo. Ella metió el suyo después. Estaba dulce."

            show nino c2_sonrojada at pj_habla(0.5)
            with disolucion_lenta

            nino "Si se lo cuentas a mis hermanas, no vuelves a comer aquí."

            narrador "Detrás de la puerta se oyeron cuatro risitas."

            mc_pensamiento "Aquel día le hice caso y me callé. Casi me pierdo esto."

            scene bg_cocina
            with dissolve

        elif nino_visitada_cap2 and nino_rama_cap2 == "fria":

            ## Cobra las pantuflas de visita (G11, Mov. 1), el sobre (cita) y el 18 corrido (G11, Mov. 7).

            scene bg_cocina
            with dissolve

            show nino c2_neutral at pj_habla(0.5)
            with dissolve

            narrador "A sus hermanas se las daba en la mano. A mí, con mantel, servilleta de tela y dos tenedores."

            nino "Buen provecho."

            show nino c2_neutral at pj_calla(0.5)
            with disolucion_lenta

            mc_pensamiento "Otra vez de visita."

            narrador "Levanté el huevo para probarlo. Debajo, con kétchup, decía «IDIOTA»."

            narrador "Nino limpiaba una sartén que ya estaba limpia."

            show nino c2_neutral at pj_habla(0.5)
            with disolucion_lenta

            nino "¿Pasa algo?"

            mc "No. Tienes buena letra."

            show nino c2_sonriendo at pj_habla(0.5)
            with disolucion_lenta

            nino "A mí no se me corre el kétchup."

            narrador "Me comí todo menos la palabra. Esa la dejé para el final."

            mc "Está rica. ¿Le pusiste el sobre?"

            show nino c2_neutral at pj_habla(0.5)
            with disolucion_lenta

            nino "Sí. Es lo práctico."

            mc_pensamiento "Estaba rica. Como cualquier hamburguesa rica. Y la idea del sobre había sido mía."

            scene bg_cocina
            with dissolve

        else:

            narrador "Fui a dar el primer mordisco y noté algo. Detrás de mí había una fila."

            show nino c2_neutral at pj_habla(0.30)
            with disolucion_lenta

            nino "¿Qué están haciendo?"

            show nino c2_neutral at pj_calla(0.30)
            show itsuki c2_neutral at pj_habla(0.90)
            with disolucion_lenta

            itsuki "Esperamos la nuestra. La del huevo."

            show itsuki c2_neutral at pj_calla(0.90)
            show yotsuba c2_sonriendo at pj_habla(0.70)
            with disolucion_lenta

            yotsuba "¡Nosotras también cumplimos años!"

            show yotsuba c2_sonriendo at pj_calla(0.70)
            show nino c2_neutral at pj_habla(0.30)
            with disolucion_lenta

            nino "Ya tienen las suyas."

            show nino c2_neutral at pj_calla(0.30)
            show ichika c2_sonriendo at pj_habla(0.10)
            with disolucion_lenta

            ichika "Sin huevo."

            show ichika c2_sonriendo at pj_calla(0.10)
            show miku c2_neutral at pj_habla(0.50)
            with disolucion_lenta

            miku_c2 "Es una injusticia histórica."

            show miku c2_neutral at pj_calla(0.50)
            show nino c2_neutral at pj_habla(0.30)
            with disolucion_lenta

            nino "Solo había uno. Y es de él."

            narrador "Pinché la yema. Oí cuatro suspiros detrás de la oreja."

            show nino c2_sonriendo at pj_habla(0.30)
            with disolucion_lenta

            nino "Come rápido. No sé cuánto las puedo contener."

            scene bg_cocina
            with dissolve

    ## --- Eco: el gesto de su cita; sin cita, la ropa ---

    $ cumple_eco = "ropa"

    if nino_visitada_cap2:

        $ cumple_eco = gesto_cap2.get("nino", "ropa")

    ## El minijuego ya cobra «lista» en su intro: en la cálida sale la ropa.

    if nino_visitada_cap2 and nino_rama_cap2 == "calida" and cumple_eco == "lista":

        $ cumple_eco = "ropa"

    show nino c2_neutral at pj_calla(0.5)
    with dissolve

    if cumple_eco == "bolsas":

        narrador "Nino me preparó una bolsa para llevar. Lo que pesaba, abajo. Los tomates, arriba de todo."

        mc "¿Quién te enseñó eso?"

        show nino c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        nino "Raiha."

    elif cumple_eco == "lista":

        narrador "En el refrigerador estaba la lista de la cena. Todo tachado, y bien recto."

        mc "Al final dice «huevo frito». Con otra tinta."

        show nino c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        nino "Se apunta aunque haya en casa. Así no se olvida."

    elif cumple_eco == "dulce":

        narrador "Nino me puso una manzana acaramelada en la mano. No supe de dónde la había sacado."

        show nino c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        nino "Te debía una."

        mc "Le falta un poco de dulce."

        show nino c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        nino "¡Idiota! ...Dámela, que la pruebo yo."

    elif cumple_eco == "ropa" and atuendo_cap2.get("nino") == "practico":

        show nino c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        nino "Tenías razón. Esto abriga. Llevo una hora delante del fuego y me estoy derritiendo."

        mc "Puedes quitarte la torera."

        show nino c2_arreglandose at pj_habla(0.5)
        with disolucion_lenta

        nino "¿Y arruinar el conjunto? Ni loca."

    elif cumple_eco == "ropa" and atuendo_cap2.get("nino") == "detalle":

        narrador "Nino me quitó la servilleta blanca y me dio una azul."

        mc "Es una servilleta."

        show nino c2_arreglandose at pj_habla(0.5)
        with disolucion_lenta

        nino "Siempre hay que buscar lo que mejor le queda a cada uno."

    elif cumple_eco == "ropa" and atuendo_cap2.get("nino") == "bonito":

        mc "Te queda bien."

        show nino c2_arreglandose at pj_habla(0.5)
        with disolucion_lenta

        nino "Ya lo sé. ¿La torera?"

        mc "El delantal."

        show nino c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        nino "...Eso no lo sabía."

    scene bg_cocina
    with dissolve

    ## --- Puente al Mov. 12 ---

    narrador "Afuera ya era de noche. No quedaba ni una hamburguesa, ni una papa, ni una miga."

    show nino c2_neutral at pj_calla(0.30)
    show itsuki c2_neutral at pj_habla(0.70)
    with dissolve

    itsuki "Nino. ¿Y el segundo plato?"

    narrador "Nino se rió. Itsuki no. No era un chiste."

    jump cap2_cumple_m12


################################################################################
##  MOV. 12 · ESTO ES UNA EMERGENCIA (Itsuki)
################################################################################

label cap2_cumple_m12:

    $ cumple_libreta = None

    ## Viene del Mov. 11. Ya es de noche; la hora no se nombra.

    scene bg_departamento_cumple_noche
    with dissolve

    if itsuki_visitada_cap2 and itsuki_rama_cap2 == "calida":

        play music cita_itsuki fadeout 1.5 fadein 1.5

    else:

        play music itsuki fadeout 1.5 fadein 1.5

    narrador "Itsuki revisó la mesa, los armarios y debajo del sofá. Después se plantó en medio de la sala."

    show ichika c2_neutral at pj_calla(0.10)
    show nino c2_neutral at pj_calla(0.30)
    show miku c2_neutral at pj_calla(0.50)
    show yotsuba c2_neutral at pj_calla(0.70)
    show itsuki c2_neutral at pj_habla(0.90)
    with dissolve

    itsuki "Atención, por favor. Esto es una emergencia."

    show itsuki c2_neutral at pj_calla(0.90)
    show ichika c2_sonriendo at pj_habla(0.10)
    with disolucion_lenta

    ichika "¿Quién se murió?"

    show ichika c2_sonriendo at pj_calla(0.10)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "La cena."

    show itsuki c2_neutral at pj_calla(0.90)
    show nino c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    if cumple_ultima == "itsuki":

        nino "Te comiste seis hamburguesas."

    else:

        nino "Te comiste cinco hamburguesas."

    show nino c2_neutral at pj_calla(0.30)
    show itsuki c2_orgullosa at pj_habla(0.90)
    with disolucion_lenta

    if cumple_ultima == "itsuki":

        itsuki "Cinco. La sexta solo la terminé. Y ahí empezó el problema."

    else:

        itsuki "Exacto. Eran cinco y se acabaron. Ahí empezó el problema."

    show itsuki c2_orgullosa at pj_calla(0.90)
    show yotsuba c2_sonriendo at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡Yo también comería algo más!"

    show yotsuba c2_sonriendo at pj_calla(0.70)
    show miku c2_neutral at pj_habla(0.50)
    with disolucion_lenta

    miku_c2 "Yo tengo sitio."

    show miku c2_neutral at pj_calla(0.50)
    show ichika c2_guino at pj_habla(0.10)
    with disolucion_lenta

    ichika "Yo también. Y juro que ya cené."

    show ichika c2_guino at pj_calla(0.10)
    show nino c2_sonrojada at pj_habla(0.30)
    with disolucion_lenta

    nino "¿¡Pero cómo es que no se llenan!?"

    show nino c2_sonrojada at pj_calla(0.30)
    show itsuki c2_orgullosa at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Se abre la asamblea. Punto uno: hay hambre. Punto dos: no hay comida."

    show itsuki c2_orgullosa at pj_calla(0.90)
    show yotsuba c2_neutral at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¿Y el punto tres?"

    show yotsuba c2_neutral at pj_calla(0.70)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "El punto tres son las ideas. Las escucho."

    show itsuki c2_neutral at pj_calla(0.90)
    show miku c2_neutral at pj_habla(0.50)
    with disolucion_lenta

    miku_c2 "Hay un castillo que tenía comida escondida en las paredes. Por si se quedaban encerrados."

    narrador "Itsuki le dio dos golpes a la pared de la sala, para ver si había algo dentro."

    show miku c2_neutral at pj_calla(0.50)
    show itsuki c2_radiante at pj_habla(0.90)
    with disolucion_lenta

    itsuki "¡Ahí hay algo! ¡Puede ser comida!"

    show itsuki c2_radiante at pj_calla(0.90)
    show nino c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    nino "Dentro solo hay cables, Itsuki."

    show nino c2_neutral at pj_calla(0.30)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Qué oportunidad perdida."

    show itsuki c2_neutral at pj_calla(0.90)
    show ichika c2_sonriendo at pj_habla(0.10)
    with disolucion_lenta

    ichika "Miku, la próxima vez cuéntale historias sin comida."

    show ichika c2_guino at pj_calla(0.30)
    show nino c2_sonrojada at pj_calla(0.45)
    show miku c2_neutral at pj_calla(0.60)
    show yotsuba c2_sonriendo at pj_calla(0.75)
    with mover

    show raiha hablando at pj_habla(0.10)
    with dissolve

    raiha "Yo quiero... algo con mucha salsa..."

    narrador "No terminó de pedirlo. Se había quedado dormida en el sofá, con el silbato en la boca."

    hide raiha
    with dissolve

    show ichika c2_guino at pj_calla(0.10)
    show nino c2_sonrojada at pj_calla(0.30)
    show miku c2_neutral at pj_calla(0.50)
    show yotsuba c2_sonriendo at pj_calla(0.70)
    with mover

    narrador "Cada vez que respiraba, pitaba."

    narrador "Ichika le puso el antifaz. Ahora Raiha dormía, pitaba y nos vigilaba, todo junto."

    if itsuki_visitada_cap2 and itsuki_rama_cap2 == "calida":

        ## --- La excusa: se la aprueba una árbitra dormida ---

        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Voy a salir por la segunda ronda. Y él viene conmigo."

        show itsuki c2_neutral at pj_calla(0.90)
        show ichika c2_guino at pj_habla(0.10)
        with disolucion_lenta

        ichika "¿Y qué opina la árbitra?"

        play sound audio.sfx_silbato volume 0.6
        narrador "Raiha pitó."

        show ichika c2_guino at pj_calla(0.10)
        show itsuki c2_sonrojada at pj_habla(0.90)
        with disolucion_lenta

        itsuki "No es ayudar. En una emergencia no se ayuda. Se colabora."

        narrador "Raiha volvió a pitar. Itsuki le hizo una reverencia."

        show itsuki c2_orgullosa at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Lo tomo como un sí."

        show itsuki c2_orgullosa at pj_calla(0.90)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Está dormida."

        show miku c2_neutral at pj_calla(0.50)
        show itsuki c2_orgullosa at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Las decisiones de la árbitra no se discuten."

        scene bg_departamento_cumple_noche
        with dissolve

        show itsuki c2_neutral at pj_habla(0.5)
        with dissolve

        narrador "Subió a su cuarto y bajó con su caja de almuerzo. Escondía algo detrás. Era la libreta."

        mc "Hoy no ibas a apuntar nada."

        show itsuki c2_orgullosa at pj_habla(0.5)
        with disolucion_lenta

        itsuki "No voy a apuntar. Voy a transcribir."

        mc "¿Y qué diferencia hay?"

        show itsuki c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Apuntar es para mí. Transcribir es para los demás."

        scene bg_departamento_cumple_noche
        with dissolve

        show ichika c2_neutral at pj_calla(0.10)
        show nino c2_neutral at pj_calla(0.30)
        show miku c2_neutral at pj_calla(0.50)
        show yotsuba c2_neutral at pj_calla(0.70)
        show itsuki c2_neutral at pj_calla(0.90)
        with dissolve

        narrador "Sus hermanas le gritaron los pedidos desde el sofá, unas por encima de otras."

        show ichika c2_sonriendo at pj_habla(0.10)
        with disolucion_lenta

        ichika "Lo que sea. Pero que no haya que masticar mucho."

        show ichika c2_sonriendo at pj_calla(0.10)
        show yotsuba c2_radiante at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Lo mío, calentito!"

        show yotsuba c2_radiante at pj_calla(0.70)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "Yo, nada. Después de esas hamburguesas no quiero ver comida en una semana."

        show nino c2_neutral at pj_calla(0.30)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "«Nino: nada.» Qué línea tan triste."

        ## --- La calle de los puestos ---

        scene bg_calle_puestos_noche
        with dissolve

        ## --- CG [NUEVO] · cg_itsuki_cumple (A31, sección de Itsuki). Solo cita cálida: sostiene unas 25 líneas ---
        ## Plano POV. Itsuki sola, de noche, en la entrada de la calle de puestos, bajo dos filas de farolillos rojos
        ## encendidos. Con un brazo aprieta la libreta cerrada contra el pecho; en la otra mano lleva la caja de
        ## almuerzo abierta y vacía, y se la enseña a la cámara. Seria y sonrojada. Ropa de calle, horquillas de
        ## estrella. Detrás, los puestos desenfocados y algo de vapor. Sin letras. Sin el protagonista.
        ## Mientras no exista, la escena va con sprites, tal como está.

        show itsuki c2_neutral at pj_habla(0.5)
        with dissolve

        narrador "Los farolillos ya estaban encendidos. Itsuki se paró en la entrada de la calle."

        itsuki "La última vez te hice una promesa. La próxima invitaba yo."

        mc "Y no la apuntaste. Te ibas a acordar tú sola."

        show itsuki c2_orgullosa at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Me acordé todos los días."

        narrador "Itsuki oyó lo que acababa de confesar. Quiso arreglarlo."

        show itsuki c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Rectifico. Casi todos."

        mc "¿Cuál no?"

        itsuki "...Lo estoy buscando."

        mc "¿Y la caja?"

        narrador "La inclinó para que viera el fondo. Estaba vacía."

        show itsuki c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Me la regalaste para llenarla. Llevo toda la tarde pensando con qué."

        mc "Raiha ya te la llenó."

        show itsuki c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Eso duró nueve segundos."

        mc "¿Y con qué la quieres llenar?"

        show itsuki c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Con un poco de cada puesto. Los seis en los que paramos tú y yo."

        mc "No van a caber."

        show itsuki c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Pues habrá que volver otro día. Y otro. Hasta que quepan."

        narrador "Le salió con toda la seriedad del mundo. Después se puso del color de los farolillos."

        itsuki "Lo digo por la caja."

        mc "Claro. Por la caja."

        puestera "¡Itsuki! ¡Otra vez acompañada!"

        itsuki "¡Es una emergencia!"

        mc_pensamiento "Antes necesitaba una deuda para volver a verme. Ahora le bastaba con una caja vacía."

        show itsuki c2_orgullosa at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Voy a leer los pedidos una sola vez. Después cierro la libreta y lo hacemos de memoria."

        show itsuki c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Los dos."

        ## --- Fin del CG · cg_itsuki_cumple ---
        ## --- El minijuego: it2 (M04) ---

        if "itsuki" in CUMPLE_MJ_JUEGO:

            play music itsuki fadeout 1.5 fadein 1.0

            call mj_ejecutar(CUMPLE_MJ_JUEGO["itsuki"], "itsuki") from _call_mj_ejecutar_cumple_itsuki

        $ cumple_res = cumple_mj.get("itsuki") or {}

        $ cumple_datos = cumple_res.get("datos") or {}

        $ cumple_ganado = cumple_res.get("resultado") == "ganado"

        $ cumple_limpio = cumple_res.get("fallos", 0) == 0 and cumple_datos.get("errores", 0) == 0

        if cumple_ganado:

            $ cumple_libreta = cumple_datos.get("libreta")

        ## --- La vuelta, despacio: vale para los tres finales del minijuego. El gesto de ella y lo que él entiende ---

        scene bg_calle_puestos_noche
        with dissolve

        play music cita_itsuki fadeout 1.5 fadein 1.5

        show itsuki c2_neutral at pj_calla(0.5)
        with dissolve

        narrador "La bolsa pesaba mucho. Cada uno la agarró de un lado y la llevamos entre los dos."

        narrador "Itsuki caminaba despacio. Con comida caliente en la mano. Eso no lo hace nunca."

        mc "Se va a enfriar."

        show itsuki c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Lo sé."

        mc "Tu casa está a diez minutos."

        show itsuki c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Hoy pueden ser quince."

        show itsuki c2_sonrojada at pj_calla(0.5)
        with disolucion_lenta

        narrador "Una pareja venía de frente. Itsuki no soltó la bolsa: se pegó a mí para dejarlos pasar."

        narrador "La pareja ya iba por la esquina. Ella seguía pegada a mi brazo."

        mc "Ya pasaron."

        show itsuki c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Vienen más."

        narrador "No venía nadie."

        mc_pensamiento "Itsuki dejaba enfriar la cena por caminar un rato más conmigo. Eso no hacía falta apuntarlo."

        scene bg_departamento_cumple_noche
        with dissolve

        play music cita_itsuki if_changed fadeout 1.5 fadein 1.5

        show ichika c2_neutral at pj_calla(0.10)
        show nino c2_neutral at pj_calla(0.30)
        show miku c2_neutral at pj_calla(0.50)
        show yotsuba c2_neutral at pj_calla(0.70)
        show itsuki c2_neutral at pj_calla(0.90)
        with dissolve

        if cumple_ganado and cumple_limpio:

            narrador "Volvimos con todo. Itsuki fue repartiendo los paquetes sin preguntar de quién era cada uno."

            show itsuki c2_orgullosa at pj_habla(0.90)
            with disolucion_lenta

            itsuki "El encargo está completo. Ni un solo error."

            show itsuki c2_orgullosa at pj_calla(0.90)
            show ichika c2_sonriendo at pj_habla(0.10)
            with disolucion_lenta

            ichika "Me trajiste justo lo que pedí. Y yo ya no me acordaba de qué era."

        elif cumple_ganado:

            narrador "Volvimos con todo. Y con un maíz asado de más. Itsuki se lo dio a Nino."

            show nino c2_sonrojada at pj_habla(0.30)
            with disolucion_lenta

            nino "Yo había pedido «nada»."

            show nino c2_sonrojada at pj_calla(0.30)
            show itsuki c2_neutral at pj_habla(0.90)
            with disolucion_lenta

            itsuki "No les quedaba."

            narrador "Nino protestó. Protestó con la boca llena, y no dejó ni un grano."

        else:

            narrador "Al final Itsuki se acordó ella sola de todo, puesto por puesto. Yo llevé las bandejas."

            mc "¿Para qué me necesitabas?"

            show itsuki c2_sonrojada at pj_habla(0.90)
            with disolucion_lenta

            itsuki "Comer sola es rápido. Pero nada más."

        ## --- La página nueva: datos["libreta"] ---

        if cumple_libreta == "nada":

            narrador "La libreta se quedó en la mesa, abierta por la página nueva. No había nada escrito."

            show ichika c2_neutral at pj_calla(0.10)
            show itsuki c2_neutral at pj_calla(0.90)
            show miku c2_neutral at pj_habla(0.50)
            with disolucion_lenta

            miku_c2 "¿Cuánto te debemos?"

            show miku c2_neutral at pj_calla(0.50)
            show itsuki c2_sonriendo at pj_habla(0.90)
            with disolucion_lenta

            itsuki "Nada. Hoy solo estamos cenando."

        elif cumple_libreta == "plan":

            narrador "La libreta se quedó en la mesa, abierta por la página nueva. Yotsuba la leyó en voz alta."

            show ichika c2_neutral at pj_calla(0.10)
            show itsuki c2_neutral at pj_calla(0.90)
            show yotsuba c2_neutral at pj_habla(0.70)
            with disolucion_lenta

            yotsuba "«Plan: volver.» ¿Volver adónde? ¿Con quién?"

            show yotsuba c2_neutral at pj_calla(0.70)
            show itsuki c2_sonrojada at pj_habla(0.90)
            with disolucion_lenta

            itsuki "¡Es un documento interno!"

        elif cumple_libreta == "mia":

            narrador "La libreta se quedó en la mesa, abierta por la página nueva. Miku sacó la lupa."

            show ichika c2_neutral at pj_calla(0.10)
            show itsuki c2_neutral at pj_calla(0.90)
            show miku c2_neutral at pj_habla(0.50)
            with disolucion_lenta

            miku_c2 "Aquí dice que él te debe una cena."

            show miku c2_neutral at pj_calla(0.50)
            show nino c2_neutral at pj_habla(0.30)
            with disolucion_lenta

            nino "¿Y por qué estás tan contenta?"

            show nino c2_neutral at pj_calla(0.30)
            show itsuki c2_sonrojada at pj_habla(0.90)
            with disolucion_lenta

            itsuki "Porque esta la pienso cobrar."

        ## --- Raiha se despierta ---

        narrador "Itsuki le acercó una bolita de pulpo a Raiha. El silbato dejó de sonar."

        show ichika c2_neutral at pj_calla(0.30)
        show nino c2_neutral at pj_calla(0.45)
        show miku c2_neutral at pj_calla(0.60)
        show yotsuba c2_neutral at pj_calla(0.75)
        show itsuki c2_neutral at pj_calla(0.90)
        with mover

        show raiha emocionada at pj_habla(0.10)
        with dissolve

        raiha "¡Falta! ¡Falta salsa!"

        show raiha emocionada at pj_calla(0.10)
        show ichika c2_guino at pj_habla(0.30)
        with disolucion_lenta

        ichika "Estaba arbitrando en sueños."

        scene bg_departamento_cumple_noche
        with dissolve

        ## --- El regalo de Itsuki: comida que no se apunta ---

        show itsuki c2_neutral at pj_habla(0.5)
        with dissolve

        narrador "Cuando las demás estaban distraídas, Itsuki me puso su caja en las manos. Pesaba."

        narrador "Dentro había un poco de cada puesto. Los seis, en orden."

        show itsuki c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Mi regalo. Este no se apunta."

        mc "Pero la caja es tuya."

        show itsuki c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        itsuki "La comida es para ti. La caja me la tienes que devolver."

        mc "¿Cuándo?"

        show itsuki c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Cuando esté vacía. ...Come despacio."

        mc_pensamiento "Entonces entendí el regalo. No era la comida."

        scene bg_departamento_cumple_noche
        with dissolve

    else:

        ## --- Sin cita cálida: el refrigerador, a oscuras ---

        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "La cocina está cerrada. Quien tenga hambre, que beba agua."

        show nino c2_neutral at pj_calla(0.30)
        show yotsuba c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¿¡Agua!?"

        show yotsuba c2_neutral at pj_calla(0.70)
        show ichika c2_sonriendo at pj_habla(0.10)
        with disolucion_lenta

        ichika "Durmiendo no se tiene hambre. Se lo recomiendo a todo el mundo."

        narrador "Nadie se atrevió a discutir con Nino. Itsuki agachó la cabeza y salió de la sala, muy digna."

        scene bg_cocina_oscuras
        with dissolve

        narrador "Un rato después fui por un vaso de agua. La luz de la cocina estaba apagada."

        narrador "La del refrigerador, no. Había alguien agachado delante."

        mc "¿Itsuki?"

        narrador "La puerta se cerró de golpe. Nos quedamos a oscuras."

        itsuki "No soy Itsuki."

        mc "¿Y quién eres?"

        itsuki "...Miku."

        miku_c2 "Yo estoy aquí."

        narrador "La voz de Miku venía de la sala. Hubo un silencio largo."

        show itsuki c2_sonrojada at pj_habla(0.5)
        with dissolve

        narrador "Itsuki volvió a abrir la puerta para tener algo de luz. Desde el sofá se oía el silbato."

        show itsuki c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Mientras Raiha pite, está dormida. Habla bajo."

        narrador "Detrás de la leche había una caja. Era la de almuerzo, la que le regalé yo."

        itsuki "Quedan tres bolitas de arroz. Las de tu hermana."

        mc "¿Las de esta tarde? ¿Llevan ahí casi cinco horas?"

        show itsuki c2_orgullosa at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Y no las toqué."

        mc_pensamiento "Itsuki. Cinco horas. Con comida en una caja. Nunca he visto nada tan heroico."

        show itsuki c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        itsuki "A las 5 las conté. Eran tres. A las 6 las volví a contar, por si acaso."

        mc "¿Y después?"

        show itsuki c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Después cerré bien la tapa. Nos estábamos mirando demasiado."

        mc "Eres muy fuerte."

        show itsuki c2_orgullosa at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Gracias. Nadie lo sabe."

        mc "Espera. ¿Tenías comida todo este tiempo? ¿Y la emergencia?"

        show itsuki c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Esa era la emergencia. No sabía cuánto más iba a aguantar."

        show itsuki c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Las estaba guardando para ti. Es mi regalo."

        if itsuki_visitada_cap2 and itsuki_rama_cap2 == "tibia":

            ## La disculpa sigue abierta: es la razón que ella tiene para verlo. Otro «casi», como el de los farolillos.

            show itsuki c2_neutral at pj_habla(0.5)
            with disolucion_lenta

            narrador "Se llevó la mano al fajín y sacó la libreta. La sostuvo un momento, sin abrirla."

            mc "¿Lo vas a apuntar?"

            itsuki "Si lo apunto, me lo tendrías que devolver."

            narrador "La libreta volvió al fajín."

            show itsuki c2_sonrojada at pj_habla(0.5)
            with disolucion_lenta

            itsuki "Y esto no quiero que me lo devuelvas."

            narrador "Me puso la primera bolita en la mano. Y dejó la suya encima un segundo de más."

            itsuki "...Qué bien cierra este refrigerador. Casi no hace ruido."

            mc_pensamiento "La otra vez fueron los farolillos. Hoy, el refrigerador. Ya voy aprendiendo a traducirla."

        elif itsuki_visitada_cap2 and itsuki_rama_cap2 == "fria":

            ## Cobra «saldado» (cita) y la línea nueva de G11, Mov. 5: «Cuatro bocados».

            show itsuki c2_neutral at pj_habla(0.5)
            with disolucion_lenta

            narrador "Sacó la libreta y la abrió por la última línea: «Cuatro bocados»."

            mc "¿Con esto me los pagas?"

            itsuki "Esa era la idea. Tres bolitas dan para cuatro bocados. Si tacho la línea, quedamos a mano."

            narrador "Apoyó el lápiz en la línea. No lo movió."

            itsuki "Ya quedamos a mano una vez. Fue una tarde muy correcta."

            mc "Demasiado."

            show itsuki c2_sonrojada at pj_habla(0.5)
            with disolucion_lenta

            itsuki "...Sí. Demasiado."

            narrador "Cerró la libreta sin tachar nada."

            show itsuki c2_neutral at pj_habla(0.5)
            with disolucion_lenta

            itsuki "Esto va aparte. Los cuatro bocados te los sigo debiendo."

            mc_pensamiento "Me sigue debiendo cuatro bocados. Ojalá tarde años en pagármelos."

        else:

            ## Sin cita: lo pilla Nino y acaba de cómplice.

            play sound audio.sfx_manija volume 1.0

            narrador "Alguien venía por el pasillo. Itsuki se escondió detrás de la puerta, con la caja en brazos."

            nino "¿Quién anda ahí?"

            mc "Yo. Vine por agua."

            nino "¿Con la luz apagada?"

            mc "Para ahorrar."

            narrador "Nino se lo pensó."

            nino "Tacaño. Y no toques nada del refrigerador."

            narrador "Los pasos se alejaron. Itsuki salió de detrás de la puerta con los ojos brillantes."

            itsuki "Mentiste por mi comida."

            mc "Se me escapó."

            show itsuki c2_orgullosa at pj_habla(0.5)
            with disolucion_lenta

            itsuki "Eso te convierte en mi cómplice. Es un cargo muy serio."

        ## --- Se las come en el suelo (común) ---

        show itsuki c2_neutral at pj_calla(0.5)
        with disolucion_lenta

        narrador "Nos sentamos en el suelo, con el refrigerador abierto a modo de lámpara."

        narrador "Me comí la primera. Itsuki me miraba sin pestañear."

        play sound audio.sfx_estomago volume 1.0

        narrador "Con la segunda se oyó un rugido en toda la cocina."

        mc "¿Quieres?"

        show itsuki c2_orgullosa at pj_habla(0.5)
        with disolucion_lenta

        itsuki "No. Un regalo es un regalo."

        mc "Te rugió el estómago."

        show itsuki c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        itsuki "...Fue el refrigerador."

        narrador "Partí la última en dos y le di la mitad más grande. Tardó un segundo en aceptarla."

        show itsuki c2_radiante at pj_habla(0.5)
        with disolucion_lenta

        itsuki "¡Gracias por la comida!"

        narrador "Lo gritó. Se le olvidó que nos estábamos escondiendo. El silbato dejó de sonar."

        ## --- Las pillan ---

        scene bg_cocina
        with dissolve

        show raiha regano at pj_calla(0.10)
        show ichika c2_neutral at pj_calla(0.30)
        show nino c2_neutral at pj_calla(0.45)
        show miku c2_neutral at pj_calla(0.60)
        show yotsuba c2_neutral at pj_calla(0.75)
        show itsuki c2_neutral at pj_calla(0.90)
        with dissolve

        play sound audio.sfx_interruptor volume 1.0
        narrador "Se encendió la luz. En la puerta estaban todas, con Raiha delante. Todavía llevaba el antifaz."

        show raiha regano at pj_habla(0.10)
        with disolucion_lenta

        raiha "¡Falta! ¿Quién ayudó a quién?"

        ## --- La excusa ---

        show raiha regano at pj_calla(0.10)
        show itsuki c2_orgullosa at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Nadie. Él comió. Yo miré."

        show itsuki c2_orgullosa at pj_calla(0.90)
        show raiha hablando at pj_habla(0.10)
        with disolucion_lenta

        raiha "...Entonces no es falta."

        show raiha hablando at pj_calla(0.10)
        show nino c2_neutral at pj_habla(0.45)
        with disolucion_lenta

        nino "Un momento. ¿¡Quedaba comida!?"

        show nino c2_neutral at pj_calla(0.45)
        show itsuki c2_sonriendo at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Ya no."

        show itsuki c2_sonriendo at pj_calla(0.90)
        show ichika c2_guino at pj_habla(0.30)
        with disolucion_lenta

        ichika "Los dos solos. Y a oscuras."

        show ichika c2_guino at pj_calla(0.30)
        show itsuki c2_sonrojada at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Había un refrigerador."

        show itsuki c2_sonrojada at pj_calla(0.90)
        show miku c2_neutral at pj_habla(0.60)
        with disolucion_lenta

        miku_c2 "Y otra Miku. La oí desde la sala."

        scene bg_cocina
        with dissolve

    scene bg_departamento_cumple_noche
    with dissolve

    ## --- Eco: el gesto de su cita; sin cita, la ropa ---

    $ cumple_eco = "ropa"

    if itsuki_visitada_cap2:

        $ cumple_eco = gesto_cap2.get("itsuki", "ropa")

    ## El minijuego ya cobra «bebida» en su intro: en la cálida sale la ropa.

    if itsuki_visitada_cap2 and itsuki_rama_cap2 == "calida" and cumple_eco == "bebida":

        $ cumple_eco = "ropa"

    show itsuki c2_neutral at pj_calla(0.5)
    with dissolve

    if cumple_eco == "bebida":

        narrador "Itsuki me trajo un vaso de té frío."

        mc "¿Cuánto te debo?"

        show itsuki c2_orgullosa at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Las bebidas no se apuntan."

        mc "Porque son líquidas."

        show itsuki c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Veo que tomaste nota."

    elif cumple_eco == "servilleta":

        narrador "Itsuki me tendió una servilleta sin decir nada."

        mc "¿Qué tengo?"

        show itsuki c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Mejilla izquierda. Desde la merienda."

        mc "¿Y no me avisaste?"

        show itsuki c2_orgullosa at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Tú tardaste cinco puestos."

    elif cumple_eco == "bandeja":

        narrador "Itsuki me quitó el vaso de una mano y el plato de la otra."

        mc "Puedo con los dos."

        show itsuki c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Ya lo sé. Pero así descansas tranquilo."

        narrador "Cuando me los devolvió, el plato estaba más limpio que antes."

    elif cumple_eco == "ropa" and atuendo_cap2.get("itsuki") == "practico":

        mc "En el acuario llamé «normal» a tu ropa."

        show itsuki c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Lo recuerdo. Con exactitud."

        mc "Me faltó la otra mitad: te queda bien."

        show itsuki c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        itsuki "...Acepto la corrección."

    elif cumple_eco == "ropa" and atuendo_cap2.get("itsuki") == "bonito":

        narrador "Itsuki se alisó la falda. No tenía ni una arruga."

        mc "Te sigue quedando bien."

        show itsuki c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        itsuki "No me mires tanto. ...Aunque hoy ya no hay comida que se enfríe."

    elif cumple_eco == "ropa" and atuendo_cap2.get("itsuki") == "detalle":

        narrador "Se le había torcido una horquilla de estrella. Le hice una seña y se la enderezó."

        mc "Ahora sí. Combina."

        show itsuki c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        itsuki "¿Con qué?"

        mc "Con todo."

        show itsuki c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        itsuki "...Eso ya me lo contaste en el acuario."

    scene bg_departamento_cumple_noche
    with dissolve

    ## --- Puente al Mov. 13 ---

    show raiha emocionada at pj_habla(0.30)
    show yotsuba c2_neutral at pj_calla(0.70)
    with dissolve

    raiha "¡Cinco regalos! ¡Ya están todos!"

    show raiha emocionada at pj_calla(0.30)
    show yotsuba c2_sonrojada at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "Todavía no."

    narrador "Las cinco se juntaron debajo de la escalera para hablar en secreto."

    narrador "A mí me sentaron en el sofá, mirando a la pared, para que no viera qué preparaban."

    jump cap2_cumple_m13


################################################################################
##  MOV. 13 · EL SEXTO (las cinco)
################################################################################

label cap2_cumple_m13:

    ## Viene del Mov. 12, de noche y con Raiha ya despierta. Es el sexto regalo: el de las cinco juntas.

    scene bg_departamento_cumple_noche
    with dissolve

    play music cumpleanos fadeout 1.5 fadein 1.5

    show raiha regano at pj_habla(0.5)
    with dissolve

    narrador "Raiha se quedó a mi lado, para vigilar que no hiciera trampa. Ya le habían contado el plan."

    raiha "¡No te des la vuelta!"

    mc "¿Qué están preparando?"

    show raiha emocionada at pj_habla(0.5)
    with disolucion_lenta

    raiha "¡Otro regalo!"

    mc "Ya me dieron cinco."

    show raiha hablando at pj_habla(0.5)
    with disolucion_lenta

    raiha "Esos eran uno de cada una. Este es de las cinco juntas."

    narrador "Se tapó la boca con las dos manos. Eso último era secreto."

    show raiha preocupada at pj_habla(0.5)
    with disolucion_lenta

    raiha "...Yo no te he contado nada."

    if mj_beats_calidos() >= 2:

        ## --- 2 o 3 beats cálidos: el pudín (CG 46). Él lo entiende por el beat de Yotsuba, que se juega siempre ---

        play sound audio.sfx_puerta_abre volume 1.0

        narrador "Se abrió la puerta de la entrada. Las cinco salieron corriendo y la cerraron de golpe."

        mc "¿Se acaban de ir?"

        raiha "No."

        narrador "En toda la casa no se oía ni una voz."

        raiha "...Están jugando a estar calladas."

        narrador "Las cinco se habían ido de su propia fiesta. Y yo seguía mirando una pared."

        scene bg_departamento_cumple_noche
        with dissolve

        ## Él sigue de cara a la pared: hasta que se da la vuelta, solo voces.

        play sound audio.sfx_puerta_abre volume 1.0

        narrador "Diez minutos después volvió a abrirse la puerta. Venían sin aliento."

        if ichika_beat_cap2 == "fria":

            ichika "Me duelen las piernas. Todo el día de pie, y ahora a correr."

        else:

            ichika "No siento las piernas. Que alguien me lleve al sofá."

        nino "¡No agites la bolsa, Yotsuba!"

        itsuki "Puedo llevarla yo."

        nino "Tú, menos que nadie."

        miku_c2 "Más bajo. Nos está oyendo."

        mc "Un poco."

        yotsuba "¡No oíste nada!"

        play sound audio.sfx_silbato volume 0.6
        narrador "Raiha pitó. Era la señal. Ya podía darme la vuelta."

        play music main_theme fadeout 1.5 fadein 1.5 volume 0.75

        ## --- CG 46 [NUEVO] · cg_cumple_pudin (A24). Solo con 2 o 3 beats cálidos: sostiene 20 líneas ---
        ## Plano POV, sentado: él mira un poco hacia arriba. Las cinco, de noche, en la sala decorada, muy juntas, hombro
        ## con hombro, despeinadas y rojas de correr. Entre todas le tienden a la cámara un solo pudín de tienda, en su
        ## vasito, con una cucharita de plástico encima. Yotsuba, en el medio, es quien lo sostiene. Ropa de calle, luz de
        ## lámpara, globos detrás. Sin velas, sin letras. Sin Raiha ni él. Mientras no exista, la escena va con sprites.

        show ichika c2_sonriendo at pj_calla(0.10)
        show nino c2_sonrojada at pj_calla(0.30)
        show miku c2_sonriendo at pj_calla(0.50)
        show yotsuba c2_radiante at pj_calla(0.70)
        show itsuki c2_sonriendo at pj_calla(0.90)
        with dissolve

        narrador "Las cinco estaban delante de mí, hombro con hombro, despeinadas de tanto correr."

        narrador "Entre todas me tendían un pudín de tienda, con una cucharita de plástico encima."

        show yotsuba c2_sonriendo at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Sorpresa!"

        mc "¿Fueron corriendo hasta la tienda por esto?"

        show yotsuba c2_sonriendo at pj_calla(0.70)
        show ichika c2_sonriendo at pj_habla(0.10)
        with disolucion_lenta

        ichika "Las cinco. Yo también corrí. Que alguien lo apunte."

        show ichika c2_sonriendo at pj_calla(0.10)
        show nino c2_sonrojada at pj_habla(0.30)
        with disolucion_lenta

        nino "Ya sé que es de tienda. No pongas esa cara."

        mc "No estoy poniendo ninguna cara."

        show nino c2_sonrojada at pj_calla(0.30)
        show yotsuba c2_sonriendo at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Sí la pones! ¡Es la misma que puso Raiha con el tiburón ballena!"

        show yotsuba c2_sonriendo at pj_calla(0.70)
        show miku c2_sonriendo at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "El primer año que vivimos aquí, celebramos con estos pudines."

        show miku c2_sonriendo at pj_calla(0.50)
        show itsuki c2_orgullosa at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Y con estas cucharitas. Lo hicimos todo igual."

        show itsuki c2_orgullosa at pj_calla(0.90)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "Había cajas hasta en la bañera. No encontré ni una olla."

        show nino c2_neutral at pj_calla(0.30)
        show ichika c2_sonriendo at pj_habla(0.10)
        with disolucion_lenta

        ichika "Y fue el mejor cumpleaños que hemos tenido en esta casa."

        show ichika c2_sonriendo at pj_calla(0.10)
        show yotsuba c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "...¿El mejor?"

        show yotsuba c2_neutral at pj_calla(0.70)
        show miku c2_sonriendo at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Hasta hoy."

        show miku c2_sonriendo at pj_calla(0.50)
        with disolucion_lenta

        narrador "Yotsuba las miró una por una. Sus hermanas nunca le habían contado eso."

        mc_pensamiento "Aquellos pudines los compró Yotsuba a última hora. Me lo contó hace un mes, en voz baja."

        mc_pensamiento "Aquella noche corrió a la tienda ella sola. Hoy fueron las cinco."

        narrador "Agarré el pudín con las dos manos. Me costó un poco encontrar la voz."

        mc "Gracias. A las cinco."

        show ichika c2_guino at pj_habla(0.10)
        with disolucion_lenta

        if ichika_beat_cap2 == "fria":

            ichika "De nada. Voy por servilletas."

        else:

            ichika "De nada. Y ahora, una silla. Para mí."

        ## --- Fin del CG 46 · cg_cumple_pudin ---
        ## Los comen todos juntos, en el suelo.

        show ichika c2_guino at pj_calla(0.30)
        show nino c2_neutral at pj_calla(0.45)
        show miku c2_sonriendo at pj_calla(0.60)
        show yotsuba c2_neutral at pj_calla(0.75)
        with mover

        show raiha hablando at pj_calla(0.10)
        with dissolve

        show yotsuba c2_sonriendo at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡Quedaban siete! ¡Los trajimos todos!"

        show yotsuba c2_sonriendo at pj_calla(0.75)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Cinco nuestros, el de Raiha y el tuyo."

        show itsuki c2_neutral at pj_calla(0.90)
        show raiha hablando at pj_habla(0.10)
        with disolucion_lenta

        raiha "¿Y por qué no usamos cucharas de verdad?"

        show raiha hablando at pj_calla(0.10)
        show yotsuba c2_radiante at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡Porque así saben mejor!"

        show yotsuba c2_radiante at pj_calla(0.75)
        show nino c2_neutral at pj_habla(0.45)
        with disolucion_lenta

        nino "Saben igual."

        narrador "Nino probó el suyo con la cucharita de plástico."

        show nino c2_sonrojada at pj_habla(0.45)
        with disolucion_lenta

        nino "...Un poco mejor."

        if ichika_beat_cap2 == "fria":

            ## Beat frío: lleva todo el día de pie. Sus hermanas la sientan lo que dura el pudín; en la foto de G13 vuelve a estar de pie.

            narrador "Nos sentamos en el suelo, en círculo. Ichika seguía de pie, repartiendo servilletas."

            show nino c2_neutral at pj_habla(0.45)
            with disolucion_lenta

            nino "Ichika. Siéntate."

            show nino c2_neutral at pj_calla(0.45)
            show ichika c2_guino at pj_habla(0.30)
            with disolucion_lenta

            ichika "Enseguida."

            narrador "Las cuatro tiraron de ella a la vez. Cayó sentada en medio del círculo."

            show ichika c2_guino at pj_calla(0.30)
            show itsuki c2_neutral at pj_habla(0.90)
            with disolucion_lenta

            itsuki "Ese «enseguida» duró siete horas."

            show itsuki c2_neutral at pj_calla(0.90)
            show ichika c2_sonrojada at pj_habla(0.30)
            with disolucion_lenta

            ichika "...Qué cómodo es el suelo."

            narrador "No se había sentado en todo el día. Aguantó ahí lo que duró el pudín."

            narrador "Itsuki se acabó su pudín antes de que yo abriera el mío."

            show ichika c2_sonrojada at pj_calla(0.30)

        else:

            narrador "Nos sentamos en el suelo, en círculo. Itsuki se acabó su pudín antes de que yo abriera el mío."

            show nino c2_sonrojada at pj_calla(0.45)

        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "¿A alguien le sobra pudín?"

        narrador "Los otros seis tapamos el nuestro con la mano."

        scene bg_departamento_cumple_noche
        with dissolve

        show yotsuba c2_neutral at pj_calla(0.5)
        with dissolve

        narrador "Yotsuba se cambió de sitio para sentarse a mi lado y me habló al oído."

        if yotsuba_beat_cap2 == "calida":

            ## Cobra «¡No les cuentes lo de los pudines!». Que Ichika también lo sabe no se revela: solo lo recuerda él.

            show yotsuba c2_neutral at pj_habla(0.5)
            with disolucion_lenta

            yotsuba "No les contaste lo de aquella noche, ¿verdad?"

            mc "Ni una palabra."

            show yotsuba c2_sonrojada at pj_habla(0.5)
            with disolucion_lenta

            yotsuba "Entonces, lo del mejor cumpleaños... Ichika lo piensa de verdad."

            mc "De verdad."

            if ichika_beat_cap2 == "fria":

                narrador "Al otro lado del círculo, Ichika se puso a mirar su pudín con muchísima atención."

            else:

                narrador "Al otro lado del círculo, Ichika cerró los ojos y se hizo la dormida."

            show yotsuba c2_radiante at pj_habla(0.5)
            with disolucion_lenta

            yotsuba "¡El mejor!"

        else:

            show yotsuba c2_sonrojada at pj_habla(0.5)
            with disolucion_lenta

            yotsuba "¿Oíste a Ichika? Fue el mejor."

            mc "La oí."

            show yotsuba c2_radiante at pj_habla(0.5)
            with disolucion_lenta

            yotsuba "¡El mejor!"

            narrador "Lo repitió tres veces más. Yo sabía por qué le importaba tanto."

        scene bg_departamento_cumple_noche
        with dissolve

        narrador "Me comí el pudín despacio, hasta raspar el fondo del vasito."

        narrador "Las demás tiraron su cucharita. Yo me guardé la mía en el bolsillo."

    else:

        ## --- 0 o 1 beats cálidos: lo envuelven a él. Cobra a Raiha buscando papel en la bolsa (G11, Mov. 7) ---

        play sound audio.sfx_hoja volume 1.0

        narrador "Detrás de mí empezó a sonar papel. Mucho papel."

        mc "¿Eso es papel?"

        raiha "¡Es arroz!"

        narrador "Algo me rodeó los brazos. Era papel blanco, con campanitas plateadas."

        scene bg_departamento_cumple_noche
        with dissolve

        show raiha emocionada at pj_calla(0.10)
        show ichika c2_sonriendo at pj_calla(0.30)
        show nino c2_neutral at pj_calla(0.45)
        show miku c2_neutral at pj_calla(0.60)
        show yotsuba c2_sonriendo at pj_habla(0.75)
        show itsuki c2_neutral at pj_calla(0.90)
        with dissolve

        yotsuba "¡No te muevas! ¡Te estamos envolviendo!"

        mc "¿A mí? ¿Para qué?"

        show yotsuba c2_sonriendo at pj_calla(0.75)
        show ichika c2_sonriendo at pj_habla(0.30)
        with disolucion_lenta

        ichika "Tus regalos venían envueltos. Los nuestros, no."

        show ichika c2_sonriendo at pj_calla(0.30)
        show itsuki c2_orgullosa at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Una media hora no se puede envolver. Un renglón, tampoco. Lo pensamos mucho."

        show itsuki c2_orgullosa at pj_calla(0.90)
        show miku c2_neutral at pj_habla(0.60)
        with disolucion_lenta

        miku_c2 "Tú sí cabes."

        show miku c2_neutral at pj_calla(0.60)
        show nino c2_neutral at pj_habla(0.45)
        with disolucion_lenta

        nino "Levanta los brazos."

        play sound audio.sfx_silbato volume 0.6
        narrador "Los levanté. Sonó el silbato."

        show nino c2_neutral at pj_calla(0.45)
        show raiha regano at pj_habla(0.10)
        with disolucion_lenta

        raiha "¡Falta! ¡Está ayudando!"

        show raiha regano at pj_calla(0.10)
        show nino c2_neutral at pj_habla(0.45)
        with disolucion_lenta

        nino "No. Se le levantaron solos."

        show nino c2_neutral at pj_calla(0.45)
        show raiha hablando at pj_habla(0.10)
        with disolucion_lenta

        raiha "...Permitido."

        narrador "Me dieron tres vueltas de papel. Solo me quedaron libres la cabeza y los pies."

        show raiha hablando at pj_calla(0.10)
        show ichika c2_guino at pj_habla(0.30)
        with disolucion_lenta

        ichika "Te queda mejor que la camisa buena."

        narrador "En el pecho me quedó un «¡Vivan los novios!» enorme. Ninguna quiso leerlo en voz alta."

        show ichika c2_guino at pj_calla(0.30)
        show yotsuba c2_saludando at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡Y ahora le escribimos encima! ¡Como a los paquetes de verdad!"

        hide raiha
        with dissolve

        show ichika c2_guino at pj_calla(0.10)
        show nino c2_neutral at pj_calla(0.30)
        show miku c2_neutral at pj_calla(0.50)
        show yotsuba c2_saludando at pj_calla(0.70)
        with mover

        narrador "El rotulador fue pasando de mano en mano. Escribían donde yo no alcanzaba a leer."

        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "No respires. Se me tuerce la letra."

        show itsuki c2_neutral at pj_calla(0.90)
        show ichika c2_guino at pj_habla(0.10)
        with disolucion_lenta

        ichika "Yo te escribo en la espalda. Así me apoyo un rato."

        show ichika c2_guino at pj_calla(0.10)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Listo. El mío es una palabra."

        show miku c2_neutral at pj_calla(0.50)
        show yotsuba c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡El mío también! ¡Pero no me cabe!"

        show yotsuba c2_neutral at pj_calla(0.70)
        show nino c2_sonrojada at pj_habla(0.30)
        with disolucion_lenta

        nino "El mío léelo al final."

        scene bg_departamento_cumple_noche
        with dissolve

        narrador "Me quité el papel con cuidado, para no romperlo, y lo extendí en el suelo."

        narrador "Itsuki había escrito «Recibido en buen estado». Miku, «Frágil»."

        narrador "Ichika, «No despertar antes del mediodía». Y Yotsuba, un «¡¡URGENTE!!» que daba la vuelta entera."

        narrador "Dejé el de Nino para el final: «No se admiten devoluciones»."

        show nino c2_sonrojada at pj_habla(0.5)
        with dissolve

        nino "Es lo que se les pone a los paquetes."

        narrador "Debajo de esa frase habían firmado las cinco."

        mc "¿Todas están de acuerdo?"

        nino "Cinco votos. Tú no votas."

        scene bg_departamento_cumple_noche
        with dissolve

        narrador "Doblé el papel muchas veces y me lo guardé en el bolsillo de la camisa buena."

        mc_pensamiento "A mi padre le sobran metros y metros de ese papel. Este trozo no se lo devuelvo."

    ## Las dos ramas acaban con la sala vacía y de noche, y con la música puesta. Sigue G13.

    jump cap2_cumple_g13


## PROVISIONAL: aquí sigue G13 (Maruo, Isanari y la foto), en este mismo archivo.
label cap2_cumple_g13:

    jump cap2_barra

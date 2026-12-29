################################################################################
##  03_cap2_cumpleanos.rpy — El cumpleaños de las cinco (cierre del capítulo)
##
##  G11 · «Cumpleaños 1» (movimientos 1 a 7). Pulido el 29/12/2026.
##  G12 y G13 siguen en este mismo archivo, a partir de cap2_cumple_g12.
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
##  Música: cotidiano (en casa) → cumpleanos (al abrirse la puerta; solo calla en «Cinco deseos») →
##          hogar (Mov. 3, foto de Nino) → cumpleanos (Miku cierra el álbum) → caos (Mov. 4, solo pastel
##          tibio) → cumpleanos → yotsuba (Mov. 6, su caja) → cumpleanos («¡Falta una cosa!»).
##
##  Lee: clima_cap2 (se calcula al abrir el Mov. 1), <h>_visitada_cap2, <h>_rama_cap2, ichika_beat_cap2,
##       miku_beat_cap2, yotsuba_beat_cap2, escondite_cap2, marca_beat("miku"),
##       marca_beat("yotsuba") y nombre_jugador.
##  CG [NUEVO]: cg_cumple_puerta, cg_cumple_banquito, cg_cumple_mesa, cg_cumple_velas,
##       cg_regalos_abiertos y cg_cumple_llaveros. Al entrar uno: scene + with dissolve en su marca,
##       fuera los show de su tramo y, al acabar, scene del departamento con las que sigan.
##  Escribe: nada que lean otras escenas (solo auxiliares del chat y de los regalos).
##  Las líneas de Miku van con miku_c2 y SIN «...»: se lo añade el hablante.
################################################################################

## FONDO [NUEVO] (A15b): departamento.webp decorado: globos en las esquinas y
## cintas de colores en la baranda de la escalera. Sin letras. PROVISIONAL: el actual.
image bg_departamento_cumple = "bg/departamento.webp"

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

    play music cotidiano fadeout 1.5 fadein 1.5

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
    show yotsuba c2_sonriendo at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡240 minutos!"

    show yotsuba c2_sonriendo at pj_calla(0.75)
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
    play music hogar fadeout 1.5 fadein 1.5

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

        narrador "Nino apoyó el cuchillo. No entró. Empujó con las dos manos y algo crujió."

        narrador "Repartió siete trozos. Nos los comimos a la vez. Se nos oía masticar."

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
        show yotsuba c2_radiante at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Está...! ¡Está...! ¡Está muy blanco!"

        show yotsuba c2_radiante at pj_calla(0.70)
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
        show yotsuba c2_radiante at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Riquísimo!"

        show yotsuba c2_radiante at pj_calla(0.70)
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
        show yotsuba c2_radiante at pj_calla(0.75)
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
        show yotsuba c2_radiante at pj_calla(0.70)
        show itsuki c2_orgullosa at pj_calla(0.90)
        with mover

        show miku c2_sonriendo at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Tenían mucha sed."

        show miku c2_sonriendo at pj_calla(0.50)
        show yotsuba c2_radiante at pj_habla(0.70)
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
    show yotsuba c2_sonriendo at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¿Y si lo guardo para luego? ¡Así me dura más!"

    show yotsuba c2_sonriendo at pj_calla(0.75)
    show ichika c2_sonriendo at pj_habla(0.30)
    with disolucion_lenta

    ichika "Eso mismo hago yo con la tarea. Y luego nunca llega."

    show ichika c2_sonriendo at pj_calla(0.30)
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

        if yotsuba_visitada_cap2 and yotsuba_rama_cap2 == "fria":

            show raiha emocionada at pj_calla(0.10)
            show yotsuba c2_radiante at pj_habla(0.75)
            with disolucion_lenta

            yotsuba "¡Muchas gracias!"

            mc_pensamiento "Me quedé esperando el «tutor» del final. Esta vez no llegó."

        else:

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

        if escondite_cap2 != "nada":

            ## Raiha gritó «¡Todavía nadie!» en la víspera (escondites con marca cálida).

            mc_pensamiento "Eso mismo había contestado Raiha anoche."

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

    ## SFX opcional [NUEVO]: sfx_silbato.
    narrador "Raiha lo probó tres veces seguidas. Miku se puso los audífonos."

    show raiha regano at pj_calla(0.10)
    with disolucion_lenta

    narrador "Eran casi las 4. Raiha ya estaba buscando en la bolsa de arroz algo para envolverme a mí."

    mc_pensamiento "Había venido a cinco cumpleaños."

    mc_pensamiento "Me iba a ir de seis."

    jump cap2_cumple_g12


## PROVISIONAL: aquí sigue G12 (los momentos de cada hermana), en este mismo archivo.
label cap2_cumple_g12:

    jump cap2_barra

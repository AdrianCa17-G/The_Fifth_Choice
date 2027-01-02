################################################################################
##  03_cap2_cumpleanos.rpy — El cumpleaños de las cinco (cierre del capítulo)
##
##  G11 · «Cumpleaños 1» (movimientos 1 a 7). Pulido el 29/12/2026.
##  G12 · «Cumpleaños 2» (movimientos 8 a 13), a partir de cap2_cumple_g12. Escrito el 29/12/2026.
##  G13 · «Cumpleaños 3» (movimientos 14 a 21), a partir de cap2_cumple_g13. Borrador del 02/01/2027, sin pulir.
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
##          Mov. 13: cumpleanos → main_theme_2 (solo con 2 o 3 beats cálidos).
##
##  Lee: clima_cap2 (se calcula al abrir el Mov. 1), <h>_visitada_cap2, <h>_rama_cap2, ichika_beat_cap2,
##       miku_beat_cap2, yotsuba_beat_cap2, escondite_cap2, marca_beat("miku"),
##       marca_beat("yotsuba") y nombre_jugador. G12: cumple_mj, gesto_cap2 y atuendo_cap2.
##  CG [NUEVO]: cg_cumple_puerta, cg_cumple_banquito, cg_cumple_mesa, cg_cumple_velas,
##       cg_regalos_abiertos y cg_cumple_llaveros. Al entrar uno: scene + with dissolve en su marca,
##       fuera los show de su tramo y, al acabar, scene del departamento con las que sigan.
##  Escribe: G11 y G12, nada que lean otras escenas (solo auxiliares). G13: maruo_respuesta_cap2 y
##       chat_cumple_respuesta, las dos para el Cap. 3.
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
## Cómo suena cada una al abrirse: (momento, archivo, volumen). La de Nino cae a plomo; Miku despega
## la cinta despacio; Itsuki arranca el papel; la de Yotsuba tintinea.
define REGALO_SFX = {
    "ichika":  [("cae", "papel_mesa.mp3", 0.6), ("tapa", "hoja.mp3", 0.6)],
    "nino":    [("cae", "mochila_suelo.mp3", 1.6), ("tapa", "hoja.mp3", 1.1)],
    "miku":    [("cae", "papel_mesa.mp3", 0.4), ("tapa", "cinta.ogg", 0.5), ("sale", "hoja.mp3", 0.4)],
    "itsuki":  [("cae", "papel_mesa.mp3", 1.0), ("tapa", "hoja.mp3", 1.6), ("sale", "taza_mesa.mp3", 0.8)],
    "yotsuba": [("cae", "papel_mesa.mp3", 0.8), ("tapa", "hoja.mp3", 0.6), ("sale", "llavero.ogg", 1.0)],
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

    def regalo_suena(ritmo, sonidos):
        """Cada sonido a su tiempo: "cae" (el golpe), "tapa" (el papel) o "sale" (el regalo)."""
        t_cae, t_espera, t_tapa, t_sube = ritmo
        cuando = {"cae": t_cae, "tapa": t_cae + t_espera, "sale": t_cae + 0.14 + t_espera + t_tapa * 0.6}
        for momento, archivo, volumen in sonidos:
            renpy.play(["<silence %.2f>" % cuando[momento], "audio/sfx/" + archivo], channel="audio", relative_volume=volumen)

    def regalo_sonidos(h):
        regalo_suena(REGALO_RITMO[h], REGALO_SFX[h])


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

        play music main_theme_2 fadeout 1.5 fadein 1.5 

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


################################################################################
##  G13 · CUMPLEAÑOS 3: LOS DOS PADRES, LA FOTO Y EL CIERRE (movimientos 14 a 21)
##  Mov. 14 cap2_cumple_g13   El fotógrafo: Isanari en la puerta.
##  Mov. 15 cap2_cumple_m15   Papá vuelve a casa: Maruo, el plato que le guardaba Nino, la foto vieja.
##  Mov. 16 cap2_cumple_m16   La otra mitad: los cinco regalos de Maruo.
##  Mov. 17 cap2_cumple_m17   La foto de Rena. Solo con los tres beats cálidos.
##  Mov. 18 cap2_cumple_m18   La pregunta de Maruo.
##  Mov. 19 cap2_cumple_m19   La foto de hoy: dos climas. Llena el hueco del álbum.
##  Mov. 20 cap2_cumple_m20   El local cerrado: el recuerdo de los Uesugi.
##  Mov. 21 cap2_cumple_m21   El nombre del grupo: el chat y la tapa del álbum.
##  En pantalla, nunca más de seis: el padre que habla ocupa el sitio de Raiha (0.10). Cuando
##  hablan los dos padres entre ellos, las cinco salen: Isanari 0.25 y Maruo 0.75.
##
##  Música: cumpleanos → extraneza (quién contrató al fotógrafo) → Mov. 15: contrato → cotidiano → hogar (el plato
##          de Nino) → tregua (la foto vieja) → cumpleanos → Mov. 16: yotsuba (su regalo) → hogar (el abrazo) →
##          cumpleanos → Mov. 17: tregua → main_theme_2 (la sonrisa) → Mov. 18: contrato → descubrimiento (la
##          pregunta) → cumpleanos → Mov. 19: main_theme_2 (la foto y el álbum) → cumpleanos → Mov. 20: acuario
##          (la calle) → hogar (el recuerdo) → Mov. 21: main_theme_2 (el nombre nuevo, hasta que se cierra el álbum).
##  Lee: mc_motivo, chat_opcion, clima_cap2, los tres beats, mj_beats_calidos(), marca_beat("miku"),
##       <h>_visitada_cap2, <h>_rama_cap2 y nombre_jugador.
##  Escribe: maruo_respuesta_cap2 ("invitacion", "ganas" o "espejo") y chat_cumple_respuesta ("comida", "manana" o "deseo").
################################################################################


################################################################################
##  LA FOTO DE HOY EN EL ÁLBUM — Mov. 19
##
##  El hueco que quedó vacío en el Mov. 3 (U21) se llena. Según clima_cap2, una foto u otra.
##
##      call album_cumple_hoy           # el álbum abierto, con las cinco fotos, el hueco y los nombres
##      $ album_cumple_pegar()          # la foto cae en su sitio, debajo de las cuatro esquinas
##      $ album_cumple_creditos()       # «Luz: papá» y «Cámara: Isanari», al lado
##      call album_cumple_guardar       # se quita sin cerrar la tapa: se cierra al final del capítulo
##
##  [NUEVO] Las fotos son los CG de la foto de hoy (A16). Mientras no existan, sale una lámina lisa.
##  Recorte de las esquinas: ui/album/album_cumple_foto_mascara.png (hecho).
##  Prueba: consola (Shift+O) → jump album_hoy_prueba
################################################################################

define ALBUM_CUMPLE_HOY = {
    "invitado": "images/cg/cap2_cumple/foto_invitado.webp",
    "amigo": "images/cg/cap2_cumple/foto_amigo.webp",
}

init 600 python:

    def album_cumple_foto_hoy(espera=None):
        """La foto de hoy en su hueco. espera = segundos hasta que cae; None = ya pegada."""
        w, alto = ALBUM_CUMPLE_HUECO_VENTANA
        ruta = ALBUM_CUMPLE_HOY.get(clima_cap2, ALBUM_CUMPLE_HOY["amigo"])
        if renpy.loadable(ruta):
            foto = Transform(ruta, xysize=(w, alto), fit="cover")
        else:
            foto = Transform("ui/album/polaroid_foto.png", xysize=(w, alto), matrixcolor=TintMatrix("#F2D9A8"))
        foto = AlphaMask(Fixed(foto, xysize=(w, alto)), "ui/album/album_cumple_foto_mascara.png")
        pagina_foto = Fixed(At(foto, corcho_colocar(ALBUM_CUMPLE_HUECO, 0, 1.0, 1.0)), xysize=(1920, 1080))
        if espera is not None:
            return At(pagina_foto, citac_cae(espera))
        return pagina_foto

    def album_cumple_pegar():
        renpy.sound.play("audio/sfx/papel_mesa.mp3")
        renpy.show("album_cumple_foto_hoy", what=album_cumple_foto_hoy(album_cumple_espera()), tag="album_cumple_foto_hoy")

    def album_cumple_creditos_lamina():
        """Los dos que no salen en la foto."""
        return Fixed(
            album_cumple_letras(_("Luz: papá"), 26, (1722, 540), 4),
            album_cumple_letras(_("Cámara: Isanari"), 26, (1720, 576), 4),
            xysize=(1920, 1080))

    def album_cumple_creditos():
        renpy.sound.play("audio/sfx/rotulador.ogg")
        renpy.show("album_cumple_creditos", what=album_cumple_creditos_lamina(), tag="album_cumple_creditos")


label album_cumple_hoy:

    $ quick_menu = False

    scene album_cumple_tapa
    with dissolve

    pause 0.8

    scene album_cumple_libro
    $ renpy.show("album_cumple_lamina", what=album_cumple_lamina(), tag="album_cumple_lamina")
    with pagina

    return


label album_cumple_guardar:

    scene bg_departamento_cumple_noche
    with dissolve

    $ quick_menu = True

    return


## PRUEBA — consola (Shift+O), en una partida de prueba: jump album_hoy_prueba
label album_hoy_prueba:

    call album_cumple_hoy from _call_album_cumple_hoy_prueba

    narrador "Un clic para pegar la foto."

    $ album_cumple_pegar()
    with dissolve

    narrador "Un clic para los créditos."

    $ album_cumple_creditos()
    with dissolve

    narrador "Un clic para salir."

    call album_cumple_guardar from _call_album_cumple_guardar_prueba

    return


## EL CHAT DE LA MEDIANOCHE Y LA ÚLTIMA PÁGINA DEL ÁLBUM — Mov. 21
##
##  Necesita 15_chat_grupo.rpy con el tipo de mensaje ("nombre", h, texto), que cambia el nombre del grupo.
##
##      call chat_ver(chat_noche(2), len(chat_noche(1)))   # enseña el tramo 2
##      $ chat_escribir(0, CHAT_NOCHE_MC[0], chat_noche(2))    # él escribe y envía
##      call album_cumple_final         # la página del 15 de abril y la tapa; acaba en negro
##
##  Arte hecho: ui/album/album_cumple_siguiente.webp (herramientas/generar_album_siguiente.py).
##  Pruebas: consola (Shift+O) → jump album_final_prueba · jump cap2_cumple_m21

default chat_cumple_respuesta = ""      # "comida", "manana" o "deseo": lo que él contesta al nombre nuevo

## Lo que escribe él: 0 y 1, sin elegir; 2, 3 y 4, los del menú; 5, lo que pide si eligió el 4.
define CHAT_NOCHE_MC = [
    ("mc", _("No. Hoy no.")),
    ("mc", _("«Tutor» está bien. Déjenlo así.")),
    ("mc", _("Gracias por la comida.")),
    ("mc", _("¿A qué hora es mañana?")),
    ("mc", _("Ya sé qué quiero para mi cumpleaños.")),
    ("mc", _("Otro como el de hoy.")),
]

init python:

    def chat_noche_miku(con, sin):
        """Miku lleva «...» si su última rama no es cálida, igual que miku_c2."""
        if marca_beat("miku") == "calida":
            return ("miku", sin)
        return ("miku", con)

    def chat_noche_tramo(n):
        """Los tramos del chat de la medianoche, en orden."""
        if n == 0:                      # lo que ya estaba: en «amigo», los mensajes del mediodía
            if store.clima_cap2 == "amigo":
                return chat_cumple_grupo()
            return []
        if n == 1:
            return [
                ("aviso", _("6 de mayo")),
                ("yotsuba", _("¡¡LA FOTO DE HOY!! ¡¡CON FOTÓGRAFO INCLUIDO!!"), "hoy"),
                ("yotsuba", _("¡¡Ya pasó la medianoche!! ¡¡FALTAN 344!!")),
                chat_noche_miku(_("...¿No eran 365?"), _("¿No eran 365?")),
                ("yotsuba", _("¡¡Esos son para el nuestro!! ¡¡El suyo va primero!!")),
                ("ichika", _("La puse de fondo de pantalla.")),
                ("nino", _("Yo también. Solo porque salgo bien.")),
                ("itsuki", _("Yo también. La luz es excelente.")),
                ("pausa", 1.4),
                ("ichika", _("Hablando de la luz. Papá se durmió en el sofá. Está roncando.")),
                ("nino", _("Ya lo oigo. Estoy en la cocina.")),
                chat_noche_miku(_("...Yo lo oigo desde mi cuarto."), _("Yo lo oigo desde mi cuarto.")),
                ("yotsuba", _("¡¡Hacía años que no oía ese ruido!!")),
                ("pausa", 1.4),
                ("ichika", _("Que nadie lo despierte. De eso sé mucho.")),
            ]
        if n == 2:                      # solo si el sábado del Cap. 1 escribió «Para eso me pagan»
            return [
                ("nino", _("Oye, tú.")),
                ("nino", _("¿También te pagan por venir?")),
            ]
        if n == 3:
            return [
                CHAT_NOCHE_MC[0],
                ("pausa", 1.8),
                ("nino", _("Ah.")),
                ("pausa", 1.2),
                ("nino", _("Mejor.")),
                ("ichika", _("Nino se está riendo sola en la cocina.")),
                ("nino", _("Mentira.")),
            ]
        if n == 4:
            return [
                ("yotsuba", _("¡¡UN MOMENTO!!")),
                ("yotsuba", _("¡¡El nombre del grupo está mal!!")),
                chat_noche_miku(_("...Lleva dos meses igual."), _("Lleva dos meses igual.")),
                ("yotsuba", _("¡¡Pues lleva dos meses mal!!")),
                ("nombre", "yotsuba", _("¡Equipo Quintillizas + !")),
                ("itsuki", _("¿Más qué?")),
                ("yotsuba", _("¡¡Se me fue el dedo!!")),
                ("nombre", "itsuki", _("Merienda")),
                ("nombre", "ichika", _("Silencio, la mayor duerme")),
                ("nombre", "miku", _("Ejército Takeda")),
                ("nino", _("Dejen el nombre en paz.")),
                ("nombre", "nino", _("La que cocina manda")),
                ("itsuki", _("Exijo una votación.")),
            ]
        if n == 5:
            return [
                CHAT_NOCHE_MC[1],
                ("pausa", 1.6),
                ("nino", _("No.")),
                ("ichika", _("No.")),
                chat_noche_miku(_("...No."), _("No.")),
                ("itsuki", _("No.")),
                ("yotsuba", _("¡¡NO!!")),
                ("itsuki", _("Cinco contra uno.")),
            ]
        if n == 6:
            return [("nombre", "yotsuba", _("¡Equipo Quintillizas + [mc]!"))]
        if n == 7:
            return [
                ("yotsuba", _("¿¿Sigues ahí??")),
                ("nino", _("Lo rompimos.")),
                ("ichika", _("Denle un minuto.")),
                ("itsuki", _("Lleva cuatro. Escribe y borra.")),
                chat_noche_miku(_("...Yo también hago eso."), _("Yo también hago eso.")),
            ]
        return []

    def chat_noche(n):
        """Todo lo del chat hasta el tramo n incluido."""
        lista = []
        for k in range(n + 1):
            if k in (2, 3) and store.chat_opcion != 2:
                continue
            lista = lista + chat_noche_tramo(k)
        return lista

    def chat_noche_final(respuesta):
        """Lo que contestan las cinco. Con «deseo», él escribe otra vez y sigue chat_noche_deseo()."""
        if respuesta == "comida":
            return [
                CHAT_NOCHE_MC[2],
                ("nino", _("La hice yo. De nada.")),
                chat_noche_miku(_("...Yo ayudé con el pastel."), _("Yo ayudé con el pastel.")),
                ("ichika", _("Yo ayudé a poner la mesa. Con la mirada.")),
                ("itsuki", _("Yo ayudé a que no sobrara.")),
                ("yotsuba", _("¡¡GRACIAS POR VENIR A COMÉRTELA!!")),
            ] + CHAT_NOCHE_ADIOS
        if respuesta == "manana":
            return [
                CHAT_NOCHE_MC[3],
                ("nino", _("A la de siempre. No llegues tarde.")),
                chat_noche_miku(_("...Puedes llegar antes."), _("Puedes llegar antes.")),
                ("itsuki", _("Antes hay merienda.")),
                ("ichika", _("Yo llegaré tarde. Y vivo aquí.")),
                ("yotsuba", _("¡¡TE ABRO YO!!")),
            ] + CHAT_NOCHE_ADIOS
        return [
            CHAT_NOCHE_MC[4],
            ("yotsuba", _("¡¡¿¿QUÉ??!!")),
            ("yotsuba", _("¡¡DILO!! ¡¡YA TENGO EL ROTULADOR!!")),
            ("itsuki", _("Un pastel.")),
            chat_noche_miku(_("...Un casco."), _("Un casco.")),
            ("ichika", _("Dormir. Es lo que pediría yo.")),
            ("nino", _("Cállense y déjenlo escribir.")),
        ]

    def chat_noche_deseo():
        return [
            CHAT_NOCHE_MC[5],
            ("pausa", 2.2),
            ("yotsuba", _("¡¡APUNTADO!!")),
            ("itsuki", _("Aprobado por unanimidad.")),
        ] + CHAT_NOCHE_ADIOS

    def chat_noche_privado(quien):
        """Solo si su cita de este capítulo fue cálida: le escribe aparte. Nadie declara nada."""
        if quien == "ichika":
            return [("ichika", _("Buenas noches. Ya estoy dormida.")), ("pausa", 1.5), ("ichika", _("Mentira. No puedo dormir."))]
        if quien == "nino":
            return [("nino", _("Te dejaste algo en la cocina.")), ("pausa", 1.5), ("nino", _("Nada. Solo quería ver si contestabas."))]
        if quien == "miku":
            return [("miku", _("¿Sigues despierto?")), ("pausa", 1.5), ("miku", _("Yo también."))]
        if quien == "yotsuba":
            return [("yotsuba", _("buenas noches")), ("pausa", 1.5), ("yotsuba", _("te lo escribo bajito"))]
        return [("itsuki", _("Me acosté y no tengo hambre.")), ("pausa", 1.5), ("itsuki", _("Nunca me había pasado."))]

    ## --- La página siguiente ---

    def album_final_texto(texto, size, xy, anclaje=0.5):
        """Una línea a mano que se escribe en su sitio. anclaje: 0.0 a la izquierda, 0.5 centrada."""
        t = Text(texto, font=gui.libreta_font, size=size, color=CORCHO_TINTA)
        if citac_animar():
            return Fixed(At(t, album_final_escrito(xy, anclaje)), xysize=(1920, 1080))
        return Fixed(Transform(t, pos=xy, anchor=(anclaje, 0.5)), xysize=(1920, 1080))

    def album_final_escribe(etiqueta, texto, size, xy, anclaje=0.5):
        renpy.sound.play("audio/sfx/rotulador.ogg")
        renpy.show(etiqueta, what=album_final_texto(texto, size, xy, anclaje), tag=etiqueta)

    def album_final_regalo(k):
        """La idea de cada una, en su renglón (0-4, en el orden de las flores)."""
        album_final_escribe("album_final_regalo_" + str(k), ALBUM_FINAL_REGALOS[k], 33, (232, 300 + 92 * k), 0.0)

    def album_final_lamina(animada=False):
        """La página del 15 de abril entera, para la Galería (U14). Mismas medidas que album_cumple_final."""
        lineas = [(_("¿Qué le regalamos?"), 50, (530, 186), 0.5)]
        for k, idea in enumerate(ALBUM_FINAL_REGALOS):
            lineas.append((idea, 33, (232, 300 + 92 * k), 0.0))
        if chat_cumple_respuesta == "deseo":
            lineas.append((_("Él: «Otro como el de hoy»"), 33, (232, 760), 0.0))
        lineas.append((_("15 de abril"), 74, (1395, 240), 0.5))
        lineas.append((None, 60, (1395, 722), 0.5))
        lineas.append((_("¡¡Faltan 344!!"), 44, (1395, 806), 0.5))
        capas = []
        for k, (texto, size, xy, anclaje) in enumerate(lineas):
            if texto is None:
                ## substitute=False: un nombre con corchetes no rompe nada.
                t = Text(persistent.nombre_jugador or nombre_jugador, font=gui.libreta_font, size=size, color=CORCHO_TINTA, substitute=False)
            else:
                t = Text(texto, font=gui.libreta_font, size=size, color=CORCHO_TINTA)
            if animada:
                capas.append(At(t, album_final_escrito(xy, anclaje, 0.5 + 0.6 * k)))
            else:
                capas.append(Transform(t, pos=xy, anchor=(anclaje, 0.5)))
        hueco = Fixed("ui/album/album_cumple_hueco.png", xysize=(1920, 1080))
        if animada:
            hueco = At(hueco, citac_cae(0.5 + 0.6 * (len(lineas) - 2)))
        return Fixed(hueco, *capas, xysize=(1920, 1080))

    def album_dos_fotos():
        """El escritorio, de noche: la foto de su familia y, apoyada al lado, la de hoy."""
        ruta = ALBUM_CUMPLE_HOY.get(clima_cap2, ALBUM_CUMPLE_HOY["amigo"])
        if renpy.loadable(ruta):
            hoy = Transform(ruta, xysize=(752, 423), fit="cover")
        else:
            hoy = Transform("ui/album/polaroid_foto.png", xysize=(752, 423), matrixcolor=TintMatrix("#F2D9A8"))
        familia = Transform("cg/foto_familiar.webp", crop=(348, 142, 1220, 752), xysize=(820, 505))
        return Fixed(
            Transform("cg/foto_familiar.webp", xysize=(1920, 1080), blur=40, matrixcolor=BrightnessMatrix(-0.10)),
            Transform(familia, pos=(90, 190)),
            Transform(Solid("#14101C"), xysize=(792, 463), pos=(1016, 215)),
            Transform(hoy, pos=(1036, 235)),
            xysize=(1920, 1080))

define CHAT_NOCHE_ADIOS = [
    ("pausa", 1.4),
    ("ichika", _("Ahora sí. Todo el mundo a dormir.")),
    ("yotsuba", _("¡¡BUENAS NOCHES!!")),
]

## Sus cinco ideas, en el orden de las flores de la página: Ichika, Nino, Miku, Yotsuba, Itsuki.
define ALBUM_FINAL_REGALOS = [
    _("Una mañana entera para dormir"),
    _("Calcetines. Los suyos están cosidos"),
    _("Un casco. De verdad, no de papel"),
    _("¡¡UN PERRO!! (idea de Raiha)"),
    _("Un pastel. Él lo comparte"),
]

image album_cumple_siguiente = "ui/album/album_cumple_siguiente.webp"

transform album_final_escrito(xy, anclaje, espera=0):
    pos xy anchor (anclaje, 0.5)
    alpha 0.0
    pause espera
    linear 0.45 alpha 1.0


## Ninguna línea: solo lo que escriben ellas mientras él duerme. Cada clic adelanta una pausa.
label album_cumple_final:

    $ quick_menu = False
    window hide

    ## Las dos páginas de hoy, con la foto ya pegada.
    scene album_cumple_libro
    $ renpy.show("album_cumple_lamina", what=album_cumple_lamina(), tag="album_cumple_lamina")
    $ renpy.show("album_cumple_foto_hoy", what=album_cumple_foto_hoy(), tag="album_cumple_foto_hoy")
    $ renpy.show("album_cumple_creditos", what=album_cumple_creditos_lamina(), tag="album_cumple_creditos")
    with Dissolve(1.5)

    pause 2.5

    ## Alguien pasa la hoja.
    play sound "audio/sfx/pagina.mp3"
    scene album_cumple_siguiente
    with pagina

    pause 1.0

    $ album_final_escribe("album_final_titulo", _("¿Qué le regalamos?"), 50, (530, 186))

    pause 1.3

    $ album_final_regalo(0)
    pause 1.5

    $ album_final_regalo(1)
    pause 1.5

    $ album_final_regalo(2)
    pause 1.5

    $ album_final_regalo(3)
    pause 1.5

    $ album_final_regalo(4)
    pause 1.5

    if chat_cumple_respuesta == "deseo":
        $ album_final_escribe("album_final_deseo", _("Él: «Otro como el de hoy»"), 33, (232, 760), 0.0)
        pause 1.5

    $ album_final_escribe("album_final_fecha", _("15 de abril"), 74, (1395, 240))
    pause 1.3

    ## El hueco, vacío: el de la foto que falta.
    $ album_cumple_hueco()
    pause 1.5

    $ album_final_escribe("album_final_nombre", "[mc]", 60, (1395, 722))
    pause 1.5

    $ album_final_escribe("album_final_faltan", _("¡¡Faltan 344!!"), 44, (1395, 806))
    pause 3.5

    ## Y se cierra, con la foto dentro. Última imagen del capítulo.
    play sound "audio/sfx/pagina.mp3"
    scene album_cumple_tapa
    with pagina

    ## Para su cuadro de la Galería (U14).
    $ renpy.mark_image_seen("cap2_album_cierre")

    pause 2.5

    stop music fadeout 4.0

    scene bg_negro
    with Dissolve(2.5)

    pause 1.0

    $ quick_menu = True
    window auto

    return


## PRUEBA — consola (Shift+O), en una partida de prueba: jump album_final_prueba
label album_final_prueba:

    call album_cumple_final from _call_album_cumple_final_prueba

    return


################################################################################
##  LOS REGALOS DE PAPÁ — Mov. 16
##
##  La otra mitad de los cinco de G11: misma animación (U22), en papel gris y con su etiqueta.
##  Después, el regalo de Maruo se aparta y llega a su lado el que le hizo él a esa hermana.
##
##      call regalo_papa("nino")        # cae, se abre y sale; se queda en pantalla
##      call regalo_mitad("nino")       # los dos juntos: el de él (izquierda) y el de Maruo
##      call regalo_diez                # los diez, por parejas
##      call regalo_cerrar              # el mismo de G11
##
##  Arte en ui/album/ (herramientas/generar_regalos_papa.py): regalo_papa_*.png.
##  Ichika recibe un sobre; la caja de Yotsuba es la más pequeña.
##  Prueba: consola (Shift+O) → jump regalo_papa_prueba
################################################################################

## (caída, espera, tapa, subida), en segundos. Aquí Itsuki abre con cuidado: el pastel no se inclina.
define REGALO_PAPA_RITMO = {
    "itsuki":  (0.45, 0.60, 1.30, 1.00),
    "nino":    (0.25, 0.60, 0.60, 1.00),
    "miku":    (0.30, 0.90, 1.20, 1.00),
    "ichika":  (0.70, 0.50, 0.60, 0.80),
    "yotsuba": (0.40, 1.30, 0.80, 0.90),
}
define REGALO_PAPA_SFX = {
    "itsuki":  [("cae", "taza_mesa.mp3", 0.9), ("tapa", "hoja.mp3", 0.6)],
    "nino":    [("cae", "lapiz_mesa.mp3", 1.6), ("tapa", "hoja.mp3", 1.0), ("sale", "crujido.ogg", 0.7)],
    "miku":    [("cae", "mochila_suelo.mp3", 0.9), ("tapa", "hoja.mp3", 0.5), ("sale", "pagina.mp3", 1.0)],
    "ichika":  [("cae", "papel_mesa.mp3", 0.5), ("tapa", "hoja.mp3", 0.8)],
    "yotsuba": [("cae", "lapiz_mesa.mp3", 0.5), ("tapa", "hoja.mp3", 0.6), ("sale", "llavero.ogg", 0.8)],
}
## Las parejas del cuadro final, en el orden en que se abren.
define REGALO_PAPA_ORDEN = ["itsuki", "nino", "miku", "ichika", "yotsuba"]


transform regalo_aparta(xy0, xy1, t):
    pos xy0 anchor (0.5, 0.5) zoom 1.0
    ease t pos xy1 zoom 0.92

transform regalo_llega(x1, y1, espera, t):
    xpos -320 ypos y1 anchor (0.5, 0.5) zoom 0.92
    pause espera
    easein t xpos x1

transform regalo_pareja(xy, espera):
    pos xy anchor (0.5, 0.5) zoom 0.64
    alpha 0.0 yoffset -70
    pause espera
    parallel:
        linear 0.20 alpha 1.0
    parallel:
        easein 0.35 yoffset 0


init 600 python:

    def regalo_papa_lamina(h, animada=False):
        """El regalo de Maruo para h. animada = la caja (o el sobre) cae y se abre."""
        color = hub_claro(PETALO_COLOR[h], 0.30)
        rayos = Transform(regalo_archivo("regalo_rayos"), matrixcolor=TintMatrix(color))
        regalo = regalo_archivo("regalo_papa_" + h)
        centro = (960, 270)
        if not animada:
            return Fixed(
                Transform(Solid("#1B1220"), alpha=0.62),
                At(rayos, regalo_quieto(centro, 0, 1.0, 0.85)),
                At(regalo, regalo_quieto(centro, 0, 1.0, 1.0)),
                xysize=(1920, 1080))
        t_cae, t_espera, t_tapa, t_sube = REGALO_PAPA_RITMO[h]
        sale = t_cae + 0.14 + t_espera + t_tapa * 0.6
        caja = (960, 400)
        tam = 1.0
        if h == "yotsuba":
            tam = 0.5
        capas = [
            At(Solid("#1B1220"), regalo_velo(0.62)),
            At(rayos, regalo_brilla(centro, sale)),
            SnowBlossom("ui/caida_" + h + "_flor.png", count=6, border=50, yspeed=(60, 130), xspeed=(-30, 30)),
        ]
        if h == "ichika":
            tapa = regalo_archivo("regalo_papa_sobre_tapa")
            frente = regalo_archivo("regalo_papa_sobre_frente")
        else:
            tapa = regalo_archivo("regalo_papa_tapa")
            ## La etiqueta: el nombre de la hermana no se traduce.
            frente = Fixed(
                regalo_archivo("regalo_papa_frente"),
                Text(h.capitalize(), font="DejaVuSans.ttf", size=40, kerning=3, color="#3A4150", pos=(500, 590), anchor=(0.5, 0.5)),
                xysize=(1000, 800))
            dentro = Transform(regalo_archivo("regalo_papa_dentro"), zoom=tam)
            capas.append(At(dentro, regalo_cae(caja, 0, t_cae)))
        capas.append(At(regalo, regalo_sube(centro, sale, t_sube)))
        capas.append(At(Transform(frente, zoom=tam), regalo_cae(caja, 0, t_cae)))
        capas.append(At(Transform(tapa, zoom=tam), regalo_tapa_sale(caja, 0, t_cae, t_espera, t_tapa)))
        return Fixed(*capas, xysize=(1920, 1080))

    def regalo_mitad_lamina(h, animada=False):
        """Los dos regalos de h: el de él, a la izquierda; el de Maruo, a la derecha."""
        color = hub_claro(PETALO_COLOR[h], 0.30)
        rayos = Transform(regalo_archivo("regalo_rayos"), matrixcolor=TintMatrix(color))
        suyo = regalo_archivo("regalo_" + h)
        papa = regalo_archivo("regalo_papa_" + h)
        izq, der = (660, 300), (1260, 300)
        if animada:
            suyo = At(suyo, regalo_llega(izq[0], izq[1], 0.15, 0.60))
            papa = At(papa, regalo_aparta((960, 270), der, 0.60))
        else:
            suyo = At(suyo, regalo_quieto(izq, 0, 0.92, 1.0))
            papa = At(papa, regalo_quieto(der, 0, 0.92, 1.0))
        return Fixed(
            Transform(Solid("#1B1220"), alpha=0.62),
            At(rayos, regalo_quieto((960, 300), 0, 1.0, 0.85)),
            papa,
            suyo,
            xysize=(1920, 1080))

    def regalo_diez_lamina(animada=False):
        """Los diez, por parejas: arriba los de él, abajo los de Maruo."""
        capas = [Transform(Solid("#1B1220"), alpha=0.62)]
        for k, h in enumerate(REGALO_PAPA_ORDEN):
            x = 230 + 365 * k
            for fila, ruta, y in ((0, "regalo_" + h, 205), (1, "regalo_papa_" + h, 560)):
                if animada:
                    capas.append(At(regalo_archivo(ruta), regalo_pareja((x, y), 0.30 * k + 0.15 * fila)))
                else:
                    capas.append(At(regalo_archivo(ruta), regalo_quieto((x, y), 0, 0.64, 1.0)))
        return Fixed(*capas, xysize=(1920, 1080))

    def regalo_poner(lamina):
        renpy.show("regalo", what=lamina, tag="regalo", zorder=90)


label regalo_papa(quien):

    $ regalo_anima = citac_animar()

    $ regalo_poner(regalo_papa_lamina(quien, regalo_anima))

    if regalo_anima:

        $ regalo_suena(REGALO_PAPA_RITMO[quien], REGALO_PAPA_SFX[quien])

        $ renpy.pause(sum(REGALO_PAPA_RITMO[quien]) + 0.35)

    else:

        with dissolve

    return


label regalo_mitad(quien):

    $ regalo_anima = citac_animar()

    $ regalo_poner(regalo_mitad_lamina(quien, regalo_anima))

    if regalo_anima:

        $ renpy.play(["<silence 0.55>", "audio/sfx/acierto.mp3"], channel="audio", relative_volume=0.6)

        $ renpy.pause(0.90)

    else:

        with dissolve

    return


label regalo_diez:

    $ regalo_anima = citac_animar()

    $ regalo_poner(regalo_diez_lamina(regalo_anima))

    if regalo_anima:

        $ renpy.pause(1.90)

    else:

        with dissolve

    return


## PRUEBA — consola (Shift+O), en una partida de prueba: jump regalo_papa_prueba
label regalo_papa_prueba:

    scene bg_departamento_cumple_noche
    with dissolve

    $ regalo_h = renpy.display_menu([("Itsuki", "itsuki"), ("Nino", "nino"), ("Miku", "miku"), ("Ichika", "ichika"), ("Yotsuba", "yotsuba"), ("Los diez", "diez"), ("Salir", "")])

    if not regalo_h:

        return

    if regalo_h == "diez":

        call regalo_diez from _call_regalo_diez_prueba

    else:

        call regalo_papa(regalo_h) from _call_regalo_papa_prueba

        narrador "Un clic para ver las dos mitades."

        call regalo_mitad(regalo_h) from _call_regalo_mitad_prueba

    narrador "Un clic para seguir."

    call regalo_cerrar from _call_regalo_cerrar_papa_prueba

    jump regalo_papa_prueba


################################################################################
##  MOV. 14 · EL FOTÓGRAFO
################################################################################

label cap2_cumple_g13:

    play music cumpleanos if_changed fadeout 1.5 fadein 1.5

    scene bg_departamento_cumple_noche
    with dissolve

    narrador "Ya era tarde. En la sala quedaban globos a medio desinflar. Y cinco hermanas, igual."

    show ichika c2_neutral at pj_calla(0.10)
    show nino c2_neutral at pj_calla(0.30)
    show miku c2_neutral at pj_calla(0.50)
    show yotsuba c2_neutral at pj_calla(0.70)
    show itsuki c2_neutral at pj_calla(0.90)
    with dissolve

    if ichika_beat_cap2 == "fria":

        narrador "Raiha estaba en el baño, lavándose las manos. Ichika ya recogía los vasos."

    else:

        narrador "Raiha estaba en el baño, lavándose las manos. Ichika ya había elegido cojín."

    play sound audio.sfx_toque_puerta volume 1.5

    narrador "Entonces alguien tocó la puerta."

    show nino c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    nino "¿Quién viene a estas horas?"

    show nino c2_neutral at pj_calla(0.30)
    show itsuki c2_orgullosa at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Que traiga comida. Que traiga comida."

    show itsuki c2_orgullosa at pj_calla(0.90)
    show yotsuba c2_saludando at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡Abro yo!"

    play sound audio.sfx_puerta_abre volume 1.0

    narrador "Abrió. Y oí una voz que conozco demasiado bien."

    isanari "¡Buenas noches! ¿Es aquí la boda de las cinco novias?"

    mc_pensamiento "No."

    show ichika c2_neutral at pj_calla(0.30)
    show nino c2_neutral at pj_calla(0.45)
    show miku c2_neutral at pj_calla(0.60)
    show yotsuba c2_saludando at pj_habla(0.75)
    show itsuki c2_orgullosa at pj_calla(0.90)
    with mover

    show yotsuba c2_saludando at pj_calla(0.75)
    show isanari sonriendo at pj_habla(0.10)
    with dissolve

    isanari "Perdón. El cumpleaños de las cinco hermanas. Se me mezclan los trabajos."

    ## Cobra «¡Y se peinó!» (Mov. 1) y «Una familia. Muy numerosa» (víspera, Mov. 5).

    show isanari sonriendo at pj_calla(0.10)
    with disolucion_lenta

    narrador "Era mi padre. Con la cámara al cuello, una lámpara al hombro y una maleta en cada mano."

    mc_pensamiento "Se había peinado. O eso creía él."

    mc_pensamiento "«Una familia. Muy numerosa.» Anoche me lo contó a la cara, y no le di más vueltas."

    show isanari sonriendo at pj_habla(0.10)
    with disolucion_lenta

    isanari "Vengo a hacer la foto. Me contrataron para esta noche."

    show isanari sonriendo at pj_calla(0.10)
    show ichika c2_sonriendo at pj_habla(0.30)
    with disolucion_lenta

    ichika "¿Un fotógrafo de verdad? ¿Para nosotras?"

    ## Cobra «¡¡La próxima, con fotógrafo incluido!!» (chat del Evento 6).

    show ichika c2_sonriendo at pj_calla(0.30)
    show yotsuba c2_radiante at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡Lo pedí yo! ¡En el grupo! ¡El día que aprobamos los exámenes!"

    show yotsuba c2_radiante at pj_calla(0.75)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "Lo pediste en un chat de seis personas. Ahí no hay fotógrafos."

    show nino c2_neutral at pj_calla(0.45)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Tardó un poco. Pero funcionó."

    ## --- «Mucho gusto» ---

    narrador "Mi padre las saludó una por una, con una reverencia cada vez. A mí me tendió la mano."

    show miku c2_neutral at pj_calla(0.60)
    show isanari sonriendo at pj_habla(0.10)
    with disolucion_lenta

    isanari "Encantado. ¿Y este joven quién es?"

    show isanari sonriendo at pj_calla(0.10)
    with disolucion_lenta

    narrador "Me guiñó un ojo. Tuve dos segundos para decidir."

    mc_pensamiento "Si contaba la verdad, me esperaba una noche entera de anécdotas. Le di la mano."

    mc "El tutor. Mucho gusto."

    show isanari sonriendo at pj_habla(0.10)
    with disolucion_lenta

    isanari "¡El tutor! ¿Y te pagan bien?"

    mc "No me quejo."

    isanari "Pues cómprate otra camisa."

    show isanari sonriendo at pj_calla(0.10)
    show nino c2_sonriendo at pj_habla(0.45)
    with disolucion_lenta

    nino "Por fin alguien se lo dice."

    ## --- La prueba de luz: las nombra sin que nadie se las presente ---

    show nino c2_sonriendo at pj_calla(0.45)
    show isanari neutral at pj_habla(0.10)
    with disolucion_lenta

    isanari "A ver, las cinco. Quietas ahí, que voy a probar la luz."

    play sound audio.sfx_interruptor volume 1.0

    narrador "Encendió la lámpara. Cinco caras iguales parpadearon a la vez."

    mc_pensamiento "Ahora venía lo de siempre: que cuál es cuál, que qué parecidas."

    isanari "Ichika, un paso a la derecha. Nino, no frunzas el ceño. Miku, levanta la barbilla."

    isanari "Yotsuba, quieta. Más quieta. Itsuki, eso es una lámpara. No se come."

    narrador "Las cinco se quedaron heladas. Y no era por la foto."

    show isanari neutral at pj_calla(0.10)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Disculpe. Todavía no nos hemos presentado."

    narrador "Mi padre se dio cuenta. Yo me puse a mirar la pecera. Un pez me miraba con lástima."

    show itsuki c2_neutral at pj_calla(0.90)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Nadie acierta a la primera."

    show miku c2_neutral at pj_calla(0.60)
    show ichika c2_guino at pj_habla(0.30)
    with disolucion_lenta

    ichika "Nuestro tutor tardó semanas. Y venía todas las tardes."

    show ichika c2_guino at pj_calla(0.30)
    show isanari sonriendo at pj_habla(0.10)
    with disolucion_lenta

    isanari "Es el oficio. Tengo muy buen ojo."

    show isanari sonriendo at pj_calla(0.10)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "Nadie tiene tan buen ojo."

    show nino c2_neutral at pj_calla(0.45)
    show isanari sonriendo at pj_habla(0.10)
    with disolucion_lenta

    isanari "He fotografiado más de 200 bodas."

    show isanari sonriendo at pj_calla(0.10)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "¿Y se sabía el nombre de las novias antes de llegar?"

    narrador "Mi padre buscó una respuesta. Yo busqué la puerta. Entonces se abrió la del baño."

    hide isanari
    show itsuki c2_neutral at pj_calla(0.90)
    show raiha hablando at pj_habla(0.10)
    with dissolve

    raiha "¡Ya me lavé las...!"

    show raiha emocionada at pj_habla(0.10)
    with disolucion_lenta

    raiha "¿¡Papá!?"

    narrador "El pez dio media vuelta y se escondió. Me habría ido con él."

    show raiha emocionada at pj_calla(0.10)
    show yotsuba c2_saludando at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¿¡Papá!? ¿¡Es el papá de Raiha!?"

    show yotsuba c2_saludando at pj_calla(0.75)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Entonces también es el de..."

    mc "Sí."

    show miku c2_neutral at pj_calla(0.60)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "¿¡Y le diste la mano!? ¿¡«Mucho gusto»!?"

    mc "Fue un reflejo."

    show nino c2_neutral at pj_calla(0.45)
    show raiha preocupada at pj_habla(0.10)
    with disolucion_lenta

    raiha "¿Le diste la mano a papá?"

    hide raiha
    show isanari sonriendo at pj_habla(0.10)
    with dissolve

    isanari "Un buen apretón de manos. Estoy orgulloso."

    ## --- «En mi casa se cena con ustedes» ---

    show isanari sonriendo at pj_calla(0.10)
    show itsuki c2_orgullosa at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Señor Uesugi, es un honor. Su hija hace unas bolitas de arroz extraordinarias."

    show itsuki c2_orgullosa at pj_calla(0.90)
    show isanari sonriendo at pj_habla(0.10)
    with disolucion_lenta

    isanari "Lo sé. Esta mañana me dejó probar dos. Por la tercera me pegó en la mano."

    show isanari sonriendo at pj_calla(0.10)
    show ichika c2_sonriendo at pj_habla(0.30)
    with disolucion_lenta

    ichika "Por eso se sabía nuestros nombres."

    show ichika c2_sonriendo at pj_calla(0.30)
    show isanari neutral at pj_habla(0.10)
    with disolucion_lenta

    isanari "Claro. En mi casa se cena con ustedes todas las noches."

    show isanari neutral at pj_calla(0.10)
    show yotsuba c2_neutral at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¿Con nosotras?"

    show yotsuba c2_neutral at pj_calla(0.75)
    show isanari sonriendo at pj_habla(0.10)
    with disolucion_lenta

    isanari "Que si Nino gritó. Que si Ichika se durmió de pie. Que si Miku corrigió un libro."

    isanari "Que si Itsuki repitió otro plato. Que si Yotsuba se cayó de una silla que no se movía."

    show isanari sonriendo at pj_calla(0.10)
    show yotsuba c2_sonrojada at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡Se movía un poco!"

    mc "Yo no hablo tanto."

    show yotsuba c2_sonrojada at pj_calla(0.75)
    show isanari neutral at pj_habla(0.10)
    with disolucion_lenta

    isanari "Él habla poco. Pero cuando habla, habla de ustedes. Así acierta cualquiera."

    narrador "Se me quedaron mirando las cinco. Busqué al pez. Seguía escondido."

    ## --- Las pistas de la víspera: solo las de sus citas cálidas ---

    show isanari sonriendo at pj_habla(0.10)
    with disolucion_lenta

    isanari "Y lo que no cuenta, se le nota."

    mc "Papá."

    isanari "Estoy trabajando, hijo. No me distraigas."

    if contar_ramas_cap("calida", 2) > 0:

        if ichika_visitada_cap2 and ichika_rama_cap2 == "calida":

            isanari "La lámpara de su cuarto. Hasta las dos de la mañana. ¿De quién es la culpa?"

            narrador "Ichika levantó la mano, muy despacio."

            show isanari sonriendo at pj_calla(0.10)
            show ichika c2_sonrojada at pj_habla(0.30)
            with disolucion_lenta

            ichika "...Mándeme a mí el recibo."

            show ichika c2_sonrojada at pj_calla(0.30)
            show isanari sonriendo at pj_habla(0.10)
            with disolucion_lenta

            isanari "Ni hablar. Es el único recibo que pago contento."

        if nino_visitada_cap2 and nino_rama_cap2 == "calida":

            isanari "Un día volvió con el cuello perfecto. Y en mi casa nadie sabe doblar un cuello."

            show isanari sonriendo at pj_calla(0.10)
            show nino c2_sonrojada at pj_habla(0.45)
            with disolucion_lenta

            nino "¿Y usted por qué lo deja salir así?"

            show nino c2_sonrojada at pj_calla(0.45)
            show isanari sonriendo at pj_habla(0.10)
            with disolucion_lenta

            isanari "Porque siempre vuelve mejor de como salió."

            narrador "Nino venía lista para regañarlo. Se quedó sin nada que regañar."

        if miku_visitada_cap2 and miku_rama_cap2 == "calida":

            isanari "Los tambores. Estudia con tambores. Ya me los sé enteros."

            narrador "Los tarareó. Se saltó la mitad, pero con mucho sentimiento."

            show isanari sonriendo at pj_calla(0.10)
            show miku c2_sonriendo at pj_habla(0.60)
            with disolucion_lenta

            miku_c2 "¿Y qué ve cuando los oye?"

            show miku c2_sonriendo at pj_calla(0.60)
            show isanari sonriendo at pj_habla(0.10)
            with disolucion_lenta

            isanari "¿Yo? La cara de mi hijo. Mira por la ventana y no pasa la página."

            show isanari sonriendo at pj_calla(0.10)
            show miku c2_sonrojada at pj_habla(0.60)
            with disolucion_lenta

            miku_c2 "Yo tampoco la paso."

            show miku c2_sonrojada at pj_calla(0.60)
            with disolucion_lenta

        if yotsuba_visitada_cap2 and yotsuba_rama_cap2 == "calida":

            isanari "Y cuatro días lavando los platos con una sola mano."

            narrador "Yotsuba escondió las dos suyas detrás de la espalda."

            show isanari sonriendo at pj_calla(0.10)
            show yotsuba c2_sonrojada at pj_habla(0.75)
            with disolucion_lenta

            yotsuba "¡Yo no sé nada de ninguna mano!"

            show yotsuba c2_sonrojada at pj_calla(0.75)
            show ichika c2_guino at pj_habla(0.30)
            with disolucion_lenta

            ichika "Nadie te ha preguntado, Yotsuba."

            show ichika c2_guino at pj_calla(0.30)
            with disolucion_lenta

        if itsuki_visitada_cap2 and itsuki_rama_cap2 == "calida":

            isanari "Y la cara que pone cuando huele a salsa."

            show isanari sonriendo at pj_calla(0.10)
            show itsuki c2_neutral at pj_habla(0.90)
            with disolucion_lenta

            itsuki "¿Qué cara?"

            narrador "Mi padre la imitó: los ojos entrecerrados y una sonrisa de tonto."

            show itsuki c2_sonrojada at pj_habla(0.90)
            with disolucion_lenta

            itsuki "...Yo pongo la misma."

            show itsuki c2_sonrojada at pj_calla(0.90)
            with disolucion_lenta

        mc_pensamiento "Llevaba semanas guardándome todo eso. Mi padre lo soltó en un minuto."

        show isanari sonriendo at pj_calla(0.10)
        with disolucion_lenta

    else:

        isanari "El otro día se rió solo, lavando los platos."

        show isanari sonriendo at pj_calla(0.10)
        show ichika c2_guino at pj_habla(0.30)
        with disolucion_lenta

        ichika "¿Y de qué se reía?"

        mc "De un chiste."

        show ichika c2_guino at pj_calla(0.30)
        show miku c2_neutral at pj_habla(0.60)
        with disolucion_lenta

        miku_c2 "Tú no te sabes ningún chiste."

        show miku c2_neutral at pj_calla(0.60)
        show isanari sonriendo at pj_habla(0.10)
        with disolucion_lenta

        isanari "¡Eso mismo le contesté yo!"

        show isanari sonriendo at pj_calla(0.10)
        show yotsuba c2_radiante at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡Se ríe de nosotras! ¡Qué bien!"

        mc_pensamiento "No lo negué. Fue peor."

        show yotsuba c2_radiante at pj_calla(0.75)
        with disolucion_lenta

    ## --- Montar el equipo: cada una con lo suyo ---

    show isanari neutral at pj_habla(0.10)
    with disolucion_lenta

    isanari "Bueno. A trabajar. Necesito diez minutos y un enchufe."

    narrador "Abrió las maletas en medio de la sala. Las cinco se acercaron a mirar. A eso lo llaman ayudar."

    show isanari neutral at pj_calla(0.10)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Esa cámara tiene marcas. ¿Estuvo en alguna batalla?"

    show miku c2_neutral at pj_calla(0.60)
    show isanari sonriendo at pj_habla(0.10)
    with disolucion_lenta

    isanari "En un bautizo. Fue terrible."

    show isanari sonriendo at pj_calla(0.10)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "¿Y en esa otra maleta qué hay?"

    show itsuki c2_neutral at pj_calla(0.90)
    show isanari sonriendo at pj_habla(0.10)
    with disolucion_lenta

    isanari "Una impresora."

    narrador "A Itsuki se le fue toda la esperanza por los hombros."

    hide isanari
    show raiha hablando at pj_habla(0.10)
    with dissolve

    raiha "¡Es la de las bodas! ¡Saca las fotos ahí mismo, para los invitados!"

    show raiha hablando at pj_calla(0.10)
    show yotsuba c2_radiante at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¿¡Ahí mismo!? ¿¡Hoy!? ¡Voy por el álbum!"

    play sound audio.sfx_correr volume 1.0

    hide yotsuba
    with dissolve

    narrador "Subió la escalera de dos en dos. Nino sujetó la lámpara para que no se cayera."

    if ichika_beat_cap2 == "fria":

        show ichika c2_sonriendo at pj_habla(0.30)
        with disolucion_lenta

        ichika "¿Le traigo un té, señor Uesugi? ¿Agua? ¿Un cojín?"

        hide raiha
        show ichika c2_sonriendo at pj_calla(0.30)
        show isanari neutral at pj_habla(0.10)
        with dissolve

        isanari "Lo que quiero es que te sientes. Me vas a salir movida."

        show isanari neutral at pj_calla(0.10)
        show ichika c2_guino at pj_habla(0.30)
        with disolucion_lenta

        ichika "Esa es otra hermana."

    else:

        show ichika c2_sonriendo at pj_habla(0.30)
        with disolucion_lenta

        ichika "Señor Uesugi, ¿en la foto hay que estar de pie?"

        hide raiha
        show ichika c2_sonriendo at pj_calla(0.30)
        show isanari sonriendo at pj_habla(0.10)
        with dissolve

        isanari "¿Por qué lo preguntas?"

        show isanari sonriendo at pj_calla(0.10)
        show ichika c2_guino at pj_habla(0.30)
        with disolucion_lenta

        ichika "Por nada. Por mi salud."

    ## Cobra «La que tienes últimamente» (víspera, Mov. 5).

    narrador "Mi padre pasó por mi lado con un cable en la mano y bajó la voz."

    show ichika c2_guino at pj_calla(0.30)
    show isanari neutral at pj_habla(0.10)
    with disolucion_lenta

    isanari "Ahí está otra vez."

    mc "¿El qué?"

    isanari "La cara de anoche."

    narrador "Siguió desenrollando el cable y no esperó a que le contestara."

    ## --- El cliente ---

    play music extraneza fadeout 2.0 fadein 2.0

    show isanari neutral at pj_calla(0.10)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "Oiga. ¿Y a usted quién lo contrató?"

    show nino c2_neutral at pj_calla(0.45)
    show isanari neutral at pj_habla(0.10)
    with disolucion_lenta

    isanari "El cliente."

    show isanari neutral at pj_calla(0.10)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "¿Qué cliente?"

    show nino c2_neutral at pj_calla(0.45)
    show isanari neutral at pj_habla(0.10)
    with disolucion_lenta

    isanari "Uno muy serio. Me llamó tres veces para confirmar la hora."

    show isanari sonriendo at pj_habla(0.10)
    with disolucion_lenta

    isanari "Y una cuarta, para preguntarme si la corbata era obligatoria."

    narrador "Nino soltó la lámpara. Ninguna se rió."

    show isanari sonriendo at pj_calla(0.10)
    show ichika c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    ichika "Corbata."

    show ichika c2_neutral at pj_calla(0.30)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Nuestro padre trabaja el 5 de mayo. Todos los años. Pide él la guardia."

    show yotsuba c2_neutral at pj_calla(0.75)
    with dissolve

    narrador "Yotsuba volvía con el álbum en brazos. Se paró en el último escalón."

    show itsuki c2_neutral at pj_calla(0.90)
    show yotsuba c2_sonriendo at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡Pero nos escribe! ¡Nunca se le olvida! ¡Siempre es el primero!"

    show yotsuba c2_sonriendo at pj_calla(0.75)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "«Felicidades.» Una palabra. Para las cinco."

    show miku c2_neutral at pj_calla(0.60)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "Así que será otro. O le habrá salido una urgencia. Siempre le sale una."

    show nino c2_neutral at pj_calla(0.45)
    show isanari neutral at pj_habla(0.10)
    with disolucion_lenta

    isanari "A mí me confirmó que venía."

    show isanari neutral at pj_calla(0.10)
    with disolucion_lenta

    narrador "Ninguna contestó. Yotsuba dejó el álbum en la mesa, con mucho cuidado."

    narrador "Ichika miró la puerta. Después, Itsuki. Al final la estábamos mirando todos."

    play sound audio.sfx_toque_puerta volume 1.0

    narrador "Dos golpes secos, exactamente iguales."

    narrador "Nadie se levantó."

    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "...Él tiene llave."

    jump cap2_cumple_m15


################################################################################
##  MOV. 15 · PAPÁ VUELVE A CASA
################################################################################

label cap2_cumple_m15:

    scene bg_departamento_cumple_noche
    with dissolve

    show ichika c2_neutral at pj_calla(0.10)
    show nino c2_neutral at pj_calla(0.30)
    show miku c2_neutral at pj_calla(0.50)
    show yotsuba c2_neutral at pj_calla(0.70)
    show itsuki c2_neutral at pj_calla(0.90)
    with dissolve

    narrador "Fue a abrir Nino. Caminó hasta la puerta como si quedara lejísimos."

    play sound audio.sfx_puerta_abre volume 1.0

    play music contrato fadeout 1.5 fadein 1.5 volume 0.6

    narrador "Maruo estaba en el pasillo. Traje oscuro, corbata, y una bolsa enorme en cada mano."

    show nino c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    nino "Tienes llave."

    maruo "Sí."

    nino "¿Y por qué tocas? Esta es tu casa."

    show ichika c2_neutral at pj_calla(0.30)
    show nino c2_neutral at pj_habla(0.45)
    show miku c2_neutral at pj_calla(0.60)
    show yotsuba c2_neutral at pj_calla(0.75)
    show itsuki c2_neutral at pj_calla(0.90)
    with mover

    show nino c2_neutral at pj_calla(0.45)
    show maruo neutral at pj_habla(0.10)
    with dissolve

    maruo "Se oía una fiesta. No sabía si debía entrar."

    narrador "Nino no le contestó. Abrió la puerta del todo y se hizo a un lado."

    narrador "Maruo entró. Las otras cuatro se habían puesto en fila, muy derechas, sin darse cuenta."

    maruo "Feliz cumpleaños."

    ## Cobra «Una palabra. Para las cinco.» (Mov. 14).

    show maruo neutral at pj_calla(0.10)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Son dos palabras."

    show miku c2_neutral at pj_calla(0.60)
    show ichika c2_guino at pj_habla(0.30)
    with disolucion_lenta

    ichika "El año pasado fue una. Vamos mejorando."

    show ichika c2_guino at pj_calla(0.30)
    show yotsuba c2_radiante at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡Viniste! ¡Viniste de verdad! ¡Y con corbata!"

    show yotsuba c2_radiante at pj_calla(0.75)
    show maruo neutral at pj_habla(0.10)
    with disolucion_lenta

    maruo "El fotógrafo no me aclaró si era obligatoria."

    narrador "Yotsuba iba a abrazarlo. Se frenó a medio paso y le dio un apretón de manos."

    maruo "Gracias por recibirme."

    mc_pensamiento "Un padre y sus cinco hijas, dándose las gracias como en una reunión de trabajo."

    narrador "Entonces Raiha se le plantó delante, con la tarjeta de la invitación en alto."

    hide maruo
    show raiha emocionada at pj_habla(0.10)
    with dissolve

    raiha "¡Buenas noches! ¡Soy Raiha! ¡Soy la invitada especial!"

    show raiha hablando at pj_habla(0.10)
    with disolucion_lenta

    raiha "¿Usted es el papá de las cinco? ¿De las cinco a la vez?"

    hide raiha
    show maruo neutral at pj_habla(0.10)
    with dissolve

    maruo "A la vez."

    hide maruo
    show raiha preocupada at pj_habla(0.10)
    with dissolve

    raiha "Debe de estar cansadísimo."

    hide raiha
    show maruo neutral at pj_habla(0.10)
    with dissolve

    narrador "Maruo se lo pensó. Creo que nadie se lo había comentado nunca."

    show maruo bajo at pj_habla(0.10)
    with disolucion_lenta

    maruo "...Un poco."

    ## --- El reencuentro · CG [NUEVO], PROVISIONAL · cg_reencuentro (candidato, A33): de «Nakano.» a «con uniforme» ---

    ## Plano medio, de noche, en la sala decorada. Isanari, con las gafas en la frente y un cable al hombro, abre

    ## los brazos; Maruo, de traje, le tiende la mano, muy recto. Ninguno cede. Entre los dos, la lámpara del

    ## fotógrafo encendida. Sin las cinco ni el protagonista. Mientras no exista, la escena va con sprites.

    scene bg_departamento_cumple_noche
    with dissolve

    play music cotidiano fadeout 1.5 fadein 1.5 volume 0.6

    narrador "Mi padre salió de detrás de la lámpara, con un cable enrollado en el hombro."

    show isanari neutral at pj_habla(0.25)
    show maruo neutral at pj_calla(0.75)
    with dissolve

    isanari "Nakano."

    show isanari neutral at pj_calla(0.25)
    show maruo neutral at pj_habla(0.75)
    with disolucion_lenta

    maruo "Uesugi."

    narrador "Uno abrió los brazos. El otro tendió la mano. Ninguno de los dos pensaba cambiar de idea."

    narrador "Acabó siendo un apretón de manos con palmada en la espalda. La palmada la puso mi padre."

    show maruo neutral at pj_calla(0.75)
    show isanari sonriendo at pj_habla(0.25)
    with disolucion_lenta

    isanari "Llegas tarde, Maruo. En el instituto te habrías puesto una falta tú mismo."

    show isanari sonriendo at pj_calla(0.25)
    show maruo neutral at pj_habla(0.75)
    with disolucion_lenta

    maruo "Hubo un contratiempo."

    show maruo neutral at pj_calla(0.75)
    show isanari sonriendo at pj_habla(0.25)
    with disolucion_lenta

    isanari "El ascensor sonó hace un buen rato. ¿Cuánto llevas ahí fuera?"

    show isanari sonriendo at pj_calla(0.25)
    show maruo bajo at pj_habla(0.75)
    with disolucion_lenta

    maruo "...Ocho minutos."

    if e6_estado_entrada == "bueno":

        ## Cobra «Una noche estuve diez minutos en el pasillo. No entré.» (e6_s2_bueno).

        mc_pensamiento "En la semana de exámenes se quedó diez minutos en el pasillo, oyéndolas. No entró."

        mc_pensamiento "Hoy le habían bastado ocho. Y había tocado la puerta."

    else:

        mc_pensamiento "Ocho minutos delante de su propia puerta, con una bolsa en cada mano."

        mc_pensamiento "No supe si eran muchos o pocos. Pero al final había tocado."

    show maruo bajo at pj_calla(0.75)
    show isanari sonriendo at pj_habla(0.25)
    with disolucion_lenta

    isanari "Por fin me vas a pagar algo. Llevo esperando desde el instituto."

    show isanari sonriendo at pj_calla(0.25)
    show maruo neutral at pj_habla(0.75)
    with disolucion_lenta

    maruo "Tú me debes once almuerzos, Isanari."

    show maruo neutral at pj_calla(0.75)
    show isanari sonriendo at pj_habla(0.25)
    with disolucion_lenta

    isanari "¿Todavía los cuentas?"

    show isanari sonriendo at pj_calla(0.25)
    show maruo neutral at pj_habla(0.75)
    with disolucion_lenta

    maruo "Doce. No conté el del festival."

    show maruo neutral at pj_calla(0.75)
    show isanari sonriendo at pj_habla(0.25)
    with disolucion_lenta

    isanari "Tienes canas."

    show isanari sonriendo at pj_calla(0.25)
    show maruo neutral at pj_habla(0.75)
    with disolucion_lenta

    maruo "Tú tienes las mismas gafas."

    show maruo neutral at pj_calla(0.75)
    show isanari sonriendo at pj_habla(0.25)
    with disolucion_lenta

    isanari "Las mismas. Nunca las pagué."

    narrador "Mi padre se reía con toda la cara. Maruo no. Pero tardó mucho en soltarle la mano."

    mc_pensamiento "Por un momento me los imaginé a los dos con uniforme."

    ## --- Fin del tramo · cg_reencuentro ---

    ## --- «¿Cenaste?» Cobra la llamada de las 11 (Cap. 1, interconexión 5) ---

    scene bg_departamento_cumple_noche
    with dissolve

    show ichika c2_neutral at pj_calla(0.30)
    show nino c2_neutral at pj_calla(0.45)
    show miku c2_neutral at pj_calla(0.60)
    show yotsuba c2_neutral at pj_calla(0.75)
    show itsuki c2_neutral at pj_calla(0.90)
    show maruo neutral at pj_calla(0.10)
    with dissolve

    narrador "Después ya nadie supo qué más hacer. Maruo seguía de pie junto a la entrada, como una visita."

    show ichika c2_guino at pj_habla(0.30)
    with disolucion_lenta

    ichika "Papá, puedes pasar más adentro. No cobramos entrada."

    narrador "Dio un paso. Uno solo."

    show ichika c2_guino at pj_calla(0.30)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "¿Cenaste?"

    mc_pensamiento "Una noche me llamó desde el hospital. Eran más de las 11."

    mc_pensamiento "Solo quería saber si sus hijas habían cenado. Hoy se lo preguntaban a él."

    show nino c2_neutral at pj_calla(0.45)
    show maruo neutral at pj_habla(0.10)
    with disolucion_lenta

    maruo "No hace falta que se molesten."

    show maruo neutral at pj_calla(0.10)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "No te pregunté eso."

    show nino c2_neutral at pj_calla(0.45)
    show maruo bajo at pj_habla(0.10)
    with disolucion_lenta

    maruo "...No. No he cenado."

    narrador "Las cinco se miraron. Ya no quedaba comida en toda la casa. De eso se había encargado Itsuki."

    show maruo bajo at pj_calla(0.10)
    show itsuki c2_sonrojada at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Lo busqué todo. Armarios, refrigerador y debajo del sofá. No queda nada."

    ## Cobra los siete platos (beat de Yotsuba, Mov. 3).

    show itsuki c2_sonrojada at pj_calla(0.90)
    show yotsuba c2_neutral at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "Apunté siete platos. Hace un mes. Los conté varias veces."

    show yotsuba c2_sonrojada at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "Y el tuyo no lo conté."

    show yotsuba c2_sonrojada at pj_calla(0.75)
    show maruo neutral at pj_habla(0.10)
    with disolucion_lenta

    maruo "Hiciste bien la cuenta. Nunca he venido."

    narrador "No había ningún reproche en la frase. Por eso sonó peor."

    show maruo neutral at pj_calla(0.10)
    show yotsuba c2_neutral at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡Pues estaba mal! ¡Son ocho!"

    play sound audio.sfx_correr volume 1.0

    narrador "Corrió a la cocina y volvió con un plato limpio. Lo puso en la mesa con las dos manos."

    show yotsuba c2_radiante at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡Ocho!"

    play sound audio.sfx_silla volume 1.0

    narrador "Ichika arrastró una silla hasta ponérsela detrás."

    show yotsuba c2_radiante at pj_calla(0.75)
    show ichika c2_sonriendo at pj_habla(0.30)
    with disolucion_lenta

    ichika "Siéntate, papá."

    if ichika_beat_cap2 == "fria":

        show ichika c2_sonriendo at pj_calla(0.30)
        show miku c2_neutral at pj_habla(0.60)
        with disolucion_lenta

        miku_c2 "Mira quién habla."

        show miku c2_neutral at pj_calla(0.60)
        with disolucion_lenta

    else:

        show ichika c2_guino at pj_habla(0.30)
        with disolucion_lenta

        ichika "Hazme caso. De sentarse sé más que nadie en esta casa."

        show ichika c2_guino at pj_calla(0.30)
        with disolucion_lenta

    narrador "Maruo se sentó. Delante tenía un plato muy limpio y completamente vacío."

    narrador "Nino llevaba un rato sin hablar. De pronto se dio la vuelta y entró en la cocina."

    ## --- El plato que Nino le guarda cada año ---

    play music hogar fadeout 2.0 fadein 2.0 volume 0.6

    play sound audio.sfx_manija volume 1.0

    scene bg_cocina
    with dissolve

    narrador "Abrió el horno. Estaba apagado. Dentro había un plato tapado con otro plato."

    narrador "Levantó el de arriba. Era una hamburguesa."

    show nino c2_neutral at pj_calla(0.30)
    show miku c2_neutral at pj_calla(0.50)
    show itsuki c2_neutral at pj_calla(0.90)
    with dissolve

    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "¿¡Estaba en el horno!? ¿¡Todo este tiempo!?"

    show itsuki c2_neutral at pj_calla(0.90)
    show nino c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    nino "Revisaste los armarios, el refrigerador y el sofá. Ya sabía dónde no ibas a mirar."

    show nino c2_neutral at pj_calla(0.30)
    show miku c2_neutral at pj_habla(0.50)
    with disolucion_lenta

    miku_c2 "¿Y para quién la guardabas?"

    show miku c2_neutral at pj_calla(0.50)
    show nino c2_sonrojada at pj_habla(0.30)
    with disolucion_lenta

    nino "Para nadie. Hice una de más."

    narrador "Itsuki se había quedado muy quieta, mirando el plato."

    show nino c2_sonrojada at pj_calla(0.30)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Nino. El 6 de mayo, cuando me levanto, siempre hay una hamburguesa en el horno."

    itsuki "Todos los años. Es mi desayuno."

    show itsuki c2_neutral at pj_calla(0.90)
    show nino c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    nino "Ya lo sé."

    show nino c2_neutral at pj_calla(0.30)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Yo creía que la dejabas para mí."

    show itsuki c2_neutral at pj_calla(0.90)
    show nino c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    nino "Era para papá. Pero él no venía, y tú te levantabas con hambre."

    show nino c2_neutral at pj_calla(0.30)
    with disolucion_lenta

    narrador "Me di la vuelta. Maruo estaba en la puerta de la cocina. Se había levantado de la silla."

    ## Cobra «Sobraba una silla» / «Y sobró comida» (Mov. 2, la mesa).

    mc_pensamiento "Lo contaron ellas mismas en la merienda. El año pasado sobró una silla. Y sobró comida."

    mc_pensamiento "No sobraban. Las dos eran para él."

    scene bg_cocina
    with dissolve

    show maruo bajo at pj_habla(0.10)
    show nino c2_neutral at pj_calla(0.30)
    show miku c2_neutral at pj_calla(0.50)
    show yotsuba c2_neutral at pj_calla(0.70)
    show itsuki c2_neutral at pj_calla(0.90)
    with dissolve

    maruo "¿Todos los años?"

    ## El primero fue el de los pudines: «No encontré ni una olla» (Mov. 13).

    show maruo bajo at pj_calla(0.10)
    show nino c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    nino "El primero no. Acabábamos de mudarnos y no encontraba ni una olla."

    show nino c2_sonrojada at pj_habla(0.30)
    with disolucion_lenta

    nino "Y no pongas esa cara. Es una hamburguesa. Está fría."

    show nino c2_sonrojada at pj_calla(0.30)
    show miku c2_neutral at pj_habla(0.50)
    with disolucion_lenta

    miku_c2 "La caliento yo."

    show miku c2_neutral at pj_calla(0.50)
    show nino c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    nino "A 160."

    show nino c2_neutral at pj_calla(0.30)
    show miku c2_sonriendo at pj_habla(0.50)
    with disolucion_lenta

    miku_c2 "Ya lo sé. Esa lección me la aprendí."

    show miku c2_sonriendo at pj_calla(0.50)
    show itsuki c2_sonrojada at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Mañana desayunaré... otra cosa."

    narrador "Le tembló la voz al final. Yotsuba le puso una mano en el hombro."

    ## --- Come. Con cita de Nino cálida o tibia llevan miel; en lo demás, no ---

    scene bg_departamento_cumple_noche
    with dissolve

    show ichika c2_neutral at pj_calla(0.30)
    show nino c2_neutral at pj_calla(0.45)
    show miku c2_neutral at pj_calla(0.60)
    show yotsuba c2_neutral at pj_calla(0.75)
    show itsuki c2_neutral at pj_calla(0.90)
    show maruo neutral at pj_calla(0.10)
    with dissolve

    narrador "Comió despacio, con la espalda muy recta. Las cinco lo miraban desde el otro lado de la mesa."

    if nino_visitada_cap2 and nino_rama_cap2 == "calida":

        show maruo bajo at pj_habla(0.10)
        with disolucion_lenta

        maruo "Lleva miel."

        show maruo bajo at pj_calla(0.10)
        show nino c2_neutral at pj_habla(0.45)
        with disolucion_lenta

        nino "Una cucharada. ¿Cómo lo sabes?"

        show nino c2_neutral at pj_calla(0.45)
        show maruo bajo at pj_habla(0.10)
        with disolucion_lenta

        maruo "Las he comido antes. Hace muchos años. Se notaba al final."

        narrador "Nino apretó un lazo entre los dedos. Esta vez no había ninguna cebolla a la que echarle la culpa."

        show maruo bajo at pj_calla(0.10)
        show nino c2_sonrojada at pj_habla(0.45)
        with disolucion_lenta

        nino "...Come. Que se enfría otra vez."

    elif nino_visitada_cap2 and nino_rama_cap2 == "tibia":

        show maruo bajo at pj_habla(0.10)
        with disolucion_lenta

        maruo "Lleva miel."

        show maruo bajo at pj_calla(0.10)
        show nino c2_neutral at pj_habla(0.45)
        with disolucion_lenta

        nino "La medida exacta. ¿Está igual?"

        show nino c2_neutral at pj_calla(0.45)
        show maruo bajo at pj_habla(0.10)
        with disolucion_lenta

        maruo "No. Esta la hiciste tú."

        narrador "Nino se quedó pensando si eso era bueno. Maruo ya iba por la mitad del plato."

        show maruo bajo at pj_calla(0.10)
        show nino c2_sonrojada at pj_habla(0.45)
        with disolucion_lenta

        nino "...Se te va a enfriar otra vez."

    else:

        show maruo neutral at pj_habla(0.10)
        with disolucion_lenta

        maruo "Está buena."

        show maruo neutral at pj_calla(0.10)
        show nino c2_neutral at pj_habla(0.45)
        with disolucion_lenta

        nino "No hace falta que seas amable."

        show nino c2_neutral at pj_calla(0.45)
        show maruo neutral at pj_habla(0.10)
        with disolucion_lenta

        maruo "No soy amable. Está buena."

        narrador "Nino se puso a buscar algo en un cajón. En ese cajón solo había manteles."

        show maruo neutral at pj_calla(0.10)
        show nino c2_sonrojada at pj_habla(0.45)
        with disolucion_lenta

        nino "...Pues come. Que se enfría otra vez."

    narrador "No dejó ni una miga. Itsuki se acercó a comprobarlo."

    show nino c2_sonrojada at pj_calla(0.45)
    show maruo neutral at pj_habla(0.10)
    with disolucion_lenta

    maruo "Gracias por la comida."

    maruo "¿A qué hora se cena aquí el 5 de mayo?"

    show maruo neutral at pj_calla(0.10)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "A la de siempre."

    show nino c2_neutral at pj_calla(0.45)
    show maruo bajo at pj_habla(0.10)
    with disolucion_lenta

    maruo "No sé cuál es."

    narrador "Nadie supo qué cara poner. Nino fue la primera en hablar."

    show maruo bajo at pj_calla(0.10)
    show nino c2_sonrojada at pj_habla(0.45)
    with disolucion_lenta

    nino "...A las 7."

    play sound audio.sfx_lapiz_raya volume 1.0

    narrador "Maruo sacó una agenda negra, buscó el año que viene y lo apuntó."

    show nino c2_sonrojada at pj_calla(0.45)
    show maruo neutral at pj_habla(0.10)
    with disolucion_lenta

    maruo "A las 7."

    ## --- La foto vieja, en todas las rutas. Ellas no la ven: reconocerían a su madre ---

    scene bg_departamento_cumple_noche
    with dissolve

    play music tregua fadeout 2.0 fadein 2.0 volume 0.6

    narrador "Después, las cinco se fueron a la cocina a lavar el plato. Uno solo. Entre las cinco."

    narrador "Tardaban mucho. Se oía el grifo, y de vez en cuando alguien se sonaba la nariz."

    narrador "Mi padre aprovechó para sentarse delante de Maruo. Sacó un sobre viejo del bolsillo."

    show isanari neutral at pj_habla(0.25)
    show maruo neutral at pj_calla(0.75)
    with dissolve

    isanari "Encontré esto buscando la impresora. Estaba en el fondo de una caja."

    ## --- CG [NUEVO], PROVISIONAL · cg_tres_foto (A20): hasta que Maruo se guarda la foto ---

    ## Foto vieja, apaisada, con los bordes gastados. Dos estudiantes de uniforme: Isanari, rubio, riéndose y despeinado;

    ## Maruo, muy serio y derecho. En medio, su profesora, joven, de pelo rojo oscuro y ojos azules, con camisa blanca:

    ## mira a la cámara sin sonreír. Detrás, un aula. Sin letras. Mientras no exista, la escena va con sprites.

    narrador "Era una foto de un aula. Dos chicos de uniforme. Uno se reía. El otro parecía estar en un funeral."

    mc "¿Ese es usted, señor?"

    show isanari neutral at pj_calla(0.25)
    show maruo neutral at pj_habla(0.75)
    with disolucion_lenta

    maruo "Sí."

    mc "¿Se había muerto alguien?"

    show maruo neutral at pj_calla(0.75)
    show isanari sonriendo at pj_habla(0.25)
    with disolucion_lenta

    isanari "Esa era su cara de estar contento."

    narrador "Entre los dos había una mujer joven, de pelo rojo y ojos muy azules. Tampoco sonreía."

    mc "¿Y ella?"

    show isanari neutral at pj_habla(0.25)
    with disolucion_lenta

    isanari "Nuestra profesora. La única que nos aguantó a los dos."

    show isanari neutral at pj_calla(0.25)
    show maruo neutral at pj_habla(0.75)
    with disolucion_lenta

    maruo "A ti te aguantó. Yo no daba problemas."

    show maruo neutral at pj_calla(0.75)
    show isanari neutral at pj_habla(0.25)
    with disolucion_lenta

    isanari "Tú le dabas uno peor. No preguntabas nunca nada, aunque no lo entendieras."

    show isanari neutral at pj_calla(0.25)
    show maruo bajo at pj_habla(0.75)
    with disolucion_lenta

    maruo "Ella se daba cuenta."

    show maruo bajo at pj_calla(0.75)
    show isanari neutral at pj_habla(0.25)
    with disolucion_lenta

    isanari "Ella se daba cuenta de todo. Nos dejaba castigados después de clase y se quedaba con nosotros."

    show isanari sonriendo at pj_habla(0.25)
    with disolucion_lenta

    isanari "Nos aprobó a los dos. A él, con un 100. A mí, con mucha paciencia."

    narrador "Mi padre le acercó la foto por encima de la mesa."

    show isanari neutral at pj_habla(0.25)
    with disolucion_lenta

    isanari "Quédatela. Yo ya me la sé de memoria."

    show isanari neutral at pj_calla(0.25)
    show maruo neutral at pj_habla(0.75)
    with disolucion_lenta

    maruo "No es necesario."

    narrador "Lo contestó mientras la guardaba. En el bolsillo de dentro de la chaqueta, junto al pecho."

    ## --- Fin del tramo · cg_tres_foto (17 líneas) ---

    if yotsuba_beat_cap2 == "calida" and ichika_beat_cap2 == "calida" and miku_beat_cap2 == "calida":

        ## Siembra del Mov. 17: la foto que se secaba debajo del trapo (víspera, Mov. 5).

        show maruo bajo at pj_habla(0.75)
        with disolucion_lenta

        maruo "¿Y la otra?"

        show maruo bajo at pj_calla(0.75)
        show isanari neutral at pj_habla(0.25)
        with disolucion_lenta

        isanari "Terminada. Cuando tú quieras."

        narrador "Maruo miró hacia la cocina. Todavía se oía el grifo."

        show isanari neutral at pj_calla(0.25)
        show maruo bajo at pj_habla(0.75)
        with disolucion_lenta

        maruo "Después."

        show maruo bajo at pj_calla(0.75)
        with disolucion_lenta

    show maruo neutral at pj_calla(0.75)
    show isanari sonriendo at pj_habla(0.25)
    with disolucion_lenta

    isanari "Entonces, con esto ya estamos en paz."

    show isanari sonriendo at pj_calla(0.25)
    show maruo neutral at pj_habla(0.75)
    with disolucion_lenta

    maruo "No. Son doce almuerzos."

    ## --- Puente al Mov. 16 ---

    scene bg_departamento_cumple_noche
    with dissolve

    play music cumpleanos fadeout 1.5 fadein 1.5

    narrador "El grifo se cerró. Salieron las cinco, con los ojos rojos y un plato limpísimo."

    show ichika c2_sonriendo at pj_calla(0.30)
    show nino c2_neutral at pj_calla(0.45)
    show miku c2_sonriendo at pj_calla(0.60)
    show yotsuba c2_sonriendo at pj_calla(0.75)
    show itsuki c2_neutral at pj_calla(0.90)
    show maruo neutral at pj_calla(0.10)
    with dissolve

    show ichika c2_sonriendo at pj_habla(0.30)
    with disolucion_lenta

    ichika "Es que insistimos mucho."

    show ichika c2_sonriendo at pj_calla(0.30)
    show yotsuba c2_neutral at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "Papá. ¿Y esas bolsas tan grandes?"

    narrador "Seguían junto a la puerta. Con las prisas, nadie se había acordado de ellas."

    show yotsuba c2_neutral at pj_calla(0.75)
    show maruo neutral at pj_habla(0.10)
    with disolucion_lenta

    maruo "Los regalos."

    narrador "Cinco caras de sorpresa. Nunca las había visto tan iguales."

    show maruo neutral at pj_calla(0.10)
    show itsuki c2_orgullosa at pj_habla(0.90)
    with disolucion_lenta

    itsuki "¿Alguno se come?"

    show itsuki c2_orgullosa at pj_calla(0.90)
    show maruo neutral at pj_habla(0.10)
    with disolucion_lenta

    maruo "Uno."

    jump cap2_cumple_m16


################################################################################
##  MOV. 16 · LA OTRA MITAD
################################################################################

label cap2_cumple_m16:

    scene bg_departamento_cumple_noche
    with dissolve

    show ichika c2_neutral at pj_calla(0.30)
    show nino c2_neutral at pj_calla(0.45)
    show miku c2_neutral at pj_calla(0.60)
    show yotsuba c2_neutral at pj_calla(0.75)
    show itsuki c2_orgullosa at pj_calla(0.90)
    show maruo neutral at pj_calla(0.10)
    with dissolve

    narrador "Maruo puso las dos bolsas en la mesa. Sacó cinco paquetes y los dejó en fila, a la misma distancia."

    narrador "Estaban envueltos en papel gris. Cada uno llevaba una etiqueta con un nombre, escrita a máquina."

    show ichika c2_guino at pj_habla(0.30)
    with disolucion_lenta

    ichika "Qué alegría de papel. Parece que nos llegó la cuenta de la luz."

    show ichika c2_guino at pj_calla(0.30)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "El mío es el más grande. Solicito empezar yo."

    ## --- Itsuki: el pastel entero (beat de Yotsuba: «Uno para mí sola») ---

    show itsuki c2_neutral at pj_calla(0.90)
    show maruo neutral at pj_habla(0.10)
    with disolucion_lenta

    maruo "Ábrelo con cuidado. No se puede inclinar."

    call regalo_papa("itsuki") from _call_regalo_papa_itsuki

    narrador "Itsuki quitó el papel sin respirar. Era un pastel de fresa. Entero, redondo y con todas las fresas."

    call regalo_cerrar from _call_regalo_cerrar_papa_itsuki

    show maruo neutral at pj_calla(0.10)
    show itsuki c2_radiante at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Un pastel. Uno para mí sola."

    show itsuki c2_radiante at pj_calla(0.90)
    show maruo neutral at pj_habla(0.10)
    with disolucion_lenta

    maruo "En la pastelería me preguntaron para cuántas personas. Respondí que para ti."

    show maruo neutral at pj_calla(0.10)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Ichika, aléjate dos metros."

    show itsuki c2_neutral at pj_calla(0.90)
    show ichika c2_sonriendo at pj_habla(0.30)
    with disolucion_lenta

    ichika "¡Me caí en uno hace años! ¡Una sola vez!"

    show ichika c2_sonriendo at pj_calla(0.30)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Dos metros."

    call regalo_mitad("itsuki") from _call_regalo_mitad_itsuki

    if itsuki_visitada_cap2 and itsuki_rama_cap2 == "calida":

        narrador "Buscó algo con la mirada. Su caja de almuerzo la tenía yo, llena de comida de los seis puestos."

        call regalo_cerrar from _call_regalo_cerrar_mitad_itsuki

        show itsuki c2_sonrojada at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Un trozo de este pastel cabría muy bien en mi caja. Cuando me la devuelvas."

        mc "Te la devuelvo vacía. Eso prometí."

        itsuki "...Pues no tardes."

        show itsuki c2_sonrojada at pj_calla(0.90)
        with disolucion_lenta

    else:

        narrador "Fue corriendo por la caja de almuerzo que le regalé yo y la puso al lado del pastel."

        call regalo_cerrar from _call_regalo_cerrar_mitad_itsuki_1

        show itsuki c2_orgullosa at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Cabe un trozo exacto. Ni una miga más. Parece que los hicieron juntos."

        mc "Yo compré la caja en una tienda de la estación."

        show itsuki c2_orgullosa at pj_calla(0.90)
        with disolucion_lenta

    ## --- Nino: el cuchillo japonés ---

    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "¿Y este? Pesa."

    show nino c2_neutral at pj_calla(0.45)
    show maruo neutral at pj_habla(0.10)
    with disolucion_lenta

    maruo "Ese no lo sacudas."

    call regalo_papa("nino") from _call_regalo_papa_nino

    narrador "Dentro había una caja de madera. Nino levantó la tapa y se quedó sorprendida."

    narrador "Era un cuchillo japonés. De los buenos. El que llevaba un mes pidiendo."

    call regalo_cerrar from _call_regalo_cerrar_papa_nino

    show maruo neutral at pj_calla(0.10)
    show yotsuba c2_sonrojada at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡Es el de la tienda! ¡Fuimos las cuatro a verlo! ¡Costaba más que nuestro sofá!"

    show yotsuba c2_sonrojada at pj_calla(0.75)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Por eso te compramos el delantal."

    show miku c2_neutral at pj_calla(0.60)
    show nino c2_sonrojada at pj_habla(0.45)
    with disolucion_lenta

    nino "...El delantal me gusta mucho de todas maneras."

    narrador "Lo sostuvo en la mano. Encajaba tan bien que volvió a mirarlo."

    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "¿Por qué no me queda grande? Todos me quedan grandes."

    show nino c2_neutral at pj_calla(0.45)
    show maruo neutral at pj_habla(0.10)
    with disolucion_lenta

    maruo "El mango está hecho a tu medida. Le llevé un guante al artesano."

    show maruo neutral at pj_calla(0.10)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "¿Un guante mío?"

    show nino c2_neutral at pj_calla(0.45)
    show maruo neutral at pj_habla(0.10)
    with disolucion_lenta

    maruo "De Ichika. Es la misma mano."

    show maruo neutral at pj_calla(0.10)
    show ichika c2_guino at pj_habla(0.30)
    with disolucion_lenta

    ichika "¡Así que no lo perdí! ¡Llevo tres semanas buscándolo!"

    call regalo_mitad("nino") from _call_regalo_mitad_nino

    narrador "Nino dejó el cuchillo en la mesa, justo al lado de la piedra de afilar que le regalé yo."

    call regalo_cerrar from _call_regalo_cerrar_mitad_nino

    hide maruo
    show ichika c2_guino at pj_calla(0.30)
    show raiha preocupada at pj_habla(0.10)
    with dissolve

    ## Cobra «Entonces va a tener dos cuchillos que cortan» (víspera, Mov. 2).

    raiha "Hermanito. Con esa piedra, Nino va a tener dos cuchillos que cortan."

    mc "Ya te lo avisé anoche."

    raiha "Da más miedo ahora que los veo."

    ## --- Miku: el libro de los estandartes ---

    hide raiha
    show maruo neutral at pj_habla(0.10)
    with dissolve

    narrador "Miku ya tenía el suyo en las piernas. Tocó el paquete con los dedos, de una esquina a la otra."

    show maruo neutral at pj_calla(0.10)
    show miku c2_sonriendo at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Es un libro. Es grande."

    call regalo_papa("miku") from _call_regalo_papa_miku

    narrador "Era el de los estandartes del Sengoku. Hacían falta las dos manos para abrirlo."

    call regalo_mitad("miku") from _call_regalo_mitad_miku

    narrador "Sacó la lupa que le regalé y la puso sobre la primera página. Se olvidó de todos nosotros."

    call regalo_cerrar from _call_regalo_cerrar_mitad_miku

    show miku c2_sonriendo at pj_calla(0.60)
    show maruo neutral at pj_habla(0.10)
    with disolucion_lenta

    maruo "Tengo una pregunta sobre la página 212."

    narrador "Miku levantó la cabeza muy despacio."

    show maruo neutral at pj_calla(0.10)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "¿Lo leíste?"

    show miku c2_neutral at pj_calla(0.60)
    show maruo neutral at pj_habla(0.10)
    with disolucion_lenta

    maruo "Por las noches, cuando hacía de guardia. Completo."

    maruo "Los mensajeros de Takeda llevaban un ciempiés en el estandarte. No entiendo por qué un ciempiés."

    show maruo neutral at pj_calla(0.10)
    show miku c2_radiante at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Porque un ciempiés solo camina hacia delante. Nunca retrocede."

    show miku c2_radiante at pj_calla(0.60)
    show maruo bajo at pj_habla(0.10)
    with disolucion_lenta

    maruo "...Ya veo. Tiene sentido."

    show maruo bajo at pj_calla(0.10)
    show miku c2_radiante at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Hay más. En la 215 hay una rana."

    show miku c2_radiante at pj_calla(0.60)
    show maruo bajo at pj_habla(0.10)
    with disolucion_lenta

    maruo "La rana tampoco la entendí."

    narrador "Estuvieron así un buen rato, con la cabeza metida en el mismo libro. Nadie los interrumpió."

    mc_pensamiento "Él no sabía cómo hablar con Miku. Así que se leyó 400 páginas para tener algo que preguntarle."

    ## --- «Recibido»: cómo lo supo ---

    show maruo bajo at pj_calla(0.10)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "Un momento. El pastel, el cuchillo, el libro. ¿Cómo sabías lo que queríamos?"

    show nino c2_neutral at pj_calla(0.45)
    show maruo neutral at pj_habla(0.10)
    with disolucion_lenta

    maruo "Recibí la lista."

    show maruo neutral at pj_calla(0.10)
    show yotsuba c2_neutral at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¿¡La mía!? ¡Te la mandé hace un mes! ¡Y solo me contestaste «Recibido»!"

    show yotsuba c2_neutral at pj_calla(0.75)
    show maruo neutral at pj_habla(0.10)
    with disolucion_lenta

    maruo "La había recibido."

    narrador "Mi padre se tapó la cara con la mano. Le temblaban los hombros de la risa."

    ## --- Ichika: el reposo hasta el mediodía ---

    show maruo neutral at pj_calla(0.10)
    show ichika c2_sonriendo at pj_habla(0.30)
    with disolucion_lenta

    ichika "Entonces el mío no se puede comprar. Yo pedí dormir."

    call regalo_papa("ichika") from _call_regalo_papa_ichika

    narrador "El suyo era solo un sobre. Dentro había una hoja con el membrete del hospital y un sello rojo."

    call regalo_cerrar from _call_regalo_cerrar_papa_ichika

    show ichika c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    ichika "«La paciente Ichika Nakano debe guardar reposo absoluto hasta el mediodía.»"

    ichika "«Válido una vez al mes. Firmado: doctor Nakano.»"

    show ichika c2_neutral at pj_calla(0.30)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "¿Eso es legal?"

    show itsuki c2_neutral at pj_calla(0.90)
    show maruo neutral at pj_habla(0.10)
    with disolucion_lenta

    maruo "Es una receta."

    show maruo neutral at pj_calla(0.10)
    show ichika c2_radiante at pj_habla(0.30)
    with disolucion_lenta

    ichika "¡Me recetaron dormir! ¡Voy a enmarcarla!"

    narrador "Se rieron todas. Maruo esperó a que terminaran."

    show ichika c2_radiante at pj_calla(0.30)
    show maruo bajo at pj_habla(0.10)
    with disolucion_lenta

    maruo "No es una broma. Cuando vuelvo del hospital, la luz de tu cuarto sigue encendida."

    narrador "Ichika seguía sonriendo, pero se le había olvidado para qué."

    show maruo bajo at pj_calla(0.10)
    show ichika c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    ichika "...¿Tanto se me nota?"

    show ichika c2_neutral at pj_calla(0.30)
    show maruo bajo at pj_habla(0.10)
    with disolucion_lenta

    maruo "Soy médico. Y soy tu padre. Debí darme cuenta antes."

    if ichika_beat_cap2 == "fria":

        narrador "Nino le quitó de las manos los vasos que llevaba. Ichika no se resistió."

        show maruo bajo at pj_calla(0.10)
        show nino c2_neutral at pj_habla(0.45)
        with disolucion_lenta

        nino "Ya oíste al médico."

        show nino c2_neutral at pj_calla(0.45)
        show ichika c2_sonrojada at pj_habla(0.30)
        with disolucion_lenta

        ichika "Empiezo mañana. Te lo prometo. Mañana."

    else:

        narrador "Ichika dobló la hoja por la mitad y se la guardó pegada al pecho."

        show maruo bajo at pj_calla(0.10)
        show ichika c2_sonrojada at pj_habla(0.30)
        with disolucion_lenta

        ichika "...Gracias, papá."

    ## Cobra «Habría comprado el liso» (Mov. 5).

    call regalo_mitad("ichika") from _call_regalo_mitad_ichika

    narrador "Después, para que no la viéramos así, se puso el antifaz. Los dos ojos pintados apuntaron a Maruo."

    call regalo_cerrar from _call_regalo_cerrar_mitad_ichika

    show ichika c2_guino at pj_habla(0.30)
    with disolucion_lenta

    ichika "¿Te gusta? Había otro liso. Apostamos a que tú habrías comprado ese."

    narrador "Maruo miró los ojos pintados. Los ojos pintados lo miraron a él. Duró bastante."

    show ichika c2_guino at pj_calla(0.30)
    show maruo neutral at pj_habla(0.10)
    with disolucion_lenta

    maruo "...Habría comprado el liso."

    narrador "Las cinco se echaron a reír. Esta vez, Maruo no esperó a que terminaran: tosió para disimular."

    ## --- Yotsuba: «Cuatro nombres. Yo tengo cinco hijas.» ---

    play music yotsuba fadeout 2.0 fadein 2.0

    narrador "Quedaba el más pequeño. Yotsuba había aplaudido con los otros cuatro, pero por ese no preguntó."

    maruo "En tu lista había cuatro nombres."

    show maruo neutral at pj_calla(0.10)
    show yotsuba c2_neutral at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡Sí! ¡Ichika, Nino, Miku e Itsuki!"

    show yotsuba c2_neutral at pj_calla(0.75)
    show maruo bajo at pj_habla(0.10)
    with disolucion_lenta

    maruo "Yo tengo cinco hijas."

    narrador "A Yotsuba se le quedaron las manos juntas, a mitad de un aplauso."

    if yotsuba_beat_cap2 == "calida":

        show maruo bajo at pj_calla(0.10)
        show nino c2_neutral at pj_habla(0.45)
        with disolucion_lenta

        nino "Nosotras también tardamos en verlo. Ya lo arreglamos."

        show nino c2_neutral at pj_calla(0.45)
        show miku c2_sonriendo at pj_habla(0.60)
        with disolucion_lenta

        miku_c2 "Ahora tiene su renglón. Y el año que viene contamos nosotras."

        show miku c2_sonriendo at pj_calla(0.60)
        show yotsuba c2_sonrojada at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "Es que... cuando te la mandé, todavía no me había apuntado."

        show yotsuba c2_sonrojada at pj_calla(0.75)
        with disolucion_lenta

    else:

        show maruo bajo at pj_calla(0.10)
        show nino c2_neutral at pj_habla(0.45)
        with disolucion_lenta

        nino "¿Cómo que cuatro? Yotsuba, ¿no te pusiste en tu propia lista?"

        show nino c2_neutral at pj_calla(0.45)
        show yotsuba c2_sonrojada at pj_habla(0.75)
        with disolucion_lenta

        yotsuba "¡Es que yo voy en el calendario! ¡Yo solo cuento los días!"

        show yotsuba c2_sonrojada at pj_calla(0.75)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Dividimos los gastos entre cuatro. Y ninguna de nosotras lo notó."

        if yotsuba_beat_cap2 == "tibia":

            mc_pensamiento "Yo sí lo noté. Le pregunté una vez, me contestó lo mismo y no insistí."

        else:

            mc_pensamiento "Yo sí lo noté. Hace un mes. Y me callé."

        show itsuki c2_neutral at pj_calla(0.90)
        with disolucion_lenta

    show maruo bajo at pj_habla(0.10)
    with disolucion_lenta

    maruo "Llevo un mes pensando qué habrías escrito tú. No lo sé. Debería saberlo."

    show maruo bajo at pj_calla(0.10)
    show yotsuba c2_neutral at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡No pasa nada! ¡Yo tampoco lo sé!"

    call regalo_papa("yotsuba") from _call_regalo_papa_yotsuba

    narrador "Maruo se lo puso en la palma de la mano. Dentro había una llave."

    call regalo_cerrar from _call_regalo_cerrar_papa_yotsuba

    yotsuba "¿Qué abre?"

    show yotsuba c2_neutral at pj_calla(0.75)
    show maruo bajo at pj_habla(0.10)
    with disolucion_lenta

    maruo "Una bicicleta. Está abajo, en la entrada. Es verde."

    show maruo bajo at pj_calla(0.10)
    show yotsuba c2_sonriendo at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "¡Así puedo llevar a Itsuki a clase! ¡Y a Miku! ¡Y las bolsas de Nino!"

    show yotsuba c2_sonriendo at pj_calla(0.75)
    show maruo neutral at pj_habla(0.10)
    with disolucion_lenta

    maruo "No puedes. Tiene un solo asiento."

    narrador "Yotsuba se quedó mirando la llave."

    show maruo bajo at pj_habla(0.10)
    with disolucion_lenta

    maruo "Es solo para ti."

    call regalo_mitad("yotsuba") from _call_regalo_mitad_yotsuba

    narrador "Enganchó la llave en el llavero del tiburón ballena. Ya tenía su primera llave."

    call regalo_cerrar from _call_regalo_cerrar_mitad_yotsuba

    ## --- El abrazo de las cinco ---

    show maruo bajo at pj_calla(0.10)
    show yotsuba c2_sonrojada at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "...Gracias, papá."

    narrador "Dio un paso hacia él y se frenó, igual que en la puerta. No sabía si podía."

    narrador "Las otras cuatro estaban igual. Cada una había dado un paso. Ninguna daba el segundo."

    show yotsuba c2_sonrojada at pj_calla(0.75)
    show ichika c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    ichika "¿Quién va primero?"

    show ichika c2_neutral at pj_calla(0.30)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Propongo que no vaya nadie primero."

    show itsuki c2_neutral at pj_calla(0.90)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "A la vez. Como con el piedra, papel o tijera."

    show miku c2_neutral at pj_calla(0.60)
    show nino c2_sonrojada at pj_habla(0.45)
    with disolucion_lenta

    nino "Ay, qué pesadas. ¡Ya!"

    ## --- CG [NUEVO], PROVISIONAL · cg_maruo_abrazo (candidato, fuera de la lista: se decide en A33): hasta «Se me resbaló el dedo» ---

    ## De noche, en la sala decorada. Las cinco abrazan a Maruo a la vez: lo rodean, apretadas, con los ojos cerrados o

    ## riéndose, ninguna más delante que otra. Ichika, apoyada en su hombro; Nino, con la frente contra la corbata y la cara

    ## roja; Miku, agarrada a la manga; Yotsuba e Itsuki, a los lados. Él, en medio, muy recto y mirando hacia abajo, con los

    ## dos brazos en el aire, sin saber dónde ponerlos. Ropa de calle. Sin el protagonista. Mientras no exista, va con sprites.

    play music hogar fadeout 1.5 fadein 1.5 volume 0.6

    scene bg_departamento_cumple_noche
    with dissolve

    show ichika c2_sonriendo at pj_calla(0.08)
    show nino c2_sonrojada at pj_calla(0.24)
    show miku c2_sonriendo at pj_calla(0.40)
    show maruo bajo at pj_calla(0.57)
    show yotsuba c2_radiante at pj_calla(0.74)
    show itsuki c2_sonrojada at pj_calla(0.91)
    with dissolve

    narrador "Chocaron contra él las cinco a la vez. Maruo dio un paso atrás para no caerse."

    narrador "Se quedó tieso, con los dos brazos en el aire. Me miró a mí. Miró a mi padre."

    isanari "Ahora se bajan los brazos, Maruo."

    narrador "Los bajó muy despacio. Eran dos brazos para cinco hijas. No sabía por dónde empezar."

    show ichika c2_sonriendo at pj_habla(0.08)
    with disolucion_lenta

    ichika "Cabemos todas. Tú solo no te muevas."

    show ichika c2_sonriendo at pj_calla(0.08)
    show miku c2_sonriendo at pj_habla(0.40)
    with disolucion_lenta

    miku_c2 "Está temblando."

    show miku c2_sonriendo at pj_calla(0.40)
    show maruo bajo at pj_habla(0.57)
    with disolucion_lenta

    maruo "No estoy temblando."

    show maruo bajo at pj_calla(0.57)
    show nino c2_sonrojada at pj_habla(0.24)
    with disolucion_lenta

    nino "No hables. Lo vas a estropear."

    show nino c2_sonrojada at pj_calla(0.24)
    show itsuki c2_sonrojada at pj_habla(0.91)
    with disolucion_lenta

    itsuki "Huele a hospital."

    show itsuki c2_sonrojada at pj_calla(0.91)
    show yotsuba c2_radiante at pj_habla(0.74)
    with disolucion_lenta

    yotsuba "¡Y a hamburguesa!"

    show yotsuba c2_radiante at pj_calla(0.74)
    show nino c2_sonrojada at pj_habla(0.24)
    with disolucion_lenta

    nino "...A la mía."

    show nino c2_sonrojada at pj_calla(0.24)
    show maruo bajo at pj_habla(0.57)
    with disolucion_lenta

    maruo "¿Cuánto dura esto?"

    show maruo bajo at pj_calla(0.57)
    show ichika c2_guino at pj_habla(0.08)
    with disolucion_lenta

    ichika "Depende. ¿Mañana a qué hora entras a trabajar?"

    show ichika c2_guino at pj_calla(0.08)
    show maruo bajo at pj_habla(0.57)
    with disolucion_lenta

    maruo "A las 8."

    show maruo bajo at pj_calla(0.57)
    show ichika c2_guino at pj_habla(0.08)
    with disolucion_lenta

    ichika "Entonces hasta las 8."

    narrador "Nadie lo soltó. Él tampoco pidió que lo soltaran."

    show ichika c2_guino at pj_calla(0.08)
    show maruo bajo at pj_habla(0.57)
    with disolucion_lenta

    maruo "Yotsuba. Lo de la lista. Si se te ocurre qué querías, dímelo."

    narrador "No le dio tiempo a contestar. Contestaron las cinco."

    quintillizas "Que vinieras."

    narrador "Sonó una sola voz. Maruo bajó la cabeza, y desde donde yo estaba ya no se le veía la cara."

    maruo "...Feliz cumpleaños."

    narrador "Eran las mismas dos palabras de antes, en la puerta. Esta vez le costó mucho más terminarlas."

    play sound audio.sfx_camara volume 1.5

    narrador "Clic."

    isanari "Perdón. Se me resbaló el dedo."

    ## --- Fin del tramo · cg_maruo_abrazo ---

    ## --- La otra mitad: los diez regalos juntos ---

    scene bg_departamento_cumple_noche
    with dissolve

    play music cumpleanos fadeout 1.5 fadein 1.5

    call regalo_diez from _call_regalo_diez

    narrador "En la mesa quedaron los diez regalos, por parejas. Nadie los había ordenado así a propósito."

    mc_pensamiento "La caja y el pastel. La piedra y el cuchillo. La lupa y el libro."

    mc_pensamiento "El antifaz y la receta. El llavero y la llave."

    mc_pensamiento "Yo compré lo que podía pagar. Él trajo la otra mitad."

    call regalo_cerrar from _call_regalo_cerrar_diez

    show isanari sonriendo at pj_habla(0.25)
    show maruo neutral at pj_calla(0.75)
    with dissolve

    isanari "Oigan, ustedes dos. ¿Se pusieron de acuerdo?"

    show isanari sonriendo at pj_calla(0.25)
    show maruo neutral at pj_habla(0.75)
    with disolucion_lenta

    maruo "No."

    mc "No."

    narrador "Lo contestamos a la vez. Maruo me miró un momento."

    maruo "La piedra es de grano fino. Es buena elección."

    mc "Gracias, señor."

    mc_pensamiento "Viniendo de él, era un discurso."

    ## --- El pastel se reparte ---

    scene bg_departamento_cumple_noche
    with dissolve

    show ichika c2_sonriendo at pj_calla(0.30)
    show nino c2_neutral at pj_calla(0.45)
    show miku c2_sonriendo at pj_calla(0.60)
    show yotsuba c2_radiante at pj_calla(0.75)
    show itsuki c2_neutral at pj_calla(0.90)
    show raiha hablando at pj_calla(0.10)
    with dissolve

    show raiha hablando at pj_habla(0.10)
    with disolucion_lenta

    raiha "¿Y ahora qué hacemos con el pastel?"

    narrador "Itsuki lo protegió con los dos brazos. Llevaba un mes esperando ese regalo: uno para ella sola."

    narrador "Miró las fresas. Después nos miró a nosotros, uno por uno."

    show raiha hablando at pj_calla(0.10)
    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "...Nino. ¿Ese cuchillo corta bien?"

    show itsuki c2_neutral at pj_calla(0.90)
    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "Ahora lo vemos. ¿En cuántos trozos?"

    show nino c2_neutral at pj_calla(0.45)
    show itsuki c2_sonrojada at pj_habla(0.90)
    with disolucion_lenta

    itsuki "En nueve."

    show itsuki c2_sonrojada at pj_calla(0.90)
    show nino c2_sonriendo at pj_habla(0.45)
    with disolucion_lenta

    nino "¿Estás segura?"

    show nino c2_sonriendo at pj_calla(0.45)
    show itsuki c2_orgullosa at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Estoy segura. Pero no me lo preguntes otra vez."

    narrador "Éramos nueve. Nino cortó nueve trozos iguales y el cuchillo no hizo ni un ruido."

    narrador "Itsuki eligió el más grande. Nadie le recordó que los nueve eran iguales."

    ## Hacia la foto de Rena (tres beats cálidos) o, en lo demás, hacia la pregunta de Maruo.

    if yotsuba_beat_cap2 == "calida" and ichika_beat_cap2 == "calida" and miku_beat_cap2 == "calida":

        narrador "Mi padre dejó su plato en la mesa y se acercó a Maruo. Ya no se estaba riendo."

        isanari "Maruo. Ya es «después»."

        jump cap2_cumple_m17

    else:

        narrador "Mientras comíamos, vi a Maruo apartarse del grupo. Se quedó solo, junto a la ventana, con su plato."

        jump cap2_cumple_m18


################################################################################
##  MOV. 17 · LA FOTO DE RENA
################################################################################

label cap2_cumple_m17:

    ## Solo con los tres beats cálidos. La lleva Isanari; Maruo es quien tiene lo que falta por contar.

    ## Música: tregua (hasta la lupa) → main_theme_2 (desde que Miku ve la sonrisa). Sin silencios.

    scene bg_departamento_cumple_noche
    with dissolve

    play music tregua fadeout 2.5 fadein 2.5 volume 0.6

    narrador "Maruo esperó a que se acabara el pastel. Después se puso de pie y se abrochó la chaqueta."

    show ichika c2_sonriendo at pj_calla(0.30)
    show nino c2_neutral at pj_calla(0.45)
    show miku c2_neutral at pj_calla(0.60)
    show yotsuba c2_neutral at pj_calla(0.75)
    show itsuki c2_neutral at pj_calla(0.90)
    show maruo neutral at pj_calla(0.10)
    with dissolve

    show maruo neutral at pj_habla(0.10)
    with disolucion_lenta

    maruo "Siéntense, por favor. Falta una cosa."

    show maruo neutral at pj_calla(0.10)
    with disolucion_lenta

    narrador "No lo pidió como una orden. Las cinco se sentaron en el suelo, muy juntas."

    ## Cobra lo que Isanari tapó con el trapo (víspera, Mov. 5).

    narrador "Mi padre sacó de la maleta algo plano, envuelto en un trapo limpio. Lo reconocí."

    mc_pensamiento "Anoche se estaba secando en su mesa. «Es de hace muchos años», me contestó. Y no hizo ninguna broma."

    narrador "Le hice una seña a Raiha. Aquello era de ellos. Nos levantamos para irnos a la cocina."

    show nino c2_neutral at pj_habla(0.45)
    with disolucion_lenta

    nino "¿Adónde van ustedes dos?"

    mc "A darles un momento."

    show nino c2_neutral at pj_calla(0.45)
    show miku c2_neutral at pj_habla(0.60)
    with disolucion_lenta

    miku_c2 "Siéntate. Nos tapas la luz."

    narrador "Raiha se metió entre Yotsuba e Itsuki. Yo me senté detrás. Nadie volvió a hablar del tema."

    show miku c2_neutral at pj_calla(0.60)
    show maruo bajo at pj_habla(0.10)
    with disolucion_lenta

    maruo "Tengo una foto que nunca les he enseñado. Se estropeó hace tiempo, por la humedad."

    maruo "Le pedí a Isanari que la arreglara. Debí hacerlo antes."

    hide maruo
    show isanari neutral at pj_habla(0.10)
    with dissolve

    isanari "Me llevó tres semanas. El agua se había comido media ventana y una esquina del suelo."

    isanari "Pero a ellas no las tocó."

    play sound audio.sfx_hoja volume 0.8

    narrador "Le dio la foto a Yotsuba, que estaba en el medio. Y Yotsuba quitó el trapo."

    ## --- CG · cg_madre_foto (A25, hecho). Fijo: dura hasta que se levantan ---

    scene cg_madre_foto
    with disolucion_lenta

    narrador "Una sala de tatami, vieja y pequeña. Cinco niñas arrodilladas en fila, con las manos en las piernas."

    narrador "El mismo vestido blanco. El mismo lazo lila. El mismo pelo, larguísimo."

    narrador "Detrás había una mujer de pelo rojo oscuro, con la camisa blanca abotonada hasta el cuello."

    narrador "Durante un rato solo se oyó el refrigerador."

    nino "...Mamá."

    mc_pensamiento "Yo ya la había visto esta noche. Más joven, en un aula, entre dos chicos de uniforme."

    narrador "Busqué a Maruo. Tenía la mano puesta encima del bolsillo de la chaqueta."

    yotsuba "Es la sala de antes. ¡Miren la ventana! ¡Está la carpa de tela!"

    yotsuba "Mamá la colgaba una vez al año. Esta foto es de un 5 de mayo."

    itsuki "La pared está igual. Se le caía la pintura a trozos, y ella ponía libros delante."

    ## --- Nadie sabe quién es quién ---

    raiha "¿Y cuál es Nino?"

    nino "Esta."

    ichika "Esa soy yo."

    miku_c2 "Yo creía que esa era yo."

    yotsuba "¡Yo soy una de las que se ríen! ¡Seguro! ¡Una de las dos!"

    itsuki "No lo sabemos, Raiha. Ni nosotras nos distinguimos."

    maruo "Ella sí. Las llamaba desde la cocina, sin mirarlas, y nunca se equivocaba."

    ichika "Señor Uesugi, ¿usted también la conocía?"

    isanari "Fue nuestra profesora. De él y mía. Y la única persona que me dio miedo en todo el instituto."

    narrador "Se oyó una risa pequeña. Se apagó enseguida."

    ## --- De dónde les viene lo que hacen. Sin los pudines y sin la receta ---

    miku_c2 "Cuéntenos algo de ella. Algo que no sepamos."

    isanari "Me llamaba todos los años después del 5 de mayo. Me contaba todo, minuto a minuto."

    isanari "Cobraba poco y ustedes eran cinco. No podía comprarles nada. Así que les daba un trabajo."

    yotsuba "¡El mío era el número! ¡Me dejaba decir cuántos días faltaban! ¡Todas las mañanas!"

    nino "Yo me subía a un banquito para vigilar la sartén. Solo vigilar. No me dejaba tocarla."

    miku_c2 "Yo ayudaba con el pastel. Lo quemaba todos los años."

    ichika "¿Tú o ella?"

    miku_c2 "Ella. Siempre ponía el horno muy fuerte. Tenía prisa por que lo probáramos."

    itsuki "La noche antes contaba las monedas en una libreta. Yo escribía el total."

    itsuki "Ella me decía: «Si lo apuntas, no se pierde.»"

    narrador "Faltaba Ichika. Tardó un poco más que las otras."

    ichika "Yo no tenía trabajo. Le pregunté cuál era el mío, y me contestó que descansar con ella."

    ichika "Ese día no iba a trabajar. Era el único del año. Su regalo era ese. El día entero."

    mc_pensamiento "El número. El banquito. El horno a 230. La libreta. Media hora sin hacer nada."

    mc_pensamiento "Llevaba dos meses viendo a esa mujer todos los días, repartida entre cinco. Y no lo sabía."

    ## --- El plan: hacerla sonreír ---

    nino "Está muy seria. Siempre salía seria en las fotos."

    isanari "En las de clase también. Sabía sonreír. Lo que no sabía era hacerlo cuando se lo pedían."

    yotsuba "Por eso ese año hicimos un plan. ¿Se acuerdan?"

    itsuki "No teníamos dinero para un regalo. Así que íbamos a regalarle una foto en la que sonriera."

    ichika "Cada una a su manera. Dos se reían a gritos. Otra ponía esa cara tan dulce."

    miku_c2 "Otra torcía la cabeza. Y la última enseñaba todos los dientes."

    yotsuba "¡Ensayamos una semana! ¡A escondidas!"

    narrador "Nino pasó el dedo por encima de la foto, sin llegar a tocarla. Señaló la boca de su madre."

    nino "Y no funcionó."

    itsuki "No. No funcionó."

    mc_pensamiento "Hablaban de un plan de cuando eran pequeñas. Todavía les dolía igual."

    ## --- Quién tomó la foto ---

    narrador "Mi padre no miraba la foto. Miraba a Maruo."

    isanari "Esa foto tenía que haberla hecho yo. Ella me lo pidió. Pero ese mes nació Raiha y no pude ir."

    raiha "¿Por mi culpa?"

    isanari "Gracias a ti. Como no pude ir, le presté mi cámara a otro. Cuéntaselo, Maruo."

    narrador "Maruo tardó tanto que pensé que no iba a contestar."

    maruo "La tomé yo."

    miku_c2 "Había un señor. Muy alto, con un maletín. Yo me acuerdo del maletín."

    maruo "Yo era su médico. Ese día iba a llevarle unos resultados. Le llevé también la cámara."

    narrador "Nadie preguntó qué resultados eran. Ya lo sabían todos."

    maruo "Me pidió que la tomara yo. No había hecho una foto en mi vida. Apreté demasiado pronto."

    maruo "Siempre he creído que la estropeé."

    isanari "Llevo media vida mirando caras en fotos. Y tres semanas mirando esta. No la estropeaste."

    isanari "Miku. ¿Tienes ahí esa lupa?"

    ## --- La lupa ---

    narrador "Miku la sacó del bolsillo. Se inclinó sobre la foto y acercó el cristal a la cara de su madre."

    narrador "Se quedó así muchísimo rato."

    miku_c2 "Las puntas de la boca."

    nino "¿Qué les pasa?"

    play music main_theme_2 fadeout 2.5 fadein 2.5 

    miku_c2 "Están subiendo."

    narrador "La lupa fue pasando de mano en mano. Nino. Ichika. Itsuki. Yotsuba. Ninguna quería soltarla."

    isanari "No estaba seria. Estaba empezando a sonreír. Maruo tomó la foto medio segundo antes."

    ichika "Medio segundo..."

    yotsuba "¿Y después? ¿Qué pasó después del clic?"

    narrador "Se giraron las cinco hacia Maruo."

    mc_pensamiento "En la foto, las cinco miran a la cámara. Su madre estaba detrás de ellas."

    mc_pensamiento "No la vieron. El único que la tenía de frente era él."

    maruo "Se rió."

    narrador "Lo contó en voz muy baja. Igual se oyó en toda la casa."

    maruo "Se tapó la boca con la mano, para que no la oyeran. Se reía tanto que le temblaban los hombros."

    maruo "Después ustedes se dieron la vuelta, y ella ya estaba seria otra vez."

    itsuki "...Nos preguntó por qué habíamos hecho tanto ruido."

    maruo "Sí. Y cuando salieron a jugar, volvió a reírse. Tuvo que sentarse."

    narrador "Nino ya no intentaba esconderlo. Se le caían las lágrimas y las dejaba caer."

    nino "¿Y por qué no nos lo contaste nunca?"

    maruo "No sabía que ustedes no lo sabían."

    maruo "Nunca les pregunté por ese día. Ni por ningún otro. Creí que hablar de ella les haría daño."

    ichika "Nosotras creíamos que te lo hacía a ti."

    narrador "Se quedaron mirándose los seis. Nadie sabía por dónde empezar a pedir perdón."

    miku_c2 "Entonces funcionó."

    yotsuba "¡Funcionó! ¡El plan funcionó!"

    ichika "Claro que funcionó. El plan era mío."

    itsuki "Era mío. Está apuntado."

    narrador "Se reían y lloraban a la vez, las cinco igual. Por un momento volvieron a ser las de la foto."

    narrador "Maruo las miraba de pie, con las manos a la espalda. Él estaba detrás. Como ella."

    nino "Papá. ¿Cómo era? Cuando se reía."

    narrador "Maruo se agachó hasta quedar a la altura de las cinco. Le crujió una rodilla."

    maruo "Hace un rato, con lo del antifaz, ustedes se rieron las cinco a la vez."

    maruo "Así. Ella se reía así."

    narrador "Nadie pudo contestarle."

    ## --- Fin del CG · cg_madre_foto ---

    ## --- La foto se queda en la mesa ---

    scene bg_departamento_cumple_noche
    with disolucion_lenta

    narrador "Pusieron la foto en el mueble de la sala, donde se viera desde cualquier sitio."

    show ichika c2_sonrojada at pj_calla(0.30)
    show nino c2_sonrojada at pj_calla(0.45)
    show miku c2_sonriendo at pj_calla(0.60)
    show yotsuba c2_sonrojada at pj_calla(0.75)
    show itsuki c2_sonrojada at pj_calla(0.90)
    with dissolve

    narrador "Raiha volvió a mi lado sin hacer ruido y me agarró la mano."

    show raiha preocupada at pj_habla(0.10)
    with dissolve

    raiha "Hermanito. ¿Mamá también se reía así?"

    narrador "No supe qué contestarle. Miré a mi padre. Él tampoco tenía ninguna broma preparada."

    hide raiha
    show isanari neutral at pj_habla(0.10)
    with dissolve

    isanari "Luego te lo cuento. En casa."

    ## Lo recoge el Mov. 20.

    narrador "Se sonó la nariz con el trapo limpio y volvió a su cámara."

    show isanari neutral at pj_calla(0.10)
    show yotsuba c2_sonriendo at pj_habla(0.75)
    with disolucion_lenta

    yotsuba "Hoy toca otra foto. Esta vez sonreímos todas."

    show yotsuba c2_sonriendo at pj_calla(0.75)
    show nino c2_sonriendo at pj_habla(0.45)
    with disolucion_lenta

    nino "Y que nadie la tome antes de tiempo."

    narrador "Miré alrededor para ver si Maruo la había oído. Ya no estaba en el círculo."

    narrador "Estaba solo, junto a la ventana, de espaldas a nosotros. Otra vez se había apartado."

    jump cap2_cumple_m18


################################################################################
##  MOV. 18 · LA PREGUNTA DE MARUO
################################################################################

label cap2_cumple_m18:

    ## La única decisión de G13. Sin puntos. Cobra mc_motivo (prólogo) y guarda maruo_respuesta_cap2 para el Cap. 3.

    ## Entra por dos caminos: el Mov. 17 (tres beats cálidos) o el Mov. 16 (lo demás).

    scene bg_departamento_cumple_noche
    with dissolve

    play music contrato fadeout 2.5 fadein 2.5 volume 0.5

    narrador "Me acerqué a la ventana. Maruo tenía el plato vacío en la mano."

    show maruo neutral at pj_habla(0.5)
    with dissolve

    mc "¿Le llevo el plato, señor?"

    maruo "No. Hoy eres un invitado. Los invitados no recogen los platos."

    ## --- CG [NUEVO], PROVISIONAL · cg_maruo_pregunta (candidato, A33): hasta «Te estoy informando de la hora» ---

    ## De noche, junto al ventanal de la sala. Maruo de espaldas, a contraluz, muy recto, con un plato en la mano. En el

    ## cristal se ven las luces de la ciudad y, encima, el reflejo de la fiesta: cinco siluetas de colores y los globos,

    ## desenfocados, y la cara de él, seria, mirándolas. Sin el protagonista. Mientras no exista, la escena va con sprites.

    mc_pensamiento "Creí que estaba mirando la ciudad. Después vi el cristal. Era de noche, y se reflejaba toda la sala."

    narrador "Las estaba mirando a ellas."

    if yotsuba_beat_cap2 == "calida" and ichika_beat_cap2 == "calida" and miku_beat_cap2 == "calida":

        narrador "En el reflejo, las cinco seguían sentadas delante del mueble. Hablando de la foto."

    else:

        narrador "En el reflejo, Nino probaba el cuchillo con una servilleta. Itsuki buscaba migas. Miku leía de pie."

        narrador "Yotsuba hacía sonar su llave. Ichika le enseñaba a Raiha la receta, para darle envidia."

    maruo "Desde aquí se las ve a las cinco."

    if clima_cap2 == "amigo":

        ## Cobra «es el único desde donde se las ve a las cinco a la vez» (Mov. 2, el banquito).

        mc_pensamiento "Eso mismo pensé yo esta tarde, sentado en el banquito."

    show maruo bajo at pj_habla(0.5)
    with disolucion_lenta

    maruo "Entre semana, cuando llego, ya están dormidas."

    mc "No se pierde nada. A esa hora gritan menos."

    narrador "Era un chiste. Maruo lo pensó como si fuera un dato."

    show maruo neutral at pj_habla(0.5)
    with disolucion_lenta

    maruo "Antes de venir revisé tu contrato."

    mc "¿Hice algo mal?"

    maruo "El 5 de mayo está en blanco. No hay horario ni tarifa. No estabas obligado a venir."

    ## Cobra el cajón del contrato (víspera, Mov. 5).

    mc "Lo sé. Yo también lo revisé. Anoche."

    narrador "Nos quedamos callados los dos. Me pareció que a él también le daba un poco de vergüenza."

    ## --- mc_motivo: por qué aceptó el trabajo. Maruo le quita ese motivo ---

    maruo "Tu padre me contó por qué aceptaste este trabajo."

    if mc_motivo == "raiha":

        maruo "Fue por tu hermana. Me pareció un buen motivo."

        maruo "Pero hoy ella tenía su propia invitación. Podía venir sin ti."

    elif mc_motivo == "no_rendirse":

        maruo "Fue porque nunca dejas un problema a medias. Me pareció un buen motivo."

        maruo "Pero mis hijas ya aprobaron. Hoy no había ningún problema que resolver."

    else:

        maruo "Fue por el dinero. Me pareció un motivo honesto."

        maruo "Pero hoy no te pago."

    narrador "Seguía de espaldas. Me miró a través del cristal."

    show maruo bajo at pj_habla(0.5)
    with disolucion_lenta

    maruo "Entonces, ¿por qué viniste?"

    ## La pregunta del capítulo (apertura, el tren), dada la vuelta.

    mc_pensamiento "Hace dos meses, en el tren del acuario, me pregunté qué era yo para ellas."

    mc_pensamiento "Él me estaba preguntando lo contrario: qué eran ellas para mí."

    play music descubrimiento fadeout 2.0 fadein 2.0 volume 0.6

    menu:

        mc_pensamiento "Esta vez no podía contestar con el contrato."

        "Porque me invitaron.":

            $ maruo_respuesta_cap2 = "invitacion"

            mc "Porque me invitaron."

            show maruo neutral at pj_habla(0.5)
            with disolucion_lenta

            maruo "Yotsuba invita a todo el mundo. Una vez invitó al técnico del ascensor."

            mc "¿Y vino?"

            maruo "Se quedó a cenar."

            if clima_cap2 == "invitado":

                mc "A mí me guardaron una silla. Tenía una tarjeta con mi nombre."

                maruo "¿Quién la escribió?"

                mc "Itsuki. Y por detrás, las otras cuatro."

            else:

                mc "A mí me tocó el banquito. Y entre las cinco me llenaron el plato."

                maruo "¿Las cinco?"

                mc "Las cinco. No me dejaron ni elegir el tenedor."

            narrador "Maruo volvió a mirar el reflejo. Tardó un buen rato en contestarme."

            show maruo bajo at pj_habla(0.5)
            with disolucion_lenta

            maruo "Al técnico no le hicieron eso."

        "Porque quería estar aquí.":

            $ maruo_respuesta_cap2 = "ganas"

            mc "Porque quería estar aquí."

            show maruo neutral at pj_habla(0.5)
            with disolucion_lenta

            maruo "Eso no es un motivo."

            mc "Es el único que tengo."

            if mc_motivo == "raiha":

                mc "Mi hermana vino porque tenía una invitación. Yo vine por mí."

            elif mc_motivo == "no_rendirse":

                mc "Llevo todo el día buscando uno mejor. No lo encontré."

            else:

                mc "Y además me costó dinero. Yo nunca gasto dinero."

            maruo "Un motivo así no se puede escribir en un contrato."

            mc "No, señor."

            show maruo bajo at pj_habla(0.5)
            with disolucion_lenta

            maruo "Son los que más me preocupan."

            narrador "Tardó un momento en terminar la frase."

            maruo "Y los que más duran."

        "Por lo mismo que usted, señor.":

            $ maruo_respuesta_cap2 = "espejo"

            mc "Por lo mismo que usted, señor."

            narrador "Maruo dejó de mirarlas a ellas. En el cristal, me miró a mí."

            show maruo neutral at pj_habla(0.5)
            with disolucion_lenta

            maruo "Yo soy su padre."

            mc "Y estuvo ocho minutos en el pasillo, sin saber si podía entrar."

            mc "Yo estuve cinco en la puerta del edificio. Con una bolsa de arroz."

            show maruo bajo at pj_habla(0.5)
            with disolucion_lenta

            maruo "¿Tú también lo dudaste?"

            mc "Yo también."

            narrador "Miró su plato vacío. Todavía quedaba una miga de pastel."

            maruo "...Pero entraste."

            mc "Usted también."

    ## --- Cierre (común): la hora de la cena ---

    narrador "Detrás de nosotros, las cinco se rieron de algo. Maruo esperó a que terminaran para hablar."

    show maruo neutral at pj_habla(0.5)
    with disolucion_lenta

    maruo "El contrato termina en marzo, cuando se gradúen."

    mc "Lo sé, señor."

    maruo "El 5 de mayo que viene ya no habrá contrato."

    mc "No."

    maruo "La cena es a las 7. Lo tengo apuntado."

    narrador "Me costó entender lo que acababa de pasar."

    mc "¿Me está invitando, señor?"

    maruo "Te estoy informando de la hora."

    ## --- Fin del tramo · cg_maruo_pregunta ---

    scene bg_departamento_cumple_noche
    with dissolve

    play music cumpleanos fadeout 1.5 fadein 1.5

    isanari "¡Maruo! ¡Ven! ¡Necesito a alguien con el pulso firme!"

    show maruo neutral at pj_habla(0.5)
    with dissolve

    maruo "Soy médico."

    isanari "¡Por eso! ¡Me vas a sostener la lámpara!"

    narrador "Maruo dejó de mirar por la ventana. Cruzó la sala y llevó él mismo su plato a la cocina."

    narrador "Nino lo vio pasar con el plato y no hizo ningún comentario. Le costó muchísimo."

    jump cap2_cumple_m19


################################################################################
##  MOV. 19 · LA FOTO DE HOY
################################################################################

label cap2_cumple_m19:

    ## Dos climas (clima_cap2): «invitado», él en el medio; «amigo», en la punta. Quién organiza depende del beat de Yotsuba.

    scene bg_departamento_cumple_noche
    with dissolve

    narrador "Mi padre apartó la mesa, colgó una sábana entre dos globos y puso la cámara en un trípode."

    show isanari neutral at pj_habla(0.25)
    show maruo neutral at pj_calla(0.75)
    with dissolve

    isanari "Maruo, la lámpara. Más arriba. Un poco más. Ahí. Y no te muevas."

    narrador "Maruo la sostuvo con los dos brazos en alto. No se movió. Ni siquiera parpadeaba."

    show isanari sonriendo at pj_habla(0.25)
    with disolucion_lenta

    isanari "¿Estás cómodo?"

    show isanari sonriendo at pj_calla(0.25)
    show maruo neutral at pj_habla(0.75)
    with disolucion_lenta

    maruo "Me pediste que no me moviera."

    show maruo neutral at pj_calla(0.75)
    show isanari sonriendo at pj_habla(0.25)
    with disolucion_lenta

    isanari "Hablar sí puedes."

    show isanari sonriendo at pj_calla(0.25)
    show maruo neutral at pj_habla(0.75)
    with disolucion_lenta

    maruo "No lo especificaste."

    ## --- Quién organiza la foto (yotsuba_beat_cap2) ---

    scene bg_departamento_cumple_noche
    with dissolve

    show ichika c2_neutral at pj_calla(0.10)
    show nino c2_neutral at pj_calla(0.30)
    show miku c2_neutral at pj_calla(0.50)
    show yotsuba c2_neutral at pj_calla(0.70)
    show itsuki c2_neutral at pj_calla(0.90)
    with dissolve

    if yotsuba_beat_cap2 == "calida":

        narrador "Yotsuba iba a dar órdenes. Se acordó de algo y se olvidó."

        show yotsuba c2_neutral at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¿Dónde me pongo yo?"

        narrador "Sus hermanas se quedaron quietas. Nunca se lo habían oído preguntar."

        show yotsuba c2_neutral at pj_calla(0.70)
        show nino c2_sonriendo at pj_habla(0.30)
        with disolucion_lenta

        nino "Aquí. A mi lado. Y suelta el álbum, que no va a escaparse."

        show nino c2_sonriendo at pj_calla(0.30)
        show ichika c2_sonriendo at pj_habla(0.10)
        with disolucion_lenta

        ichika "La mayor coloca a las demás. Yo me siento, y ustedes se acercan."

        show ichika c2_sonriendo at pj_calla(0.10)
        with disolucion_lenta

    elif yotsuba_beat_cap2 == "tibia":

        show yotsuba c2_saludando at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Ichika, ahí! ¡Nino, a su lado! ¡Miku, más al medio!"

        narrador "Llegó hasta Itsuki y se quedó mirando la fila. Faltaba una."

        show yotsuba c2_saludando at pj_calla(0.70)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Ahora tú, Yotsuba. Te coloco yo."

        show itsuki c2_neutral at pj_calla(0.90)
        show yotsuba c2_sonrojada at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Ah! ¡Sí! ...¿Así?"

        show yotsuba c2_sonrojada at pj_calla(0.70)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Un poco más a la izquierda. Perfecto."

        show itsuki c2_neutral at pj_calla(0.90)
        with disolucion_lenta

    else:

        show yotsuba c2_saludando at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Todas en fila! ¡Ichika, ahí! ¡Miku, más al medio! ¡Nino, sonríe! ¡Itsuki, deja de masticar!"

        yotsuba "¡Y a la de tres corro yo! ¡Una! ¡Dos!"

        show yotsuba c2_saludando at pj_calla(0.70)
        show miku c2_neutral at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Yotsuba. Hay un fotógrafo."

        narrador "Yotsuba miró a mi padre. Miró la cámara. Ya tenía un pie en el aire."

        show miku c2_neutral at pj_calla(0.50)
        show yotsuba c2_sonriendo at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Es verdad! ¡Hoy no tengo que correr!"

        show yotsuba c2_sonriendo at pj_calla(0.70)
        with disolucion_lenta

    if ichika_beat_cap2 == "fria":

        narrador "Ichika fue la última en llegar. Venía de la cocina, con un plato de servilletas en la mano."

    show ichika c2_sonriendo at pj_calla(0.30)
    show nino c2_sonriendo at pj_calla(0.45)
    show miku c2_neutral at pj_calla(0.60)
    show yotsuba c2_neutral at pj_calla(0.75)
    show itsuki c2_neutral at pj_calla(0.90)
    with mover

    show raiha regano at pj_habla(0.10)
    with dissolve

    raiha "¡Más juntas! ¡Que no se vea la sábana!"

    play sound audio.sfx_silbato volume 0.6

    narrador "Pitó. Nadie sabía qué falta era, pero las cinco se apretaron."

    ## --- «Hoy la tomo yo»: cobra «Los que toman la foto nunca salen en ella» (final del Cap. 1) ---

    scene bg_departamento_cumple_noche
    with dissolve

    narrador "Yo me puse en mi sitio de siempre: detrás de la cámara, al lado de mi padre."

    show isanari neutral at pj_habla(0.5)
    with dissolve

    isanari "¿Qué haces aquí?"

    mc "Ayudarte."

    isanari "No necesito ayuda. Necesito que salgas en la foto."

    mc "Tú me enseñaste que los que toman la foto nunca salen en ella."

    show isanari sonriendo at pj_habla(0.5)
    with disolucion_lenta

    isanari "Claro. Y hoy la tomo yo."

    narrador "Me agarró por los hombros, me dio la vuelta y me empujó hacia ellas."

    ## --- Dónde se pone él, según el clima ---

    if clima_cap2 == "invitado":

        scene bg_departamento_cumple_noche
        with dissolve

        show ichika c2_neutral at pj_calla(0.10)
        show nino c2_neutral at pj_calla(0.30)
        show miku c2_neutral at pj_calla(0.50)
        show yotsuba c2_neutral at pj_calla(0.70)
        show itsuki c2_neutral at pj_calla(0.90)
        with dissolve

        narrador "Las cinco estaban muy juntas. Pero en el medio habían dejado un hueco. Era de mi tamaño."

        mc "Me pongo en la punta. Así no tapo a nadie."

        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Ese no es tu sitio. Tu sitio es este."

        show itsuki c2_neutral at pj_calla(0.90)
        show nino c2_sonrojada at pj_habla(0.30)
        with disolucion_lenta

        nino "Date prisa. No puedo aguantar esta sonrisa toda la noche."

        show nino c2_sonrojada at pj_calla(0.30)
        show ichika c2_guino at pj_habla(0.10)
        with disolucion_lenta

        ichika "Lo medimos. Lo hizo Miku, con la mano."

        show ichika c2_guino at pj_calla(0.10)
        show miku c2_sonriendo at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Lo comprobé dos veces. Cabes justo."

        show miku c2_sonriendo at pj_calla(0.50)
        show yotsuba c2_radiante at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Y Raiha va delante! ¡Como en los equipos de fútbol!"

        narrador "Entré en el hueco. Se cerró enseguida, por los dos lados. Ya no podía moverme ni queriendo."

        show yotsuba c2_radiante at pj_calla(0.70)
        with disolucion_lenta

    else:

        scene bg_departamento_cumple_noche
        with dissolve

        show ichika c2_neutral at pj_calla(0.10)
        show nino c2_neutral at pj_calla(0.30)
        show miku c2_neutral at pj_calla(0.50)
        show yotsuba c2_neutral at pj_calla(0.70)
        show itsuki c2_neutral at pj_calla(0.90)
        with dissolve

        narrador "Me puse en la punta, al lado de Itsuki. Me pareció el sitio más fácil."

        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "¿Ves bien desde ahí?"

        mc "Perfectamente."

        isanari "Más cerca, hijo. No muerden."

        show itsuki c2_orgullosa at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Hoy ya cené."

        narrador "Di medio paso. Raiha se puso delante de mí e hizo una mueca."

        show itsuki c2_orgullosa at pj_calla(0.90)
        show ichika c2_guino at pj_habla(0.10)
        with disolucion_lenta

        ichika "Todavía puedes acercarte dos pasos más."

        mc "Aquí estoy bien."

        narrador "Nadie insistió. Se cerraron un poco hacia mi lado, y ya está."

        show ichika c2_guino at pj_calla(0.10)
        with disolucion_lenta

    ## --- Seis intentos, como en el álbum ---

    scene bg_departamento_cumple_noche
    with dissolve

    show ichika c2_neutral at pj_calla(0.10)
    show nino c2_neutral at pj_calla(0.30)
    show miku c2_neutral at pj_calla(0.50)
    show yotsuba c2_neutral at pj_calla(0.70)
    show itsuki c2_neutral at pj_calla(0.90)
    with dissolve

    isanari "¡Quietas! ¡Miren aquí! ¡Una, dos y...!"

    play sound audio.sfx_camara volume 1.5

    narrador "Clic."

    isanari "Ichika salió con los ojos cerrados."

    show ichika c2_sonriendo at pj_habla(0.10)
    with disolucion_lenta

    ichika "Estaba pestañeando. Despacio."

    play sound audio.sfx_camara volume 1.5

    narrador "Clic."

    isanari "Itsuki está masticando."

    show ichika c2_sonriendo at pj_calla(0.10)
    show itsuki c2_sonrojada at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Era la última fresa. No podía esperar."

    play sound audio.sfx_camara volume 1.5

    narrador "Clic."

    isanari "Nino le está arreglando el pelo a Miku."

    show itsuki c2_sonrojada at pj_calla(0.90)
    show nino c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    nino "Porque lo tenía torcido."

    show nino c2_neutral at pj_calla(0.30)
    show miku c2_neutral at pj_habla(0.50)
    with disolucion_lenta

    miku_c2 "Era a propósito."

    play sound audio.sfx_camara volume 1.5

    narrador "Clic."

    isanari "Hay una mancha verde."

    show miku c2_neutral at pj_calla(0.50)
    show yotsuba c2_sonrojada at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡Pero si no corrí! ¡Solo respiré muy fuerte!"

    play sound audio.sfx_camara volume 1.5

    narrador "Clic."

    isanari "Y en esta mi hija está pitando."

    maruo "Llevo once minutos con la lámpara en alto."

    isanari "¿Te pesa?"

    maruo "No. Solo lo informo."

    narrador "Mi padre se pasó la mano por la cara. Ni en 200 bodas había sudado tanto."

    isanari "Último intento. Cuando cuente tres, todos gritan «arroz». ¿Entendido?"

    show yotsuba c2_neutral at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¿Por qué «arroz»?"

    raiha "¡Porque los regalos eran arroz!"

    isanari "Una. Dos. ¡Tres!"

    quintillizas "¡ARROZ!"

    narrador "Lo gritamos todos, yo también. Y cuando ya nos habíamos callado, se oyó una voz muy seria."

    maruo "Arroz."

    narrador "Había llegado tarde. Lo soltó como si leyera un análisis de sangre."

    narrador "Las cinco se dieron la vuelta para mirarlo. Y se echaron a reír. Las cinco a la vez."

    if yotsuba_beat_cap2 == "calida" and ichika_beat_cap2 == "calida" and miku_beat_cap2 == "calida":

        ## Cobra el Mov. 17: aquella se tomó medio segundo antes de la risa.

        narrador "Mi padre tenía el dedo en el botón. Esta vez esperó medio segundo más."

    else:

        narrador "Mi padre ya tenía el dedo en el botón."

    play sound audio.sfx_camara volume 1.5

    narrador "Clic."

    ## --- CG [NUEVO], PROVISIONAL · cg_cumple_foto_invitado / cg_cumple_foto_amigo (A16): hasta «Esa es la cara» ---

    ## Es la foto misma, apaisada. Sala decorada, de noche, con una sábana blanca detrás y globos. Las cinco, de pie y muy

    ## juntas, a mitad de una carcajada, mirando a la cámara. Raiha, delante, con los brazos en alto y el silbato colgando.

    ## Nítida: nadie sale movido. Nadie más en la foto: ni Maruo ni Isanari. Sin letras.

    ## invitado  él en el medio, entre las cinco. No mira a la cámara: tiene la cara vuelta hacia ellas, así que solo se le

    ## ven la nuca, la oreja y el pelo.

    ## amigo     él en la punta derecha, medio paso separado, también con la cara vuelta hacia ellas.

    ## Con el beat frío de Ichika, ella sostiene un plato: se resuelve con una variante recortada o se queda solo en el texto.

    ## Las cuatro esquinas de la foto quedan tapadas en el álbum (un 20 % de cada lado): que no haya caras ahí.

    ## Mientras no exista, la escena va con sprites, tal como está.

    play sound audio.sfx_hoja volume 1.2

    ## Dura hasta que se guarda el álbum: la foto, el hueco y los créditos van con el mismo tema.
    play music main_theme_2 fadeout 1.5 fadein 1.5

    narrador "La impresora zumbó un rato y sacó una hoja todavía tibia. Nos amontonamos todos encima."

    show yotsuba c2_neutral at pj_calla(0.70)
    show ichika c2_radiante at pj_habla(0.10)
    with disolucion_lenta

    ichika "¡Salgo despierta! ¡Con los dos ojos! Quiero diez copias."

    if ichika_beat_cap2 == "fria":

        narrador "Después se acercó más. En la foto llevaba un plato de servilletas en la mano."

        show ichika c2_neutral at pj_habla(0.10)
        with disolucion_lenta

        ichika "...Creía que lo había soltado."

        show ichika c2_neutral at pj_calla(0.10)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "El año que viene te lo quito yo."

        show nino c2_neutral at pj_calla(0.30)
        with disolucion_lenta

    show ichika c2_radiante at pj_calla(0.10)
    show nino c2_sonriendo at pj_habla(0.30)
    with disolucion_lenta

    nino "Tengo un lazo torcido. ...Da igual. Que se quede así."

    show nino c2_sonriendo at pj_calla(0.30)
    show miku c2_sonriendo at pj_habla(0.50)
    with disolucion_lenta

    miku_c2 "No sale ninguna mano robando comida."

    show miku c2_sonriendo at pj_calla(0.50)
    show itsuki c2_orgullosa at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Las tenía ocupadas. Me estaba riendo."

    show itsuki c2_orgullosa at pj_calla(0.90)
    show yotsuba c2_neutral at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "Un momento. ¿Esa soy yo?"

    narrador "Acercó tanto la cara que casi tocó el papel con la nariz."

    show yotsuba c2_radiante at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡No me veo borrosa! ¡Salgo completa! ¡Tengo cara!"

    ## Cobra la foto del acuario: «te corté la cabeza».

    raiha "¡Hermanito! ¡Y tú tienes cabeza! ¡En la del acuario no tenías!"

    narrador "Era verdad. Salía entero. Pero yo era el único que no miraba a la cámara."

    if clima_cap2 == "invitado":

        show yotsuba c2_radiante at pj_calla(0.70)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "¿Y tú qué estabas mirando?"

        show nino c2_neutral at pj_calla(0.30)
        with disolucion_lenta

        narrador "Las cinco siguieron con el dedo la dirección de mis ojos."

        narrador "Las estaba mirando a ellas."

        narrador "Ninguna hizo un chiste. Yo esperaba por lo menos uno de Ichika."

        show itsuki c2_sonrojada at pj_habla(0.90)
        with disolucion_lenta

        itsuki "...Salió una buena foto."

        show itsuki c2_sonrojada at pj_calla(0.90)
        show miku c2_sonrojada at pj_habla(0.50)
        with disolucion_lenta

        miku_c2 "Sí."

        show miku c2_sonrojada at pj_calla(0.50)
        with disolucion_lenta

    else:

        show yotsuba c2_radiante at pj_calla(0.70)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "¿Y tú por qué miras para este lado? La cámara estaba enfrente."

        mc "Se estaban riendo. Me distraje."

        narrador "Las cinco volvieron a mirarla. Yo estaba en la punta, casi fuera, con la cara vuelta hacia ellas."

        show nino c2_neutral at pj_calla(0.30)
        show yotsuba c2_sonriendo at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡La próxima te pones más cerca! ¡Así no tienes que estirar el cuello!"

        show yotsuba c2_sonriendo at pj_calla(0.70)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Lo apunto."

        show itsuki c2_neutral at pj_calla(0.90)
        with disolucion_lenta

    ## Cobra «Esa no. Esa ya la tengo.» / «La que tienes últimamente.» (víspera, Mov. 5).

    narrador "Mi padre la miraba por encima de mi hombro. Me puso la mano en la cabeza, como cuando era niño."

    isanari "Esa es la cara que te pedía yo anoche."

    ## --- Fin del tramo · cg_cumple_foto_* ---

    ## --- El hueco del álbum (U21) ---

    scene bg_departamento_cumple_noche
    with dissolve

    play sound audio.sfx_correr volume 0.8

    narrador "Yotsuba fue por el álbum y lo abrió en el suelo. Nos sentamos alrededor. Los nueve."

    call album_cumple_hoy from _call_album_cumple_hoy

    narrador "El hueco seguía vacío, con los siete nombres escritos debajo."

    yotsuba "¿Quién la pega?"

    narrador "Levantamos la mano todos. Todos menos uno."

    nino "Que la pegue papá. Tiene buen pulso."

    maruo "Yo no salgo en la foto."

    miku_c2 "Por eso. Así haces algo."

    narrador "Maruo se arrodilló con el traje puesto. Tomó la foto por los bordes, sin tocar la imagen."

    $ album_cumple_pegar()

    with dissolve

    narrador "La metió debajo de las cuatro esquinas a la primera. No quedó torcida ni un milímetro."

    if clima_cap2 == "invitado":

        narrador "En la lista, mi nombre estaba en el medio, rodeado por los de ellas. En la foto, yo también."

    else:

        narrador "En la lista, mi nombre estaba en el medio. En la foto, yo estaba en la punta."

        mc_pensamiento "Yotsuba había escrito los nombres un mes antes. Lo de la punta había sido cosa mía."

    yotsuba "¡Falta una cosa!"

    narrador "Destapó el rotulador y escribió dos líneas más, al lado de la foto."

    $ album_cumple_creditos()

    with dissolve

    yotsuba "«Luz: papá.» «Cámara: Isanari.» ¡Ya está! ¡Ahora sí estamos todos!"

    narrador "Nadie cerró el álbum. Nos quedamos mirándolo un rato más."

    call album_cumple_guardar from _call_album_cumple_guardar

    ## --- La otra foto: la del abrazo (Mov. 16, «Se me resbaló el dedo») ---

    play music cumpleanos fadeout 2.0 fadein 2.0 volume 0.7

    narrador "Mientras ellas le enseñaban a Raiha las fotos viejas, la impresora volvió a zumbar. Bajito."

    show isanari neutral at pj_habla(0.25)
    show maruo neutral at pj_calla(0.75)
    with dissolve

    isanari "Toma. Esta no va en el álbum. Es para ti."

    narrador "Era la del abrazo. Maruo, tieso, con los ojos muy abiertos y cinco hijas agarradas a la chaqueta."

    show isanari neutral at pj_calla(0.25)
    show maruo neutral at pj_habla(0.75)
    with disolucion_lenta

    maruo "Creí que se te había resbalado el dedo."

    show maruo neutral at pj_calla(0.75)
    show isanari sonriendo at pj_habla(0.25)
    with disolucion_lenta

    isanari "Se me resbaló con mucha puntería."

    show isanari sonriendo at pj_calla(0.25)
    show maruo bajo at pj_habla(0.75)
    with disolucion_lenta

    maruo "Salgo mal."

    show maruo bajo at pj_calla(0.75)
    show isanari sonriendo at pj_habla(0.25)
    with disolucion_lenta

    isanari "Sales fatal. Es la mejor foto que he hecho en años."

    narrador "Maruo la miró bastante más tiempo del que hacía falta para ver si salía mal."

    narrador "Después se la guardó en el bolsillo de dentro, junto a la otra."

    show isanari sonriendo at pj_calla(0.25)
    show maruo neutral at pj_habla(0.75)
    with disolucion_lenta

    maruo "¿Cuánto te debo?"

    show maruo neutral at pj_calla(0.75)
    show isanari sonriendo at pj_habla(0.25)
    with disolucion_lenta

    isanari "Descuéntame un almuerzo."

    show isanari sonriendo at pj_calla(0.25)
    show maruo neutral at pj_habla(0.75)
    with disolucion_lenta

    maruo "Once."

    show maruo neutral at pj_calla(0.75)
    show isanari sonriendo at pj_habla(0.25)
    with disolucion_lenta

    isanari "Once."

    narrador "Y se dieron la mano otra vez. Ahora ninguno de los dos tuvo que pensar cómo."

    jump cap2_cumple_m20


################################################################################
##  MOV. 20 · EL LOCAL CERRADO
################################################################################

label cap2_cumple_m20:

    ## En todas las rutas y entero. Con los tres beats cálidos, además, contesta la pregunta de Raiha del Mov. 17.

    ## Música: cumpleanos (viene de la foto del abrazo) → acuario (la calle) → hogar (el recuerdo). Sin silencios.

    ## --- La puerta ---

    scene bg_departamento_cumple_noche
    with dissolve

    narrador "Eran casi las 11 cuando mi padre cerró la última maleta. Las cinco nos acompañaron a la puerta."

    show ichika c2_neutral at pj_calla(0.10)
    show nino c2_neutral at pj_calla(0.30)
    show miku c2_neutral at pj_calla(0.50)
    show yotsuba c2_neutral at pj_calla(0.70)
    show itsuki c2_neutral at pj_calla(0.90)
    with dissolve

    show itsuki c2_neutral at pj_habla(0.90)
    with disolucion_lenta

    itsuki "Comida para mañana. Son tres raciones. Las conté dos veces y no me comí ninguna."

    show itsuki c2_neutral at pj_calla(0.90)
    show nino c2_neutral at pj_habla(0.30)
    with disolucion_lenta

    nino "Las cajas me las devuelven. Lavadas."

    show nino c2_neutral at pj_calla(0.30)
    show ichika c2_guino at pj_habla(0.10)
    with disolucion_lenta

    ichika "Hoy duermo con el antifaz. Si mañana llego a clase con él puesto, no me despiertes."

    show ichika c2_guino at pj_calla(0.10)
    show miku c2_sonriendo at pj_habla(0.50)
    with disolucion_lenta

    miku_c2 "Raiha. Vuelve cuando quieras. No hace falta invitación."

    show miku c2_sonriendo at pj_calla(0.50)
    show yotsuba c2_radiante at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡Y el próximo es dentro de 365 días! ¡Ya empecé a contar!"

    if clima_cap2 == "invitado":

        show yotsuba c2_radiante at pj_calla(0.70)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Vuelvan pronto. Los tres."

        show itsuki c2_neutral at pj_calla(0.90)
        show nino c2_sonrojada at pj_habla(0.30)
        with disolucion_lenta

        nino "Y tú, avisa cuando llegues. Que luego no contestas."

        show nino c2_sonrojada at pj_calla(0.30)
        with disolucion_lenta

    else:

        show yotsuba c2_radiante at pj_calla(0.70)
        show itsuki c2_neutral at pj_habla(0.90)
        with disolucion_lenta

        itsuki "Gracias por venir. A los tres."

        show itsuki c2_neutral at pj_calla(0.90)
        show nino c2_neutral at pj_habla(0.30)
        with disolucion_lenta

        nino "Y avisen cuando lleguen."

        show nino c2_neutral at pj_calla(0.30)
        with disolucion_lenta

    scene bg_departamento_cumple_noche
    with dissolve

    narrador "Maruo estaba detrás de ellas, en el pasillo. Se había quitado la chaqueta."

    show isanari neutral at pj_calla(0.25)
    show maruo neutral at pj_calla(0.75)
    with dissolve

    show isanari neutral at pj_habla(0.25)
    with disolucion_lenta

    isanari "¿Bajas con nosotros?"

    show isanari neutral at pj_calla(0.25)
    show maruo neutral at pj_habla(0.75)
    with disolucion_lenta

    maruo "No. Hoy duermo aquí."

    narrador "A su espalda, las cinco se miraron. Nadie gritó. Yotsuba se tapó la boca con las dos manos."

    ## --- La calle ---

    scene bg_calle_comercial_noche
    with disolucion_lenta

    play music acuario fadeout 2.5 fadein 2.5 volume 0.5

    narrador "A esa hora no había nadie en la calle. Solo se oían las ruedas de las maletas."

    show raiha hablando at pj_calla(0.30)
    show isanari neutral at pj_calla(0.70)
    with dissolve

    show raiha hablando at pj_habla(0.30)
    with disolucion_lenta

    raiha "No tengo sueño. Que conste."

    show raiha hablando at pj_calla(0.30)
    show isanari sonriendo at pj_habla(0.70)
    with disolucion_lenta

    isanari "Llevas bostezando desde el ascensor."

    narrador "En la esquina, mi padre dobló a la izquierda. Nosotros siempre vamos por la derecha."

    mc "Papá. Es por aquí."

    show isanari neutral at pj_habla(0.70)
    with disolucion_lenta

    isanari "Hoy vamos por esta."

    mc_pensamiento "Yo sabía lo que había en esa calle. Por la derecha se tarda cuatro minutos más."

    mc_pensamiento "Llevo años yendo por la derecha. Creía que mi padre no se había dado cuenta."

    isanari "Yo también doy la vuelta. Cuatro minutos. Los tengo contados."

    narrador "Nos miramos. Los dos llevábamos años haciendo lo mismo, y ninguno se lo había contado al otro."

    show isanari neutral at pj_calla(0.70)
    show raiha hablando at pj_habla(0.30)
    with disolucion_lenta

    raiha "Yo paso por ahí todos los días."

    narrador "Nos giramos los dos hacia ella."

    raiha "Es el camino corto a la escuela. El de ustedes es larguísimo."

    ## --- El local ---

    scene bg_local_cerrado
    with disolucion_lenta

    narrador "El local seguía ahí, entre una lavandería cerrada y una tienda de paraguas."

    narrador "La persiana de metal estaba oxidada. Del letrero solo quedaban los agujeros de los tornillos."

    show raiha hablando at pj_calla(0.30)
    show isanari neutral at pj_calla(0.70)
    with dissolve

    show raiha hablando at pj_habla(0.30)
    with disolucion_lenta

    raiha "La persiana también tiene un agujero. Por aquí se ve todo."

    narrador "Se agachó y pegó el ojo al metal, igual que al cristal del acuario."

    raiha "Hay una barra. Y un taburete muy alto. Y una olla enorme que nadie se llevó."

    mc "¿Sabías que era el nuestro?"

    show raiha preocupada at pj_habla(0.30)
    with disolucion_lenta

    raiha "Claro. Pero cuando pregunto, los dos se ponen serios. Así que ya no pregunto."

    narrador "Mi padre soltó las maletas."

    if yotsuba_beat_cap2 == "calida" and ichika_beat_cap2 == "calida" and miku_beat_cap2 == "calida":

        ## Cobra «¿Mamá también se reía así?» / «Luego te lo cuento. En casa.» (Mov. 17).

        show raiha preocupada at pj_calla(0.30)
        show isanari neutral at pj_habla(0.70)
        with disolucion_lenta

        isanari "Hace un rato me preguntaste si mamá se reía como la profesora. Te debo la respuesta."

        show isanari neutral at pj_calla(0.70)
        show raiha hablando at pj_habla(0.30)
        with disolucion_lenta

        raiha "Dijiste que en casa."

        show raiha hablando at pj_calla(0.30)
        show isanari neutral at pj_habla(0.70)
        with disolucion_lenta

        isanari "Esto también cuenta como casa."

        isanari "Y no. La profesora se tapaba la boca para que no la oyeran. A tu madre se la oía desde la calle."

    else:

        show raiha preocupada at pj_calla(0.30)
        show isanari neutral at pj_habla(0.70)
        with disolucion_lenta

        isanari "Pregúntame hoy. Si me pongo serio, me pitas."

        show isanari neutral at pj_calla(0.70)
        show raiha hablando at pj_habla(0.30)
        with disolucion_lenta

        raiha "...¿Cómo era mamá?"

        show raiha hablando at pj_calla(0.30)
        show isanari sonriendo at pj_habla(0.70)
        with disolucion_lenta

        isanari "Ruidosa. Se reía tan fuerte que se la oía desde la calle."

        show isanari neutral at pj_habla(0.70)
        with disolucion_lenta

        isanari "Yo sabía si era un buen día antes de abrir la puerta."

    show isanari neutral at pj_calla(0.70)
    show raiha hablando at pj_habla(0.30)
    with disolucion_lenta

    raiha "¿Y dónde se ponía?"

    show raiha hablando at pj_calla(0.30)
    show isanari neutral at pj_habla(0.70)
    with disolucion_lenta

    isanari "Mira otra vez por el agujero. Yo te voy diciendo."

    ## --- CG [NUEVO], FIJO · cg_uesugi_restaurante: hasta «no volví a abrir» ---

    ## El restaurante por dentro, hace unos diez años, de noche y lleno de luz cálida. Local pequeño: una barra de madera

    ## gastada, una olla muy grande con vapor y carteles en blanco (sin letras). Plano desde el lado de los clientes.

    ## la madre   detrás de la barra, de frente, riéndose con la boca abierta. Pelo negro con flequillo de lado y una coleta

    ## baja sobre el hombro (la de cg_familia), delantal. Deja en la barra un plato tapado con otro plato.

    ## Raiha      bebé, dormida, atada a la espalda de la madre con un pañuelo. Asoma la cabecita por encima del hombro.

    ## él         de unos siete años, de espaldas, sentado en un taburete alto con dos cojines, inclinado sobre una libreta,

    ## con un lápiz. Pelo negro con dos mechones de punta. No se le ve la cara.

    ## Isanari   más joven, al fondo, entrando por la puerta con la cámara al cuello y riéndose. Más pequeño que los demás.

    ## Salen los cuatro. Al lado del niño, un sitio vacío, delante del plato tapado.

    ## Hasta que exista: la calle del local, borrosa y en tono cálido.

    scene cg_uesugi_restaurante
    with disolucion_lenta

    play music hogar fadeout 2.5 fadein 2.5

    isanari "La olla estaba siempre en el fuego, y tu madre delante. Servía y hablaba con todos a la vez."

    raiha "¿Y yo dónde estaba?"

    isanari "En su espalda. Te ataba con un pañuelo y trabajaba así todo el día. Solo te dormías ahí."

    raiha "¿Con ese ruido?"

    isanari "El ruido te daba igual. Te despertabas cuando ella se callaba."

    narrador "Raiha no contestó. Pero se acercó más al agujero."

    raiha "¿Y mi hermano?"

    isanari "En la barra, encima de dos cojines. Si no, no llegaba. Hacía la tarea ahí todas las tardes."

    isanari "La acababa en diez minutos y pedía más. Así que tu madre le daba las cuentas del día."

    mc_pensamiento "De eso me acordaba un poco. Del olor a caldo. De la barra, que se me pegaba a los codos."

    isanari "No fallaba ni una. Hasta que un día vino a buscarme, muy serio, con la libreta en la mano."

    isanari "Me dijo: «Papá, mamá cobra mal»."

    mc "¿Yo dije eso?"

    isanari "Habías contado los platos. Todas las noches faltaba por cobrar uno. A veces, tres."

    ## --- El plato de más ---

    isanari "Ella siempre hacía un plato de más. Lo tapaba y lo dejaba en la barra, por si llegaba alguien."

    raiha "¿Y llegaba alguien?"

    isanari "Siempre. Un estudiante a fin de mes. El dueño de la lavandería, cuando tuvo que cerrar."

    isanari "Se quedaban en la puerta, mirando los precios. Ella los veía antes que nadie."

    isanari "Les ponía el plato delante y se iba a lavar ollas. Así no tenían que darle explicaciones."

    raiha "¿Y a la hora de pagar?"

    isanari "Les decía que ya estaba pagado. Que había invitado el cliente de antes."

    mc_pensamiento "Un plato tapado con otro plato, para que no se enfriara. Entonces me acordé."

    mc_pensamiento "Y esta misma noche había visto uno igual. Estaba en el horno de Nino, esperando a su padre."

    mc "Le pregunté si apuntaba ese plato. Me contestó que sí. Que lo apuntara, pero que no lo sumara."

    narrador "Mi padre tardó en seguir."

    isanari "No sabía que te acordabas."

    mc "Yo tampoco."

    isanari "Esa libreta la tengo yo. En el cajón, debajo de las cartas del banco."

    isanari "Un día me senté a sumar lo que tú no sumaste. Es casi la mitad de lo que debemos."

    narrador "Nadie me lo había contado nunca."

    mc_pensamiento "Me sé esa deuda de memoria. Siempre creí que era el precio de un negocio que salió mal."

    mc_pensamiento "La mitad eran cenas de gente que no podía pagarlas."

    raiha "¿Y mamá sabía que no salían las cuentas?"

    isanari "Mejor que nadie. Se las hacía tu hermano."

    isanari "Una noche me enojé. Le dije que, si seguía así, íbamos a tener que cerrar."

    isanari "Me contestó: «Pues cerramos. Pero antes, que cene todo el mundo»."

    raiha "Es que quería que volvieran."

    isanari "¿Cómo?"

    ## Cobra la frase de Raiha de la víspera (Mov. 4 y 5).

    raiha "Uno solo gasta dinero en la gente que quiere volver a ver. Lo digo siempre."

    isanari "...Sí. Y volvían."

    ## --- El año que lo llevó solo ---

    isanari "Cuando ella falleció, lo abrí yo. Aguanté un año. Yo solo, con esa olla."

    isanari "Quemaba el arroz todos los días. Y la gente seguía viniendo. Los del plato de más, los primeros."

    isanari "Se comían todo y me decían que estaba riquísimo. Dejaban el dinero y se iban corriendo."

    isanari "Cuando iba a recoger, siempre había de más."

    narrador "Se le fue la voz. Tosió, y esperó hasta que le volvió."

    isanari "Una noche llegué a casa a las 12. Tú le estabas dando la cena a Raiha."

    isanari "Ella estaba llorando y tú le cantabas las tablas de multiplicar. Al día siguiente no volví a abrir."

    ## --- Fin del CG · cg_uesugi_restaurante ---

    scene bg_local_cerrado
    with disolucion_lenta

    narrador "Raiha se apartó de la persiana. Se le había quedado la marca del metal alrededor del ojo."

    show raiha preocupada at pj_calla(0.30)
    with dissolve

    show raiha preocupada at pj_habla(0.30)
    with disolucion_lenta

    raiha "Hermanito. ¿Me llevas?"

    narrador "Me agaché y se me subió a la espalda. Apoyó la cabeza en mi hombro. Al minuto ya dormía."

    ## --- Padre e hijo ---

    scene bg_local_cerrado
    with dissolve

    show isanari neutral at pj_calla(0.5)
    with dissolve

    show isanari neutral at pj_habla(0.5)
    with disolucion_lenta

    isanari "Me pidió que cuidara tres cosas. A ti, a Raiha y esto."

    narrador "Puso la mano abierta sobre la persiana."

    isanari "Esto lo perdí. Y encima te pasé a ti la cuenta."

    mc "Las cuentas ya las hacía antes."

    isanari "No es lo mismo, hijo."

    narrador "No lo era. Llevaba años esperando a que yo me enojara por eso. Y yo no estaba enojado."

    mc "Te pidió tres cosas. Cumpliste dos."

    isanari "...Sí."

    mc "Dos de tres. Con eso se aprueba."

    narrador "Intentó hacer una broma. No le salió ninguna."

    isanari "¿Así, sin repasar?"

    ## Cobra «Examen sorpresa aprobado» (final del Cap. 1), al revés.

    show isanari neutral at pj_calla(0.5)
    with disolucion_lenta

    mc "Es un examen sorpresa, papá. No se repasa."

    narrador "Se bajó las gafas de sol de la frente y se las puso. Eran más de las 11 de la noche."

    narrador "Estuvimos un rato callados, mirando la persiana. Raiha respiraba despacio contra mi cuello."

    show isanari neutral at pj_habla(0.5)
    with disolucion_lenta

    isanari "Maruo me contó que hoy no te pagaba."

    mc "No. Hoy no."

    isanari "Y fuiste igual. Con cinco regalos, que los pagaste tú."

    show isanari sonriendo at pj_habla(0.5)
    with disolucion_lenta

    isanari "Tampoco sabes cobrar. Eso no lo sacaste de mí."

    narrador "No supe qué contestarle. Le acomodé los pies a Raiha para que no le colgaran."

    isanari "Si te hubiera visto esta noche en esa mesa, con toda esa gente, la habrías oído reírse desde aquí."

    show isanari sonriendo at pj_calla(0.5)
    with disolucion_lenta

    mc_pensamiento "La deuda seguía donde estaba. Mañana iba a ser la misma cantidad."

    mc_pensamiento "Pero ya sabía qué estaba pagando. Y no me importaba seguir pagándolo."

    narrador "Antes de irnos, mi padre se plantó delante de la persiana y juntó las manos."

    ## Cobra «Así lo decía tu madre» (final del Cap. 1).

    show isanari neutral at pj_habla(0.5)
    with disolucion_lenta

    isanari "Gracias por la comida."

    mc "Gracias por la comida."

    raiha "...por la comida."

    narrador "Estaba dormida. Lo murmuró igual, sin despegar la cara de mi espalda."

    narrador "Después seguimos recto por esa calle, los tres. Llegamos a casa cuatro minutos antes."

    jump cap2_cumple_m21


################################################################################
##  MOV. 21 · EL NOMBRE DEL GRUPO (final del capítulo)
################################################################################

label cap2_cumple_m21:

    ## El final del capítulo. Los dos climas comparten la escena; cambian los recuerdos, el chat y la respuesta.

    ## Música: hogar (viene del Mov. 20) → main_theme_2, desde el nombre nuevo hasta que se cierra el álbum.

    ## --- Raiha ---

    scene bg_sala
    with disolucion_lenta

    narrador "Mi padre dejó las maletas en la entrada y se quedó dormido antes de quitarse los zapatos."

    narrador "Yo acosté a Raiha. El silbato no se lo pude quitar: lo tenía agarrado con toda la mano."

    raiha "...Hermanito. ¿Volvemos mañana?"

    mc "Mañana tienes escuela."

    raiha "...Pasado."

    narrador "Se dio la vuelta y siguió durmiendo."

    ## --- El cajón ---

    scene bg_cuarto_mc
    with dissolve

    narrador "En mi cuarto encendí la lámpara y me vacié los bolsillos encima del escritorio."

    if mj_beats_calidos() >= 2:

        narrador "Solo había una cucharita de plástico. La lavé, la sequé con la camisa y la dejé bajo la luz."

        mc_pensamiento "En la tienda las regalan. Esta no la cambiaría por la vajilla entera de Maruo."

    else:

        narrador "Solo había un papel de boda doblado muchas veces. Lo abrí y lo alisé con la mano."

        mc_pensamiento "«Frágil.» «¡¡URGENTE!!» «No se admiten devoluciones.» Y debajo, cinco firmas."

    if yotsuba_visitada_cap2 and yotsuba_rama_cap2 == "tibia":

        narrador "En la muñeca todavía se leía «Vale por una rueda». Me lavé las manos sin mojar esa parte."

    if itsuki_visitada_cap2 and itsuki_rama_cap2 == "calida":

        narrador "Lavé también la caja de Itsuki. Si tardo en devolvérsela, va a venir ella a buscarla."

        mc_pensamiento "Pensé en tardar un poco."

    narrador "Abrí el cajón. Encima de todo estaba el contrato, donde lo dejé anoche."

    mc_pensamiento "El 5 de mayo seguía en blanco. Ni horario ni tarifa."

    narrador "Agarré un lápiz y escribí en ese hueco: «De 3 a 11»."

    mc_pensamiento "Ocho horas. Lo más que había durado en esa casa eran tres."

    narrador "Al lado va lo que cobro. Iba a poner un cero, por costumbre. No lo puse."

    ## Cobra «Que lo apuntara, pero que no lo sumara» (Mov. 20).

    mc_pensamiento "Mi madre me enseñó a hacerlo de otra manera. Hay días que se apuntan y no se suman."

    if mj_beats_calidos() >= 2:

        narrador "Puse la cucharita encima del contrato y cerré el cajón despacio."

    else:

        narrador "Puse el papel encima del contrato y cerré el cajón despacio."

    ## --- La foto de siempre ---

    scene cg_familia
    with disolucion_lenta

    narrador "La foto de mi familia estaba donde siempre, junto a la lámpara."

    mc_pensamiento "Mi madre sale sonriendo con la boca cerrada. Siempre pensé que era una mujer callada."

    mc_pensamiento "Ahora sé que no. El fotógrafo le pediría que se estuviera quieta un segundo."

    mc_pensamiento "Y seguro que se echó a reír justo después del clic."

    narrador "Me quedé un rato mirándola. Casi podía oírla."

    ## --- El chat ---

    scene bg_cuarto_mc
    with dissolve

    narrador "Entonces vibró el celular. Eran las 12:04."

    $ quick_menu = False

    call chat_ver(chat_noche(1), len(chat_noche(0))) from _call_chat_noche_1

    mc_pensamiento "El mío también estaba roncando. Debe de ser cosa de padres."

    if chat_opcion == 2:

        ## Cobra «Si algo sale mal, la culpa es mía. Para eso me pagan.» (sábado del Cap. 1).

        call chat_ver(chat_noche(2), len(chat_noche(1))) from _call_chat_noche_2

        mc_pensamiento "«Para eso me pagan.» Lo escribí yo, hace dos meses, en este mismo chat. Nino no se olvida de nada."

        $ chat_escribir(0, CHAT_NOCHE_MC[0], chat_noche(2))

        call chat_ver(chat_noche(3), len(chat_noche(2)) + 1) from _call_chat_noche_3

        mc_pensamiento "Lo contestó en medio segundo. Se estaba riendo."

    ## --- El nombre del grupo. Cobra «Yotsuba nunca lo cambió» (Cap. 1, Evento 6) ---

    call chat_ver(chat_noche(4), len(chat_noche(3))) from _call_chat_noche_4

    narrador "En menos de un minuto, el grupo se había llamado de cinco maneras distintas."

    mc_pensamiento "Se iban a pasar así toda la noche. Y todo, por una palabra que a mí no me molestaba."

    $ chat_escribir(0, CHAT_NOCHE_MC[1], chat_noche(4))

    call chat_ver(chat_noche(5), len(chat_noche(4)) + 1) from _call_chat_noche_5

    narrador "Después se quedaron calladas las cinco. Solo quedó un aviso: «Yotsuba está escribiendo...»"

    narrador "Y desaparecía. Y volvía a salir."

    play music main_theme_2 fadeout 2.5 fadein 2.5

    call chat_ver(chat_noche(6), len(chat_noche(5))) from _call_chat_noche_6

    narrador "Nadie añadió nada más."

    mc_pensamiento "Ese grupo lo creó Yotsuba el primer mes. Nunca le había querido cambiar el nombre."

    narrador "Donde antes ponía mi trabajo, ahora ponía mi nombre."

    narrador "Lo leí dos veces. La segunda me costó, porque la pantalla se veía borrosa."

    narrador "La limpié con la manga. Seguía borrosa."

    call chat_ver(chat_noche(7), len(chat_noche(6))) from _call_chat_noche_7

    narrador "Me reí solo, en mi cuarto, con la manga mojada."

    ## --- Lo que contesta. Sin puntos: guarda chat_cumple_respuesta para el Cap. 3 ---

    menu:

        mc_pensamiento "La noche de los boletines no supe qué contestarles. Esta vez sí."

        "Gracias por la comida.":

            $ chat_cumple_respuesta = "comida"

            $ chat_escribir(0, CHAT_NOCHE_MC[2], chat_noche(7))

            call chat_ver(chat_noche(7) + chat_noche_final("comida"), len(chat_noche(7)) + 1) from _call_chat_noche_8

            mc_pensamiento "Lo escribí como lo decía ella. Por la comida y por todo lo demás."

        "¿A qué hora es mañana?":

            $ chat_cumple_respuesta = "manana"

            $ chat_escribir(0, CHAT_NOCHE_MC[3], chat_noche(7))

            call chat_ver(chat_noche(7) + chat_noche_final("manana"), len(chat_noche(7)) + 1) from _call_chat_noche_9

            mc_pensamiento "La hora la pone el contrato, y me la sé de memoria. Solo quería que me la dijeran ellas."

        "Ya sé qué quiero para mi cumpleaños.":

            ## Cobra «Todavía no lo sé» (Mov. 10).

            $ chat_cumple_respuesta = "deseo"

            $ chat_escribir(0, CHAT_NOCHE_MC[4], chat_noche(7))

            call chat_ver(chat_noche(7) + chat_noche_final("deseo"), len(chat_noche(7)) + 1) from _call_chat_noche_10

            mc_pensamiento "Esta tarde me lo preguntó Yotsuba y no supe contestarle. Nunca pido nada."

            $ chat_escribir(0, CHAT_NOCHE_MC[5], chat_noche(7) + chat_noche_final("deseo"))

            call chat_ver(chat_noche(7) + chat_noche_final("deseo") + chat_noche_deseo(), len(chat_noche(7) + chat_noche_final("deseo")) + 1) from _call_chat_noche_11

            mc_pensamiento "Era lo único que quería. Y lo pedí."

    hide screen chat_grupo

    with dissolve

    $ quick_menu = True

    ## --- Las que tuvieron una cita cálida le escriben aparte (de ninguna a tres) ---

    if (ichika_visitada_cap2 and ichika_rama_cap2 == "calida") or (nino_visitada_cap2 and nino_rama_cap2 == "calida") or (miku_visitada_cap2 and miku_rama_cap2 == "calida") or (yotsuba_visitada_cap2 and yotsuba_rama_cap2 == "calida") or (itsuki_visitada_cap2 and itsuki_rama_cap2 == "calida"):

        narrador "Ya había dejado el celular en la mesa cuando volvió a vibrar. Esta vez no era el grupo."

        if ichika_visitada_cap2 and ichika_rama_cap2 == "calida":

            call chat_privado_ver("ichika", chat_noche_privado("ichika")) from _call_chat_noche_ichika

        if nino_visitada_cap2 and nino_rama_cap2 == "calida":

            call chat_privado_ver("nino", chat_noche_privado("nino")) from _call_chat_noche_nino

        if miku_visitada_cap2 and miku_rama_cap2 == "calida":

            call chat_privado_ver("miku", chat_noche_privado("miku")) from _call_chat_noche_miku

        if yotsuba_visitada_cap2 and yotsuba_rama_cap2 == "calida":

            call chat_privado_ver("yotsuba", chat_noche_privado("yotsuba")) from _call_chat_noche_yotsuba

        if itsuki_visitada_cap2 and itsuki_rama_cap2 == "calida":

            call chat_privado_ver("itsuki", chat_noche_privado("itsuki")) from _call_chat_noche_itsuki

        narrador "Contesté. Tardé más que con el grupo, y eso que escribí la mitad."

    ## --- Las dos fotos. Cobra «La otra deja fuera a alguien... Yo» y «Yotsuba dijo que salgo en la próxima» (Cap. 1) ---

    narrador "Puse la foto de hoy en la pantalla y apoyé el celular en el marco de la otra."

    $ renpy.scene()

    $ renpy.show("cumple_dos_fotos", what=album_dos_fotos(), tag="cumple_dos_fotos")

    with disolucion_lenta

    mc_pensamiento "Yotsuba me prometió que en la próxima salía yo."

    mc_pensamiento "Dos fotos, una al lado de la otra. Ahora salgo en las dos."

    mc "Buenas noches."

    narrador "Se lo dije a todos. A los de una foto y a los de la otra."

    narrador "Me dormí antes de que se apagara la pantalla."

    scene bg_negro
    with disolucion_lenta

    ## --- El álbum, mientras él duerme. Si se hace el ending, entra aquí: antes de la barra ---

    call album_cumple_final from _call_album_cumple_final

    jump cap2_barra

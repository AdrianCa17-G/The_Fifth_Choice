################################################################################
##  15_chat_grupo.rpy — Chat del grupo «¡Equipo Quintillizas + Tutor!»
##  Una sola pantalla para sus tres apariciones (debut en la interc. 4, decisión
##  del sábado en la interc. 6 y noche del Evento 6), alimentada por listas.
##
##  Uso:  call chat_ver(lista, desde)   → los mensajes desde `desde` entran con su
##        ritmo (los anteriores ya están: historial). Un clic completa el chat y
##        otro continúa. Al volver, el chat queda ATENUADO detrás de los diálogos.
##        hide screen chat_grupo + with dissolve para quitarlo.
##  Historial (U09): chat_antes() reconstruye lo anterior a esa lista y la pantalla lo
##        pone delante. Con el chat delante se sube con el dedo o la rueda; el clic,
##        estando arriba, baja a lo último, y el siguiente continúa.
##  Prueba: consola → jump chat_grupo_prueba
################################################################################

## --- Datos ---------------------------------------------------------------------
## Cada elemento es una tupla:
##   ("aviso", texto)          aviso del sistema, centrado
##   ("sale", h) / ("vuelve", h)   «h salió del grupo» / «Yotsuba añadió a h»
##   (h, texto) / (h, texto, foto)  mensaje; h = hermana o "mc". foto: "boletin",
##                                  "almohada", "grupo", "hoy" (la del 5 de mayo)
##   ("pausa", segundos)       espera más larga entre dos mensajes
##   ("borra", h)              el último mensaje de h pasa a «Se eliminó este mensaje»
##   ("capitulo", texto)       separador de capítulo (historial)
##   ("nombre", h, texto)      «h cambió el nombre del grupo a «texto»»; cambia también el encabezado

define CHAT_CORAZON = "{font=DejaVuSans.ttf}{size=+8}♥{/size}{/font}"

## Prioridad -1: 03_cap2_apertura.rpy los usa y carga antes que este archivo.
define -1 CHAT_CAP1 = ("capitulo", _("Capítulo 1"))
define -1 CHAT_CAP2 = ("capitulo", _("Capítulo 2"))

define CHAT_DEBUT = [
    ("aviso", _("Yotsuba creó el grupo «¡Equipo Quintillizas + Tutor!»")),
    ("aviso", _("Yotsuba te añadió")),
    ("yotsuba", _("¡¡¡Buenos días, equipo!!!")),
    ("yotsuba", _("¡Las cinco y nuestro sexto integrante! ¡¡Equipo completo!!")),
    ("yotsuba", _("¡Todo lo de estudiar, aquí! ¡¡Sin excepciones!!")),
    ("sale", "nino"),
    ("yotsuba", _("¿¿Nino??")),
]

## La semana hasta el sábado: Nino se sale tres veces y Yotsuba la mete tres veces
## (la primera salida es la del debut; la primera vuelta, la del beat de Nino).
define CHAT_SEMANA = CHAT_DEBUT + [
    ("vuelve", "nino"),
    ("yotsuba", _("¡¡Bienvenida de vuelta!!")),
    ("sale", "nino"),
    ("vuelve", "nino"),
    ("yotsuba", _("¡Ese botón no es para eso!")),
    ("sale", "nino"),
    ("vuelve", "nino"),
    ("yotsuba", _("¡Ya sé que lo silenciaste! ¡¡Igual cuenta!!")),
]

## Sábado: el mensaje del MC (mismos textos que el menú) y la respuesta de Yotsuba.
define CHAT_SABADO_OPCION = [
    [("mc", _("Duerman bien. Recuerden que no es el fin del mundo.")),
     ("yotsuba", _("¡¡Ella ya está lista!!"), "almohada")],
    [("mc", _("Confío en las cinco. Pase lo que pase el lunes.")),
     ("yotsuba", _("¡¡¡¡¡GRACIAS!!!!!!"))],
    [("mc", _("Si algo sale mal, la culpa es mía. Para eso me pagan.")),
     ("yotsuba", _("¡La culpa no se paga, se comparte!"))],
]

## Sábado: las demás, según clima_cap1. Cualquier otro clima: nadie más contesta.
define CHAT_SABADO_CLIMA = {
    "buena": [
        ("ichika", CHAT_CORAZON),
        ("ichika", _("jajaja")),
        ("nino", _("Qué dramático.")),
        ("pausa", 1.8),
        ("nino", _("Descansen.")),
        ("miku", "..."),
        ("miku", _("Gracias.")),
        ("itsuki", _("Recibido.")),
    ],
    "mixta": [
        ("ichika", CHAT_CORAZON),
        ("pausa", 0.9),
        ("borra", "ichika"),
        ("ichika", _("jajaja")),
        ("nino", _("Qué dramático.")),
    ],
}

define CHAT_TITULO = _("¡Equipo Quintillizas + Tutor!")

default chat_lista = []
default chat_n = 0
default chat_atenuado = False
default chat_opcion = 0
default chat_borrador = None          # ChatBorrador mientras el jugador escribe

init python:

    def chat_sabado(opcion, clima):
        """Historial de la semana + mensaje del MC + respuestas del sábado."""
        return CHAT_SEMANA + CHAT_SABADO_OPCION[opcion] + CHAT_SABADO_CLIMA.get(clima, [])

    def chat_e6(miku_calida):
        """Noche del Evento 6. El primero (la foto de la tarde) ya estaba: desde = 1.
        Miku pierde el «...» solo en la cálida (REVISION_MIKU_CAP1, P4)."""
        if miku_calida:
            miku = _("Sociales: cien.")
        else:
            miku = _("...Sociales: cien.")
        return [
            ("yotsuba", _("¡¡La foto de hoy!! ¡¡La próxima, con fotógrafo incluido!!"), "grupo"),
            ("yotsuba", _("¡¡¡CIEN EN JAPONÉS!!! ¡¡¡MIREN!!!"), "boletin"),
            ("yotsuba", _("¡¡Manden el suyo!! ¡¡Sin trampas!!")),
            ("ichika", _("Cien en matemáticas. Pueden aplaudir. Con moderación."), "boletin"),
            ("miku", miku, "boletin"),
            ("nino", _("Que conste que no me salí."), "boletin"),
            ("itsuki", _("Ciencias: cien. Es un dato, no una celebración."), "boletin"),
            ("yotsuba", _("¡¡¡ES UNA CELEBRACIÓN!!!")),
            ("itsuki", _("Está bien. Una celebración pequeña.")),
        ]

    def chat_antes(lista):
        """Todo lo del grupo anterior a `lista`, reconstruido con lo que la partida ya guarda."""
        antes = [CHAT_CAP1]
        if lista[:1] == CHAT_DEBUT[:1]:         # debut, semana y sábado: ya empiezan por el debut
            return antes
        antes = antes + chat_sabado(store.chat_opcion, store.clima_cap1)
        e6 = chat_e6(rama_de("miku") == "calida")
        if lista[:1] == e6[:1]:
            return antes
        antes = antes + e6
        if CHAT_CAP2 in lista:                  # el domingo: trae su propio separador
            return antes
        return antes + chat_cap2_domingo()      # cualquier chat posterior del Cap. 2

    def chat_nombre(quien):
        if quien == "mc":
            return store.nombre_jugador
        return quien.capitalize()

    def chat_titulo(lista, n):
        """El nombre del grupo después de lista[:n]: el último cambio o el de siempre."""
        titulo = CHAT_TITULO
        for item in lista[:n]:
            if item[0] == "nombre":
                titulo = item[2]
        return titulo

    def chat_titulo_size(titulo):
        """Un nombre largo baja de cuerpo para caber en el encabezado."""
        largo = len(renpy.substitute(__(titulo)))
        if largo <= 30:
            return 24
        if largo <= 35:
            return 20
        return 17

    def chat_filas(lista, n):
        """Agrupa lista[:n] en filas para la pantalla y dice quién está fuera.
        Fila: ("aviso", texto), ("capitulo", texto) o (quien, [(texto, foto), ...]) con mensajes seguidos."""
        filas = []
        fuera = set()
        for item in lista[:n]:
            tipo = item[0]
            if tipo == "pausa":
                continue
            if tipo == "sale":
                fuera.add(item[1])
                filas.append(("aviso", __("{} salió del grupo").format(__(chat_nombre(item[1])))))
                continue
            if tipo == "vuelve":
                fuera.discard(item[1])
                filas.append(("aviso", __("Yotsuba añadió a {}").format(__(chat_nombre(item[1])))))
                continue
            if tipo == "nombre":
                filas.append(("aviso", __("{} cambió el nombre del grupo a «{}»").format(__(chat_nombre(item[1])), __(item[2]))))
                continue
            if tipo in ("aviso", "capitulo"):
                filas.append((tipo, item[1]))
                continue
            if tipo == "borra":
                for fila in reversed(filas):
                    if fila[0] == item[1]:
                        fila[1][-1] = (_("Se eliminó este mensaje"), "borrado")
                        break
                continue
            foto = None
            if len(item) > 2:
                foto = item[2]
            if filas and filas[-1][0] == tipo:
                filas[-1][1].append((item[1], foto))
            else:
                filas.append((tipo, [(item[1], foto)]))
        return filas, fuera

    def chat_espera(item):
        """Cuánto tarda en llegar el siguiente después de este."""
        tipo = item[0]
        if tipo == "pausa":
            return item[1]
        if tipo in ("aviso", "capitulo", "sale", "vuelve", "borra"):
            return 0.7
        if tipo == "nombre":
            return 1.3
        if tipo == "mc":
            return 0.6
        espera = min(1.6, 0.5 + 0.03 * len(item[1]))
        if len(item) > 2:
            espera += 0.4
        return espera

    def chat_reproducir(desde):
        """Hace entrar chat_lista[desde:] con su ritmo. Un clic lo completa.
        Sin animación (estado final directo) en rollback o partida cargada, en modo
        saltar y con «Transiciones» apagado. Suena sfx_celular una vez por ráfaga
        (mensajes seguidos de la misma hermana): la primera a 1.5, las demás a
        0.75. El MC no suena."""
        lista = store.chat_lista
        if renpy.in_rollback() or renpy.is_skipping() or preferences.transitions == 0:
            store.chat_n = len(lista)
            return
        primero = True
        ultimo = None
        for k in range(desde, len(lista)):
            item = lista[k]
            quien = item[0]
            store.chat_n = k + 1
            if quien in PETALO_COLOR and quien != ultimo:
                if primero:
                    renpy.sound.play(audio.sfx_celular, relative_volume=1.5)
                    primero = False
                else:
                    renpy.sound.play(audio.sfx_celular, relative_volume=0.75)
            if quien != "pausa":
                ultimo = quien
            if renpy.pause(chat_espera(item)):
                store.chat_n = len(lista)
                return

    def chat_autocomprobar():
        """Asserts de los datos del chat. Consola: $ chat_autocomprobar()"""
        def cuenta(lista, tipo):
            return len([i for i in lista if i[0] == tipo])
        assert cuenta(CHAT_SEMANA, "sale") == 3, "Nino se sale 3 veces antes del sábado"
        assert cuenta(CHAT_SEMANA, "vuelve") == 3, "Yotsuba la mete 3 veces"
        filas, fuera = chat_filas(CHAT_DEBUT, len(CHAT_DEBUT))
        assert fuera == {"nino"}, "al acabar el debut Nino está fuera"
        filas, fuera = chat_filas(CHAT_SEMANA, len(CHAT_SEMANA))
        assert fuera == set(), "el sábado Nino está dentro"
        for calida in (True, False):
            e6 = chat_e6(calida)
            assert cuenta(e6, "sale") == 0, "en el E6 Nino no se sale"
        assert chat_e6(True)[4][1] == "Sociales: cien."
        assert chat_e6(False)[4][1] == "...Sociales: cien."
        for op in range(3):
            for clima in ("buena", "mixta", "mala"):
                lista = chat_sabado(op, clima)
                assert lista[len(CHAT_SEMANA)][0] == "mc", "el primero nuevo es el del MC"
                filas, fuera = chat_filas(lista, len(lista))
                assert fuera == set()
        filas, fuera = chat_filas(chat_sabado(0, "mixta"), len(chat_sabado(0, "mixta")))
        textos = [m[0] for f in filas if f[0] == "ichika" for m in f[1]]
        assert textos == ["Se eliminó este mensaje", "jajaja"], repr(textos)
        ## Historial (U09): qué va delante de cada chat, con el estado de la partida actual.
        sabado = [CHAT_CAP1] + chat_sabado(store.chat_opcion, store.clima_cap1)
        e6 = chat_e6(rama_de("miku") == "calida")
        for lista in (CHAT_DEBUT, CHAT_SEMANA, chat_sabado(1, "buena")):
            assert chat_antes(lista) == [CHAT_CAP1]
        for calida in (True, False):
            assert chat_antes(chat_e6(calida)) == sabado
            for lista in (chat_cap2_raiha(calida), chat_cap2_grupo_a(calida), chat_cap2_dormir(calida)):
                assert lista.count(CHAT_CAP2) == 1
                assert chat_antes(lista) == sabado + e6
        assert chat_antes([("yotsuba", "x")]) == sabado + e6 + chat_cap2_domingo()
        return True


## --- Medidas ---------------------------------------------------------------------
## El celular entero queda por encima de la caja de diálogo (que empieza en y 830):
## atenuado detrás de los diálogos, no tapa ni lo tapan.
define CHAT_W = 560
define CHAT_H = 790
define CHAT_Y = 16
define CHAT_BORDE = 14                 # bisel del celular
define CHAT_CAB = 104                  # alto del encabezado
define CHAT_BARRA = 64                 # alto de la barra de escribir
define CHAT_LISTA_W = CHAT_W - 2 * CHAT_BORDE - 28
define CHAT_LISTA_H = CHAT_H - 2 * CHAT_BORDE - CHAT_CAB - CHAT_BARRA - 20
define CHAT_LISTA_AIRE = 44            # al subir del todo, lo primero no queda bajo el degradado
define CHAT_GLOBO_W = 340
define CHAT_NEUTRO = "#D9D2E6"
## Cap. 2 (ui_estilo "album", U06): el celular es una captura impresa pegada en el
## álbum. Mismas medidas, ritmos y sonidos; cambian colores y carcasa.
define CHAT_PAPEL = "#F7F0E4"           # = PAPEL_COLOR de generar_ui.py
define CHAT_TINTA = "#3E2E24"           # = CORCHO_TINTA

init python:

    def chat_redondo(color, radio=14, alpha=1.0):
        """Rectángulo redondeado del color dado, a partir de opcion_neutra (radio 28)."""
        z = radio / 28.0
        return Frame(Transform("ui/opcion_neutra.png", zoom=z, matrixcolor=TintMatrix(color), alpha=alpha),
                     radio, radio, radio, radio)

    ## Foto de perfil: la cara de su chibi (images/chibis, 512×512) en un círculo de su color.
    ## Valor: (expresión, y del centro de la cara en el PNG).
    CHAT_PERFIL = {
        "ichika":  ("feliz", 205),
        "nino":    ("neutral", 222),
        "miku":    ("neutral", 205),
        "yotsuba": ("feliz", 190),
        "itsuki":  ("feliz", 190),
    }

    def chat_foto_perfil(quien, lado):
        expresion, cy = CHAT_PERFIL[quien]
        cara = Transform(MJ_CHIBI_RUTA + quien + "_" + expresion + ".png", crop=(161, cy - 85, 190, 190), xysize=(lado, lado))
        fondo = Transform("ui/hub_sello_fondo.png", matrixcolor=TintMatrix(ui_mezclar(PETALO_COLOR[quien], CORT_FONDO, 0.45)), xysize=(lado, lado))
        disco = Transform("ui/hub_sello_fondo.png", xysize=(lado, lado))
        return AlphaMask(Fixed(fondo, cara, xysize=(lado, lado)), disco)

    def chat_degradado(color=CORT_FONDO):
        """Lo viejo se pierde por arriba: franjas del fondo, de opacas a transparentes."""
        capas = []
        for k in range(10):
            capas.append(Transform(Solid(color), xsize=CHAT_LISTA_W, ysize=6, ypos=k * 6, alpha=0.95 - k * 0.095))
        return Fixed(*capas, xysize=(CHAT_LISTA_W, 60))


init python:

    import pygame

    class ChatScroll(renpy.display.behavior.Adjustment):
        """El scroll de la lista. Abajo, sigue abajo cuando llega un mensaje; si se está
        leyendo arriba, no se mueve."""

        def __init__(self):
            super(ChatScroll, self).__init__(range=1, value=1, ranged=chat_scroll_crece)
            self.abajo = True

        def change(self, value, end_animation=True):
            rv = super(ChatScroll, self).change(value, end_animation)
            self.abajo = (self.value >= self.range)
            return rv

        def bajar(self):
            self.end_animation(instantly=True)
            self.change(self.range)

    def chat_scroll_crece(scroll):
        if scroll.abajo:
            scroll.value = scroll.range

    def chat_clic(scroll):
        """Clic de continuar: arriba, baja a lo último y no continúa; abajo, sigue su camino."""
        ## Tras arrastrar, el foco se queda en la lista y espacio/Enter no continuarían.
        if isinstance(renpy.display.focus.get_focused(), renpy.display.viewport.Viewport):
            renpy.display.focus.mouse_handler(None, -1, -1)
        if not scroll.abajo:
            scroll.bajar()
            raise renpy.IgnoreEvent()

    class ChatBorrador(renpy.Displayable):
        """El mensaje a medio escribir, en la barra. Sale solo, letra a letra; cada toque o
        tecla adelanta unas cuantas, así que parece que escribe el jugador y nadie se atasca."""

        LETRA = 0.07            # segundos por letra
        EMPUJE = 3              # letras por toque o tecla

        def __init__(self, texto, tinta, ancho, entero=False):
            super(ChatBorrador, self).__init__()
            self.texto = texto
            self.tinta = tinta
            self.ancho = ancho
            self.letras = float(len(texto)) if entero else 0.0
            self.listo = entero
            self.antes = None

        def render(self, width, height, st, at):
            if self.antes is not None and st > self.antes:
                self.letras += (st - self.antes) / self.LETRA
            self.antes = st
            if self.letras >= len(self.texto) and not self.listo:
                self.listo = True
                renpy.restart_interaction()         # enciende el botón de enviar
            cursor = "|" if int(st * 2) % 2 == 0 else ""
            t = Text(self.texto[:int(self.letras)] + cursor, size=19, color=self.tinta, layout="nobreak", substitute=False)
            r = renpy.render(t, 4000, height, st, at)
            rv = renpy.Render(self.ancho, r.height)
            ## Si no cabe, se ve el final, como en un celular.
            rv.blit(r, (min(0, self.ancho - 8 - r.width), 0))
            renpy.redraw(self, 0.25 if self.listo else 0.03)
            return rv.subsurface((0, 0, self.ancho, r.height))

        def event(self, ev, x, y, st):
            if renpy.display.focus.get_grab() is not None:      # se está arrastrando la lista
                return None
            letra = getattr(ev, "unicode", "")
            tecla = ev.type == pygame.KEYDOWN and letra and letra.isprintable()
            if self.listo:
                ## Quien sigue tecleando no debe disparar atajos (H, S, F...); el espacio envía.
                if tecla and letra != " ":
                    raise renpy.IgnoreEvent()
                return None
            if tecla or renpy.map_event(ev, "dismiss"):
                self.letras += self.EMPUJE
                renpy.redraw(self, 0)
                raise renpy.IgnoreEvent()

    def chat_escribir(opcion, mensaje=None, previos=None):
        """El jugador escribe y envía el mensaje que eligió. Devuelve la opción.
        Sábado (Cap. 1): chat_escribir(0-2). En cualquier otro chat, `mensaje` es la tupla
        ("mc", texto) y `previos`, la lista de lo que ya se ve.
        En rollback, al cargar o con «Transiciones» apagado sale ya escrito; saltando, pasa."""
        if mensaje is None:
            mensaje = CHAT_SABADO_OPCION[opcion][0]
            previos = CHAT_SEMANA
        ventana = store._window
        store._window = False
        store.chat_atenuado = False
        tinta = "#FFF8FC"
        if store.ui_estilo == "album":
            tinta = CHAT_TINTA
        entero = renpy.in_rollback() or preferences.transitions == 0
        store.chat_borrador = ChatBorrador(__(mensaje[1]), tinta, CHAT_LISTA_W - 64 - 40, entero)
        renpy.pause()
        store.chat_borrador = None
        store.chat_lista = previos + [mensaje]
        store.chat_n = len(store.chat_lista)
        if not (entero or renpy.is_skipping()):
            renpy.pause(chat_espera(mensaje))
        store.chat_atenuado = True
        store._window = ventana
        return opcion

    ## Auto no cierra el chat mientras se lee arriba ni envía un mensaje a medio escribir.
    chat_afm_previo = config.afm_callback

    def chat_afm():
        pantalla = renpy.get_screen("chat_grupo")
        if pantalla and not pantalla.scope["scroll"].abajo:
            return False
        if store.chat_borrador and not store.chat_borrador.listo:
            return False
        return chat_afm_previo is None or chat_afm_previo()

    config.afm_callback = chat_afm


transform chat_entra:
    alpha 0.0 yoffset 14
    ease 0.25 alpha 1.0 yoffset 0

## El botón de enviar, cuando el mensaje ya está escrito.
transform chat_pulso:
    xanchor 0.5 yanchor 0.5
    ease 0.45 zoom 1.16
    ease 0.45 zoom 1.0
    repeat

transform chat_velo:
    on appear:
        alpha 1.0
    on show:
        alpha 0.0
        ease 0.4 alpha 1.0
    on hide:
        ease 0.3 alpha 0.0


## --- Piezas ------------------------------------------------------------------------

## Avatar: la flor en el color de la hermana; el MC, su inicial (nunca una cara).
screen chat_avatar(quien, lado=36):
    fixed:
        xysize (lado, lado)
        if quien == "mc":
            add Transform("ui/hub_sello_fondo.png", matrixcolor=TintMatrix(CHAT_NEUTRO), xysize=(lado, lado))
            text ui_mayus(nombre_jugador[:1]):
                align (0.5, 0.5)
                font gui.name_text_font
                size int(lado * 0.55)
                color "#2B1B3F"
        else:
            add chat_foto_perfil(quien, lado)

## Boletín en miniatura: los números no se leen.
screen e6_chat_foto(quien):

    $ color = PETALO_COLOR[quien]

    fixed:
        xysize (120, 76)
        add Solid("#F6EEDC")
        add Solid(color, xsize=120, ysize=14)
        add Solid("#B9B1A0", xsize=84, ysize=4) xpos 12 ypos 26
        add Solid("#B9B1A0", xsize=96, ysize=4) xpos 12 ypos 38
        add Solid("#B9B1A0", xsize=70, ysize=4) xpos 12 ypos 50
        add Transform("ui/flor.png", matrixcolor=TintMatrix("#D35443"), zoom=0.4) xpos 84 ypos 40

## La almohada de Yotsuba, con cara dibujada.
screen chat_foto_almohada():
    fixed:
        xysize (160, 100)
        add Solid("#2E3A5C")
        add chat_redondo("#F3EEFA", 18):
            xysize (124, 64)
            align (0.5, 0.55)
        text "{font=DejaVuSans.ttf}•◡•{/font}":
            align (0.5, 0.56)
            size 26
            color "#3A2A55"

## La foto de la tarde: el CG en pequeño.
screen chat_foto_grupo():
    add Transform("cg_cinco_aprobadas", xysize=(224, 126))

## La foto del 5 de mayo (Cap. 2, Mov. 19 y 21). Sin archivo, una lámina lisa.
screen chat_foto_hoy():
    $ ruta = ALBUM_CUMPLE_HOY.get(clima_cap2, ALBUM_CUMPLE_HOY["amigo"])
    if renpy.loadable(ruta):
        add Transform(ruta, xysize=(224, 126), fit="cover")
    else:
        add Transform("ui/album/polaroid_foto.png", xysize=(224, 126), matrixcolor=TintMatrix("#F2D9A8"))

screen chat_globo(texto, foto, fondo, tinta, quien):
    frame:
        background chat_redondo(fondo, 16)
        padding (16, 10, 16, 10)
        xmaximum CHAT_GLOBO_W
        vbox:
            spacing 8
            if foto == "boletin":
                use e6_chat_foto(quien)
            elif foto == "almohada":
                use chat_foto_almohada
            elif foto == "grupo":
                use chat_foto_grupo
            elif foto == "hoy":
                use chat_foto_hoy
            if foto == "borrado":
                text texto:
                    size 19
                    italic True
                    color tinta
            else:
                text texto:
                    size 21
                    color tinta
                    line_spacing 2

screen chat_fila_hermana(quien, mensajes):
    $ color = PETALO_COLOR[quien]
    ## Cap. 2 (ui_estilo "album"): globos de papel teñido y tinta.
    $ color_nombre = color
    $ fondo_globo = ui_mezclar(color, CORT_FONDO, 0.62)
    $ tinta_globo = "#FFF8FC"
    $ fondo_borrado = ui_mezclar(color, CORT_FONDO, 0.85)
    $ tinta_borrado = "#B9B0C9"
    if ui_estilo == "album":
        $ color_nombre = TARJETA_TONO[quien]
        $ fondo_globo = ui_mezclar(color, CHAT_PAPEL, 0.55)
        $ tinta_globo = CHAT_TINTA
        $ fondo_borrado = ui_mezclar(color, CHAT_PAPEL, 0.85)
        $ tinta_borrado = "#8E86A0"
    hbox:
        spacing 10
        use chat_avatar(quien, 46)
        vbox:
            spacing 5
            text chat_nombre(quien):
                font gui.name_text_font
                size 18
                color color_nombre
            for texto, foto in mensajes:
                if foto == "borrado":
                    use chat_globo(texto, foto, fondo_borrado, tinta_borrado, quien)
                else:
                    use chat_globo(texto, foto, fondo_globo, tinta_globo, quien)

screen chat_fila_mc(mensajes):
    $ color_nombre = CHAT_NEUTRO
    if ui_estilo == "album":
        $ color_nombre = CHAT_TINTA
    hbox:
        xalign 1.0
        spacing 10
        vbox:
            spacing 5
            text "[nombre_jugador]":
                xalign 1.0
                font gui.name_text_font
                size 18
                color color_nombre
            for texto, foto in mensajes:
                frame:
                    xalign 1.0
                    background chat_redondo(CHAT_NEUTRO, 16)
                    padding (16, 10, 16, 10)
                    xmaximum CHAT_GLOBO_W
                    text texto:
                        size 21
                        color "#2B1B3F"
                        line_spacing 2
        use chat_avatar("mc")

screen chat_aviso(texto):
    $ fondo_aviso = ui_mezclar(CORT_FONDO, "#FFFFFF", 0.12)
    $ tinta_aviso = "#E8DFF5"
    if ui_estilo == "album":
        $ fondo_aviso = ui_mezclar(CHAT_PAPEL, CHAT_TINTA, 0.10)
        $ tinta_aviso = CHAT_TINTA
    frame:
        xalign 0.5
        background chat_redondo(fondo_aviso, 14)
        padding (16, 6, 16, 6)
        xmaximum 440
        text texto:
            size 17
            color tinta_aviso
            text_align 0.5
            xalign 0.5


## Separador de capítulo: el nombre entre dos líneas finas.
screen chat_separador(texto):
    $ tinta_sep = "#CFC6E0"
    if ui_estilo == "album":
        $ tinta_sep = CHAT_TINTA
    hbox:
        xalign 0.5
        spacing 14
        add Solid(tinta_sep, xsize=110, ysize=1, alpha=0.45) yalign 0.5
        text texto:
            font gui.name_text_font
            size 19
            color tinta_sep
            yalign 0.5
        add Solid(tinta_sep, xsize=110, ysize=1, alpha=0.45) yalign 0.5

## Barrita: fina y sin texto; solo avisa de que hay más. No sale si todo cabe.
style chat_barrita is vscrollbar:
    xsize 5
    base_bar Solid("#8E86A033")
    thumb Solid("#8E86A0CC")
    unscrollable "hide"
    keyboard_focus False


## --- La pantalla ---------------------------------------------------------------------

screen chat_grupo():

    zorder -5

    default degradado = chat_degradado()
    default degradado_album = chat_degradado(CHAT_PAPEL)

    ## Lo de antes (U09) va delante. Lo que ya estaba al abrir no se anima.
    $ antes = chat_antes(chat_lista)
    $ filas, fuera = chat_filas(antes + chat_lista, len(antes) + chat_n)
    $ titulo = chat_titulo(antes + chat_lista, len(antes) + chat_n)
    default viejas = len(filas)
    default scroll = ChatScroll()

    ## Atenuado, siempre en lo último: es de lo que hablan los diálogos.
    if chat_atenuado:
        $ scroll.bajar()
    else:
        key "dismiss" action Function(chat_clic, scroll) capture False

    $ miembros = 6 - len(fuera)

    ## Cap. 2 (ui_estilo "album"): captura impresa pegada en el álbum.
    $ es_album = (ui_estilo == "album")
    $ cab_fondo = ui_mezclar(CORT_FONDO, "#FFFFFF", 0.07)
    $ cab_linea = CHAT_NEUTRO
    $ cab_tinta = "#FFF8FC"
    $ cab_sub = "#CFC6E0"
    $ barra_fondo = ui_mezclar(CORT_FONDO, "#FFFFFF", 0.08)
    $ barra_tinta = "#8E86A0"
    if es_album:
        $ cab_fondo = ui_mezclar(CHAT_PAPEL, CHAT_TINTA, 0.07)
        $ cab_linea = CHAT_TINTA
        $ cab_tinta = CHAT_TINTA
        $ cab_sub = ui_mezclar(CHAT_TINTA, CHAT_PAPEL, 0.35)
        $ barra_fondo = ui_mezclar(CHAT_PAPEL, CHAT_TINTA, 0.08)
        $ barra_tinta = ui_mezclar(CHAT_TINTA, CHAT_PAPEL, 0.45)

    add Solid("#0B0712C8")

    fixed:
        xalign 0.5
        ypos CHAT_Y
        xysize (CHAT_W, CHAT_H)

        if es_album:
            ## Sombra leve, borde blanco de foto y la pantalla de papel.
            add chat_redondo("#000000", 20, 0.22) xpos 6 ypos 8 xysize (CHAT_W, CHAT_H)
            add chat_redondo("#FBF8F2", 20) xysize (CHAT_W, CHAT_H)
            ## Crop: dentro de un fixed, Tile llena todo el padre aunque lleve size.
            add Crop((0, 0, CHAT_W - 2 * CHAT_BORDE, CHAT_H - 2 * CHAT_BORDE), Tile("ui/album/papel.png")) xpos CHAT_BORDE ypos CHAT_BORDE
        else:
            ## Carcasa y pantalla ciruela
            add chat_redondo("#120A1C", 44) xysize (CHAT_W, CHAT_H)
            add Frame(Transform("ui/opcion_marco.png", zoom=44 / 28.0, matrixcolor=TintMatrix(CHAT_NEUTRO), alpha=0.35), 44, 44, 44, 44) xysize (CHAT_W, CHAT_H)
            add chat_redondo(CORT_FONDO, 32) xpos CHAT_BORDE ypos CHAT_BORDE xysize (CHAT_W - 2 * CHAT_BORDE, CHAT_H - 2 * CHAT_BORDE)

        ## Flor de agua
        add Transform("ui/flor.png", zoom=6.0, alpha=0.05, matrixcolor=TintMatrix(C_ICHIKA)) xalign 0.5 ypos (CHAT_BORDE + CHAT_CAB + 90)

        ## Encabezado: avatar del grupo, nombre y los seis miembros
        fixed:
            xpos CHAT_BORDE
            ypos CHAT_BORDE
            xysize (CHAT_W - 2 * CHAT_BORDE, CHAT_CAB)

            add chat_redondo(cab_fondo, 32) xysize (CHAT_W - 2 * CHAT_BORDE, CHAT_CAB)
            add Solid(cab_fondo) ypos (CHAT_CAB - 34) xysize (CHAT_W - 2 * CHAT_BORDE, 34)
            add Solid(cab_linea, xsize=CHAT_W - 2 * CHAT_BORDE, ysize=1, alpha=0.18) ypos (CHAT_CAB - 1)

            fixed:
                xpos 18
                yalign 0.5
                xysize (60, 60)
                add Transform("ui/hub_sello_fondo.png", matrixcolor=TintMatrix(ui_mezclar(C_YOTSUBA, CORT_FONDO, 0.55)), xysize=(60, 60))
                add Transform("ui/flor.png", matrixcolor=TintMatrix("#FFF8FC"), xysize=(40, 40)) align (0.5, 0.5)

            vbox:
                xpos 92
                yalign 0.5
                spacing 6
                text titulo:
                    font gui.name_text_font
                    size chat_titulo_size(titulo)
                    color cab_tinta
                hbox:
                    spacing 4
                    for h in PETALO_ORDEN:
                        if h in fuera:
                            add Transform("ui/flor.png", matrixcolor=TintMatrix("#8E8A96"), alpha=0.35, xysize=(22, 22)) yalign 0.5
                        else:
                            add Transform("ui/flor.png", matrixcolor=TintMatrix(PETALO_COLOR[h]), xysize=(22, 22)) yalign 0.5
                    use chat_avatar("mc", 22)
                    null width 8
                    text __("{} miembros").format(miembros):
                        yalign 0.5
                        size 16
                        color cab_sub

        ## Mensajes: pegados abajo; lo viejo se va por arriba (el viewport recorta).
        ## Solo se desplaza con el chat delante: la rueda, atenuado, es «Atrás».
        viewport:
            xpos (CHAT_BORDE + 14)
            ypos (CHAT_BORDE + CHAT_CAB + 10)
            xysize (CHAT_LISTA_W, CHAT_LISTA_H)
            yadjustment scroll
            mousewheel (not chat_atenuado)
            draggable (not chat_atenuado)

            frame:
                background None
                padding (0, CHAT_LISTA_AIRE, 0, 0)
                xsize CHAT_LISTA_W
                yminimum CHAT_LISTA_H

                vbox:
                    yalign 1.0
                    xsize CHAT_LISTA_W
                    spacing 14

                    for k, fila in enumerate(filas):
                        if fila[0] == "capitulo":
                            fixed:
                                xsize CHAT_LISTA_W
                                yfit True
                                use chat_separador(fila[1])
                        elif fila[0] == "aviso":
                            fixed at (chat_entra if k >= viejas else None):
                                xsize CHAT_LISTA_W
                                yfit True
                                use chat_aviso(fila[1])
                        elif fila[0] == "mc":
                            fixed at (chat_entra if k >= viejas else None):
                                xsize CHAT_LISTA_W
                                yfit True
                                use chat_fila_mc(fila[1])
                        else:
                            fixed at (chat_entra if k >= viejas else None):
                                fit_first True
                                use chat_fila_hermana(fila[0], fila[1])

        if es_album:
            add degradado_album xpos (CHAT_BORDE + 14) ypos (CHAT_BORDE + CHAT_CAB + 10)
        else:
            add degradado xpos (CHAT_BORDE + 14) ypos (CHAT_BORDE + CHAT_CAB + 10)

        if not chat_atenuado:
            vbar adjustment scroll:
                style "chat_barrita"
                xpos (CHAT_BORDE + 14 + CHAT_LISTA_W + 5)
                ypos (CHAT_BORDE + CHAT_CAB + 10)
                ysize CHAT_LISTA_H

        ## Barra de escribir: decorativa, salvo cuando el jugador escribe (chat_escribir)
        fixed:
            xpos (CHAT_BORDE + 14)
            ypos (CHAT_H - CHAT_BORDE - CHAT_BARRA)
            xysize (CHAT_LISTA_W, CHAT_BARRA - 12)
            add chat_redondo(barra_fondo, 24) xysize (CHAT_LISTA_W - 64, CHAT_BARRA - 12)
            if chat_borrador:
                add chat_borrador xpos 22 yalign 0.5
            else:
                text _("Mensaje"):
                    xpos 22
                    yalign 0.5
                    size 19
                    color barra_tinta
            fixed:
                xalign 1.0
                xysize (CHAT_BARRA - 12, CHAT_BARRA - 12)
                if chat_borrador and chat_borrador.listo:
                    add Transform("ui/hub_sello_fondo.png", matrixcolor=TintMatrix(C_ICHIKA), xysize=(CHAT_BARRA - 12, CHAT_BARRA - 12)) at chat_pulso:
                        pos ((CHAT_BARRA - 12) // 2, (CHAT_BARRA - 12) // 2)
                else:
                    add Transform("ui/hub_sello_fondo.png", matrixcolor=TintMatrix(ui_mezclar(C_ICHIKA, CORT_FONDO, 0.35)), xysize=(CHAT_BARRA - 12, CHAT_BARRA - 12))
                add Transform("ui/flor.png", matrixcolor=TintMatrix("#FFF8FC"), xysize=(30, 30)) align (0.5, 0.5)

        ## Las dos washi que la pegan al álbum (de Yotsuba: el grupo es suyo).
        if es_album:
            add "ui/album/washi_yotsuba.png" at prog_washi((40, 22), -38)
            add "ui/album/washi_yotsuba.png" at prog_washi((CHAT_W - 40, 22), 38)

        ## Atenuado: detrás de los diálogos
        if es_album:
            showif chat_atenuado:
                add chat_redondo("#05030A", 20, 0.62) xysize (CHAT_W, CHAT_H) at chat_velo
        else:
            showif chat_atenuado:
                add chat_redondo("#05030A", 44, 0.62) xysize (CHAT_W, CHAT_H) at chat_velo


## --- Etiquetas -------------------------------------------------------------------------

## lista: los mensajes. desde: cuántos ya estaban (historial, sin animar ni sonar).
label chat_ver(lista, desde=0):

    $ chat_lista = lista
    $ chat_atenuado = False
    window hide

    if not renpy.get_screen("chat_grupo"):
        $ chat_n = desde
        show screen chat_grupo
        with Dissolve(0.4)

    $ chat_reproducir(desde)

    ## Clic para continuar (el chat ya está entero).
    $ renpy.pause()

    $ chat_atenuado = True
    window auto

    return


## PRUEBA — consola (Shift+O): jump chat_grupo_prueba
## Recorre las tres apariciones: debut, sábado (3 mensajes × 3 climas) y Evento 6
## (Miku cálida y no cálida). No escribe variables de ruta ni puntos; el historial del
## Evento 6 sale con las de la partida (chat_opcion, clima_cap1).
label chat_grupo_prueba:

    $ chat_autocomprobar()
    $ quick_menu = False
    scene bg_cuarto_mc
    with fade
    play music hogar fadein 1.0 volume 0.7

    narrador "Prueba del chat · 1 · Debut (interconexión 4)."

    call chat_ver(CHAT_DEBUT) from _call_chat_ver_4
    narrador "Debut: Nino fuera, 5 miembros."
    hide screen chat_grupo
    with dissolve

    $ chat_prueba_op = 0
    while chat_prueba_op < 3:
        $ chat_prueba_cl = 0
        while chat_prueba_cl < 3:
            $ chat_prueba_clima = ["buena", "mixta", "mala"][chat_prueba_cl]
            narrador "Sábado · mensaje [chat_prueba_op] · clima [chat_prueba_clima]."
            call chat_ver(CHAT_SEMANA, len(CHAT_SEMANA)) from _call_chat_ver_5
            narrador "Historial: tres salidas, tres vueltas."
            call chat_ver(chat_sabado(chat_prueba_op, chat_prueba_clima), len(CHAT_SEMANA)) from _call_chat_ver_6
            narrador "Fin del sábado [chat_prueba_op] / [chat_prueba_clima]."
            hide screen chat_grupo
            with dissolve
            $ chat_prueba_cl += 1
        $ chat_prueba_op += 1

    narrador "Evento 6 · Miku cálida."
    call chat_ver(chat_e6(True), 1) from _call_chat_ver_7
    narrador "Nino no se había salido. Ni una vez en toda la semana de exámenes."
    hide screen chat_grupo
    with dissolve

    narrador "Evento 6 · Miku tibia, fría o no visitada."
    call chat_ver(chat_e6(False), 1) from _call_chat_ver_8
    narrador "Fin de la prueba."
    hide screen chat_grupo
    with dissolve

    $ quick_menu = True
    return

## PRUEBA — consola (Shift+O): jump chat_album_prueba
## Variante álbum del Cap. 2 (U06) con chats del Cap. 1 de ejemplo: el chat del
## Cap. 2 lo escribe G13 y lo integra C07. No escribe variables de ruta. El primero
## hace de chat posterior del Cap. 2: lleva delante el historial entero (U09).
## Texto con renpy.say: no genera líneas que traducir.
label chat_album_prueba:

    $ chat_prueba_estilo = ui_estilo
    $ ui_estilo = "album"
    $ quick_menu = False
    scene bg_cuarto_mc
    with fade

    $ renpy.say(narrador, "PRUEBA · chat en estilo álbum · debut.")
    call chat_ver([("aviso", "PRUEBA · estilo álbum")] + CHAT_DEBUT) from _call_chat_ver_album_1
    $ renpy.say(narrador, "PRUEBA · atenuado detrás del diálogo.")
    hide screen chat_grupo
    with dissolve

    $ renpy.say(narrador, "PRUEBA · mensaje del MC y uno borrado.")
    call chat_ver(chat_sabado(0, "mixta"), len(CHAT_SEMANA)) from _call_chat_ver_album_3
    hide screen chat_grupo
    with dissolve

    $ renpy.say(narrador, "PRUEBA · fotos y Miku cálida.")
    call chat_ver(chat_e6(True), 1) from _call_chat_ver_album_2
    $ renpy.say(narrador, "Fin de la prueba.")
    hide screen chat_grupo
    with dissolve

    $ ui_estilo = chat_prueba_estilo
    $ quick_menu = True
    return

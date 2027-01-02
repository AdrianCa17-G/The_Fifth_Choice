################################################################################
##  THE FIFTH CHOICE — Fan Visual Novel
##  Archivo: 00_definiciones.rpy   (FASE 0 — Nucleo del proyecto)
##  Motor: Ren'Py 8.5.3
##
##  Aqui vive TODO lo que no es narrativa y lo comparte mas de un capitulo:
##  personajes, variables, fondos, sprites, CG reutilizados, transforms,
##  audio, funciones de apoyo, la pantalla de nombre y `label start`.
##
##  Los archivos de capitulo contienen SOLO su `label` y sus CG propios.
##  Si un CG acaba usandose en un segundo capitulo, sube aqui.
################################################################################

################################################################################
##  1. PERSONAJES
################################################################################

define C_ICHIKA  = "#FFB7C5"
define C_NINO    = "#C39BD3"
define C_MIKU    = "#5DADE2"
define C_YOTSUBA = "#58D68D"
define C_ITSUKI  = "#EC7063"

## --- Protagonista ---------------------------------------------------------

default decision_hermana = None
default decision_pistas = ["calida", "tibia", "fria"]
default decision_orden = []          # posición de cada opción en pantalla (lo sortea decision_peso)
default decision_titulo = ""
default decision_motivo = ""
default decision_saltando = False   # lo apunta decision_peso(): el menú corta el modo saltar antes

define mc = ui_personaje("[nombre_jugador]", "#F2F3F4")

## Pensamientos: hoja de libreta crema con tinta oscura.
define mc_pensamiento = Character(
    None,
    what_color="#2F2A44",
    what_font=gui.libreta_font,
    what_size=gui.libreta_text_size,
    what_xpos=150,
    what_xsize=1100,
    window_style="caja",
    window_background="ui/libreta.png",
    show_tipo="pensamiento",
    ctc="ctc_libreta",
    ctc_position="nestled"
)

## Narrador: caja oscura translúcida, texto claro.
define narrador = Character(
    None,
    what_color="#E6E0F0",
    window_style="caja",
    window_background="ui/caja_narrador.png",
    show_tipo="narrador",
    ctc="ctc_claro",
    ctc_position="nestled"
)

## El narrador INTERNO de Ren'Py (sin la "d"). Lo usan las cajas vacías de las
## transiciones y las preguntas de los menu:. Tiene que verse igual que el tuyo.
define narrator = Character(
    None,
    what_color="#E6E0F0",
    window_style="caja",
    window_background="ui/caja_narrador.png",
    show_tipo="narrador",
    ctc="ctc_claro",
    ctc_position="nestled"
)

## El profesor reutiliza la caja del narrador, pero con placa de nombre.
define profe = Character(
    _("Profesor"),
    what_color="#E6E0F0",
    window_style="caja",
    window_background="ui/caja_narrador.png",
    show_tipo="narrador",
    show_placa="#C9C3D6",
    show_tinta="#2B2B35",
    ctc="ctc_claro",
    ctc_position="nestled"
)

## --- Las quintillizas -----------------------------------------------------
define ichika  = ui_personaje(_("Ichika"),  C_ICHIKA,  "ichika",  "ui/deco_ichika.png")
define nino    = ui_personaje(_("Nino"),    C_NINO,    "nino",    "ui/deco_nino.png")
define miku    = ui_personaje(_("Miku"),    C_MIKU,    "miku",    "ui/deco_miku.png")
define yotsuba = ui_personaje(_("Yotsuba"), C_YOTSUBA, "yotsuba", "ui/deco_yotsuba.png")
define itsuki  = ui_personaje(_("Itsuki"),  C_ITSUKI,  "itsuki",  "ui/deco_itsuki.png")

## Sin pétalo a propósito: el jugador todavía no sabe que son cinco.
define itsuki_inicio = ui_personaje(_("Estudiante Nueva"), C_ITSUKI)

## Las cinco a la vez: se encienden los cinco pétalos, cada uno con su color.
define quintillizas = ui_personaje(_("Las quintillizas"), "#F4D03F", "todas")
define voz          = ui_personaje("???", "#95A5A6")

## Voz interior de cada hermana (Evento 6): caja de su color, sin placa.
define ichika_int  = ui_interior(C_ICHIKA,  "ichika")
define nino_int    = ui_interior(C_NINO,    "nino")
define miku_int    = ui_interior(C_MIKU,    "miku")
define yotsuba_int = ui_interior(C_YOTSUBA, "yotsuba")
define itsuki_int  = ui_interior(C_ITSUKI,  "itsuki")

## --- Secundarios ----------------------------------------------------------
define isanari = ui_personaje(_("Isanari"), "#A9925C")
define raiha   = ui_personaje(_("Raiha"),   "#F5B7B1")
define maruo   = ui_personaje(_("Maruo"),   "#9AA7A8")

## Secundarios de una sola cita del Cap. 2, sin sprite: verdulero y vendedor en
## «La receta» (Nino), puestera en «La deuda» (Itsuki).
define verdulero = ui_personaje(_("Verdulero"), "#A39482")
define vendedor  = ui_personaje(_("Vendedor"),  "#8E8A7A")
define puestera  = ui_personaje(_("Puestera"),  "#A08C7A")

## --- Miku en el Cap. 2 -----------------------------------------------------
## Sus líneas van sin «...» y se lo añade al decirlas si su última rama no es
## cálida: la de la cita del Cap. 2 si ya pasó; si no, la del Cap. 1.
init python:
    class HablanteMikuC2(ADVCharacter):
        def __call__(self, what, *args, **kwargs):
            if marca_beat("miku") != "calida":
                what = "..." + what
            return ADVCharacter.__call__(self, what, *args, **kwargs)

define miku_c2 = HablanteMikuC2(kind=miku)

## NOTA DE ASSETS:
## En escenas grupales el protagonista aparece como silueta oscura.
## Cuando tengas el asset, descomenta y ajusta la ruta:
# image futaro_silueta = "images/sprites/futaro_silueta.webp"


################################################################################
##  2. VARIABLES
################################################################################

## --- Identidad del jugador ---------------------------------------------------
default nombre_jugador = "Futaro"

## Motivo para aceptar el trabajo (menú de sabor del prólogo). No es un punto.
default mc_motivo = "dinero"

## --- Puntos de afinidad ------------------------------------------------------
## El jugador los ve SOLO en la barra de cierre de capítulo
## (14_progreso_chicas.rpy), como porcentaje = puntos × 10. El diálogo y la voz
## interior nunca los mencionan.
## Se acumulan a lo largo del Prólogo y los Capítulos 1 a 3.
default puntos_ichika  = 0
default puntos_nino    = 0
default puntos_miku    = 0
default puntos_yotsuba = 0
default puntos_itsuki  = 0

## --- Desempate ---------------------------------------------------------------
## Guarda el nombre de la primera chica con la que el jugador tuvo una decisión
## positiva. Se escribe UNA sola vez, en la primera elección con puntaje > 0.
default primera_conexion = ""
default primera_decision_hecha = False


## --- Visita completada -------------------------------------------------------
## Guarda el nombre de la chica con la que el jugador tuvo una interacción
## en su hub. Como son 3 en el cap1 solo 3 marcarán True.
default ichika_visitada_cap1  = False
default nino_visitada_cap1    = False
default miku_visitada_cap1    = False
default yotsuba_visitada_cap1 = False
default itsuki_visitada_cap1  = False


default tiempo_restante = _("casi cuatro semanas")
default maruo_ultimatum = False
default despido_cap1 = False
default nino_rama_beat = None
default clima_cap1 = "mixta"
default despido_en_beat = False


## --- Rama completada -------------------------------------------------------
## Guarda la rama de cada chica que se usa dentro de cada hub, ahora no sirve
## pero es mejor mantenerlo de manera global.
default ichika_rama_cap1  = None
default nino_rama_cap1    = None
default miku_rama_cap1    = None
default yotsuba_rama_cap1 = None
default itsuki_rama_cap1  = None

## --- Progreso persistente (sobrevive entre partidas) -------------------------
## Se marcan True al alcanzar el final romántico correspondiente.
default persistent.ruta_ichika_completa  = False
default persistent.ruta_nino_completa    = False
default persistent.ruta_miku_completa    = False
default persistent.ruta_yotsuba_completa = False
default persistent.ruta_itsuki_completa  = False

## Se activa cuando las cinco rutas están completas.
default persistent.final_secreto_desbloqueado = False

## Opcional: registro de finales vistos, útil para una galería futura.
default persistent.final_malo_visto = False

## Nombre permanente para el jugador
default persistent.nombre_jugador = ""

## --- Contador de desaires del Capitulo 1 (INVISIBLE) -------------------------
## Va aparte de los puntos y no resta afinidad. Sube solo cuando el jugador
## elige la opcion fria dentro de un evento de hermana. Se lee una sola vez, al
## cerrar el Capitulo 1: con 3 de 3, despido temprano.

default desaires_cap1 = 0


default hub_visitadas = []

## --- Ecos del Cap. 1 que cobra el Cap. 2 (CAP2_DEFINICION.md §6, nivel 2) ----
## Los escribe la primera línea de cada opción de su menú. None = partida de la
## v1.1 que ya había pasado ese menú: el eco simplemente no aparece.
default eco_rendirse = None    # 01_prologo, «¿Por qué no me rindo?»
default eco_azotea = None      # 01_prologo, la azotea con Itsuki
default eco_cena = None        # 02_cap1_apertura, «¿Cuánto les cuento?»
default eco_almuerzo = None    # 02_cap1_conexiones, el almuerzo de Raiha
default eco_fechas = None      # 02_cap1_conexiones, las cinco fechas

## --- Capítulo 2 (CAP2_DEFINICION.md §12) -------------------------------------
## Rama de cada cita ("calida", "tibia", "fria"; se lee con rama_cap(h, 2)) y si hubo cita.
default ichika_rama_cap2  = None
default nino_rama_cap2    = None
default miku_rama_cap2    = None
default yotsuba_rama_cap2 = None
default itsuki_rama_cap2  = None

default ichika_visitada_cap2  = False
default nino_visitada_cap2    = False
default miku_visitada_cap2    = False
default yotsuba_visitada_cap2 = False
default itsuki_visitada_cap2  = False

default hub_visitadas_cap2 = []      # hermanas de las citas, en orden de hub (celos y ecos)
default desaires_cap2 = 0            # frías del Cap. 2; no hay despido
default clima_cap2 = "amigo"         # "invitado" / "amigo": se calcula en C07, no en la víspera
default yotsuba_beat_cap2 = None     # decisión de cada beat (eco sin puntos)
default ichika_beat_cap2 = None
default miku_beat_cap2 = None
default maruo_respuesta_cap2 = None  # «¿Por qué vino usted?», para el Cap. 3
default cumple_mj = {}               # resultados de los minijuegos del cumpleaños (como e6_mj)
default gesto_cap2 = {}             # menú de gesto de cada cita; eco en G12
## Cómo quedó la disculpa del día 1 en «La deuda», para el Cap. 3: "saldada" (cálida),
## "pendiente" (tibia) o "tachada" (fría). None si no hubo cita.
default itsuki_disculpa_cap2 = None

## Nombre de la hermana del hub en curso, para [nombre_h!t] en las interconexiones.
## Cada interconexión lo asigna; el default evita la pantalla de error si una línea lo lee antes.
default nombre_h = ""

## --- Evento 6 · cierre del Capítulo 1 ----------------------------------------
## e6_iniciar() (10_minijuegos.rpy) los rellena. Aquí solo el valor inicial.
default e6_estado_entrada = "mixto"
default e6_estado = {}
default e6_frase = {}
default e6_promesas = []
default e6_notas = {}
default e6_mj = {}
default e6_puntos_ini = {}

default persistent.e6_mj_ganado_ichika  = False
default persistent.e6_mj_ganado_nino    = False
default persistent.e6_mj_ganado_miku    = False
default persistent.e6_mj_ganado_yotsuba = False
default persistent.e6_mj_ganado_itsuki  = False

################################################################################
##  3. FONDOS BG
################################################################################

image bg_cuarto_mc     = "bg/cuarto_mc.webp"        ## de noche
image bg_cuarto_mc_dia = "bg/cuarto_mc_dia.webp"
image bg_comedor       = "bg/comedor.webp"
image bg_escuela     = "bg/escuela.webp"
image bg_aula          = "bg/aula_manana.webp"
image bg_azotea_tarde  = "bg/azotea_tarde.webp"
image bg_edificio      = "bg/edificio.webp" 
image bg_entrada_edificio      = "bg/entrada_edificio.webp" 
image bg_entrada_edificio_tarde = Transform(
    "bg/entrada_edificio.webp",
    matrixcolor = Matrix([
        2.1, 0.0, 0.0, 0.09,
        0.0, 1.45, 0.0, 0.09,
        0.0, 0.0, 0.7, 0.09,
        0.0, 0.0, 0.0, 1.0,
    ])
)
image bg_departamento  = "bg/departamento.webp"
image bg_departamento_anochecer = "images/bg/departamento_anochecer.webp"
    
## Cap. 2, cumpleaños (Mov. 20)
## La calle de vuelta a casa: la misma calle comercial de la cita de Nino, de noche.
image bg_calle_comercial_noche = Transform(
    "images/bg/cap2_citas/calle_comercial.webp",
    matrixcolor = BrightnessMatrix(-0.22) * SaturationMatrix(0.55) * TintMatrix("#7f8fc4")
)

## [NUEVO] bg_local_cerrado: una calle estrecha, de noche, con una farola. En el centro, un local pequeño con la
## persiana de metal bajada y oxidada, y encima la marca de un letrero que ya no está. A un lado, una lavandería
## cerrada; al otro, una tienda de paraguas. Sin letras y sin gente. Hasta que exista, la calle de noche, más cerca.
image bg_local_cerrado = Transform(
    "images/bg/cap2_citas/calle_comercial.webp",
    crop = (560, 250, 1120, 630),
    xysize = (1920, 1080),
    matrixcolor = BrightnessMatrix(-0.28) * SaturationMatrix(0.45) * TintMatrix("#7f8fc4")
)

image bg_negro         = Solid("#000000")

################################################################################
##  4. FONDOS CG COMPARTIDOS
##  Solo los que usa mas de un capitulo. Los trece CG del prologo siguen
##  declarados en 01_prologo.rpy; estos tres subieron porque la apertura del
##  Capitulo 1 los reutiliza sin tocarlos.
################################################################################

image cg_calificacion        = "cg/calificacion.webp"
image cg_maruo_reunion       = "cg/maruo_umbral.webp"
image cg_hermanas_estudiando = "cg/estudio_hermanas.webp"
image cg_cinco_estudiando    = "cg/cinco_estudiando.webp"
image cg_cinco_repasando     = "cg/cinco_repasando.webp"

# Cap. 2, cumpleaños
image cg_madre_foto          = "images/cg/cap2_cumple/madre_foto.webp"

## [NUEVO] cg_uesugi_restaurante: la descripción está en la escena. Hasta que exista, la calle, borrosa y cálida.
image cg_uesugi_restaurante = Transform(
    "images/bg/cap2_citas/calle_comercial.webp",
    crop = (560, 250, 1120, 630),
    xysize = (1920, 1080),
    blur = 24,
    matrixcolor = BrightnessMatrix(-0.12) * SaturationMatrix(0.6) * TintMatrix("#ffcf94")
)

################################################################################
##  5. SPRITES
################################################################################

image raiha hablando    = "sprites/raiha_sprites/raiha_hablando.png"
image raiha regano      = "sprites/raiha_sprites/raiha_regano.png"
image raiha preocupada      = "sprites/raiha_sprites/raiha_preocupada.png"

image isanari neutral      = "sprites/isanari_sprites/isanari_neutral.png"
image isanari sonriendo    = "sprites/isanari_sprites/isanari_sonrisa.png"

## neutral y timida reescaladas a la IPD del set (26/11/2026; lienzo 946/945 por el ahoge): sin zoom propio.
image itsuki neutral   = "sprites/itsuki_sprites/itsuki_neutral.png"
image itsuki sonriendo   = "sprites/itsuki_sprites/itsuki_sonriendo.png"
image itsuki molesta   = "sprites/itsuki_sprites/itsuki_molesta.png"
image itsuki sorprendida   = "sprites/itsuki_sprites/itsuki_sorprendida.png"
image itsuki timida   = "sprites/itsuki_sprites/itsuki_timida.png"

image ichika neutral   = "sprites/ichika_sprites/ichika_neutral.png"
image ichika sonriendo   = "sprites/ichika_sprites/ichika_sonriendo.png"
image ichika agotada   = "sprites/ichika_sprites/ichika_agotada.png"
image ichika determinada   = "sprites/ichika_sprites/ichika_determinada.png"

image nino neutral   = "sprites/nino_sprites/nino_neutral.png"
image nino pillada   = "sprites/nino_sprites/nino_pillada.png"
image nino nerviosa   = "sprites/nino_sprites/nino_nerviosa.png"
image nino molesta   = "sprites/nino_sprites/nino_molesta.png"
image nino seria   = "sprites/nino_sprites/nino_seria.png"

image miku neutral   = "sprites/miku_sprites/miku_neutral.png"
image miku animada   = "sprites/miku_sprites/miku_animada.png"
image miku relajada = "sprites/miku_sprites/miku_relajada.png"
image miku encogida   = "sprites/miku_sprites/miku_encogida.png"

image yotsuba neutral  = "sprites/yotsuba_sprites/yotsuba_neutral.png"
image yotsuba sonriendo   = "sprites/yotsuba_sprites/yotsuba_sonriendo.png"
## Sprites rehechos (26/11/2026): las cinco comparten escala y línea de ojos, sin zoom propio.
image yotsuba incomoda   = "sprites/yotsuba_sprites/yotsuba_incomoda.png"
image yotsuba sorprendida = "sprites/yotsuba_sprites/yotsuba_sorprendida.png"
image yotsuba seria       = "sprites/yotsuba_sprites/yotsuba_seria.png"


################################################################################
##  5.2. SPRITES CAPITULO 2
################################################################################

## Sprites de calle de las cinco 
## Misma etiqueta que en el Cap. 1, prefijo c2_.

image yotsuba c2_neutral   = "sprites/yotsuba_sprites/cap2/yotsuba_c2_neutral.png"
image yotsuba c2_sonriendo = "sprites/yotsuba_sprites/cap2/yotsuba_c2_sonriendo.png"
image yotsuba c2_sonrojada = "sprites/yotsuba_sprites/cap2/yotsuba_c2_sonrojada.png"
image yotsuba c2_saludando    = "sprites/yotsuba_sprites/cap2/yotsuba_c2_saludando.png"
image yotsuba c2_radiante = "sprites/yotsuba_sprites/cap2/yotsuba_c2_radiante.png"


image ichika c2_neutral   = "sprites/ichika_sprites/cap2/ichika_c2_neutral.png"
image ichika c2_sonriendo = "sprites/ichika_sprites/cap2/ichika_c2_sonriendo.png"
image ichika c2_sonrojada = "sprites/ichika_sprites/cap2/ichika_c2_sonrojada.png"
image ichika c2_radiante  = "sprites/ichika_sprites/cap2/ichika_c2_radiante.png"
image ichika c2_guino         = "sprites/ichika_sprites/cap2/ichika_c2_guino.png"


image nino c2_neutral     = "sprites/nino_sprites/cap2/nino_c2_neutral.png"
image nino c2_sonriendo   = "sprites/nino_sprites/cap2/nino_c2_sonriendo.png"
image nino c2_sonrojada   = "sprites/nino_sprites/cap2/nino_c2_sonrojada.png"
image nino c2_arreglandose    = "sprites/nino_sprites/cap2/nino_c2_arreglandose.png"
image nino c2_radiante    = "sprites/nino_sprites/cap2/nino_c2_radiante.png"


image miku c2_neutral     = "sprites/miku_sprites/cap2/miku_c2_neutral.png"
image miku c2_sonriendo   = "sprites/miku_sprites/cap2/miku_c2_sonriendo.png"
image miku c2_sonrojada   = "sprites/miku_sprites/cap2/miku_c2_sonrojada.png"
image miku c2_escondida       = "sprites/miku_sprites/cap2/miku_c2_escondida.png"
image miku c2_radiante    = "sprites/miku_sprites/cap2/miku_c2_radiante.png"


image itsuki c2_neutral   = "sprites/itsuki_sprites/cap2/itsuki_c2_neutral.png"
image itsuki c2_sonriendo = "sprites/itsuki_sprites/cap2/itsuki_c2_sonriendo.png"
image itsuki c2_sonrojada = "sprites/itsuki_sprites/cap2/itsuki_c2_sonrojada.png"
image itsuki c2_orgullosa     = "sprites/itsuki_sprites/cap2/itsuki_c2_orgullosa.png"
image itsuki c2_radiante  = "sprites/itsuki_sprites/cap2/itsuki_c2_radiante.png"

## Raiha emocionada (A13a): mismo tamaño y línea de ojos que raiha_hablando.
image raiha emocionada = "sprites/raiha_sprites/raiha_emocionada.png"

## SPRITES [NUEVO] de Maruo (A13b): dos, con el mismo cuerpo y la misma altura de ojos. Traje oscuro, camisa
## lila claro y corbata de pata de gallo, como en cg_maruo_reunion. De pie, muy recto, brazos a los lados.
##   neutral  mira al frente, sin expresión.
##   bajo     la mirada hacia abajo y el ceño suelto. No sonríe.
## PROVISIONAL: la silueta de Ren'Py.
image maruo neutral = Placeholder("boy")
image maruo bajo = Placeholder("boy")


################################################################################
##  6. TRANSFORMS
################################################################################


## Posiciones de la formación de las cinco hermanas.
## Se usan solo en la escena 5; el resto de escenas van con literales.
define X_ICHIKA  = 0.10
define X_NINO    = 0.30
define X_MIKU    = 0.50
define X_YOTSUBA = 0.70
define X_ITSUKI  = 0.90

## REGLA DEL PROYECTO
## Todo `show` lleva SIEMPRE su posición, aunque solo cambie el tinte.
## `at` reemplaza el transform entero, no lo suma: si `pj_habla` no
## declarara la x, Ren'Py tendría que heredarla del transform anterior, y
## lo que hereda es el estado del instante. Con una animación a medias
## (clic rápido o regresión) el sprite se congela donde iba y se encima.
## Reafirmar la posición absoluta en cada show hace que eso no pueda pasar.

transform pj(x=0.5):
    xanchor 0.5
    yanchor 1.0
    xpos x
    ypos 1.0
    zoom 1.0
    matrixcolor TintMatrix("#ffffff")

transform pj_habla(x=0.5):
    xanchor 0.5
    yanchor 1.0
    xpos x
    ypos 1.0
    ease 0.25 zoom 1.01 matrixcolor TintMatrix("#ffffff")

transform pj_calla(x=0.5):
    # Se encoge un poquito y se oscurece con un tono grisáceo suave
    xanchor 0.5
    yanchor 1.0
    xpos x
    ypos 1.0
    ease 0.25 zoom 0.99 matrixcolor TintMatrix("#a0a0a0")

## Los desplazamientos van como TRANSICIÓN, nunca como `ease` dentro del
## transform. Un clic salta una transición a su estado final; un clic NO
## adelanta una animación ATL. Esa diferencia era el origen del bug.
##
## `mover` SOLO mueve. Los parámetros enter/leave de MoveTransition piden un
## transform con la posición de partida, no una transición: pasarles
## `dissolve` revienta con AttributeError al renderizar. Quien entra en
## escena se muestra en una sentencia aparte con `with dissolve`.
define mover = MoveTransition(0.6)

# Definir dissolve que dura 1.2 segundos
define disolucion_lenta = Dissolve(0.4)

define fade_dia   = Fade(0.7, 0.4, 0.7)

define corte_seco = Dissolve(0.1)


################################################################################
##  7. AUDIO
##  El canal `ambiente` es aparte para que el viento de la azotea pueda sonar
##  por debajo de la musica sin cortarla.
################################################################################

init python:
    ## El canal `ambiente` va al mezclador de MUSICA, no al de efectos. Con
    ## "sfx" el viento se comportaba como un golpe puntual: se ponia delante
    ## del texto en vez de quedarse detras. Ademas, asi el jugador lo puede
    ## regular desde el control de musica de las preferencias.
    renpy.music.register_channel("ambiente", "music", loop=True)

    ## El punto de partida del jugador lo fija `config.default_music_volume = 0.7` (y
    ## `config.default_sfx_volume = 1.0`) en `options.rpy`; el botón **Restablecer** de
    ## Opciones vuelve a esos valores.

## Musica --------------------------------------------------------------------
## `hogar` suena SOLO dos veces en todo el prologo: bajo el retrato
## familiar y en "Bien. Que sea difícil." Es el tema de Futaro. Si sonara
## tambien durante la cena dejaria de ser un tema y seria fondo.

define audio.hogar     = "audio/bgm/hogar.ogg"
define audio.cena      = "audio/bgm/cena.ogg"
define audio.cotidiano = "audio/bgm/cotidiano.ogg"
define audio.incomodo  = "audio/bgm/incomodo.ogg"
define audio.extraneza = "audio/bgm/extraneza.ogg"
define audio.caos      = "audio/bgm/caos.ogg"
define audio.contrato  = "audio/bgm/contrato.ogg"
define audio.derrota   = "audio/bgm/derrota.ogg"
define audio.descubrimiento   = "audio/bgm/descubrimiento.ogg"

## Tema principal de cada hermana--------------------------------------------
## Son los temas principales que representa a cada hermana y su 
## personalidad. Debutan en los hubs para despues dar al tema principal
## que es descubrimiento.

define audio.itsuki     = "audio/bgm/bgm_hermanas/itsuki_tema.ogg"
define audio.yotsuba    = "audio/bgm/bgm_hermanas/yotsuba_tema.ogg"
define audio.miku       = "audio/bgm/bgm_hermanas/miku_tema.ogg"
define audio.nino       = "audio/bgm/bgm_hermanas/nino_tema.ogg"
define audio.ichika     = "audio/bgm/bgm_hermanas/ichika_tema.ogg"


## Ambiente (en bucle) -------------------------------------------------------
define audio.amb_viento = "audio/amb_viento.ogg"
define audio.amb_silencio_exterior = "audio/silencio_exterior.ogg"
## Los 3 primeros segundos son la picada y suenan una vez; el bucle son las curvas (AU02)
define audio.amb_montana_rusa = "<loop 3.0>audio/amb_montana_rusa.ogg"

## Efectos -------------------------------------------------------------------
##
## ESCALA DE VOLUMEN — la referencia es 2.5, no 1.0. Ren'Py multiplica de
## verdad por encima de 1.0, y los efectos se calibraron contra la musica ya
## sonando, no en abstracto.

define audio.sfx_papel_mesa    = "audio/sfx/papel_mesa.mp3"
define audio.sfx_timbre        = "audio/sfx/timbre.mp3"
define audio.sfx_silla         = "audio/sfx/silla.mp3"
define audio.sfx_celular       = "audio/sfx/celular.mp3"
define audio.sfx_toque_puerta  = "audio/sfx/toque_puerta.mp3"
define audio.sfx_manija        = "audio/sfx/manija.mp3"
define audio.sfx_puerta_abre   = "audio/sfx/puerta_abre.mp3"
define audio.sfx_correr        = "audio/sfx/correr.mp3"
define audio.sfx_portazo       = "audio/sfx/portazo.mp3"
define audio.sfx_bolsa         = "audio/sfx/bolsa.mp3"
define audio.sfx_hoja          = "audio/sfx/hoja.mp3"
define audio.sfx_puerta_cierra = "audio/sfx/puerta_cierra.mp3"
define audio.sfx_pisadas_pista = "audio/sfx/pisadas_pista.ogg"
define audio.amb_reloj         = "audio/amb_reloj.ogg"

## Efectos del Cap. 2 (AU02), hechos con Earshot y sintesis propia: sin credito (GUIA_AUDIO §4)
define audio.sfx_silbato       = "audio/sfx/silbato.ogg"
define audio.sfx_llavero       = "audio/sfx/llavero.ogg"
define audio.sfx_rotulador     = "audio/sfx/rotulador.ogg"
define audio.sfx_globo         = "audio/sfx/globo.ogg"
define audio.sfx_clac          = "audio/sfx/clac.ogg"
define audio.sfx_refrigerador  = "audio/sfx/refrigerador.ogg"
define audio.sfx_crujido       = "audio/sfx/crujido.ogg"
define audio.sfx_interruptor   = "audio/sfx/interruptor.ogg"
define audio.sfx_lapiz_raya    = "audio/sfx/lapiz_raya.ogg"
define audio.sfx_aplausos      = "audio/sfx/aplausos.ogg"
define audio.sfx_lata          = "audio/sfx/lata.ogg"
define audio.sfx_monedas       = "audio/sfx/monedas.ogg"
define audio.sfx_soplido       = "audio/sfx/soplido.ogg"
define audio.sfx_cinta         = "audio/sfx/cinta.ogg"


## Musica del hub
define audio.hub = "audio/bgm/hub.ogg"

## Musica del Cap. 2 (AU01): acuario y cumpleanos. Las cinco de las citas (audio.cita_<hermana>) se definen en sus 03_cap2_*.rpy
## "<loop X>" = el bucle vuelve a X segundos; el ogg ya termina en el punto de bucle (GUIA_AUDIO §3)
define audio.acuario = "<loop 60.07>audio/bgm/cap2/acuario.ogg"
define audio.cumpleanos = "<loop 33.646>audio/bgm/cap2/cumpleanos.ogg"
## Tema principal del Cap. 2: sustituye a main_theme (G12, Mov. 13, y G13). El mismo archivo que el menu (audio.menu_cap2)
define audio.main_theme_2 = "<loop 71.54>audio/bgm/cap2/main_theme_2.ogg"

## Efectos de interfaz (hub)
define audio.sfx_hhover = "audio/sfx/hub_hover.mp3"
define audio.sfx_hclick = "audio/sfx/hub_click.mp3"


## Efectos de interfaz (compartidos: menu principal y elecciones)
define audio.sfx_hover = "audio/sfx/hover.mp3"
define audio.sfx_click = "audio/sfx/click.mp3"

## Acierto y fallo dentro de los minijuegos (generar_cortinillas.py mj). Los lanza mj_sfx().
define audio.sfx_acierto = "audio/sfx/acierto.mp3"
define audio.sfx_fallo = "audio/sfx/fallo.mp3"

################################################################################
##  8. LÓGICA DEL CÁLCULO SECRETO  (documentación — se implementa en FASE 5)
################################################################################
##
##  CUÁNDO SE EJECUTA
##  Al cerrar el Capítulo 3, antes del epílogo. El jugador no ve ningún número,
##  ningún menú de selección y ninguna pista explícita del sistema.
##
##  PASO 1 — UMBRAL MÍNIMO
##  mayor = max(puntos_ichika, puntos_nino, puntos_miku, puntos_yotsuba,
##              puntos_itsuki)
##  Si mayor < 10  ->  FINAL MALO (Futaro es despedido). Fin del cálculo.
##  El umbral castiga al jugador disperso: repartir atención entre las cinco
##  sin comprometerse con ninguna no debe premiarse.
##
##  PASO 2 — SELECCIÓN DE GANADORA
##  Se recorren las candidatas SIEMPRE en este orden fijo:
##      ichika -> nino -> miku -> yotsuba -> itsuki
##  Se conserva la primera que alcance el valor `mayor`.
##  Comparar con `>` (no con `>=`) garantiza que, ante empate, prevalezca la
##  primera del orden; el desempate real se resuelve en el Paso 3.
##
##  PASO 3 — DESEMPATE
##  Se construye la lista `empatadas` con todas las chicas cuyo puntaje == mayor.
##  a) Si len(empatadas) == 1        -> esa es la ganadora.
##  b) Si primera_conexion está en `empatadas` -> gana primera_conexion.
##     (La primera decisión positiva del jugador desempata: quien llegó antes
##      al corazón del protagonista.)
##  c) Si primera_conexion está vacía o no participa del empate -> se aplica la
##     prioridad canónica: Ichika > Nino > Miku > Yotsuba > Itsuki.
##
##  PASO 4 — MARCADO PERSISTENTE
##  Al entrar al final romántico X se ejecuta:
##      $ persistent.ruta_X_completa = True
##
##  PASO 5 — DESBLOQUEO DEL FINAL SECRETO
##  Tras marcar la ruta, se evalúa:
##      if (persistent.ruta_ichika_completa and persistent.ruta_nino_completa
##          and persistent.ruta_miku_completa and persistent.ruta_yotsuba_completa
##          and persistent.ruta_itsuki_completa):
##          $ persistent.final_secreto_desbloqueado = True
##  Con la bandera activa, el Final Secreto (polígamo) se ofrece DESPUÉS del
##  quinto final romántico, no antes: es una recompensa por completar el juego.
##
##  ESQUELETO DE REFERENCIA PARA FASE 5 (05_finales.rpy)
##  ------------------------------------------------------------------------
##  label calculo_secreto:
##      python:
##          candidatas = [
##              ("ichika",  puntos_ichika),
##              ("nino",    puntos_nino),
##              ("miku",    puntos_miku),
##              ("yotsuba", puntos_yotsuba),
##              ("itsuki",  puntos_itsuki),
##          ]
##          mayor = max(p for _, p in candidatas)
##          if mayor < 10:
##              ganadora = "ninguna"
##          else:
##              empatadas = [n for n, p in candidatas if p == mayor]
##              if len(empatadas) == 1:
##                  ganadora = empatadas[0]
##              elif primera_conexion in empatadas:
##                  ganadora = primera_conexion
##              else:
##                  ganadora = empatadas[0]   # ya viene en orden canónico
##      if ganadora == "ninguna":
##          jump final_malo
##      jump expression "final_" + ganadora
##  ------------------------------------------------------------------------
##
##  HELPER SUGERIDO PARA LAS DECISIONES (Capítulos 1 a 3)
##  Evita repetir la lógica de primera_conexion en cada choice:
##      $ sumar_punto("miku", 2)
##  Implementación disponible más abajo, en la sección 4.
##
################################################################################


################################################################################
##  9. FUNCIONES DE APOYO
################################################################################

init python:

    def sumar_punto(chica, cantidad=1):
        """
        Suma afinidad y registra la primera conexión del jugador.
        Uso dentro de un choice:  $ sumar_punto("nino", 2)
        """
        store_var = "puntos_" + chica
        setattr(store, store_var, getattr(store, store_var) + cantidad)

        if cantidad > 0 and not store.primera_decision_hecha:
            store.primera_conexion = chica
            store.primera_decision_hecha = True

    def rutas_completadas():
        """Cuántas rutas románticas lleva completadas el jugador (0 a 5)."""
        return sum([
            persistent.ruta_ichika_completa,
            persistent.ruta_nino_completa,
            persistent.ruta_miku_completa,
            persistent.ruta_yotsuba_completa,
            persistent.ruta_itsuki_completa,
        ])

    def rama_de(hermana):
        return getattr(store, hermana + "_rama_cap1")


    def contar_ramas(tipo):
        total = 0
        for hermana in ["ichika", "nino", "miku", "yotsuba", "itsuki"]:
            if getattr(store, hermana + "_rama_cap1") == tipo:
                total += 1
        return total

################################################################################
##  10. PANTALLA DE ENTRADA DE NOMBRE
################################################################################

screen pantalla_nombre():

    modal True
    zorder 200

    ## Fondo sobrio. Si prefieres reutilizar el arte del menú, comenta la línea
    ## siguiente y descomenta la de Fondo_Menu.png.
    add "#0B0B10"
    # add "Fondo_Menu.png"

    frame:
        xalign 0.5
        yalign 0.5
        xsize 780
        xpadding 60
        ypadding 50
        background Solid("#15151FE6")

        vbox:
            spacing 26
            xalign 0.5

            text _("Antes de empezar..."):
                size 24
                color "#8E9AAF"
                xalign 0.5

            text _("¿Cuál es tu nombre?"):
                size 44
                color "#FFFFFF"
                xalign 0.5

            input:
                value VariableInputValue("nombre_jugador", returnable=True)
                length 16
                allow "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZáéíóúÁÉÍÓÚñÑüÜ '-"
                size 38
                color "#FFB7C5"
                xalign 0.5

            text _("Deja «Futaro» si prefieres vivir la historia tal como fue."):
                size 19
                color "#6C7A89"
                italic True
                xalign 0.5

            textbutton _("Continuar"):
                xalign 0.5
                text_size 26
                action Return(True)

    ## Enter también confirma.
    key "K_RETURN" action Return(True)


label configurar_nombre:

    call screen pantalla_nombre

    python:
        nombre_jugador = nombre_jugador.strip()
        if not nombre_jugador:
            nombre_jugador = "Futaro"
        persistent.nombre_jugador = nombre_jugador

    return


################################################################################
##  11. PUNTO DE ENTRADA
################################################################################
##  IMPORTANTE: `label start` vive AQUÍ y en ningún otro archivo.
##  01_prologo.rpy debe abrir con `label prologo:` — si define su propio
##  `label start`, Ren'Py lanzará un error de etiqueta duplicada.
################################################################################

################################################################################
##  Video #8: lanzamiento del Capítulo 1.
##  Cómo lanzarlo: partida nueva, en el primer diálogo Shift+O (consola) y:
##      jump grabacion_lanzamiento
##  Sin música a propósito: la voz y la música van en la edición.
##  Las cortinillas y animaciones sí traen su propio jingle.
################################################################################

label grabacion_lanzamiento:

    ## --- Preparación ---------------------------------------------------------
    $ hub_visitadas = []
    $ tiempo_restante = _("casi cuatro semanas")
    $ quick_menu = False
    $ ui_escena("normal")
    window hide
    stop music
    stop ambiente

    ## --- 1 · GANCHO: «Hoy sale The Fifth Choice» (0-3 s) ----------------------
    ## El logo y «YA DISPONIBLE» se ponen encima en CapCut.
    scene cg_familia
    with fade
    pause 4.5

    ## --- 2 · PREMISA: deuda + tutor de cinco hermanas (3-12 s) -----------------
    scene cg_hermanas_estudiando
    with dissolve
    pause 4.5

    ## --- 3 · LAS QUINTILLIZAS: una línea cada una (12-27 s) --------------------
    ## Orden del guion: Ichika, Nino, Miku, Yotsuba, Itsuki. 3 s por hermana.
    scene cg_ichika_puerta
    with dissolve
    pause 3.8

    scene cg_nino_pasillo
    with dissolve
    pause 3.8

    scene cg_miku_sofa
    with dissolve
    pause 3.8

    scene cg_yotsuba_corriendo
    with dissolve
    pause 4.5

    scene cg_itsuki_sentada
    with dissolve
    pause 4.0

    ## --- 4 · ACLARACIÓN: «Capítulo 1 de 3» (34-34 s) ---------------------------
    ## El mapa: entra por la izquierda, cruza despacio y haz clic en Ichika
    ## (la primera banda, la rosa).
    scene bg_negro
    with fade
    pause 0.8
    call screen mapa_hub(1)

    ## --- 5 · «Capítulo uno… ya disponible» (34-37 s) ---------------------------
    ## La tarjeta de inicio del capítulo: CAPÍTULO 01 · Un estudiante perfecto.
    ## Dura más de 3 s; quédate con el tramo en que el título ya está completo.
    call cortinilla_cap1_inicio from _call_cortinilla_cap1_inicio_2

    scene bg_negro
    with fade
    pause 1.5
    stop cortinilla fadeout 0.5

    scene bg_negro
    with fade

    return

label start:

    stop music fadeout 1.5

    scene bg_negro

    call configurar_nombre from _call_configurar_nombre

    jump prologo

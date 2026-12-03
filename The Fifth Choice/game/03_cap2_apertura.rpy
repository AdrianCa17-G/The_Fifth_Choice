################################################################################
##  03_cap2_apertura.rpy — Apertura del Capítulo 2 · «El acuario» (G01)
##
##  A1 · El domingo (corregido)
##  A2 · Yotsuba en la entrada (CG ampliado)
##  A3 · Las otras cuatro (corregido)
##  A4 · El gran tanque (corregido; final con las seis en pantalla)
##  A5 · Yotsuba y Raiha (corregido)
##  A6 · La foto y el cierre   ← ESTE BLOQUE (borrador para corrección)
##
##  Regla de estreno: ninguna hermana sale con sprite de calle antes de su CG del
##  acuario (A2-A3). En A1 solo hay chat, sprites del Cap. 1 (uniforme) o voz.
##  Regla de Miku: sus líneas del Cap. 2 van sin «...» con el hablante miku_c2
##  [NUEVO, lo define Code]: añade «...» al mostrar si su rama no fue cálida.
##
##  Lee:     e6_domingo, e6_domingo_hermana, e6_promesas, e6_estado_entrada,
##           eco_cena, <h>_rama_cap1 (vía rama_de)
##  Escribe: atuendo_cap2 [NUEVA], nombre_h (auxiliar ya existente)
##  Guion:   docs/CAPITULO_2/CAP2_DEFINICION.md §8 y §6 (ecos 1 y 2).
################################################################################


init python:

    ## Chats de la mañana del domingo. Mismo formato que 15_chat_grupo.rpy.
    ## Miku solo pierde el «...» si su rama del Cap. 1 fue cálida (igual que chat_e6).

    def chat_cap2_raiha(miku_calida):
        """Variante «raiha»: él avisa de que va al acuario y Yotsuba se apunta."""
        if miku_calida:
            miku = _("Yo también voy.")
        else:
            miku = _("...Voy.")
        return [
            ("yotsuba", _("¡¡Buenos días, equipo!! ¿¿Qué hace todo el mundo en su primer domingo libre??")),
            ("mc", _("Llevo a mi hermana al acuario.")),
            ("yotsuba", _("¡¡¿¿TU HERMANA??!!")),
            ("yotsuba", _("¡¡¿¿Podemos conocerla??!!")),
            ("ichika", _("Si va Yotsuba, voy yo. Alguien tiene que vigilarla.")),
            ("nino", _("Yo no voy.")),
            ("pausa", 1.8),
            ("nino", _("¿A qué hora?")),
            ("itsuki", _("¿El acuario tiene cafetería?")),
            ("itsuki", _("Por si nos da hambre...")),
            ("miku", miku),
            ("yotsuba", _("¡¡A LAS DIEZ EN LA ENTRADA!! ¡¡LAS CINCO!!")),
        ]

    def chat_cap2_grupo_a(miku_calida):
        """Variante «grupo», primera parte: las respuestas a su mensaje de anoche."""
        if miku_calida:
            miku = _("Y con poca gente.")
        else:
            miku = _("...Y con poca gente.")
        return [
            ("mc", _("¿Y la próxima foto, cuándo?")),
            ("yotsuba", _("¡¡MAÑANA!!")),
            ("yotsuba", _("¡¡Hoy, quiero decir!! ¡¡Ya es mañana!!")),
            ("ichika", _("El fotógrafo elige el sitio. Es lo justo.")),
            ("nino", _("Que no cueste mucho.")),
            ("itsuki", _("Y que tenga comida.")),
            ("miku", miku),
            ("yotsuba", _("¡¿Dónde?! ¡¡Decide tú!!")),
        ]

    ## Hablante de Miku en el Cap. 2: sus líneas van sin «...» y se lo añade al
    ## decirlas si su rama del Cap. 1 no fue cálida (misma regla que los chats).
    class HablanteMikuC2(ADVCharacter):
        def __call__(self, what, *args, **kwargs):
            if rama_de("miku") != "calida":
                what = "..." + what
            return ADVCharacter.__call__(self, what, *args, **kwargs)

define miku_c2 = HablanteMikuC2(kind=miku)

################################################################################
##  CG PROPIOS DE LA APERTURA
##  Ilustraciones de momentos concretos de estas escenas.
################################################################################

## SON BORRADORES; DESPUÉS LOS REEMPLAZAMOS CUANDO TENGAMOS LOS DEFINITIVOS

##image cg_itsuki_apertura     = "cg/cap1_apertura/itsuki_apertura.webp"

##image cg_cinco_sentadas      = "cg/cap1_apertura/cinco_sentadas.webp"

##image cg_libreta             = "cg/cap1_apertura/libreta.webp"

## --- [NUEVO] Assets de A2-A6 (rutas propuestas; Code las confirma en C02) ---

## Fondo del acuario: vestíbulo con tanques. Sirve para toda la apertura;
## los tanques concretos de cada hermana van en su CG.
image bg_acuario = "images/bg/cap2_apertura/acuario.webp"

## CG individual de Yotsuba (sección de Yotsuba en la Galería): bajo el cartel
## del tiburón ballena, saludando con los dos brazos. Plano POV, sin el MC.
image cg_yotsuba_acuario = "cg/cap2_apertura/yotsuba_acuario.webp"

## Sprites de calle de Yotsuba (A01). Misma etiqueta que en el Cap. 1, prefijo c2_.
image yotsuba c2_neutral   = "sprites/yotsuba_sprites/cap2/yotsuba_c2_neutral.png"
image yotsuba c2_sonriendo = "sprites/yotsuba_sprites/cap2/yotsuba_c2_sonriendo.png"
image yotsuba c2_sonrojada = "sprites/yotsuba_sprites/cap2/yotsuba_c2_sonrojada.png"

## CG individuales de las otras cuatro (cada uno en la sección de su hermana).
## Planos POV, sin el MC.
## Ichika: última grada del anfiteatro de los delfines, codos en las rodillas.
image cg_ichika_acuario = "cg/cap2_apertura/ichika_acuario.webp"
## Nino: sala oscura de las medusas, luz azul en la cara, mirándose en el cristal.
image cg_nino_acuario   = "cg/cap2_apertura/nino_acuario.webp"
## Miku: ante el tanque del celacanto, leyendo el panel, audífonos al cuello.
image cg_miku_acuario   = "cg/cap2_apertura/miku_acuario.webp"
## Itsuki: cafetería con pared de cristal al tanque de los atunes, bandeja delante.
image cg_itsuki_acuario = "cg/cap2_apertura/itsuki_acuario.webp"

## Sprites de calle de las otras cuatro (A02-A05).
image ichika c2_neutral   = "sprites/ichika_sprites/cap2/ichika_c2_neutral.png"
image ichika c2_sonriendo = "sprites/ichika_sprites/cap2/ichika_c2_sonriendo.png"
image ichika c2_sonrojada = "sprites/ichika_sprites/cap2/ichika_c2_sonrojada.png"
image nino c2_neutral     = "sprites/nino_sprites/cap2/nino_c2_neutral.png"
image nino c2_sonriendo   = "sprites/nino_sprites/cap2/nino_c2_sonriendo.png"
image nino c2_sonrojada   = "sprites/nino_sprites/cap2/nino_c2_sonrojada.png"
image miku c2_neutral     = "sprites/miku_sprites/cap2/miku_c2_neutral.png"
image miku c2_sonriendo   = "sprites/miku_sprites/cap2/miku_c2_sonriendo.png"
image miku c2_sonrojada   = "sprites/miku_sprites/cap2/miku_c2_sonrojada.png"
image itsuki c2_neutral   = "sprites/itsuki_sprites/cap2/itsuki_c2_neutral.png"
image itsuki c2_sonriendo = "sprites/itsuki_sprites/cap2/itsuki_c2_sonriendo.png"
image itsuki c2_sonrojada = "sprites/itsuki_sprites/cap2/itsuki_c2_sonrojada.png"
image ichika c2_guino         = "sprites/ichika_sprites/cap2/ichika_c2_guino.png"
image nino c2_arreglandose    = "sprites/nino_sprites/cap2/nino_c2_arreglandose.png"
image miku c2_escondida       = "sprites/miku_sprites/cap2/miku_c2_escondida.png"
image yotsuba c2_saludando    = "sprites/yotsuba_sprites/cap2/yotsuba_c2_saludando.png"
image itsuki c2_orgullosa     = "sprites/itsuki_sprites/cap2/itsuki_c2_orgullosa.png"
image ichika c2_radiante  = "sprites/ichika_sprites/cap2/ichika_c2_radiante.png"
image nino c2_radiante    = "sprites/nino_sprites/cap2/nino_c2_radiante.png"
image miku c2_radiante    = "sprites/miku_sprites/cap2/miku_c2_radiante.png"
image yotsuba c2_radiante = "sprites/yotsuba_sprites/cap2/yotsuba_c2_radiante.png"
image itsuki c2_radiante  = "sprites/itsuki_sprites/cap2/itsuki_c2_radiante.png"

## Sprite nuevo de Raiha (mismo tamaño y línea de ojos que raiha_hablando).
## Code puede moverlo a 00_definiciones.rpy junto a los otros tres.
image raiha emocionada = "sprites/raiha_sprites/raiha_emocionada.png"

## CG de Raiha ante el tanque grande (sección «Capítulo 2» de la Galería).
## Solo LoRA de Raiha: de espaldas o de perfil, manos en el cristal, el tiburón
## ballena pasando por encima. Sin el MC.
image cg_raiha_tanque = "cg/cap2_apertura/raiha_tanque.webp"

## CG de Yotsuba y Raiha en el cristal del tanque grande (sección «Capítulo 2»,
## no la de Yotsuba). Las dos sentadas en el suelo, frente pegada al cristal,
## Raiha con el llavero del tiburón ballena. POV un paso atrás, sin el MC.
image cg_yotsuba_raiha = "cg/cap2_apertura/yotsuba_raiha.webp"

## CG de la foto que toma Raiha (sección «Capítulo 2»). Composición de foto de
## grupo: el MC en el centro y las cinco apretadas a su alrededor, sonriendo, con
## el tanque grande y el tiburón ballena detrás. Raiha la toma desde abajo: el
## borde superior corta al MC por el cuello (se le ve del cuello para abajo, nunca
## la cara). Las cinco con su ropa de calle del Cap. 2. Encuadre de celular,
## un poco torcido. (Adrian tiene una imagen de referencia solo para la pose.)
image cg_foto_acuario = "cg/cap2_apertura/foto_acuario.webp"

## [NUEVA] Variable: qué le dijo el MC de su atuendo a cada hermana.
## Valores: "detalle" / "bonito" / "practico". Se cobra en el cumpleaños (G12);
## la de Nino siembra además su lado de la moda para el Cap. 3.
default atuendo_cap2 = {}

################################################################################
##  Segunda parte: él contesta.
################################################################################

define CHAT_CAP2_GRUPO_B = [
    ("mc", _("El acuario. Y llevo a mi hermana.")),
    ("yotsuba", _("¡¡¡SÍÍÍ!!!")),
    ("ichika", _("Por fin conocemos a la famosa hermana.")),
    ("yotsuba", _("¡¡A LAS DIEZ EN LA ENTRADA!!")),
]

################################################################################
## Variante «dormir»: Raiha contesta desde el celular de él (sale como «mc»).
################################################################################

define CHAT_CAP2_DORMIR = [
    ("yotsuba", _("¡¡Buenos días, equipo!!")),
    ("pausa", 1.5),
    ("yotsuba", _("¿¿[mc], sigues vivo?? ¡¡Es tu primer domingo libre!!")),
    ("pausa", 2.0),
    ("mc", _("hola soy raiha la hermana. esta dormido")),
    ("mc", _("le dije que dormir tambien es importante")),
    ("yotsuba", _("¡¡HOLA, RAIHA!! ¡¡Soy Yotsuba!!")),
    ("mc", _("la de la pista?")),
    ("yotsuba", _("¡¡¿¿Cómo sabes eso??!!")),
    ("mc", _("lo adivine yo")),
    ("yotsuba", _("¡¡Entonces tenemos que conocernos!! ¿¿Qué te gusta??")),
    ("mc", _("los peces. bueno no. ya soy grande")),
    ("yotsuba", _("¡¡A mí me encantan los peces y soy muy grande!!")),
    ("yotsuba", _("¡¡Ya está!!")),
    ("yotsuba", _("¡¡ACUARIO!! ¡¡HOY!! ¡¡LAS CINCO!!")),
    ("nino", _("¿Quién decidió eso?")),
    ("yotsuba", _("¡¡Raiha!!")),
    ("pausa", 1.5),
    ("nino", _("...Bueno.")),
]

################################################################################
##  ENTRADA
################################################################################

label cap2_apertura:

    $ ui_escena("normal")

    ## [NUEVO] Tarjeta del Capítulo 2 (U02, estilo «Álbum de primavera»).
    ## Título y cinta por definir. Cuando exista:
    ## call cortinilla_cap2_inicio from _call_cortinilla_cap2_inicio

    ## A1 · El domingo. Cualquier valor raro de e6_domingo cae en «dormir».
    if e6_domingo == "raiha":
        call cap2_ap_domingo_raiha from _call_cap2_ap_domingo_raiha
    elif e6_domingo == "grupo":
        call cap2_ap_domingo_grupo from _call_cap2_ap_domingo_grupo
    elif e6_domingo == "promesa" and e6_domingo_hermana != "":
        call cap2_ap_domingo_promesa from _call_cap2_ap_domingo_promesa
    else:
        call cap2_ap_domingo_dormir from _call_cap2_ap_domingo_dormir

    ## A2 · Yotsuba en la entrada.
    call cap2_ap_yotsuba from _call_cap2_ap_yotsuba

    ## A3 · Las otras cuatro, una a una.
    call cap2_ap_ichika from _call_cap2_ap_ichika
    call cap2_ap_nino from _call_cap2_ap_nino
    call cap2_ap_miku from _call_cap2_ap_miku
    call cap2_ap_itsuki from _call_cap2_ap_itsuki

    ## A4 · El gran tanque.
    call cap2_ap_gran_tanque from _call_cap2_ap_gran_tanque

    ## A5 · Yotsuba y Raiha.
    call cap2_ap_yotsuba_raiha from _call_cap2_ap_yotsuba_raiha

    ## A6 · La foto y el cierre.
    call cap2_ap_foto from _call_cap2_ap_foto

    jump cap2_interconexion_1


################################################################################
##  A1 · EL DOMINGO · variante «raiha» (era la salida prometida)
################################################################################

label cap2_ap_domingo_raiha:

    scene bg_cuarto_mc
    with fade_dia

    play music hogar fadein 2.0 volume 1.0

    narrador "Domingo. Las siete y diez."

    narrador "Raiha estaba despierta desde antes del amanecer. Se la oía desde el pasillo."

    show raiha emocionada at pj_habla(0.5)
    with dissolve

    raiha "¡Hermanito! ¡Abren a las nueve! ¡Si salimos ya, llegamos primeros!"

    mc "Si salimos ya, tendremos que esperar afuera a que abran."

    raiha "¡Pues esperamos!"

    narrador "Traía la hoja de la excursión. Esta vez no la había doblado para tapar el precio."

    play sound audio.sfx_celular volume 1.5

    narrador "El celular vibró con un mensaje."

    narrador "Era Yotsuba. A las siete y doce de un domingo."

    call chat_ver(chat_cap2_raiha(rama_de("miku") == "calida"), 0) from _call_chat_ver_cap2_raiha

    hide screen chat_grupo
    with dissolve

    show raiha hablando at pj_habla(0.5)
    with disolucion_lenta

    raiha "¿Quiénes son? ¿Por qué escriben gritando?"

    mc "Las quintillizas. Mis alumnas. Vienen al acuario."

    show raiha emocionada at pj_habla(0.5)
    with disolucion_lenta

    raiha "¿¡Las cinco!? ¿¡Las de la foto!? ¿¡Y la de la pista!?"

    mc "Y la de la pista."

    raiha "¡Entonces tenemos que apurarnos ya!"

    mc_pensamiento "Íbamos a esperar afuera a que abrieran. Y por una vez, no me importó."

    hide raiha
    with dissolve

    return


################################################################################
##  A1 · EL DOMINGO · variante «dormir» (Raiha lo despierta a mediodía)
##  Cobra «¡Pues mañana no te despierto! ...Salvo que haya curry» (e6_retrato).
################################################################################

label cap2_ap_domingo_dormir:

    scene bg_cuarto_mc
    with fade_dia

    play music hogar fadein 2.0 volume 1.0

    narrador "Dormí como no dormía desde antes del contrato."

    narrador "Hasta que algo me sacudió el hombro."

    show raiha hablando at pj_habla(0.5)
    with dissolve

    raiha "Hermanito. Son las doce."

    mc "...Dijiste que no me despertabas."

    raiha "Dije que no te despertaba salvo que hubiera curry."

    mc "¿Hay curry?"

    raiha "No. Hay algo mejor."

    narrador "Tenía mi celular en la mano. Y cara de culpable."

    mc "Raiha. ¿Qué hiciste?"

    raiha "Sonaba y sonaba. Alguien tenía que contestar."

    call chat_ver(CHAT_CAP2_DORMIR, 0) from _call_chat_ver_cap2_dormir

    hide screen chat_grupo
    with dissolve

    mc "Raiha. Ese es mi celular."

    show raiha emocionada at pj_habla(0.5)
    with disolucion_lenta

    raiha "¡Y ahora es un plan! ¡A las dos en la entrada!"

    mc_pensamiento "Mi hermana organizó mi domingo mientras yo dormía."

    mc_pensamiento "Y le salió mejor de lo que me habría salido a mí."

    hide raiha
    with dissolve

    return


################################################################################
##  A1 · EL DOMINGO · variante «grupo» (las cinco proponen ir)
##  Cobra su mensaje del E6: «¿Y la próxima foto, cuándo?». Reutiliza
##  cg_cinco_aprobadas con el mismo tinte que en e6_retrato.
################################################################################

label cap2_ap_domingo_grupo:

    scene bg_cuarto_mc
    with fade_dia

    play music hogar fadein 2.0 volume 1.0

    narrador "Desperté con el celular en el pecho. Me había dormido sin leer nada."

    if e6_estado_entrada == "superado":

        scene cg_cinco_aprobadas at e6_tinte_superado
        with dissolve

    elif e6_estado_entrada == "bueno":

        scene cg_cinco_aprobadas at e6_tinte_bueno
        with dissolve

    else:

        scene cg_cinco_aprobadas at e6_tinte_mixto
        with dissolve

    mc_pensamiento "Arriba de todo, la foto de ayer. Cinco boletines en alto."

    mc_pensamiento "Y debajo, cinco respuestas a una sola pregunta."

    scene bg_cuarto_mc
    with dissolve

    ## Su mensaje ya estaba enviado: entra como historial (desde = 1).
    call chat_ver(chat_cap2_grupo_a(rama_de("miku") == "calida"), 1) from _call_chat_ver_cap2_grupo_a

    mc_pensamiento "Barato, con comida y con poca gente. Ese sitio no existe."

    mc_pensamiento "Pero en esta casa había alguien que llevaba tiempo queriendo ir a un sitio."

    mc_pensamiento "La hoja de la excursión seguía en el comedor, doblada para que no se viera el precio."

    call chat_ver(chat_cap2_grupo_a(rama_de("miku") == "calida") + CHAT_CAP2_GRUPO_B, 8) from _call_chat_ver_cap2_grupo_b

    hide screen chat_grupo
    with dissolve

    play sound audio.sfx_toque_puerta volume 1.0

    show raiha hablando at pj_habla(0.5)
    with dissolve

    raiha "Hermanito, ¿con quién hablas tan temprano?"

    mc "Con las cinco. Vamos al acuario."

    raiha "...¿Vamos?"

    mc "Vamos. Tú también."

    show raiha emocionada at pj_habla(0.5)
    with disolucion_lenta

    raiha "¿¡Yo también!?"

    mc_pensamiento "Pregunté por la próxima foto. No había pensado en quién iba a salir en ella."

    hide raiha
    with dissolve

    return


################################################################################
##  A1 · EL DOMINGO · variante «promesa»
##  Cumple primero la promesa a e6_domingo_hermana, en su fondo del Cap. 1.
##  El instituto abre el domingo para clubes y estudio libre. Raiha espera fuera:
##  conoce a las cinco a la vez, en el acuario.
##  Solo un gesto rápido por hermana: el encuentro completo es su cita, que abrirá
##  con «Volviste» (CAP2_DEFINICION §5).
##  Estreno: en el instituto, uniforme y sprite del Cap. 1; Nino, solo voz.
################################################################################

label cap2_ap_domingo_promesa:

    scene bg_cuarto_mc
    with fade_dia

    play music hogar fadein 2.0 volume 1.0

    narrador "Me levanté temprano. Tenía una promesa pendiente, y si lo pensaba mucho, no iba a ir."

    show raiha hablando at pj_habla(0.5)
    with dissolve

    raiha "¿Vas donde la persona que te esperó?"

    mc "Sí. Un rato."

    raiha "Voy contigo."

    mc "No te van a dejar entrar."

    show raiha regano at pj_habla(0.5)
    with disolucion_lenta

    raiha "Te espero afuera. Esperar es lo peor, pero por ti lo aguanto."

    raiha "Y después me llevas al acuario. Una promesa por otra."

    mc_pensamiento "Me negoció el domingo en tres frases. Lo saca de papá."

    hide raiha
    with dissolve

    stop music fadeout 1.5

    call expression ("cap2_ap_promesa_" + e6_domingo_hermana) from _call_expression_cap2_ap_promesa

    ## Eco 2: la otra promesa sigue pendiente (se cobra en su cita).
    python:
        nombre_h = ""
        for h in e6_promesas:
            if h != e6_domingo_hermana:
                nombre_h = h.capitalize()

    if e6_domingo_hermana == "nino":

        scene bg_centro_comercial
        with fade

    else:

        scene bg_escuela
        with fade

    show raiha regano at pj_habla(0.5)
    with dissolve

    narrador "Raiha seguía donde la dejé, con un jugo de caja vacío."

    raiha "Cuarenta minutos, hermanito."

    mc "¿Los contaste?"

    raiha "Esperar es lo peor. ¿Cumpliste?"

    mc "Cumplí."

    show raiha emocionada at pj_habla(0.5)
    with disolucion_lenta

    raiha "¡Pues ahora la mía! ¡Acuario!"

    mc "Y no vamos solos."

    if nombre_h != "":

        mc_pensamiento "Una promesa cumplida. Todavía me quedaba la de [nombre_h!t]."

    hide raiha
    with dissolve

    return


## --- Las cinco promesas (e6_<h>_promesa) -------------------------------------

label cap2_ap_promesa_yotsuba:

    scene bg_pista_atletismo
    with fade

    play music yotsuba fadein 2.0

    narrador "Yotsuba estaba en la pista con el club. Me vio y se paró en seco."

    show yotsuba sorprendida at pj_habla(0.5)
    with dissolve

    yotsuba "¿¡Viniste!? ¿¡Un domingo!?"

    mc "Te debo dos vueltas. Las cronometro yo."

    narrador "Las corrió. Yo le iba diciendo los tiempos y ella los repetía en voz alta."

    show yotsuba sonriendo at pj_habla(0.5)
    with disolucion_lenta

    yotsuba "¡¡Mejor marca del mes!! ¡Porque alguien miraba!"

    mc "Mi hermana me espera en la puerta. Le prometí el acuario."

    yotsuba "¿¡Tu hermana!? ¡¡Me cambio y aviso a las demás!!"

    narrador "Salió hacia los vestuarios antes de que pudiera decirle que no hacía falta."

    hide yotsuba
    with dissolve

    stop music fadeout 1.5

    return


label cap2_ap_promesa_ichika:

    scene bg_sala_ensayo
    with fade

    play music ichika fadein 2.0

    narrador "Ichika ensayaba sola, con el guion en la mano. Me senté al fondo sin avisar."

    narrador "Cuando me vio, no le dio tiempo a poner ninguna cara."

    show ichika neutral at pj_habla(0.5)
    with dissolve

    ichika "...¿Cuánto llevas ahí?"

    mc "Lo suficiente. Lo haces mejor cuando crees que no hay nadie."

    show ichika sonriendo at pj_habla(0.5)
    with disolucion_lenta

    ichika "Entonces vete, y me sale perfecto."

    ichika "...Es broma. Quédate a la última."

    mc "Mi hermana me espera fuera. Le prometí el acuario."

    ichika "Yotsuba quiere sacarnos a las cinco hoy. Ya tiene plan."

    ichika "Voy a casa a cambiarme. El uniforme en domingo no cuenta."

    hide ichika
    with dissolve

    stop music fadeout 1.5

    return


label cap2_ap_promesa_miku:

    scene bg_biblioteca
    with fade

    play music miku fadein 2.0

    narrador "La biblioteca abría el domingo para quien quisiera estudiar. Miku estaba en su mesa."

    narrador "Me senté en la silla de enfrente. Abrí el mismo libro que ella, uno de castillos."

    show miku neutral at pj_habla(0.5)
    with dissolve

    miku_c2 "Lo tienes al revés."

    mc "Lo leía así a propósito."

    show miku relajada at pj_habla(0.5)
    with disolucion_lenta

    miku_c2 "Mentira."

    narrador "No me quitó el libro. Lo giró ella, despacio, y volvió al suyo."

    mc "Mi hermana me espera fuera. Le prometí el acuario."

    miku_c2 "Yotsuba quiere salir hoy. Las cinco."

    miku_c2 "Paso por casa a cambiarme. Y voy."

    hide miku
    with dissolve

    stop music fadeout 1.5

    return


label cap2_ap_promesa_itsuki:

    scene bg_azotea
    with fade

    play music itsuki fadein 2.0

    narrador "Subí a la azotea con comida para dos. Itsuki estaba en su rincón, estudiando."

    show itsuki sorprendida at pj_habla(0.5)
    with dissolve

    itsuki "¿Qué haces aquí un domingo?"

    mc "Traigo comida para dos. Con una condición: cierra el cuaderno."

    narrador "Lo miró un rato. Después lo cerró."

    show itsuki timida at pj_habla(0.5)
    with disolucion_lenta

    itsuki "Una vez. Y no lo apuntes."

    narrador "Comimos sin hablar mucho. Fue la comida más tranquila del mes."

    mc "Mi hermana me espera abajo. Le prometí el acuario."

    itsuki "Yotsuba está organizando una salida. Iré a casa a cambiarme primero."

    hide itsuki
    with dissolve

    stop music fadeout 1.5

    return


label cap2_ap_promesa_nino:

    scene bg_centro_comercial
    with fade

    play music nino fadein 2.0

    narrador "Fui directo al pasillo de importados. La oí antes de verla."

    nino "Esto no es la misma marca. Mienten hasta en el envase."

    narrador "Fui a asomarme por la estantería."

    nino "¡No! No te asomes."

    mc_pensamiento "No me dejó verla. Solo pude oír su voz."

    mc "¿Por qué?"

    nino "Porque hoy no voy de uniforme y todavía no... Da igual. Toma."

    narrador "Una cesta apareció por encima de la estantería. Pesaba como para cinco."

    mc_pensamiento "Prometí cargar una cesta aunque no me la pidiera. No me dio tiempo."

    nino "Yotsuba quiere arrastrarnos a algún sitio hoy."

    mc "Al acuario. Mi hermana me espera en la entrada."

    nino "...Bueno. Llevo esto a casa y voy."

    stop music fadeout 1.5

    return


################################################################################
##  A2 · YOTSUBA EN LA ENTRADA
##  Primera hermana con ropa de calle: CG antes que sprite (regla de estreno).
##  Es la primera en conocer a Raiha y la primera amiga. Siembra el gancho:
##  «En mi equipo nadie dice "me da igual"», dicho por quien siempre se lo dice
##  a sí misma (se cobra en A5).
##  Marcas: «tutor» solo con rama fría del Cap. 1. Ecos: e6_domingo («dormir»:
##  ya hablaron por el chat; «promesa» con Yotsuba: ya la vio esta mañana).
##  Escribe: atuendo_cap2["yotsuba"].
################################################################################

label cap2_ap_yotsuba:

    stop music fadeout 1.5

    scene bg_negro
    with fade

    narrador "El acuario quedaba a dos estaciones de casa. Raiha las contó en voz alta."

    scene bg_acuario
    with fade_dia

    narrador "Un domingo de vacaciones, el vestíbulo estaba lleno de familias."

    narrador "Raiha se quedó quieta delante del cartel del tiburón ballena. Sin decir nada."

    mc_pensamiento "«Ya soy grande», me dijo una vez. Le duró hasta la puerta."

    play music yotsuba fadein 2.0

    yotsuba "¡¡Aquíííí!!"

    scene cg_yotsuba_acuario
    with dissolve

    narrador "Yotsuba saludaba con los dos brazos debajo del cartel. Estaba sola."

    mc_pensamiento "Era la primera vez que la veía sin uniforme."

    mc_pensamiento "Y aun así, con tanta gente, la vi antes que a nadie."

    narrador "Raiha se había quedado pegada al primer tanque de la entrada. Fui yo solo hasta el cartel."

    if rama_de("yotsuba") == "fria":

        yotsuba "¡Tutor! ¡Llegaron!"

    else:

        yotsuba "¡¡Llegaron!!"

    if e6_domingo == "promesa" and e6_domingo_hermana == "yotsuba":

        yotsuba "¡Dos veces en un domingo! ¡Eso también es récord!"

    mc "¿Llevas mucho esperando?"

    yotsuba "¡Nada! ...Cuarenta y tres minutos."

    yotsuba "¡Pero no los conté a propósito! ¡Se cuentan solos!"

    mc "¿Y las demás?"

    yotsuba "Llegaron después. Les dije que esperaran aquí, todas juntas."

    yotsuba "Aguantaron cuatro minutos. ¡Es nuestro récord!"

    mc "¿Y tú por qué no te fuiste con ninguna?"

    yotsuba "¡Porque alguien tenía que esperarlos! Si no, llegan y no hay nadie."

    mc_pensamiento "Lo dijo como si quedarse ella sola fuera lo más normal del mundo."

    yotsuba "¿Sabes qué es lo mejor de hoy?"

    mc "¿Que no hay examen?"

    yotsuba "¡Que hoy no vienes a darnos clase! Hoy vienes porque sí."

    mc_pensamiento "No supe qué contestar a eso."

    if e6_domingo == "dormir":

        yotsuba "¿Y Raiha? ¡Me prometió por el chat que venía!"

    else:

        yotsuba "¿Y tu hermana? ¡No me digas que no vino!"

    scene bg_acuario
    with dissolve

    show raiha hablando at pj_calla(0.25)
    show yotsuba c2_sonriendo at pj_habla(0.70)
    with dissolve

    narrador "Raiha volvió del tanque y se quedó medio escondida detrás de mí."

    narrador "Yotsuba se agachó hasta quedar a su altura."

    if e6_domingo == "dormir":

        yotsuba "¿Raiha? ¿La del chat?"

        show yotsuba c2_sonriendo at pj_calla(0.70)
        show raiha emocionada at pj_habla(0.25)
        with disolucion_lenta

        raiha "¡Y tú, la de la pista!"

        show raiha emocionada at pj_calla(0.25)
        show yotsuba c2_sonriendo at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¡Eres más pequeña que en el chat!"

        show yotsuba c2_sonriendo at pj_calla(0.70)
        show raiha regano at pj_habla(0.25)
        with disolucion_lenta

        raiha "¡En el chat no se ve la altura!"

    else:

        yotsuba "¡Tú tienes que ser Raiha!"

        show yotsuba c2_sonriendo at pj_calla(0.70)
        show raiha hablando at pj_habla(0.25)
        with disolucion_lenta

        raiha "Y tú... ¿eres la de la pista?"

        show raiha hablando at pj_calla(0.25)
        show yotsuba c2_sonrojada at pj_habla(0.70)
        with disolucion_lenta

        yotsuba "¿¡Cómo lo sabes!?"

        show yotsuba c2_sonrojada at pj_calla(0.70)
        show raiha emocionada at pj_habla(0.25)
        with disolucion_lenta

        raiha "Lo adiviné yo. Antes que él."

    show raiha hablando at pj_calla(0.25)
    show yotsuba c2_sonriendo at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡Entonces hoy decides tú! ¿Qué quieres ver primero?"

    show yotsuba c2_sonriendo at pj_calla(0.70)
    show raiha hablando at pj_habla(0.25)
    with disolucion_lenta

    raiha "Lo que quieran ustedes. A mí me da igual."

    mc_pensamiento "Mentira. Llevaba toda la mañana con el mapa de la excursión en la mano."

    show raiha hablando at pj_calla(0.25)
    show yotsuba c2_sonriendo at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡Eso no vale! ¡En mi equipo nadie dice «me da igual»!"

    mc_pensamiento "Dicho por ella, tenía gracia."

    hide raiha
    with dissolve
    show yotsuba at pj(0.5)
    with mover

    yotsuba "¡Ah! Y la ropa me la eligió Ichika. ¿A que tiene buen ojo?"

    mc_pensamiento "Quería saber qué me parecía su ropa. Pero el mérito se lo pasaba a Ichika."

    ## Menú de sabor (sin puntos). Eco en el cumpleaños (G12).
    menu:

        mc_pensamiento "¿Qué le digo?"

        "«Te ves muy bien.»":

            $ atuendo_cap2["yotsuba"] = "bonito"

            mc "Te ves muy bien."

            yotsuba "¿De verdad? ¡Se lo digo a Ichika! ¡Le va a encantar!"

            mc "Te lo decía a ti, no a Ichika."

            yotsuba "¡Ya, ya! ¡Pero el mérito es suyo!"

        "«Parece cómoda para caminar todo el día.»":

            $ atuendo_cap2["yotsuba"] = "practico"

            mc "Parece cómoda para caminar todo el día."

            yotsuba "¡Lo es! ¡Podría dar diez vueltas al acuario!"

            yotsuba "Ichika quería que me pusiera algo con tacón. ¡Le dije que ni loca!"

            mc_pensamiento "Le dije algo de tutor, y ella se lo tomó como un cumplido."

        "«La eligió Ichika, pero a quien le queda bien es a ti.»":

            $ atuendo_cap2["yotsuba"] = "detalle"

            mc "La eligió Ichika. Pero a quien le queda bien es a ti."

            show yotsuba c2_sonrojada at pj_habla(0.50)
            with disolucion_lenta

            yotsuba "¡Eso es trampa! ¡El mérito era de Ichika!"

            yotsuba "...Pero gracias."

            narrador "Lo dijo mirando el cartel del tiburón, sonrojada."

    show yotsuba c2_sonriendo at pj_habla(0.70)
    with mover
    show raiha hablando at pj_calla(0.25)
    with dissolve

    yotsuba "¡A buscarlas! Raiha, tú mandas. ¿Por dónde empezamos?"

    show yotsuba c2_sonriendo at pj_calla(0.70)
    show raiha hablando at pj_habla(0.25)
    with disolucion_lenta

    raiha "...Por los delfines."

    show raiha hablando at pj_calla(0.25)
    show yotsuba c2_saludando at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡¡Por los delfines!!"

    hide yotsuba
    hide raiha
    with dissolve

    narrador "Yotsuba echó a andar con Raiha de la mano. Ninguna de las dos me esperó."

    mc_pensamiento "Diez minutos, y Raiha ya tenía a otra persona que la llevaba de la mano."

    mc_pensamiento "Ya tenía una amiga nueva."

    return


################################################################################
##  A3 · LAS OTRAS CUATRO, UNA A UNA
##  Orden: Ichika (delfines) → Nino (medusas) → Miku (celacanto) → Itsuki (atunes).
##  Cada una: CG (estreno; ella y él, 11-23 líneas) → sprite de calle,
##  presentación a Raiha y menú de atuendo (sin puntos, eco en el cumpleaños).
##  Marcas: saludo según su rama del Cap. 1 (cálida / tibia / fría / no visitada);
##  si fue la hermana de la promesa de esta mañana, una línea propia en su lugar.
##  Raiha y Yotsuba van por delante: en cada CG él está a solas con ella.
##  Siembra de A5: Raiha sale de la tienda de recuerdos con una bolsa escondida.
##  Escribe: atuendo_cap2["ichika" / "nino" / "miku" / "itsuki"].
################################################################################


## --- Ichika · anfiteatro de los delfines -------------------------------------

label cap2_ap_ichika:

    scene bg_acuario
    with fade

    narrador "El show de los delfines todavía no empezaba. Las gradas estaban casi vacías."

    narrador "Raiha y Yotsuba bajaron corriendo hasta la primera fila. Yo me quedé arriba."

    narrador "Porque arriba, en la última grada, había alguien sentada sola."

    play music ichika fadein 2.0

    scene cg_ichika_acuario
    with dissolve

    narrador "Ichika miraba a los cuidadores practicar con los delfines. Una y otra vez el mismo salto."

    narrador "Bien despierta, con los codos en las rodillas."

    mc_pensamiento "La había visto dormir en tres sitios distintos del instituto."

    mc_pensamiento "Pero nunca la había visto tan concentrada."

    if e6_domingo == "promesa" and e6_domingo_hermana == "ichika":

        ichika "Ya van dos veces hoy."

        ichika "Empiezo a pensar que me sigues."

    elif rama_de("ichika") == "calida":

        ichika "Llegas tarde. Te guardé un sitio solo para ti..."

        ichika "Es broma. Pero siéntate."

    elif rama_de("ichika") == "tibia":

        ichika "¡El tutor en su día libre! Siéntate, que esto es mejor que el teatro."

    elif rama_de("ichika") == "fria":

        ichika "Ah. Hoy no traes deberes, ¿verdad?"

        narrador "Lo dijo sonriendo. Pero se sentó un poco más derecha."

    else:

        ichika "Vaya. Así que de verdad viniste."

    narrador "Me senté a su lado."

    mc "¿No bajas con las demás?"

    ichika "Desde aquí se ve mejor. Mira el delfín de la izquierda."

    ichika "Ha fallado el salto tres veces. Y cada vez le dan el pescado igual."

    mc "Es un ensayo."

    ichika "Por eso. En el ensayo te premian por intentarlo."

    ichika "En la función, solo si sale."

    mc_pensamiento "Lo dijo mirando el agua. No creo que hablara del delfín."

    ichika "Esta primavera tenemos obra en el club. Me tocó un papel con frases muy bonitas."

    ichika "Ya veremos si me las creo."

    narrador "Abajo, el delfín de la izquierda saltó por fin. Raiha aplaudió más fuerte que nadie."

    ichika "¿Ves? Con público siempre sale."

    mc "¿Y a ti?"

    ichika "A mí siempre me sale. Con o sin público. Es mi especialidad."

    narrador "Me guiñó un ojo. Ese guiño sí era de actriz. Lo de antes, no."

    scene bg_acuario
    with dissolve

    show raiha emocionada at pj_habla(0.25)
    show ichika c2_sonriendo at pj_calla(0.70)
    with dissolve

    narrador "Raiha subió las gradas de dos en dos, con Yotsuba detrás."

    raiha "¡Hermanito! ¡Saltó! ¡El de la izquierda saltó!"

    show raiha emocionada at pj_calla(0.25)
    show ichika c2_sonriendo at pj_habla(0.70)
    with disolucion_lenta

    ichika "Así que tú eres la famosa Raiha. ¿Eres tú la que lo manda?"

    show ichika c2_sonriendo at pj_calla(0.70)
    show raiha hablando at pj_habla(0.25)
    with disolucion_lenta

    raiha "Alguien tiene que hacerlo."

    show raiha hablando at pj_calla(0.25)
    show ichika c2_sonriendo at pj_habla(0.70)
    with disolucion_lenta

    ichika "Me caes bien. Soy Ichika, la mayor de las cinco."

    ichika "Aunque sea por unos minutos."

    hide raiha
    with dissolve
    show ichika at pj(0.5)
    with mover

    ichika "Y tú llevas un rato a mi lado sin decir nada de mi ropa."

    ichika "Eso es o muy bueno o muy malo. Tú dirás."

    mc_pensamiento "Lo convirtió en broma antes de que pudiera tomármelo en serio."

    ## Menú de sabor (sin puntos). Eco en el cumpleaños (G12).
    menu:

        mc_pensamiento "¿Qué le digo?"

        "«Esa ropa la elegiste tú. No parece de ningún personaje.»":

            $ atuendo_cap2["ichika"] = "detalle"

            mc "Esa ropa la elegiste tú, ¿no?"

            mc "No parece de ningún personaje. Parece tuya."

            show ichika c2_sonrojada at pj_habla(0.50)
            with disolucion_lenta

            ichika "...Esa no me la sabía."

            narrador "Por un segundo, se quedó sin ninguna broma preparada."

        "«Te queda muy bien.»":

            $ atuendo_cap2["ichika"] = "bonito"

            mc "Te queda muy bien."

            ichika "Lo sé. Pero gracias por confirmarlo."

            show ichika c2_guino at pj_habla(0.50)
            with disolucion_lenta

            ichika "Si quieres, repítelo más alto. Por si Nino anda cerca."

            mc_pensamiento "Se lo tomó como un halago. Y siguió mirando a los delfines."

        "«Se ve cómoda.»":

            $ atuendo_cap2["ichika"] = "practico"

            mc "Se ve cómoda."

            mc "Buena para pasar la mañana sentada en una grada."

            ichika "Qué romántico. Lo voy a apuntar para la obra."

            mc_pensamiento "No supe si lo decía en broma. Creo que ella tampoco."

    show ichika c2_sonriendo at pj_habla(0.50)
    with disolucion_lenta

    ichika "Nino se fue a ver las medusas. Dice que esa luz le queda bien."

    hide ichika
    with dissolve

    stop music fadeout 1.5

    return


## --- Nino · la sala de las medusas -------------------------------------------

label cap2_ap_nino:

    scene bg_acuario
    with fade

    narrador "La sala de las medusas estaba casi a oscuras. Solo brillaban los tanques."

    narrador "Raiha se pegó al primero con la boca abierta. Yotsuba, a su lado, igual."

    narrador "Nino estaba al fondo, delante del tanque más grande."

    play music nino fadein 2.0

    if e6_domingo == "promesa" and e6_domingo_hermana == "nino":

        nino "Ahora sí. Ya puedes mirar."

    scene cg_nino_acuario
    with dissolve

    narrador "La luz de las medusas le daba en la cara. Se miraba en el reflejo del cristal."

    narrador "Arreglándose el pelo. Hasta que me vio aparecer en el mismo reflejo."

    nino "...No me estaba mirando. Estaba mirando las medusas."

    mc "No dije nada."

    nino "Lo pensaste. Se te nota."

    if e6_domingo == "promesa" and e6_domingo_hermana == "nino":

        nino "Y la cesta la dejé en casa. Pesaba demasiado para traerla de paseo."

    elif rama_de("nino") == "calida":

        nino "...Llegaste. Ya era hora."

        narrador "Me hizo sitio frente al tanque sin que se lo pidiera."

    elif rama_de("nino") == "tibia":

        nino "Así que viniste. Pensé que dormirías todo el domingo."

    elif rama_de("nino") == "fria":

        nino "Ah. Eres tú."

        narrador "Se apartó un poco. No mucho."

    else:

        nino "Vaya. Así que tienes domingos libres."

        nino "Creí que solo te la pasabas encerrado estudiando como un nerd."

    mc "¿Por qué viniste a esta sala?"

    nino "Porque es la única donde no hay niños gritando."

    raiha "¡Wooow! ¡Esa medusa es enorme!"

    nino "...Era la única."

    mc "Ichika dice que viniste porque esta luz te queda bien."

    nino "Ichika habla demasiado."

    nino "Y además tiene razón. Pero eso no se lo digas."

    narrador "Una medusa pasó flotando delante de nosotros, sin ninguna prisa."

    nino "Mírala. Flota todo el día y nadie le pide que sea útil."

    mc "Hoy tú tampoco tienes que serlo."

    nino "Yo siempre soy útil. Si no, en casa no se come."

    narrador "Lo dijo orgullosa. Pero se le notaba cansada."

    scene bg_acuario
    with dissolve

    show raiha hablando at pj_calla(0.25)
    show nino c2_neutral at pj_habla(0.70)
    with dissolve

    narrador "Raiha llegó corriendo, con el moño a punto de caerse."

    nino "Ven aquí. Se te va a caer."

    narrador "Nino se lo volvió a poner en dos segundos, sin preguntar."

    show nino c2_neutral at pj_calla(0.70)
    show raiha emocionada at pj_habla(0.25)
    with disolucion_lenta

    raiha "¡Gracias! ¿Tú eres Nino?"

    show raiha emocionada at pj_calla(0.25)
    show nino c2_neutral at pj_habla(0.70)
    with disolucion_lenta

    nino "Sí. Y esto no ha pasado. No se lo cuentes a nadie."

    show nino c2_neutral at pj_calla(0.70)
    show raiha hablando at pj_habla(0.25)
    with disolucion_lenta

    raiha "¿Por qué?"

    show raiha hablando at pj_calla(0.25)
    show nino c2_neutral at pj_habla(0.70)
    with disolucion_lenta

    nino "Porque tengo una reputación."

    narrador "Después me miró a mí. Y luego a su propia ropa."

    hide raiha
    with dissolve
    show nino at pj(0.5)
    with mover

    nino "Si vas a decir algo de cómo voy, dilo ya. No tengo todo el día."

    mc_pensamiento "No era una pregunta. Era una orden."

    ## Menú de sabor (sin puntos). Eco en el cumpleaños (G12) y siembra del Cap. 3.
    menu:

        mc_pensamiento "¿Qué le digo?"

        "«Se ve que abriga bien.»":

            $ atuendo_cap2["nino"] = "practico"

            mc "Se ve que abriga bien."

            nino "¿Que abriga? ¿Eso es todo lo que tienes?"

            nino "Eres un caso perdido."

            narrador "Se cruzó de brazos. Pero no me lo discutió."

        "«Lo combinaste todo con cuidado. Se nota.»":

            $ atuendo_cap2["nino"] = "detalle"

            mc "Lo combinaste todo con cuidado. Se nota."

            show nino c2_sonrojada at pj_habla(0.50)
            with disolucion_lenta

            nino "...Claro que lo combiné. No me visto a oscuras."

            nino "Siempre hay que buscar lo que mejor le queda a cada uno."

            narrador "Y se giró muy rápido hacia las medusas."

        "«Te queda bien.»":

            $ atuendo_cap2["nino"] = "bonito"

            mc "Te queda bien."

            nino "Ya lo sé."

            show nino c2_arreglandose at pj_habla(0.50)
            with disolucion_lenta

            narrador "Pero se volvió a mirar en el cristal. Por si acaso."

            nino "...Aunque no está mal que alguien lo diga."

    show nino c2_neutral at pj_habla(0.50)
    with mover

    nino "Miku está con el pez feo. El viejo. Lleva media hora leyendo el cartel."

    hide nino
    with dissolve

    stop music fadeout 1.5

    return


## --- Miku · la sala del celacanto -------------------------------------------
## Sus líneas van con miku_c2 (sin «...» escrito; lo añade el hablante).

label cap2_ap_miku:

    scene bg_acuario
    with fade

    narrador "Al fondo del pasillo había una sala pequeña, sin gente y sin ruido."

    narrador "Enfrente estaba la tienda de recuerdos. Raiha arrastró a Yotsuba hacia dentro."

    narrador "Entré solo."

    play music miku fadein 2.0

    scene cg_miku_acuario
    with dissolve

    narrador "Miku estaba parada frente al tanque de un pez rarísimo."

    narrador "Leía el cartel, con los audífonos al cuello."

    narrador "No me oyó llegar. O hizo como que no."

    if e6_domingo == "promesa" and e6_domingo_hermana == "miku":

        miku_c2 "Esta vez no traes el libro al revés."

    elif rama_de("miku") == "calida":

        miku_c2 "Llegaste. Ven, mira esto."

    elif rama_de("miku") == "tibia":

        miku_c2 "Hola. Ven."

    elif rama_de("miku") == "fria":

        miku_c2 "Ah. Hola."

        narrador "Se puso uno de los auriculares. Solo uno."

    else:

        miku_c2 "No pensé que vinieras."

    miku_c2 "Se llama celacanto. Creían que se había extinguido con los dinosaurios."

    miku_c2 "Hasta que unos pescadores sacaron uno vivo. Igualito a los fósiles."

    mc "¿No cambió nada en todo ese tiempo?"

    miku_c2 "Casi nada. Se quedó quieto en el fondo, donde nadie lo buscaba."

    mc_pensamiento "Miku estaba hablando más que en todo el mes. Y ni se daba cuenta."

    mc "Suena a alguien que conozco."

    miku_c2 "¿A quién?"

    mc "A nadie. Sigue."

    miku_c2 "Ahora la gente hace cola para verlo. Y él sigue igual."

    miku_c2 "Creo que no sabe que es famoso."

    narrador "El pez gigante movió una aleta, muy despacio, y volvió a quedarse quieto."

    miku_c2 "¿Ves? Le da igual."

    mc_pensamiento "A ella no. Llevaba media hora leyendo el mismo cartel."

    miku_c2 "Me gustan los peces viejos. Como los castillos."

    mc "¿Por qué?"

    miku_c2 "Porque siguen ahí, aunque ya nadie pelee por ellos."

    scene bg_acuario
    with dissolve

    show raiha hablando at pj_calla(0.25)
    show miku c2_neutral at pj_calla(0.70)
    with dissolve

    narrador "Raiha volvió de la tienda con Yotsuba."

    narrador "Traía una bolsa pequeña escondida a la espalda."

    show raiha hablando at pj_habla(0.25)
    with disolucion_lenta

    raiha "¿Ese pez es de verdad? Parece de piedra."

    show raiha hablando at pj_calla(0.25)
    show miku c2_neutral at pj_habla(0.70)
    with disolucion_lenta

    miku_c2 "Es más viejo que los dinosaurios."

    show miku c2_neutral at pj_calla(0.70)
    show raiha emocionada at pj_habla(0.25)
    with disolucion_lenta

    raiha "¿¡Más viejo que papá!?"

    show raiha emocionada at pj_calla(0.25)
    show miku c2_sonriendo at pj_habla(0.70)
    with disolucion_lenta

    narrador "Miku se tapó la boca. Tardé en darme cuenta de que se estaba riendo."

    miku_c2 "Un poco más."

    hide raiha
    with dissolve
    show miku at pj(0.5)
    with mover

    narrador "Después se miró en el cristal, se tocó la manga y me miró a mí. Sin decir nada."

    mc_pensamiento "No me lo iba a preguntar. Pero estaba esperando."

    ## Menú de sabor (sin puntos). Eco en el cumpleaños (G12).
    menu:

        mc_pensamiento "¿Qué le digo?"

        "«Te queda bien.»":

            $ atuendo_cap2["miku"] = "bonito"

            mc "Te queda bien."

            miku_c2 "Gracias."

            narrador "Volvió a mirar el cartel."

            mc_pensamiento "Pero ya no lo estaba leyendo."

        "«Va con los audífonos. Como si la eligieras pensando en ellos.»":

            $ atuendo_cap2["miku"] = "detalle"

            mc "Va con los audífonos."

            mc "Como si la hubieras elegido pensando en ellos."

            show miku c2_sonrojada at pj_habla(0.50)
            with disolucion_lenta

            miku_c2 "Es que la elegí así."

            show miku c2_escondida at pj_habla(0.50)
            with disolucion_lenta

            narrador "Y se subió el cuello de la ropa hasta la nariz."

        "«Aquí dentro hace frío. ¿Vas abrigada?»":

            $ atuendo_cap2["miku"] = "practico"

            mc "Aquí dentro hace frío. ¿Vas bien abrigada?"

            miku_c2 "Sí."

            narrador "Se cerró un poco más la ropa. Y no dijo nada más."

            mc_pensamiento "Creo que esperaba que le dijera otra cosa."

    show miku c2_neutral at pj_habla(0.50)
    with mover

    miku_c2 "Itsuki fue a la cafetería hace una hora. Dijo que solo iba a mirar el menú."

    hide miku
    with dissolve

    stop music fadeout 1.5

    return


## --- Itsuki · la cafetería del tanque de los atunes ---------------------------
## No salda los cuatro bocados ni la disculpa: las dos cosas son de su cita.

label cap2_ap_itsuki:

    scene bg_acuario
    with fade

    narrador "La cafetería del acuario tenía una pared de cristal que daba al tanque de los atunes."

    narrador "Raiha y Yotsuba se quedaron en la barandilla contando atunes. Se perdieron en el doce."

    play music itsuki fadein 2.0

    scene cg_itsuki_acuario
    with dissolve

    narrador "Itsuki estaba junto al cristal, con una bandeja delante y la vista fija en los atunes."

    narrador "Muy seria. Como si estuviera estudiando."

    if e6_domingo == "promesa" and e6_domingo_hermana == "itsuki":

        itsuki "Dos comidas contigo el mismo día. No lo conviertas en costumbre."

    elif rama_de("itsuki") == "calida":

        itsuki "Llegas a tiempo. Iba a pedir otra cosa para comer."

    elif rama_de("itsuki") == "tibia":

        itsuki "Hola. Siéntate, si quieres."

    elif rama_de("itsuki") == "fria":

        itsuki "Hola."

        narrador "Ni una palabra más. Pero quitó su bolso de la otra silla."

    else:

        itsuki "Hola. No esperaba verte fuera de clase."

    mc "¿Qué estudias con tanta atención?"

    itsuki "A los atunes. Nadan sin parar toda la vida."

    itsuki "Si se detienen, se ahogan. Es un dato científico."

    mc "¿Y por eso los miras desde la cafetería?"

    itsuki "Es el mejor ángulo de observación."

    narrador "En la bandeja había un plato vacío. Y otro empezado."

    mc "Ya veo. Observación."

    itsuki "...Es un acuario. Da hambre. No es culpa mía."

    narrador "Nos quedamos mirando los atunes. Dieron tres vueltas al tanque."

    itsuki "Oye..."

    mc "Oye..."

    narrador "Lo dijimos a la vez. Y a la vez nos callamos."

    itsuki "Tú primero."

    mc "No, tú."

    narrador "Al final, ninguno dijo nada. Los atunes siguieron dando vueltas."

    mc_pensamiento "Ellos no pueden pararse, porque se ahogan."

    mc_pensamiento "Nosotros sí podíamos. Y nos paramos. Por orgullo."

    scene bg_acuario
    with dissolve

    show raiha hablando at pj_habla(0.25)
    show itsuki c2_neutral at pj_calla(0.70)
    with dissolve

    raiha "¿Tú eres Itsuki? ¿La de la caja de almuerzo?"

    show raiha hablando at pj_calla(0.25)
    show itsuki c2_sonrojada at pj_habla(0.70)
    with disolucion_lenta

    itsuki "...¿Cómo sabes eso?"

    show itsuki c2_sonrojada at pj_calla(0.70)
    show raiha emocionada at pj_habla(0.25)
    with disolucion_lenta

    raiha "Volvió más vacía que nunca. Lo noté."

    show raiha emocionada at pj_calla(0.25)
    show itsuki c2_neutral at pj_habla(0.70)
    with disolucion_lenta

    itsuki "Entonces te lo debo a ti. Gracias por el almuerzo. Estaba... muy correcto."

    show itsuki c2_neutral at pj_calla(0.70)
    show raiha hablando at pj_habla(0.25)
    with disolucion_lenta

    raiha "¿Correcto?"

    mc "Es su forma de decir que estaba delicioso."

    show raiha hablando at pj_calla(0.25)
    show itsuki c2_orgullosa at pj_habla(0.70)
    with disolucion_lenta

    itsuki "No lo es."

    hide raiha
    with dissolve
    show itsuki at pj(0.5)
    with mover

    itsuki "¿Y ocurre algo con mi ropa? Llevas un rato mirándola."

    mc_pensamiento "Lo dijo como si tuviera una mancha. No como alguien que espera un cumplido."

    ## Menú de sabor (sin puntos). Eco en el cumpleaños (G12).
    menu:

        mc_pensamiento "¿Qué le digo?"

        "«Nada. Es ropa normal para salir.»":

            $ atuendo_cap2["itsuki"] = "practico"

            mc "Nada. Es ropa normal para salir."

            itsuki "Bien. Esa era la idea."

            narrador "Asintió, satisfecha."

            mc_pensamiento "Aunque juraría que también un poco decepcionada."

        "«Te queda bien.»":

            $ atuendo_cap2["itsuki"] = "bonito"

            mc "Te queda bien."

            itsuki "...Gracias. Supongo."

            narrador "Se alisó la ropa con la mano, aunque no tenía ninguna arruga."

            itsuki "No me mires tanto. Se me enfría la comida."

        "«Las horquillas de estrella combinan con todo.»":

            $ atuendo_cap2["itsuki"] = "detalle"

            mc "Las horquillas de estrella combinan con todo lo que te pones."

            show itsuki c2_sonrojada at pj_habla(0.50)
            with disolucion_lenta

            itsuki "Las llevo siempre. No tienen mérito."

            narrador "Pero se tocó una, para comprobar que seguía en su sitio."

            itsuki "...Gracias por notarlo."

    hide itsuki
    with dissolve

    yotsuba "¡¡Ya está!! ¡¡Nos encontraste a las cinco!!"

    yotsuba "¡¡Y ya estamos todas juntas!!"

    yotsuba "¡¡Al tanque grande, todas!!"

    stop music fadeout 1.5

    return


################################################################################
##  A4 · EL GRAN TANQUE
##  Raiha ante el tanque grande (CG de la sección «Capítulo 2»). Luego llegan las
##  cinco y el grupo lo recibe según e6_estado_entrada (eco 8):
##    bueno    → las cinco van hacia él
##    mixto    → Yotsuba e Ichika se acercan; las demás saludan desde más atrás
##    superado → alivio compartido («seguimos aquí»), sin nombrar a nadie
##  Eco 11 (eco_cena): «verdad» → Raiha suelta la frase y Yotsuba se disculpa;
##  «va_bien» → Raiha repite lo de la cena; «otra» o None → línea neutra.
##  Al llegar, Raiha y quien habla; las demás, fuera de cuadro. En el eco 11,
##  las seis en pantalla: Raiha en 0.10 y las cinco de 0.40 a 0.88.
################################################################################

label cap2_ap_gran_tanque:

    scene bg_acuario
    with fade

    narrador "El tanque grande ocupaba una pared entera, del suelo al techo."

    narrador "Raiha llegó primera. Y se quedó quieta delante del cristal."

    ## [PROVISIONAL] Música del acuario pendiente de decidir.
    play music main_theme fadein 2.0 volume 1.0

    scene cg_raiha_tanque
    with dissolve

    narrador "Un tiburón ballena pasó por encima de ella, despacio. Era enorme."

    narrador "Raiha tenía las dos manos pegadas al cristal y la boca abierta."

    raiha "Hermanito... es más grande que nuestra casa."

    mc "Es más grande que el edificio entero."

    raiha "¿Y no se choca con las paredes?"

    mc "Supongo que ya se sabe el camino."

    raiha "...Antes me gustaban mucho los peces."

    mc "¿Y ahora?"

    raiha "Ahora también. Pero no se lo digas a nadie."

    mc_pensamiento "Desde lo de la excursión, decía que ya era grande para estas cosas."

    mc_pensamiento "Y ahí estaba. Con la nariz pegada al cristal."

    mc_pensamiento "No se lo iba a contar a nadie. Se lo había prometido."

    scene bg_acuario
    with dissolve

    narrador "Detrás de nosotros se oyeron pasos. Y la voz de Yotsuba, más alta que todas."

    if e6_estado_entrada == "bueno":

        narrador "Llegaron las cinco a la vez y se pusieron a nuestro alrededor."

        show raiha emocionada at pj_calla(0.25)
        show ichika c2_sonriendo at pj_habla(0.70)
        with dissolve

        ichika "Por fin. Todos juntos."

        nino "Yo solo vine por las medusas."

        yotsuba "¡Mentira! ¡Fuiste la primera en llegar después de mí!"

        nino "...Eso no cuenta."

        mc_pensamiento "Hace un mes, no se sentaban a menos de dos sillas de mí."

        mc_pensamiento "Ahora tenía a las cinco alrededor, discutiendo por quién llegó antes."

    elif e6_estado_entrada == "superado":

        narrador "Las cinco llegaron juntas. Se pararon ante el cristal y, por un momento, nadie habló."

        show raiha hablando at pj_calla(0.25)
        show ichika c2_neutral at pj_habla(0.70)
        with dissolve

        ichika "¿Te das cuenta? Hace una semana, esto no estaba nada claro."

        yotsuba "¡Pero aquí estamos! ¡Los siete!"

        mc "Los siete."

        show ichika c2_sonriendo at pj_habla(0.70)
        with disolucion_lenta

        ichika "Pues que no se repita. Mi corazón ya no está para esos sustos."

        mc_pensamiento "Nadie dijo nada más. No hacía falta."

        mc_pensamiento "Seguíamos aquí. Con eso bastaba por hoy."

    else:

        narrador "Yotsuba e Ichika vinieron directo hacia nosotros. Las demás, un poco más atrás."

        show raiha hablando at pj_calla(0.25)
        show ichika c2_sonriendo at pj_habla(0.70)
        with dissolve

        ichika "Por fin. ¿Estamos todos?"

        yotsuba "¡Todos!"

        narrador "Las otras saludaron desde donde estaban. Cada una a su manera."

        mc_pensamiento "No estábamos todos igual de cerca. Pero estábamos todos."

        mc_pensamiento "Hace un mes, eso habría sido imposible."

    hide ichika
    with dissolve

    ## Las seis en pantalla: Raiha a la izquierda; las cinco juntas, Yotsuba la más cercana.
    show raiha hablando at pj_calla(0.10)
    with mover

    show yotsuba c2_sonriendo at pj_calla(0.40)
    show ichika c2_sonriendo at pj_calla(0.52)
    show nino c2_neutral at pj_calla(0.64)
    show miku c2_neutral at pj_calla(0.76)
    show itsuki c2_neutral at pj_calla(0.88)
    with dissolve

    narrador "Raiha se dio la vuelta y las miró a las cinco. Una por una."

    if eco_cena == "verdad":

        show raiha regano at pj_habla(0.10)
        with disolucion_lenta

        raiha "...Un momento."

        raiha "¡Ustedes son las que fallaron a propósito!"

        show raiha regano at pj_calla(0.10)
        show yotsuba c2_neutral at pj_calla(0.40)
        show ichika c2_neutral at pj_calla(0.52)
        with disolucion_lenta

        narrador "Cinco caras iguales se quedaron congeladas a la vez."

        mc_pensamiento "Se lo conté en la cena, el segundo día. Y Raiha no se olvida de nada."

        narrador "Yotsuba fue la primera en moverse. Se agachó otra vez a su altura."

        show yotsuba c2_neutral at pj_habla(0.40)
        with disolucion_lenta

        yotsuba "Sí. Fuimos nosotras. Perdón."

        narrador "Detrás de ella, las otras cuatro bajaron la cabeza. Hasta Nino."

        show yotsuba c2_neutral at pj_calla(0.40)
        show raiha hablando at pj_habla(0.10)
        with disolucion_lenta

        raiha "...¿Me pides perdón a mí?"

        show raiha hablando at pj_calla(0.10)
        show yotsuba c2_neutral at pj_habla(0.40)
        with disolucion_lenta

        yotsuba "Esa noche tu hermano llegó triste a casa por nuestra culpa. Tú lo viste."

        show yotsuba c2_neutral at pj_calla(0.40)
        show raiha hablando at pj_habla(0.10)
        with disolucion_lenta

        raiha "...Bueno. Pero ahora ya aprueban, ¿no?"

        show raiha hablando at pj_calla(0.10)
        show yotsuba c2_sonriendo at pj_habla(0.40)
        show ichika c2_sonriendo at pj_calla(0.52)
        show nino c2_sonriendo at pj_calla(0.64)
        show miku c2_sonriendo at pj_calla(0.76)
        show itsuki c2_sonriendo at pj_calla(0.88)
        with disolucion_lenta

        yotsuba "¡Todas!"

        show yotsuba c2_sonriendo at pj_calla(0.40)
        show raiha emocionada at pj_habla(0.10)
        with disolucion_lenta

        raiha "Entonces las perdono. A todas."

        show raiha emocionada at pj_calla(0.10)
        show ichika c2_sonriendo at pj_habla(0.52)
        with disolucion_lenta

        ichika "Menos mal. Das más miedo que tu hermano."

        show ichika c2_sonriendo at pj_calla(0.52)
        with disolucion_lenta

        mc_pensamiento "Mi hermana tardó diez segundos en perdonarlas. A mí me costó un mes."

    elif eco_cena == "va_bien":

        show raiha hablando at pj_habla(0.10)
        with disolucion_lenta

        raiha "Mi hermano dijo en la cena que todo iba bien. Desde el primer día."

        show raiha hablando at pj_calla(0.10)
        show yotsuba c2_neutral at pj_calla(0.40)
        show ichika c2_neutral at pj_calla(0.52)
        with disolucion_lenta

        narrador "Las cinco se miraron entre ellas."

        show ichika c2_sonriendo at pj_habla(0.52)
        with disolucion_lenta

        ichika "...Desde el primer día. Claro."

        show ichika c2_sonriendo at pj_calla(0.52)
        show yotsuba c2_sonriendo at pj_habla(0.40)
        with disolucion_lenta

        yotsuba "¡Clarísimo!"

        show yotsuba c2_sonriendo at pj_calla(0.40)
        show nino c2_sonriendo at pj_habla(0.64)
        with disolucion_lenta

        nino "Sí, sí. Fuimos unas alumnas ejemplares."

        show nino c2_sonriendo at pj_calla(0.64)
        show miku c2_sonriendo at pj_calla(0.76)
        show itsuki c2_sonrojada at pj_calla(0.88)
        show raiha regano at pj_habla(0.10)
        with disolucion_lenta

        raiha "¿Por qué se ríen?"

        mc "Por nada. Mira, ahí vuelve el tiburón."

        mc_pensamiento "Algún día se lo cuento. Hoy no."

    else:

        show raiha emocionada at pj_habla(0.10)
        with disolucion_lenta

        raiha "Gracias por aguantar a mi hermano. No es fácil."

        show raiha emocionada at pj_calla(0.10)
        show yotsuba c2_sonriendo at pj_habla(0.40)
        with disolucion_lenta

        yotsuba "¡Si es él quien nos aguanta a nosotras! ¡Somos cinco!"

        show yotsuba c2_sonriendo at pj_calla(0.40)
        show raiha hablando at pj_habla(0.10)
        with disolucion_lenta

        raiha "Ya. Pero él solo se queja por cinco."

        show raiha hablando at pj_calla(0.10)
        show nino c2_sonriendo at pj_habla(0.64)
        with disolucion_lenta

        nino "Eso es verdad."

        mc "Estoy aquí, ¿sabes?"

        show nino c2_sonriendo at pj_calla(0.64)
        show ichika c2_sonriendo at pj_calla(0.52)
        show miku c2_sonriendo at pj_calla(0.76)
        show itsuki c2_sonriendo at pj_calla(0.88)
        with disolucion_lenta

        narrador "Se rieron las seis. Yo no. Bueno, un poco."

    hide raiha
    hide yotsuba
    hide ichika
    hide nino
    hide miku
    hide itsuki
    with dissolve

    stop music fadeout 1.5

    return


################################################################################
##  A5 · YOTSUBA Y RAIHA (gancho de Yotsuba antes del hub 1)
##  CG cg_yotsuba_raiha: exclusivo de la sección «Capítulo 2» de la Galería.
##  Cobra la siembra de A2 («En mi equipo nadie dice "me da igual"») y la bolsa
##  de la tienda (A3): Yotsuba le regaló a Raiha el último llavero, que había
##  comprado para ella misma. Raiha se lo presta «hasta que sepa qué quiere».
##  Siembra: beat de Yotsuba (no está en su propia lista) y su cita
##  («¿Y tú qué quieres hacer hoy?»). El llavero puede volver en el cumpleaños.
##  Sin variables.
################################################################################

label cap2_ap_yotsuba_raiha:

    scene bg_acuario
    with fade

    narrador "Las demás se adelantaron hacia los pingüinos. Raiha no se movió del cristal."

    narrador "Yotsuba tampoco. Se sentó en el suelo a su lado, sin pensarlo."

    play music yotsuba fadein 2.0

    scene cg_yotsuba_raiha
    with dissolve

    narrador "Las dos tenían la frente pegada al cristal. Yo me quedé un paso atrás."

    narrador "Raiha sacó la bolsa de la tienda. Dentro había un llavero del tiburón ballena."

    raiha "Yotsuba. ¿Por qué me lo regalaste?"

    yotsuba "¡Porque no le quitabas los ojos de encima!"

    raiha "Pero era para ti. Te vi pagarlo."

    yotsuba "...¿Me viste?"

    raiha "Y era el último."

    yotsuba "¡Por eso! Si es el último, mejor que lo tenga quien más lo quiera."

    mc_pensamiento "Lo dijo rápido. Se notaba que no era la primera vez que lo hacía."

    raiha "¿Y tú no lo querías?"

    yotsuba "A mí me da igual. Ya tengo muchas cosas."

    raiha "Tú dijiste que en tu equipo nadie dice «me da igual»."

    narrador "Yotsuba fue a decir algo. Pero se calló."

    yotsuba "...Me pillaste."

    raiha "Entonces, ¿tú qué querías ver hoy?"

    narrador "Yotsuba miró el tanque. Luego a Raiha. Luego a mí."

    yotsuba "Pues... no sé. Creo que nunca me lo he preguntado."

    mc_pensamiento "Cuarenta y tres minutos esperando en la entrada. Y no sabía qué quería ver."

    raiha "Entonces te lo presto. Me lo devuelves cuando sepas qué quieres tú."

    yotsuba "...Trato hecho."

    narrador "Se dieron la mano muy serias. Como si firmaran un contrato."

    mc_pensamiento "Mi hermana acababa de hacerle la pregunta que nadie le hacía."

    mc_pensamiento "Y me di cuenta de que yo tampoco se la había hecho nunca."

    scene bg_acuario
    with dissolve

    show raiha emocionada at pj_calla(0.25)
    show yotsuba c2_sonriendo at pj_habla(0.70)
    with dissolve

    yotsuba "¡Bueno! ¡A los pingüinos, que se nos van!"

    narrador "Se levantó de un salto, con el llavero bien apretado en el puño."

    show yotsuba c2_sonriendo at pj_calla(0.70)
    show raiha emocionada at pj_habla(0.25)
    with disolucion_lenta

    raiha "¡Los pingüinos no se van, Yotsuba! ¡Viven aquí!"

    show raiha emocionada at pj_calla(0.25)
    show yotsuba c2_sonrojada at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡Pues por si acaso!"

    hide yotsuba
    hide raiha
    with dissolve

    narrador "Salieron corriendo las dos. Otra vez sin esperarme."

    stop music fadeout 1.5

    return


################################################################################
##  A6 · LA FOTO Y EL CIERRE
##  Cobra «¿Y la próxima foto, cuándo?» (E6) y el «salgo en la próxima» de
##  Yotsuba: la toma Raiha y él sale en medio, pero cortado del cuello arriba.
##  CG cg_foto_acuario: sección «Capítulo 2». Siembra la foto de Isanari en el
##  cumpleaños (en medio / en un borde / fuera, según clima_cap2).
##  Cierre: empiezan las vacaciones de primavera, las clases del contrato siguen
##  y él se hace, una sola vez, la pregunta del capítulo. Sin variables.
##  Después: jump cap2_interconexion_1 (desde cap2_apertura).
################################################################################

label cap2_ap_foto:

    scene bg_acuario
    with fade

    play music main_theme fadein 2.0 volume 1.0

    narrador "A la salida, el tiburón ballena volvió a pasar por el tanque grande."

    narrador "Raiha se plantó delante de nosotros con mi celular en la mano."

    show raiha emocionada at pj_habla(0.5)
    with dissolve

    raiha "¡Foto! ¡Las cinco delante del tiburón!"

    raiha "¡Y tú también, hermanito! ¡Ponte con ellas!"

    mc "Yo hago la foto. Tú ponte con ellas."

    show raiha regano at pj_habla(0.5)
    with disolucion_lenta

    raiha "No. Siempre sales tú haciendo la foto. O sea, que nunca sales."

    mc_pensamiento "No supe qué contestarle. Tenía razón."

    hide raiha
    with dissolve

    narrador "Fui a ponerme en una esquina. Yotsuba me agarró del brazo y me metió en medio."

    yotsuba "¡Aquí! ¡En el centro! ¡Que eres el invitado!"

    scene cg_foto_acuario
    with dissolve

    raiha "¡Más juntas! ¡Nino, no pongas esa cara!"

    nino "Es mi cara normal."

    raiha "¡Pues pon otra!"

    yotsuba "¡Yo pongo dos dedos! ¡No, cuatro! ¡No, cinco, uno por cada una!"

    ichika "Así no se te va a ver la cara, Yotsuba."

    itsuki "¿Ya? Se me cansa la sonrisa."

    miku_c2 "Todavía no ha hecho ninguna."

    raiha "¡A la de tres! Uno... dos..."

    play audio audio.sfx_camara volume 1.5

    narrador "El flash nos pilló a todos a medias. A mí, más que a nadie."

    narrador "Raiha miró la pantalla y frunció el ceño."

    raiha "Hermanito... te corté."

    mc "¿Mucho?"

    raiha "La cabeza. Entera. Es que eres muy alto y desde aquí no cabes."

    nino "Pues así estás mejor."

    yotsuba "¡Pero sale! ¡Eso cuenta!"

    mc_pensamiento "Las cinco sonriendo delante del tiburón. Y yo en medio, sin cabeza."

    mc_pensamiento "Pero salía en la foto."

    scene bg_acuario
    with dissolve

    show raiha emocionada at pj_calla(0.25)
    show yotsuba c2_sonriendo at pj_habla(0.70)
    with dissolve

    yotsuba "¡Y mañana empiezan las vacaciones de primavera!"

    ichika "Vacaciones para el instituto. Nosotras seguimos teniendo tutor."

    itsuki "Las clases siguen igual, ¿verdad?"

    mc "Igual. El contrato no se va de vacaciones."

    nino "Qué pena. Para ti, digo."

    show yotsuba c2_sonriendo at pj_calla(0.70)
    show raiha emocionada at pj_habla(0.25)
    with disolucion_lenta

    raiha "¡Yotsuba! ¿La próxima vez puedo venir?"

    show raiha emocionada at pj_calla(0.25)
    show yotsuba c2_sonriendo at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡La próxima vez vienes de invitada especial!"

    ## Despedida en la puerta: las seis en pantalla, como en A4.
    show raiha emocionada at pj_calla(0.10)
    show yotsuba c2_sonriendo at pj_calla(0.40)
    with mover

    show ichika c2_sonriendo at pj_calla(0.52)
    show nino c2_neutral at pj_calla(0.64)
    show miku c2_neutral at pj_calla(0.76)
    show itsuki c2_neutral at pj_calla(0.88)
    with dissolve

    narrador "En la puerta del acuario nos despedimos. Cada una a su manera."

    show ichika c2_sonriendo at pj_habla(0.52)
    with disolucion_lenta

    ichika "Cuida a tu hermano, Raiha. Lo necesitamos entero para la próxima clase."

    show ichika c2_sonriendo at pj_calla(0.52)
    show raiha emocionada at pj_habla(0.10)
    with disolucion_lenta

    raiha "¡Lo cuido yo! ¡Siempre!"

    show raiha emocionada at pj_calla(0.10)
    show nino c2_neutral at pj_habla(0.64)
    with disolucion_lenta

    nino "A la próxima ven con el moño bien atado."

    show nino c2_neutral at pj_calla(0.64)
    show miku c2_sonriendo at pj_habla(0.76)
    with disolucion_lenta

    miku_c2 "Adiós, Raiha. Otro día te enseño un castillo."

    show miku c2_sonriendo at pj_calla(0.76)
    show itsuki c2_sonriendo at pj_habla(0.88)
    with disolucion_lenta

    itsuki "Gracias otra vez por el almuerzo. Te debo una."

    show itsuki c2_sonriendo at pj_calla(0.88)
    show raiha emocionada at pj_habla(0.10)
    with disolucion_lenta

    raiha "¡Adiós a todas! ¡Hasta la próxima!"

    show raiha emocionada at pj_calla(0.10)
    with disolucion_lenta

    mc "Nos vemos en clase."

    show yotsuba c2_sonriendo at pj_habla(0.40)
    with disolucion_lenta

    yotsuba "¡En clase y antes! ¡Las vacaciones son muy largas!"

    hide raiha
    hide yotsuba
    hide ichika
    hide nino
    hide miku
    hide itsuki
    with dissolve

    narrador "Yotsuba nos dijo adiós con el llavero en la mano hasta que doblamos la esquina."

    scene bg_negro
    with fade

    narrador "En el tren de vuelta, Raiha se durmió sobre mi brazo a la segunda estación."

    narrador "Seguía con el celular en la mano. Con la foto abierta."

    scene cg_foto_acuario
    with dissolve

    mc_pensamiento "Hoy no había clase. Nadie me pagaba por estar ahí."

    mc_pensamiento "Y aun así, fui. Y ellas me esperaban."

    mc_pensamiento "Si no era el tutor... ¿qué era yo para ellas?"

    scene bg_negro
    with dissolve

    raiha "...Hermanito."

    mc "¿Mm?"

    raiha "Yotsuba me cae muy bien."

    raiha "Y las otras cuatro también. Un poco menos. Pero también."

    mc_pensamiento "Volvió a dormirse antes de que pudiera contestarle."

    stop music fadeout 2.0

    scene bg_cuarto_mc
    with fade

    play music hogar fadein 2.0 volume 1.0

    narrador "Dejé el celular en el escritorio. Con la foto todavía abierta."

    mc_pensamiento "El contrato dice a qué hora entro y a qué hora salgo."

    mc_pensamiento "De las tardes libres no dice nada."

    mc_pensamiento "Dos semanas de vacaciones. No me iban a alcanzar para las cinco."

    mc_pensamiento "Esta vez nadie me iba a mandar a verlas."

    mc_pensamiento "Si quiero saber qué soy yo para ellas, tendré que buscar por mi cuenta."

    narrador "Apagué la pantalla."

    stop music fadeout 2.0

    scene bg_negro
    with fade

    narrador "Primer día de vacaciones."

    return


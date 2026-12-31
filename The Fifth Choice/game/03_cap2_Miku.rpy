################################################################################
##  03_cap2_Miku.rpy — Cita de Miku · «La guía» (G04)
##
##  MOV. 1 · Llegada
##  MOV. 2 · La cita (la audioguía y la armadura) + menú de gesto
##  MOV. 3 · La Grieta (el estandarte y el grupo de desconocidos)
##  MOV. 4 · La Decisión (decision_peso, 3 ramas)
##  MOV. 5 · Lo que queda de la tarde
##  MOV. 6 · Despedida (CG 5 del banco de la salida, solo en la cálida)
##
##  Se llama desde cap2_hub (03_cap2_hubs.rpy) y vuelve con return.
##  Lee:     rama_de("miku"), miku_visitada_cap1, e6_domingo, e6_domingo_hermana
##  Escribe: miku_rama_cap2, miku_visitada_cap2, desaires_cap2 (Mov. 4),
##           gesto_cap2["miku"] (Mov. 2) y los puntos con sumar_punto
##           (cálida 3, tibia 1, fría 0). El menú de gesto no suma puntos.
##  Guion:   docs/CAPITULO_2/CAP2_DEFINICION.md §5.
##
##  Voz: las líneas de Miku van con miku_c2, sin «...» delante. El hablante lo
##  añade solo si su rama del Cap. 1 no fue cálida. Los silencios puros van con
##  miku "...", para que no salga «......».
##  Regla de la cita: no hay cocina. Va de lo que ella ama, no de lo que hace.
##  Su miedo son las caras de la gente («la de esperar a que termine», Cap. 1),
##  no sus hermanas, la escuela ni su padre.
################################################################################

## --- [NUEVO] Assets de la cita (rutas propuestas; Code las confirma) ----------

## Fondo: la sala del Sengoku. Penumbra cálida: armadura de melena blanca en su
## vitrina a la izquierda (la «del centro» de la sala), estandarte con asta al fondo
## a la derecha, vitrina de espadas a la derecha y banca baja en medio. Toda la cita.
image bg_museo_sengoku = "images/bg/cap2_citas/museo_sengoku.webp"

## La misma sala a la hora de cerrar (Mov. 5 y 6): luz más baja y más cálida.
image bg_museo_sengoku_cierre = Transform(
    "images/bg/cap2_citas/museo_sengoku.webp",
    matrixcolor = BrightnessMatrix(-0.08) * SaturationMatrix(0.9) * TintMatrix("#f0dcc4")
)

## CG 1 · Llegada (sección de Miku en la Galería). POV de pie, sin el MC. Miku
## sentada en una mesa de la cafetería de la entrada, con las manos sobre el mapa
## y las dos entradas en su borde. Audífonos al cuello. A la izquierda, la silla
## vacía, vista de lado. En la pared, el cartel de la exposición: un casco de
## samurái.
image cg_miku_vestibulo = "images/cg/cap2_citas/miku_vestibulo.webp"

## CG 2 · La cita (sección de Miku). Frente a la armadura de Takeda, en su vitrina:
## Miku de tres cuartos, señalando el casco de melena blanca con el brazo de lado
## y hablando con ganas. El MC fuera de cuadro: la cámara es él, un paso detrás,
## sin nuca ni pelo en primer plano.
image cg_miku_armadura = "images/cg/cap2_citas/miku_armadura.webp"

## CG 3 · La Grieta (sección de Miku). POV entre el grupo, sin el MC. Dos señores
## canosos de traje gris, desenfocados en los bordes. Miku de frente, junto al
## estandarte: labios entreabiertos y una mano en un auricular, con los
## audífonos al cuello.
##
image cg_miku_estandarte = "images/cg/cap2_citas/miku_estandarte.webp"

## CG 4 · La Decisión (sección de Miku). Misma semilla que el CG 3. Mira a cámara
## por encima de los señores, con los labios apretados y los dedos apretando el
## auricular, aún al cuello. El estandarte a su derecha y la vitrina de espadas
## más allá.
image cg_miku_mirada = "images/cg/cap2_citas/miku_mirada.webp"

## CG 5 · Momento cálido (sección de Miku). Solo en la rama cálida. Tono romántico.
## Un banco frente al museo, al atardecer. Miku con los audífonos puestos y la
## cabeza en el hombro del MC; el auricular de su lado queda contra él. Ojos
## cerrados, mejillas rojas. Del MC solo se ve la manga corta azul marino, en el
## borde izquierdo, cortada por el borde del cuadro y sin pelo ni muñeca.
##
image cg_miku_banco = "images/cg/cap2_citas/miku_banco.webp"

## Pista nueva de la cita: suena de la Llegada a la Grieta (CAP2_DEFINICION §10).
## Code puede moverla a 00_definiciones.rpy con las demás pistas.
define audio.cita_miku = "audio/bgm/cap2/cita_miku.ogg"

## Visitantes del museo (Mov. 3 a 5). Un solo hablante para cualquier desconocido.
define visitante = ui_personaje(_("Visitante"), "#95A5A6")


label cap2_cita_miku:

    ############################################################################
    ##  MOVIMIENTO 1 · Llegada
    ##  El pretexto: una exposición sobre Takeda y le sobra una entrada. Todo el
    ##  movimiento pasa sobre el CG 1 (la mesa del vestíbulo): tronco común y,
    ##  después, la marca según el Cap. 1: «Volviste» / no visitada (la silla de
    ##  enfrente) / cálida (la soda de matcha) / tibia («Todavía estoy pensando qué
    ##  querías decir») / fría («Hoy no»). El sprite entra al pasar a la sala.
    ##  El mapa del museo lo cobra el gesto «mapa» (Mov. 2).
    ############################################################################

    scene cg_miku_vestibulo
    with pagina

    play music cita_miku fadein 2.0

    narrador "La noche anterior me llegó un mensaje de Miku."

    narrador "«Me sobra una entrada. Museo de historia. Mañana a las diez.»"

    mc_pensamiento "Para ser Miku, eso era casi una carta. Lo había pensado mucho."

    narrador "La encontré sentada en la cafetería de la entrada, revisando el mapa del museo."

    narrador "Tenía nuestras dos entradas encima del mapa, bien ordenadas."

    narrador "En la pared, un cartel con un casco de melena blanca: «Takeda Shingen, el Tigre de Kai»."

    mc "¿Llevas mucho rato?"

    miku_c2 "Abrieron a las nueve."

    mc "Quedamos a las diez."

    miku_c2 "Ya. Quería verla sola primero. Por si lloraba."

    mc "¿Y lloraste?"

    miku_c2 "No te lo voy a decir."

    narrador "Dejó una entrada sobre la mesa, frente a mí."

    miku_c2 "Me sobraba. No iba a dejar que se perdiera."

    mc_pensamiento "No me lo creí ni un segundo, pero preferí seguirle la corriente."

    if e6_domingo == "promesa" and e6_domingo_hermana == "miku":

        ## No visitada en el Cap. 1, pero el domingo él se sentó enfrente en la
        ## biblioteca (03_cap2_apertura.rpy, cap2_ap_promesa_miku).
        narrador "Me senté en la silla de enfrente. Ella la miró, y después me miró a mí."

        miku_c2 "Volviste."

        mc "Dije que me iba a sentar enfrente. No dije cuántas veces."

        miku_c2 "Dos veces seguidas ya no es casualidad."

        narrador "Lo dijo muy seria. Pero giró el mapa para que lo viéramos los dos."

    elif not miku_visitada_cap1:

        ## No visitada en el Cap. 1: cumple la promesa del E6 (e6_promesas). La
        ## promesa era de su libreta: a ella nunca se la dijo en voz alta.
        narrador "Enfrente de ella había una silla libre. Me senté sin preguntar."

        mc_pensamiento "No era la biblioteca. Pero la silla de enfrente seguía vacía. Hasta hoy."

        miku_c2 "Esa silla siempre se queda vacía."

        mc "Ya no."

        narrador "Se me quedó mirando un rato largo. Después giró el mapa hacia mí."

        mc_pensamiento "No dijo nada más. Pero ya no lo miraba sola."

    elif rama_de("miku") == "calida":

        narrador "Sacó del bolso dos latas verdes y empujó una hacia mi lado de la mesa."

        miku_c2 "Soda de matcha. Para entrar con fuerzas."

        play sound audio.sfx_lata volume 0.8
        narrador "La abrí sin que me lo pidiera. Esta vez no se quedó esperando el veredicto."

        mc "Sigue sabiendo a pasto."

        miku_c2 "Sí. Y sigue siendo bueno."

        mc_pensamiento "Ya no ponía un silencio delante de cada frase. Yo todavía no me acostumbraba."

    elif rama_de("miku") == "tibia":

        miku_c2 "Todavía estoy pensando qué querías decir."

        mc "¿Con qué?"

        miku_c2 "Con que se me da bien."

        mc "¿Sigues con eso?"

        miku_c2 "Sí. Por eso te invité. Para que lo veas de cerca."

        mc_pensamiento "Para que lo viera y le dijera si era verdad. Seguía esperando una nota."

    else:

        ## La única vez que el Cap. 2 nombra la rama fría de Miku en el Cap. 1.
        miku_c2 "Hoy no."

        mc "¿Hoy no qué?"

        miku_c2 "Hoy no hay temario. Aquí nada entra en el examen."

        narrador "Lo dijo sin enfado, como quien pone una regla."

        mc "Entendido."

        mc_pensamiento "Me pareció justo. La otra regla la había puesto yo."

    scene bg_museo_sengoku
    with dissolve

    show miku c2_neutral at pj_habla(0.5)
    with dissolve

    miku_c2 "La exposición está en la sala del Sengoku, al fondo. Vamos por orden."

    mc "¿Hay un orden?"

    show miku c2_sonriendo at pj_habla(0.5)
    with disolucion_lenta

    miku_c2 "Siempre hay un orden."

    show miku c2_sonriendo at pj_calla(0.5)
    with disolucion_lenta

    narrador "Cruzó las primeras salas sin mirar ni un cartel. Se sabía el camino de memoria."

    mc_pensamiento "Una hora antes de que yo llegara. Y seguro que no era la primera vez que venía."

    hide miku
    with dissolve

    jump cap2_miku_m2


label cap2_miku_m2:

    ############################################################################
    ##  MOVIMIENTO 2 · La cita
    ##  Solo pasarlo bien. Él alquila una audioguía; Miku se adelanta a lo que va a
    ##  decir, la corrige y acaba haciendo ella de guía (el título de la cita).
    ##  CG 2 frente a la armadura. Después busca en la cara de él «la de esperar a
    ##  que termine» y no la encuentra: estreno de c2_radiante, lo ven las tres
    ##  ramas. Se repite una sola vez, en el Mov. 5 de la cálida.
    ##  Menú de gesto (sin puntos): ella se va a la última vitrina y le explica una
    ##  carta en voz baja, sola. gesto_cap2["miku"] = "silencio" / "mapa" /
    ##  "foto". Eco en el cumpleaños (G12). Si es «foto», el Mov. 5 de la cálida
    ##  añade una línea. Las tres opciones vuelven a la misma línea.
    ############################################################################

    scene bg_museo_sengoku
    with dissolve

    narrador "En la puerta de la sala alquilé una audioguía. Un aparato con un solo auricular."

    show miku c2_neutral at pj_habla(0.5)
    with dissolve

    miku_c2 "¿Para qué es eso?"

    mc "Para entender lo que estoy viendo."

    miku_c2 "Ponle el 4. Es sobre la armadura del centro."

    narrador "Apreté el 4. Una voz muy seria empezó a hablar de la armadura."

    miku_c2 "Ahora va a decir que la melena del casco es de pelo de caballo."

    narrador "Diez segundos después, la voz dijo que la melena del casco era de pelo de caballo."

    show miku c2_sonriendo at pj_habla(0.5)
    with disolucion_lenta

    miku_c2 "Es de yak. Un animal de las montañas del Tíbet. La traían de muy lejos."

    mc "¿Y por qué la audioguía dice otra cosa?"

    miku_c2 "Porque la grabaron con prisa."

    narrador "Le bajé el volumen hasta que la voz se calló. Miku siguió sola, y lo hizo mejor."

    mc_pensamiento "La audioguía me costó 500 yenes. La guía de Miku era gratis y sabía más."

    hide miku
    with dissolve

    scene cg_miku_armadura
    with dissolve

    narrador "Frente a la armadura, Miku se olvidó de bajar la voz."

    miku_c2 "Este casco lo copiaron mil veces. En cuadros, en películas, en videojuegos."

    miku_c2 "Y este también es una copia. Casi todo lo que la gente conoce de él lo es."

    mc "¿Entonces qué estamos mirando?"

    miku_c2 "Lo que la gente se imaginó que era él. Eso también es historia."

    mc "¿Y cómo era de verdad?"

    miku_c2 "Escribió sus propias leyes. En una decía que, si él la rompía, cualquiera podía reclamarle."

    mc "¿Un señor de la guerra que se ponía reglas a sí mismo?"

    miku_c2 "Por eso me gusta. Le decían el Tigre de Kai, y aun así dejaba que lo corrigieran."

    mc_pensamiento "El cartel de la vitrina tenía tres líneas. Ella ya iba por la décima, sin mirarlo."

    mc "Sigue."

    narrador "Y siguió. Una vitrina, y otra, y otra más."

    scene bg_museo_sengoku
    with dissolve

    show miku c2_neutral at pj_habla(0.5)
    with dissolve

    narrador "En la cuarta vitrina se calló de golpe y se quedó mirándome la cara."

    mc "¿Qué pasa?"

    miku_c2 "Estaba buscando tu cara."

    mc "¿Qué cara?"

    miku_c2 "La de esperar a que termine. La que pone la gente cuando hablo de esto."

    ## Estreno de c2_radiante: lo ven las tres ramas. Se repite en el Mov. 5 cálido.
    show miku c2_radiante at pj_habla(0.5)
    with disolucion_lenta

    miku_c2 "No la tienes."

    mc_pensamiento "Sonrió. Y yo lo único que había hecho era escucharla."

    show miku c2_sonriendo at pj_habla(0.5)
    with disolucion_lenta

    miku_c2 "Espérame un momento. Al fondo hay cartas escritas por él. De verdad, no copias."

    show miku c2_sonriendo at pj_calla(0.5)
    with disolucion_lenta

    narrador "Se fue a la última vitrina. El mapa se le quedó en la banca del centro."

    hide miku
    with dissolve

    narrador "Leía con la nariz casi pegada al cristal. Y hablaba sola, en voz baja."

    mc_pensamiento "Seguía contando la carta, aunque yo me había quedado en la banca. No podía evitarlo."

    ## --- Menú de gesto (sin puntos). Eco en el cumpleaños, G12 -----------------
    menu:

        mc_pensamiento "Ni se acuerda de que estoy aquí. Tengo un minuto."

        "Ponerme a su lado y leer la carta con ella, sin decir nada.":

            $ gesto_cap2["miku"] = "silencio"

            narrador "Fui hasta la vitrina y me puse a su lado. No dije nada."

            narrador "La carta estaba en japonés antiguo. No entendí ni una línea. Me quedé igual."

            show miku c2_neutral at pj_habla(0.5)
            with dissolve

            narrador "Ella siguió leyendo. Al rato se acercó un poco, sin darse la vuelta."

            miku_c2 "No entiendes nada, ¿verdad?"

            mc "Ni una palabra."

            miku_c2 "¿Y por qué no te vas a mirar otra cosa?"

            mc "Porque aquí se siente bien."

            show miku c2_sonrojada at pj_habla(0.5)
            with disolucion_lenta

            miku_c2 "Casi nadie aguanta un silencio conmigo sin sacar el celular."

        "Marcarle en el mapa las piezas que me fue explicando.":

            $ gesto_cap2["miku"] = "mapa"

            narrador "Tomé su mapa de la banca. Con un lápiz, resalté las piezas que me había explicado."

            narrador "Les puse un número a cada una, en el mismo orden en que las vimos."

            show miku c2_neutral at pj_habla(0.5)
            with dissolve

            miku_c2 "¿Qué haces con mi mapa?"

            mc "Tu recorrido. Por si algún día quieres repetirlo."

            narrador "Lo miró un buen rato. Siguió los números con el dedo."

            show miku c2_sonrojada at pj_habla(0.5)
            with disolucion_lenta

            miku_c2 "Es el orden en que lo haría yo. Si fuera guía."

            narrador "No lo guardó en el bolso. Lo dobló y se lo metió en el bolsillo de la chaqueta."

        "Sacarle una foto mientras habla sola frente a la vitrina.":

            $ gesto_cap2["miku"] = "foto"

            play audio audio.sfx_camara volume 1.0

            narrador "Saqué el celular. El sonido de la cámara rebotó en toda la sala."

            show miku c2_escondida at pj_habla(0.5)
            with dissolve

            narrador "Se dio la vuelta y se subió el cuello del suéter hasta la nariz."

            miku_c2 "Bórrala."

            mc "Salías contando la carta."

            miku_c2 "Estaba hablando sola."

            mc "Por eso salió bien."

            narrador "Me miró por encima del cuello del suéter. No volvió a pedírmelo."

            miku_c2 "No se la enseñes a nadie."

    show miku c2_sonriendo at pj_habla(0.5)
    with disolucion_lenta

    miku_c2 "Falta la mejor parte. La dejé para el final. Para eso es el orden."

    mc "¿Cuál es?"

    miku_c2 "La del fondo. El estandarte."

    show miku c2_sonriendo at pj_calla(0.5)
    with disolucion_lenta

    narrador "Fue hacia el fondo sin esperarme. Toda la mañana sin prisa, y ahora casi corría."

    hide miku
    with dissolve

    jump cap2_miku_m3


label cap2_miku_m3:

    ############################################################################
    ##  MOVIMIENTO 3 · La Grieta
    ##  El estandarte de Takeda (Furinkazan). Ella le explica las cuatro frases a
    ##  él; a la tercera se ha juntado un grupo de desconocidos detrás y alguien
    ##  pregunta si es la guía. Se da la vuelta, ve las caras y se congela justo en
    ##  «inmóvil como la montaña». La mano se le va sola a los audífonos (su escudo
    ##  del Cap. 1) y se queda a medio subir: el cálido del Mov. 4 la baja.
    ##  Él ve las caras de verdad (una libreta, una niña con la boca abierta), pero
    ##  no las nombra: lo que significan lo descubre ella en la cálida.
    ##  Música: la pista de la cita se apaga al llegar el grupo; tregua cuando ella se da la vuelta (AU02).
    ############################################################################

    scene bg_museo_sengoku
    with dissolve

    narrador "Colgando al fondo de la sala había una tela desgastada, con cuatro líneas escritas."

    show miku c2_neutral at pj_habla(0.5)
    with dissolve

    miku_c2 "Es el estandarte de Takeda. Lo llevaba a todas sus batallas."

    mc "¿Qué dice?"

    miku_c2 "Es una frase de un libro chino de estrategia. Cuatro líneas."

    miku_c2 "Rápido como el viento. Callado como el bosque."

    stop music fadeout 3.0

    narrador "Detrás de nosotros se oyeron pasos. Un señor mayor se paró a escuchar. Después, dos más."

    miku_c2 "Feroz como el fuego..."

    narrador "Cuando terminó la tercera, ya había un grupo entero a nuestra espalda."

    hide miku
    with dissolve

    scene cg_miku_estandarte
    with dissolve

    visitante "Perdona, ¿tú eres la guía?"

    play music tregua fadein 2.0 volume 0.5
    narrador "Miku se dio la vuelta. Vio las caras. Una, dos, diez."

    miku_c2 "Y... inmóvil como la..."

    narrador "La voz se le cortó en la última palabra."

    narrador "La mano se le fue sola a los audífonos del cuello. Se quedó ahí, a medio subir."

    mc_pensamiento "Se le cerró la voz. Y todos la están mirando."

    narrador "Un señor con una libreta. Una niña con la boca abierta. Una pareja tomada del brazo."

    narrador "La niña le tiró de la manga a su madre y señaló el estandarte."

    visitante "¿Inmóvil como qué?"

    miku "..."

    narrador "Alguien carraspeó. El señor de la libreta tenía el lápiz en el aire, esperando."

    mc_pensamiento "Inmóvil como la montaña. Y ahí estaba ella, sin poder moverse."

    narrador "Nadie dijo nada. Ella tampoco."

    jump cap2_miku_m4


label cap2_miku_m4:

    ############################################################################
    ##  MOVIMIENTO 4 · La Decisión
    ##  CG 4 (al menos 10 líneas) → sprite → «Hora de decidir» y tarjetas.
    ##  El tema de Miku entra aquí (CAP2_DEFINICION §10).
    ##  Un visitante pregunta el año: la fría lo contesta («Me sé la fecha»).
    ##  Las opciones se escriben cálida / tibia / fría, que es el orden de las
    ##  pistas por defecto de decision_peso; las tarjetas salen barajadas.
    ##  Cálida: él le baja la mano de los audífonos, se la sostiene un segundo bajo
    ##          la vitrina (donde nadie lo ve) y levanta la otra para preguntarle,
    ##          como uno más del grupo. Ella le contesta a él y recupera la voz.
    ##  Tibia:  la saca de ahí con una excusa. La protege y la deja sin terminar.
    ##  Fría:   la frase y la fecha las dice él. Resuelve y le quita la voz.
    ############################################################################

    play music miku fadein 2.0

    scene cg_miku_mirada
    with dissolve

    narrador "Miku no miraba el estandarte ni al grupo. Me buscaba a mí, por encima de los hombros."

    miku_c2 "Me están mirando."

    mc "Estabas explicando."

    miku_c2 "A ti. Te lo estaba explicando a ti."

    narrador "Lo dijo bien bajo, para que solo la oyera yo."

    miku_c2 "Si me pongo los audífonos, ¿se van a ir?"

    narrador "No supe qué contestarle. Nadie se movía."

    visitante "¿Y en qué batalla lo usó? ¿En qué año fue?"

    narrador "Miku quiso decir algo. No le salió nada."

    miku_c2 "Ya ponen la cara."

    mc_pensamiento "Desde donde estaba ella, todas las caras le parecían la misma."

    narrador "Apretaba el borde de los audífonos con los dedos. Un segundo más y se los ponía."

    mc_pensamiento "Faltaban una palabra y una fecha. Y yo me sabía las dos."

    scene bg_museo_sengoku
    with dissolve

    show miku c2_escondida at pj_calla(0.5)
    with dissolve

    $ decision_peso("miku", _("¿Qué harás por Miku?"), _("Se le cerró la voz delante de un grupo de desconocidos. Y te está mirando a ti."))

    menu:

        mc_pensamiento "Tiene la mano en los audífonos. Y me está mirando a mí."

        "Bajarle la mano de los audífonos y hacerle una pregunta.":
            jump cap2_miku_m4a

        "Inventar que se nos hace tarde y llevármela a otra sala.":
            jump cap2_miku_m4b

        "Terminar yo la explicación. Me sé la fecha.":
            jump cap2_miku_m4c


## ---------------------------------------------------------------
## Movimiento 4A · Rama cálida
## ---------------------------------------------------------------

label cap2_miku_m4a:

    $ miku_rama_cap2 = "calida"
    $ miku_visitada_cap2 = True
    $ sumar_punto("miku", 3)

    narrador "Me acerqué y le bajé la mano de los audífonos. Despacio."

    narrador "La retuve bajo el borde de la vitrina, donde nadie la veía. Estaba helada."

    narrador "Y levanté la otra mano, como uno más del grupo."

    mc "Una pregunta. ¿Por qué la montaña va al final?"

    show miku c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    miku_c2 "¿Qué?"

    mc "Viento, bosque, fuego. Todo eso es moverse. ¿Por qué termina en quedarse quieto?"

    narrador "Me miró a mí. Solo a mí. Y me contestó."

    miku_c2 "Porque es lo más difícil. Correr, cualquiera puede."

    miku_c2 "Quedarse quieto cuando todo a tu alrededor se mueve, eso no."

    miku_c2 "Inmóvil como la montaña."

    show miku c2_neutral at pj_calla(0.5)
    with disolucion_lenta

    narrador "Terminó la frase. Y después levantó la vista hacia los demás."

    play sound audio.sfx_aplausos volume 0.8
    narrador "La niña aplaudió. Después, el resto del grupo."

    visitante "¡Muy bien, señorita! Eso no lo sabíamos."

    mc_pensamiento "No le daban miedo las preguntas. Le daban miedo las caras."

    mc_pensamiento "Así que le di una pregunta. Y una sola cara para contestarla: la mía."

    jump cap2_miku_m5


## ---------------------------------------------------------------
## Movimiento 4B · Rama tibia
## ---------------------------------------------------------------

label cap2_miku_m4b:

    $ miku_rama_cap2 = "tibia"
    $ miku_visitada_cap2 = True
    $ sumar_punto("miku", 1)

    mc "Perdón, se nos hace tarde. Nos están esperando."

    narrador "Nadie nos esperaba. Le toqué el hombro y le señalé la sala de al lado."

    narrador "Miku me siguió sin levantar la cabeza. El grupo se abrió para dejarnos pasar."

    show miku c2_escondida at pj_calla(0.5)
    with disolucion_lenta

    narrador "Antes de cruzar la puerta, se subió los audífonos. No sonaba nada."

    visitante "Ah... qué pena. ¡Gracias de todas formas!"

    narrador "Ella no se dio la vuelta."

    mc_pensamiento "La saqué de ahí. Era lo amable."

    mc_pensamiento "Vi cómo se le iba la mano a los audífonos. Y en vez de preguntarme por qué..."

    mc_pensamiento "...la ayudé a esconderse."

    jump cap2_miku_m5


## ---------------------------------------------------------------
## Movimiento 4C · Rama fría
## ---------------------------------------------------------------

label cap2_miku_m4c:

    $ miku_rama_cap2 = "fria"
    $ miku_visitada_cap2 = True
    $ desaires_cap2 += 1

    mc "Inmóvil como la montaña."

    mc "Lo llevó a la cuarta batalla de Kawanakajima. En 1561."

    narrador "El grupo se giró hacia mí. El señor de la libreta lo apuntó."

    visitante "¡Gracias, joven! Muy claro."

    narrador "Se fueron a la siguiente vitrina, contentos."

    show miku c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    miku_c2 "Gracias. Te lo sabías."

    mc "Entró en el examen."

    show miku c2_neutral at pj_calla(0.5)
    with disolucion_lenta

    narrador "Se bajó la mano de los audífonos. No se los puso. Tampoco volvió a hablar."

    mc_pensamiento "Lo resolví en diez segundos. Nadie se quedó con la duda."

    mc_pensamiento "La respuesta era suya. Lo pensé un segundo, y lo dejé ahí."

    jump cap2_miku_m5


label cap2_miku_m5:

    ############################################################################
    ##  MOVIMIENTO 5 · Lo que queda de la tarde
    ##  Cálida: el grupo se queda. Ella misma da la fecha (espejo de la fría) y los
    ##          guía vitrina por vitrina. Todos fotografían a «la guía» y él
    ##          también, como uno más del grupo: es la foto que ella publicará
    ##          (Mov. 6). Si el gesto fue «foto», una línea más. Segunda y última
    ##          vez de c2_radiante.
    ##  Tibia:  la sala de cerámica. Se baja los audífonos y el tema vuelve; la
    ##          parte que no terminó «era para ellos».
    ##  Fría:   el resto del recorrido en silencio; el grupo escucha ahora la
    ##          audioguía de la melena de caballo, y él no dice nada.
    ##  Música: la cálida sigue con el tema de Miku. La tibia y la fría lo cortan
    ##          al empezar; la tibia lo retoma cuando ella se baja los audífonos y la fría sigue con derrota.
    ############################################################################

    if miku_rama_cap2 == "calida":

        scene bg_museo_sengoku
        with dissolve

        show miku c2_neutral at pj_habla(0.5)
        with dissolve

        visitante "¿Y en qué año lo usó, entonces?"

        miku_c2 "En 1561. En la cuarta batalla de Kawanakajima."

        miku_c2 "Fue la más grande de las cinco. Y al final no la ganó nadie."

        narrador "Ya no me miraba a mí. Le hablaba al grupo."

        narrador "Los llevó vitrina por vitrina. La niña se le pegó al lado y no la soltó en todo el rato."

        narrador "En la armadura, todos sacaron el celular para fotografiar a la guía."

        play audio audio.sfx_camara volume 1.0

        narrador "Yo también le saqué una, desde el fondo."

        if gesto_cap2.get("miku") == "foto":

            mc_pensamiento "Era la segunda foto que le sacaba hoy. En esta no se tapó la cara."

        ## Segunda y última vez de c2_radiante en la cita.
        show miku c2_radiante at pj_habla(0.5)
        with disolucion_lenta

        visitante "¡Muchas gracias, señorita! Esto no venía en la audioguía."

        narrador "Les dijo adiós con la mano hasta que salieron de la sala."

        miku_c2 "Hablé con diez personas."

        mc "Con once. La niña cuenta por dos."

        miku_c2 "Y no pusieron la cara."

        mc "No. Ninguno."

        show miku c2_radiante at pj_calla(0.5)
        with disolucion_lenta

    elif miku_rama_cap2 == "tibia":

        stop music fadeout 2.0

        scene bg_museo_sengoku_cierre
        with obturador

        narrador "La sala de al lado era de cerámica. Miku no miró ni un plato."

        show miku c2_escondida at pj_calla(0.5)
        with dissolve

        narrador "Estuvo un buen rato de cara a una vitrina, con los audífonos puestos."

        mc "¿Estás bien?"

        play music miku fadein 2.0

        show miku c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        narrador "Se los bajó al cuello."

        miku_c2 "Sí. Gracias por sacarme de ahí."

        miku_c2 "Era la mejor parte. Y no la terminé."

        mc "Termínala ahora. Te escucho."

        miku_c2 "A ti ya te la dije. Esa parte era para ellos."

        mc "Podemos volver. Seguro que siguen en la sala."

        miku_c2 "No. Ya se habrán ido."

        narrador "No fuimos a comprobarlo."

        show miku c2_neutral at pj_calla(0.5)
        with disolucion_lenta

        mc_pensamiento "Se sabía todo. Lo que no le salió fue decirlo delante de alguien más."

    else:

        stop music fadeout 2.0

        scene bg_museo_sengoku_cierre
        with obturador

        narrador "Seguimos el recorrido. Ella delante, sin hablar."

        show miku c2_neutral at pj_calla(0.5)
        with dissolve

        narrador "En cada vitrina leía el cartel entero. Tres líneas. Y pasaba a la siguiente."

        play music derrota fadein 2.0
        mc "¿No me vas a contar esta?"

        show miku c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        miku_c2 "Ya lo dice el cartel."

        mc "El cartel tiene tres líneas."

        miku_c2 "Con tres líneas basta."

        mc_pensamiento "Delante de la armadura, ella había ido por la décima."

        show miku c2_neutral at pj_calla(0.5)
        with disolucion_lenta

        narrador "Al otro lado de la sala, el señor de la libreta escuchaba una audioguía."

        narrador "La del 4. La de la melena de pelo de caballo."

        mc_pensamiento "Me acordé del yak. No dije nada. Ella tampoco."

    jump cap2_miku_m6


label cap2_miku_m6:

    ############################################################################
    ##  MOVIMIENTO 6 · Despedida
    ##  Cálida: el banco de la salida, al atardecer (CG 5, tono romántico). El
    ##          gesto físico es de ella: se pone los audífonos y apoya la cabeza en
    ##          su hombro; el auricular de su lado queda contra él y la música le
    ##          llega bajito. Suena el tema de un drama de samuráis: lo que escucha
    ##          cuando no quiere que nadie le hable. Él sabe lo que ella siente, en
    ##          un pensamiento; nadie lo dice en voz alta.
    ##          Siembra de los celos (§7): ella le pide la foto que él le sacó en
    ##          el Mov. 5. La publica esa noche en el chat del grupo, pero eso ya
    ##          pasa en la interconexión siguiente (G14 / G15), en el cuarto del MC.
    ##  Tibia:  la puerta del museo. Se quita los audífonos para ofrecérselos y se
    ##          los vuelve a colgar: el «casi».
    ##  Fría:   una despedida correcta en la puerta; los audífonos suenan.
    ############################################################################

    if miku_rama_cap2 == "calida":

        scene bg_museo_sengoku_cierre
        with dissolve

        narrador "Salimos a las cinco. Éramos los últimos de la sala."

        narrador "Afuera había un banco frente a la entrada. Se sentó, y yo a su lado."

        scene cg_miku_banco
        with dissolve

        narrador "Se quitó los audífonos del cuello y se los puso. Después se apoyó en mi hombro."

        miku_c2 "No te muevas. Así se oye."

        narrador "El auricular de mi lado quedó apretado entre su oreja y mi hombro."

        narrador "La música me llegaba bajito, a través de la tela."

        narrador "Sonaban tambores. Y después, una orquesta entera."

        mc "¿Esto qué es?"

        miku_c2 "La música de una serie de samuráis. La pongo camino a clase."

        miku_c2 "Para sentir que voy a caballo."

        mc "¿Y cuando no vas a clase?"

        miku_c2 "Cuando no quiero que nadie me hable."

        mc "¿Y por qué me la prestas?"

        miku_c2 "Porque hoy no me hizo falta."

        narrador "No se movió. Yo tampoco. La canción terminó y empezó otra."

        mc_pensamiento "Me dejó entrar al único sitio donde nadie le pone caras."

        mc_pensamiento "Y sabía por qué me dejaba entrar a mí. Lo supe ahí, con su cabeza en mi hombro."

        mc_pensamiento "No lo dije. Ella tampoco. Inmóviles, como la montaña."

        miku_c2 "Pásame la foto. La de la armadura."

        if gesto_cap2.get("miku") == "foto":

            mc "¿No me dijiste que no se la enseñara a nadie?"

            miku_c2 "Esa es la otra. En esta salgo hablando con gente."

        narrador "Cuando acabó la tercera canción, se levantó y se colgó los audífonos al cuello."

        narrador "En la esquina se dio la vuelta y me dijo adiós con la mano."

        narrador "Como al grupo, pero más tiempo."

        mc_pensamiento "Mi cara no era la de esperar a que termine. Era la de no querer que se acabara."

        stop music fadeout 3.0

        scene bg_negro
        with fade

    elif miku_rama_cap2 == "tibia":

        scene bg_museo_sengoku_cierre
        with dissolve

        narrador "Salimos a las cinco. En la puerta, Miku se quitó los audífonos del cuello."

        show miku c2_sonrojada at pj_habla(0.5)
        with dissolve

        miku_c2 "¿Quieres oír lo que...?"

        narrador "Dudó con ellos en la mano. Y se los volvió a colgar."

        show miku c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        miku_c2 "Nada. Otro día."

        miku_c2 "Me gustó que vinieras."

        hide miku
        with dissolve

        stop music fadeout 2.0

        narrador "Se fue calle abajo con los audífonos al cuello. No se los subió."

        mc_pensamiento "Iba a enseñarme algo. Y yo la dejé guardárselo, igual que la explicación."

    else:

        scene bg_museo_sengoku_cierre
        with dissolve

        narrador "Salimos a las cinco. En la puerta, Miku se colgó el bolso del hombro."

        show miku c2_neutral at pj_habla(0.5)
        with dissolve

        miku_c2 "Gracias por acompañarme. Y por la fecha."

        mc "No fue nada."

        show miku c2_neutral at pj_calla(0.5)
        with disolucion_lenta

        narrador "Se subió los audífonos. Desde donde yo estaba, se oía la música."

        hide miku
        with dissolve

        stop music fadeout 2.0
        mc_pensamiento "Fue una buena tarde. Ella tuvo su museo y yo acerté la fecha."

        mc_pensamiento "Aunque la fecha, en realidad, también se la sabía ella."

    return

################################################################################
##  03_cap2_beat_Ichika.rpy — Beat de Ichika · «El horario de las cinco» (G08)
##
##  MOV. 1 · Llegada        Nadie cuadra la Golden Week. Ichika llega tarde y lo
##                          resuelve de corrido; lo tapa con «me lo aprendí como un guion».
##  MOV. 2 · Grieta         Él recorre su fila: el hueco existía y ella lo tapó.
##  MOV. 3 · Decisión       Sin puntos; escribe ichika_beat_cap2.
##  MOV. 4 · Cierre         Vuelven las demás y el horario queda como él lo dejó.
##  Pulido final G08 (18/12/2026).
##
##  Se llega desde cap2_interconexion_4 y se sale a cap2_interconexion_5.
##  Lugar: el restaurante familiar de la estación, el sábado antes de la Golden Week.
##  Faltan 11 días para el 5 de mayo. Las cinco y él; Ichika llega tarde del ensayo.
##
##  Lee:     marca_beat("ichika") (rama del Cap. 2 si su cita ya pasó, si no la del
##           Cap. 1, None si nunca la visitó), yotsuba_beat_cap2 (quién dice el
##           número), hub_visitadas_cap2 + rama_cap() (celos de la interc. 4).
##  Escribe: ichika_beat_cap2 = "calida" / "tibia" / "fria" (Mov. 3). Sin puntos.
##           tiempo_restante = "11 días" (Mov. 4).
##  Fija para otras escenas (no cambiar sin revisarlas):
##           la tarde del 4, la cocina entera para Nino (cita de Nino, línea ya escrita);
##           la mañana del 3, la cocina para Miku sin preguntarle (beat de Miku);
##           «lo repartiste entero y no te dejaste nada» (cita de Ichika, Mov. 2).
##  Guion:   docs/CAPITULO_2/CAP2_DEFINICION.md §4 (Beat 2) y §7 (celos de la interc. 4).
##
##  NOTA PARA C05: marca_beat() vive aquí de momento porque la interc. 4 (G15) la
##  necesita ANTES de entrar a este label. Al integrar, muévela a 17_continuidad.rpy
##  junto a rama_cap() y contar_ramas_cap(), y borra el init python de este archivo.
################################################################################

## --- Rama que marca la llegada de un beat (compartida con G15) ----------------
## La del Cap. 2 si su cita ya pasó; si no, la del Cap. 1; None si nunca la visitó.
## La interc. 4 tiene que llamarla con "ichika" para decidir los celos (§7), porque
## ichika_marca_beat todavía no existe cuando ella corre.

init python:

    def marca_beat(hermana):
        if getattr(store, hermana + "_visitada_cap2", False):
            return rama_cap(hermana, 2)
        if getattr(store, hermana + "_visitada_cap1", False):
            return rama_de(hermana)
        return None


## --- [NUEVO] Assets del beat (rutas propuestas; Code las confirma) -----------

## Fondo · Restaurante familiar de la estación, mediodía. Vista desde un reservado
## del fondo: dos bancos tapizados enfrentados, mesa larga con vasos de agua y
## manteles de papel, ventana grande a la calle; al fondo, la barra de bebidas y el
## pasillo. Sin personas.
image bg_restaurante_familiar = "images/bg/cap2_beats/restaurante_familiar.webp"

## CG 1 · El cálculo (sección de Ichika en la Galería). CG individual: solo Ichika;
## las demás suenan fuera de cuadro. Plano POV desde el banco de enfrente, sin el MC.
## Sostiene ~17 líneas.
## Ichika inclinada sobre la mesa, escribe con un bolígrafo de punta mordida en el
## reverso del mantel de papel, ya medio lleno de una cuadrícula a mano. No mira el
## papel: mira de reojo hacia un lado, fuera de cuadro, a quien le está hablando,
## con media sonrisa. Junto a su mano, una servilleta arrugada llena de flechas.
## Vasos de agua alrededor.
image cg_ichika_mantel = "images/cg/cap2_beats/ichika_mantel.webp"

## CG 2 · Grieta (sección de Ichika). CG individual, plano POV desde el banco, sin
## el MC. Sostiene ~18 líneas.
## El mantel girado hacia quien mira, lleno de la cuadrícula a mano; el dedo
## índice de Ichika apoyado encima de un solo cuadro, tapándolo. Ella de pie junto a
## la mesa, con un vaso de agua recién servido en la otra mano, un poco inclinada.
## Sonríe con la boca; los ojos no acompañan. Al fondo, desenfocada, la barra de bebidas.
image cg_ichika_cuadro = "images/cg/cap2_beats/ichika_cuadro.webp"

## Rama de Ichika que marca este beat (ver marca_beat, arriba).
default ichika_marca_beat = None

## Hermana de la cita cálida del hub 2 si se activaron los celos de la interc. 4
## (§7); None si no. Se cobra en el Mov. 2 con la tarde de clase.
default ichika_celos_beat = None

## Nombre de esa hermana para el texto (convención de nombre_h, 00_definiciones.rpy).
default nombre_celos = ""


label cap2_beat_ichika:

    ############################################################################
    ##  MOVIMIENTO 1 · Llegada
    ##  Yotsuba pone el problema sobre la mesa y las condiciones se atascan unas
    ##  con otras: seis días, cinco agendas y cada regalo se compra sin la que lo
    ##  recibe. Él no consigue cuadrarlo en tres servilletas. Ichika llega tarde
    ##  (marca: dónde se sienta), saca su propio bolígrafo y lo resuelve de corrido
    ##  en el reverso del mantel (CG 1), mirando a sus hermanas y no al papel. Lo
    ##  tapa con el chiste del guion, que lleva la cuenta dentro. Yotsuba se
    ##  equivoca en una fecha y ella lo recalcula en dos segundos, con el motivo:
    ##  un guion no se recalcula.
    ############################################################################

    $ ichika_marca_beat = marca_beat("ichika")

    ## Celos (§7): la cita del hub 2 fue cálida con otra hermana y la última rama
    ## de Ichika no es la fría. G15 tiene que usar esta misma condición, llamando a
    ## marca_beat("ichika") porque ichika_marca_beat aún no está puesta allí.
    $ ichika_celos_beat = None
    if len(hub_visitadas_cap2) >= 2:
        if hub_visitadas_cap2[1] != "ichika" and rama_cap(hub_visitadas_cap2[1], 2) == "calida":
            if ichika_marca_beat != "fria":
                $ ichika_celos_beat = hub_visitadas_cap2[1]

    scene bg_restaurante_familiar
    with pagina

    play music cotidiano fadein 2.0

    narrador "Sábado al mediodía. El restaurante familiar de la estación, el reservado del fondo."

    narrador "Seis vasos de agua y un sitio vacío."

    mc_pensamiento "Yotsuba nos había citado por el chat: «Reunión de organización. ¡Obligatoria!»."

    mc_pensamiento "Itsuki contestó que sí cuando leyó «menú del día»."

    ## --- El número del día: lo dice quien lleva la cuenta (beat de Yotsuba) ----

    if yotsuba_beat_cap2 == "fria":

        show yotsuba c2_saludando at pj_habla(0.70)
        with dissolve

        yotsuba "¡Faltan 11! ¡Y en 5 días empieza la Golden Week!"

    else:

        mc "Faltan 11."

        show yotsuba c2_sonriendo at pj_habla(0.70)
        with dissolve

        narrador "Yotsuba asintió con fuerza. Ese número ya no lo decía ella."

        yotsuba "¡Y en 5 días empieza la Golden Week!"

    ## --- El problema: las condiciones chocan unas con otras ---------------------

    show yotsuba c2_saludando at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "Problema: son seis días y nunca estamos libres a la vez."

    yotsuba "Yo tengo entrenamiento todas las mañanas. ¡Y el torneo es el 1, todo el día!"

    show yotsuba c2_saludando at pj_calla(0.70)
    show nino c2_neutral at pj_habla(0.25)
    with dissolve

    nino "El 4 por la tarde la cocina es mía. Eso no se negocia."

    hide yotsuba
    show nino c2_neutral at pj_calla(0.25)
    show miku c2_neutral at pj_habla(0.70)
    with dissolve

    miku_c2 "Yo necesito la cocina una mañana. Sola."

    show miku c2_neutral at pj_calla(0.70)
    show nino c2_neutral at pj_habla(0.25)
    with dissolve

    nino "¿Cómo que sola? La cocina no se pide."

    show nino c2_neutral at pj_calla(0.25)
    show miku c2_neutral at pj_habla(0.70)
    with dissolve

    miku_c2 "Acabas de pedirla tú."

    show miku c2_neutral at pj_calla(0.70)
    show nino c2_neutral at pj_habla(0.25)
    with dissolve

    nino "Yo la uso. Es distinto."

    show nino c2_neutral at pj_calla(0.25)
    show miku c2_escondida at pj_habla(0.70)
    with disolucion_lenta

    miku_c2 "Para nada. Déjalo."

    hide miku
    hide nino
    show itsuki c2_neutral at pj_habla(0.25)
    with dissolve

    itsuki "Solicito dos tardes para comprar regalos."

    itsuki "Y que no se toquen las horas de comer. Ninguno de los seis días."

    show itsuki c2_neutral at pj_calla(0.25)
    show yotsuba c2_saludando at pj_habla(0.70)
    with dissolve

    yotsuba "¡Y nadie puede estar cuando compran su regalo! Si no, se acaba la sorpresa."

    show yotsuba c2_saludando at pj_calla(0.70)
    show itsuki c2_orgullosa at pj_habla(0.25)
    with disolucion_lenta

    itsuki "Y nadie puede decir qué compra. Por eso lo solicito por escrito."

    hide itsuki
    show yotsuba c2_sonriendo at pj_habla(0.70)
    with dissolve

    yotsuba "Ichika dice que ensaya cuando pueda. Que se acomoda a lo que sobre."

    hide yotsuba
    with dissolve

    mc_pensamiento "Y yo tenía que darles clase igual, con vacaciones o sin ellas. Una tarde con cada una."

    narrador "Le pedí un bolígrafo al camarero y me puse con una servilleta."

    narrador "En la primera, Nino estaba en la cocina y en el torneo a la vez."

    narrador "En la segunda, Itsuki acababa comprando su propio regalo."

    show nino c2_sonriendo at pj_habla(0.25)
    with dissolve

    nino "¿Y este es el cerebrito que nos pusieron?"

    mc "Hay demasiadas condiciones."

    show nino c2_sonriendo at pj_calla(0.25)
    show itsuki c2_orgullosa at pj_habla(0.70)
    with dissolve

    itsuki "Son cinco personas y seis días. No es física cuántica."

    mc "Ya lo sé. Por eso me molesta."

    hide nino
    hide itsuki
    with dissolve

    ## --- Llega Ichika. Marca de rama: dónde se sienta -------------------------

    narrador "Iba por la tercera servilleta cuando Ichika apareció en la puerta, con el bolso del ensayo."

    show ichika c2_sonriendo at pj_habla(0.5)
    with dissolve

    ichika "¡Perdón, perdón! El director no nos soltaba."

    narrador "Quedaba un sitio libre, el de la ventana, al lado de Nino."

    if ichika_marca_beat == "calida":

        narrador "No lo tomó. Me movió un poco y se sentó a mi lado."

        mc_pensamiento "Había sitio. No preguntó si me molestaba."

    elif ichika_marca_beat == "tibia":

        narrador "Se metió en el banco de enfrente, apretada contra Yotsuba."

        narrador "Lo primero que hizo fue robarme una papa frita del plato."

        ichika "Impuesto de llegada."

    elif ichika_marca_beat == "fria":

        narrador "Arrastró una silla hasta la punta de la mesa, junto al pasillo. No se quitó el bolso."

        ichika "Me voy en una hora. Tengo otro ensayo."

    else:

        narrador "Se sentó en el sitio de la ventana y saludó a todas con la mano."

    show ichika c2_sonriendo at pj_habla(0.5)
    with disolucion_lenta

    ichika "¿Y eso? Parece un mapa del metro."

    mc "Es el horario de la Golden Week."

    ichika "Ah. ¿Y por dónde se sale? Porque yo le veo tres cruces y ninguna estación."

    show ichika c2_sonriendo at pj_calla(0.5)
    show nino c2_neutral at pj_habla(0.25)
    with dissolve

    nino "Por ningún lado. Va por la tercera servilleta."

    hide nino
    with dissolve

    narrador "Ichika miró mi servilleta un segundo. Después le dio la vuelta a su mantel de papel."

    hide ichika
    with dissolve

    ## --- CG 1 · El cálculo -------------------------------------------------------

    scene cg_ichika_mantel
    with dissolve

    play sound audio.sfx_papel_mesa volume 1.5

    narrador "Del bolso sacó su propio bolígrafo, con la punta mordida, y empezó una cuadrícula."

    narrador "Mientras escribía le sostenía la mirada a cada una. La mano iba sola, por debajo."

    ichika "Yotsuba, el torneo, ¿hasta qué hora?"

    yotsuba "¡Hasta las 5!"

    ichika "Nino, el 3 por la mañana vas a comprar lo que necesitas para el 4."

    nino "Eso ya lo tenía pensado."

    ichika "Ya lo sé. Así esa mañana la cocina se queda vacía. Miku, es toda tuya."

    miku_c2 "¿Cómo sabías...?"

    ichika "No sé nada. Por eso no pregunto."

    narrador "Le hablaba a la cara a cada una y escribía a ciegas."

    narrador "Les leía la respuesta antes de oírla. No esperaba a que terminaran."

    ichika "Itsuki, tú compras el 30 y el 2. Esos días no te va a ver ninguna."

    itsuki "¿Y las comidas?"

    ichika "A las 12:30 todos los días. Ni un minuto más tarde."

    ichika "Y una clase con el tutor cada tarde. Menos el 4, que es de Nino."

    narrador "Tapó el bolígrafo y giró el mantel hacia el centro de la mesa."

    ichika "Listo. Nadie choca con nadie."

    ## --- El chiste que tapa el talento, con la cuenta dentro ---------------------

    scene bg_restaurante_familiar
    with dissolve

    narrador "En la mesa nadie dijo nada."

    narrador "El camarero venía con los postres. Se quedó parado, mirando el mantel."

    show nino c2_neutral at pj_habla(0.25)
    with dissolve

    nino "...¿Desde cuándo haces eso?"

    show nino c2_neutral at pj_calla(0.25)
    show itsuki c2_neutral at pj_habla(0.70)
    with dissolve

    itsuki "Sin calculadora. Y sin mirar el papel."

    hide nino
    hide itsuki
    with dissolve

    show ichika c2_guino at pj_habla(0.5)
    with dissolve

    ichika "¡Ay, por favor! Yotsuba lo mandó todo al chat anoche. Me lo aprendí como un guion."

    ichika "Veinte minutos de tren: tres lecturas de cinco, y cinco de siesta."

    ichika "Memoria de actriz. No tiene más misterio."

    show ichika c2_sonriendo at pj_calla(0.5)
    with disolucion_lenta

    narrador "Yotsuba se rió primero. Las demás, detrás."

    show ichika c2_sonriendo at pj_calla(0.5)
    show nino c2_sonriendo at pj_habla(0.25)
    with dissolve

    nino "Ya decía yo."

    hide nino
    with dissolve

    mc_pensamiento "Yotsuba mandó lo que pedía cada una. El horario no existía hasta hace cinco minutos."

    mc_pensamiento "Y los veinte minutos de tren se los había repartido mientras hablaba."

    ## --- La prueba: un dato cambiado --------------------------------------------

    show ichika c2_sonriendo at pj_calla(0.5)
    show yotsuba c2_sonrojada at pj_habla(0.70)
    with dissolve

    yotsuba "Ay... perdón. El torneo no es el 1. Es el 2. Lo escribí mal en el chat."

    show yotsuba c2_sonrojada at pj_calla(0.70)
    show ichika c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    narrador "Ichika ni suspiró. Tachó tres cuadros, escribió encima y volvió a girar el mantel."

    ichika "Ya está. Itsuki, compras el 1 en vez del 2: el 2 estamos todas en la grada."

    ichika "Y la clase de Yotsuba del 2 pasa al 30. El 2 llega a casa sin piernas."

    show ichika c2_sonriendo at pj_calla(0.5)
    with disolucion_lenta

    narrador "A Itsuki no le dio tiempo ni a terminarse el agua."

    hide yotsuba
    with dissolve

    mc_pensamiento "Un guion se aprende y ya está. Pero no se cambia en dos segundos."

    mc_pensamiento "No se lo había aprendido. Lo estaba calculando ahí mismo, delante de todas."

    hide ichika
    with dissolve

    jump cap2_beat_ichika_m2


label cap2_beat_ichika_m2:

    ############################################################################
    ##  MOVIMIENTO 2 · Grieta
    ##  La mesa se vacía. Él recorre la fila de Ichika tarde por tarde, en orden:
    ##  las seis llenas y ninguna clase suya. La del 3 está escrita más pequeña y
    ##  dice «Ensayo (sola)»; el 3 es festivo y el club no ensaya. No es un hueco
    ##  que se le olvidó: es un cuadro que se inventó. Celos (si se activaron): su
    ##  clase se la dio a la hermana de la cita cálida; el nombre lo dice el
    ##  narrador, nunca ella (doblaje). CG 2: el dedo sobre el cuadro. Debajo del
    ##  cálculo: «Si estás ocupada todas las tardes, nadie se fija en ti.» No
    ##  confiesa nada del pasado: la pilla una cuenta, y la cuenta es sobre ella.
    ############################################################################

    stop music fadeout 2.0

    scene bg_restaurante_familiar
    with dissolve

    narrador "Al rato, la mesa se vació. Yotsuba se llevó a Miku a la barra de bebidas."

    narrador "Itsuki fue a mirar los postres de cerca. Nino salió a contestar una llamada."

    if ichika_marca_beat == "calida":

        narrador "Ichika se levantó a rellenar su vaso. Desde mi sitio, el mantel me quedaba de frente."

    else:

        narrador "Ichika se levantó a rellenar su vaso. Giré el mantel hacia mí."

    mc_pensamiento "Lo revisé como reviso un examen: buscando el error."

    narrador "No había ninguno. Nadie veía comprar su regalo. Nunca había dos en la cocina."

    narrador "La fila de Ichika la dejé para el final. Fui tarde por tarde."

    narrador "El 29, ensayo. El 30, ensayo. El 1, compras."

    narrador "El 2, el torneo de Yotsuba, en la grada. El 4, decorar el departamento."

    narrador "Seis tardes y ningún hueco. Y ni una sola clase conmigo en toda la fila."

    narrador "Quedaba el 3. Lo había escrito con letra más pequeña que el resto: «Ensayo (sola)»."

    mc_pensamiento "El 3 es festivo. El instituto está cerrado."

    mc_pensamiento "Rehíce el horario sin ese ensayo, por si acaso. Todo seguía encajando."

    mc_pensamiento "Esa tarde no se la había pedido nadie. Era su tarde libre. Y la llenó a propósito."

    if ichika_celos_beat is not None:

        $ nombre_celos = ichika_celos_beat.capitalize()

        narrador "Busqué dónde había ido a parar su clase. Estaba dos filas más arriba."

        narrador "[nombre_celos!t] tenía dos tardes conmigo. La suya y la de Ichika."

        mc_pensamiento "Eso tampoco era un error."

    ## --- CG 2 · El cuadro --------------------------------------------------------

    scene cg_ichika_cuadro
    with dissolve

    narrador "Volvió con el vaso lleno. Vio dónde tenía yo el dedo y puso el suyo encima."

    ichika "No mires ahí. Me salió la letra fea."

    mc "El 3 es festivo. El club no ensaya."

    ichika "Por eso dice «sola»."

    mc "Si quito ese ensayo, el horario funciona igual. Lo comprobé dos veces."

    ichika "Qué aplicado. Dos revisiones, a 2.000 el rato: te debo 4.000. Te los paso el martes."

    narrador "La cifra le salió sola. La broma vino después, a buscarla."

    mc "No es un descuido. Te sobraba una tarde y la llenaste tú."

    ichika "..."

    ichika "Si estás ocupada todas las tardes, nadie se fija en ti."

    ichika "Pero si te sobra una, alguien te pregunta qué hiciste. O si estás cansada."

    mc "¿Y lo estás?"

    ichika "Dormí siete. Siete y media."

    narrador "Fue el único número que corrigió en toda la tarde. Y era sobre ella."

    ichika "...¿Ves? Ya empezó."

    if ichika_celos_beat is not None:

        mc "¿Y tu clase?"

        ichika "A ella le va a servir más que a mí. Yo me lo sé todo, ¿no?"

        mc_pensamiento "No miró la fila de las clases para decirlo. Ya sabía lo que había en ella."

    ## --- Vuelven las demás -----------------------------------------------------

    scene bg_restaurante_familiar
    with dissolve

    show ichika c2_neutral at pj_habla(0.5)
    with dissolve

    narrador "Quitó el dedo. El cuadro seguía ahí, con su letra pequeña."

    ichika "No lo hagas más grande de lo que es. Es una tarde."

    show ichika c2_sonriendo at pj_calla(0.5)
    with disolucion_lenta

    narrador "Desde la barra se oía a Yotsuba discutiendo con la máquina de refrescos."

    mc_pensamiento "Una tarde. La única que tenía."

    mc_pensamiento "Y la llenó antes de que nadie se diera cuenta de que existía."

    jump cap2_beat_ichika_m3


label cap2_beat_ichika_m3:

    ############################################################################
    ##  MOVIMIENTO 3 · Decisión
    ##  Sin puntos y sin «Hora de decidir», como los otros beats.
    ##  Orden en pantalla: tibia, fría, cálida (la cálida va 3.ª: en el beat de
    ##  Yotsuba va 2.ª, en el de Miku 1.ª y en el de Nino del Cap. 1, 1.ª).
    ##  Cálida: tacha «Ensayo (sola)» y no escribe nada encima. Se le QUITA algo:
    ##          el hueco existe y se ve. Si las demás preguntan, contesta él. Le
    ##          pide el bolígrafo a ella, que es el suyo.
    ##  Tibia:  hace él su tarea de decorar. Suena a la más generosa, pero no toca
    ##          el cuadro del 3 (en el Cierre ella llena también el hueco que él le dejó).
    ##  Fría:   le da la razón (el horario funciona, y es verdad) y lo reparte en
    ##          cinco copias, con su «Ensayo (sola)» escrito cinco veces de su puño.
    ############################################################################

    play music ichika fadein 2.0

    narrador "Yotsuba ya volvía de la barra con una bandeja llena de vasos."

    mc_pensamiento "Tenía medio minuto antes de que volvieran todas."

    menu:

        mc_pensamiento "Antes de que se siente, algo tengo que hacer con ese cuadro."

        "Hacer yo una de sus tareas, para quitarle trabajo.":
            jump cap2_beat_ichika_m3b

        "Su horario funciona. Repartirlo para que lo tengan todas.":
            jump cap2_beat_ichika_m3c

        "Tachar ese ensayo y dejarle la tarde libre.":
            jump cap2_beat_ichika_m3a


## ---------------------------------------------------------------
## Movimiento 3A · Rama cálida
## ---------------------------------------------------------------

label cap2_beat_ichika_m3a:

    $ ichika_beat_cap2 = "calida"

    mc "El bolígrafo."

    narrador "Lo soltó en mi mano sin preguntar para qué. Creyó que iba a apuntar algo."

    narrador "Taché «Ensayo (sola)». Una raya de lado a lado. No escribí nada encima."

    show ichika c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    ichika "¿Qué haces? Ahora ahí hay un hueco."

    mc "Ya lo había. Ahora se ve."

    ichika "Lo van a ver todas."

    mc "Si preguntan, contesto yo."

    ichika "Mientes fatal, ¿lo sabías?"

    mc "Por eso no voy a mentir. Voy a decir que esa tarde es tuya."

    narrador "Alargó la mano hacia el bolígrafo. La dejó a medio camino."

    show ichika c2_sonrojada at pj_habla(0.5)
    with disolucion_lenta

    ichika "...Una tarde entera. No me acuerdo de la última vez."

    ichika "Si me la paso durmiendo, no me despiertes."

    mc "No pensaba."

    show ichika c2_sonrojada at pj_calla(0.5)
    with disolucion_lenta

    narrador "No volvió a tocar el bolígrafo. Se quedó en la mesa, entre los dos."

    mc_pensamiento "Le había quitado un ensayo, nada más. Una raya de bolígrafo."

    mc_pensamiento "Y se le notó en los hombros. Los bajó por primera vez en todo el día."

    jump cap2_beat_ichika_m4


## ---------------------------------------------------------------
## Movimiento 3B · Rama tibia
## ---------------------------------------------------------------

label cap2_beat_ichika_m3b:

    $ ichika_beat_cap2 = "tibia"

    mc "Dame una de tus tareas. Lo de decorar, el 4. Lo hago yo."

    show ichika c2_radiante at pj_habla(0.5)
    with disolucion_lenta

    ichika "¿En serio? ¡Me salvas la vida!"

    narrador "Tachó «decorar» en su fila y puso mi nombre al lado, con letra grande."

    ichika "Ya está. Tutor decorador. Te queda bien."

    mc "¿Y el 3?"

    show ichika c2_sonriendo at pj_habla(0.5)
    with disolucion_lenta

    ichika "El 3 ensayo. Ya te lo dije."

    narrador "Lo dijo sonriendo, igual que todo lo demás. Y no soltó el bolígrafo."

    show ichika c2_sonriendo at pj_calla(0.5)
    with disolucion_lenta

    mc_pensamiento "Le quité una tarde de trabajo. Eso era bueno."

    mc_pensamiento "Pero el cuadro del 3 seguía lleno. Y lo dejé estar."

    jump cap2_beat_ichika_m4


## ---------------------------------------------------------------
## Movimiento 3C · Rama fría
## ---------------------------------------------------------------

label cap2_beat_ichika_m3c:

    $ ichika_beat_cap2 = "fria"

    mc_pensamiento "Es su horario. Y funciona. Lo comprobé dos veces."

    mc "Está bien hecho. Si quieres lo reparto. Una copia para cada una."

    show ichika c2_sonriendo at pj_habla(0.5)
    with disolucion_lenta

    ichika "¡Eso sí que es un tutor útil!"

    narrador "Le pedí cinco servilletas al camarero y copié la cuadrícula en cada una."

    narrador "Con mi mejor letra. Todos los cuadros, sin saltarme ninguno."

    show ichika c2_sonriendo at pj_calla(0.5)
    with disolucion_lenta

    mc_pensamiento "También el del 3. «Ensayo (sola)», cinco veces, de mi puño y letra."

    mc_pensamiento "Ella lo había escrito pequeño, en un papel que se tira al salir."

    mc_pensamiento "Cuando repartí las copias, ese cuadro dejó de ser suyo. Pasó a ser de las cinco."

    jump cap2_beat_ichika_m4


label cap2_beat_ichika_m4:

    ############################################################################
    ##  MOVIMIENTO 4 · Cierre
    ##  Vuelven las demás con los refrescos y ven el horario como quedó.
    ##  Cálida: Nino ve el cuadro tachado y empiezan las preguntas («¿Ves? Ya
    ##          empezó», cobrado). Él contesta que esa tarde es de Ichika y no hay
    ##          más que explicar. Yotsuba lo celebra y a Ichika se le escapa la risa
    ##          que no ensaya. Al irse, dobla el mantel despacio y se lo guarda; en
    ##          la puerta le pide que no cuente que no fue memoria, y hace una cuenta
    ##          de cabeza con ella dentro («una tarde al año. No te acostumbres»).
    ##  Tibia:  Yotsuba celebra al «tutor decorador». Antes del postre, Ichika ya
    ##          ha escrito «ensayo» en el hueco que él le dejó.
    ##  Fría:   cada una se lleva su copia. Ichika se va pronto, al ensayo.
    ##  Común:  «11 días. Y Ichika ya los tenía repartidos todos.» tiempo_restante.
    ##  Siembra (cumpleaños, G12): cálida, se duerme en el sofá a media fiesta y sus
    ##  hermanas la tapan; tibia, tiene libre lo que él le cubrió y lo llena con otra
    ##  cosa; fría, pasa la fiesta de pie, repartiendo, y sale en la foto con un plato.
    ############################################################################

    scene bg_restaurante_familiar
    with dissolve

    narrador "Volvieron todas a la vez, con los refrescos y una montaña de postres para Itsuki."

    if ichika_beat_cap2 == "calida":

        show nino c2_neutral at pj_habla(0.25)
        with dissolve

        nino "¿Y esto tachado? El 3 por la tarde."

        mc "Es de Ichika. Esa tarde no tiene nada."

        show nino c2_neutral at pj_calla(0.25)
        show itsuki c2_neutral at pj_habla(0.70)
        with dissolve

        itsuki "¿Nada? ¿Te encuentras mal?"

        narrador "Ichika me miró de reojo. Ya empezaban las preguntas."

        mc "Está bien. Es una tarde libre. No hay nada más que explicar."

        hide nino
        hide itsuki
        show yotsuba c2_radiante at pj_habla(0.70)
        with dissolve

        yotsuba "¡Una tarde libre! ¡Qué envidia! ¡Yo quiero una!"

        show yotsuba c2_radiante at pj_calla(0.70)
        show nino c2_sonriendo at pj_habla(0.25)
        with dissolve

        nino "Si te aburres, a la cocina no entras."

        hide nino
        hide yotsuba
        with dissolve

        show ichika c2_sonriendo at pj_habla(0.5)
        with dissolve

        narrador "Ichika se rió. No la risa de los chistes: la que se le escapa."

        ichika "Tranquilas. Pienso aburrirme muchísimo."

        show ichika c2_sonriendo at pj_calla(0.5)
        with disolucion_lenta

        narrador "Al irnos, dobló el mantel despacio y se lo guardó en el bolso."

        narrador "Con cuidado de no arrugar la raya."

        narrador "En la puerta, las demás discutían quién pagaba los postres de Itsuki."

        narrador "Ichika se quedó a mi lado, un paso atrás del grupo."

        show ichika c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        ichika "Lo de la memoria de actriz... no se lo cuentes."

        mc "¿Que no fue memoria?"

        ichika "Que sigan creyendo que solo me sé bien los guiones. Así nadie me pide más cuentas."

        mc "No pensaba decir nada."

        show ichika c2_guino at pj_habla(0.5)
        with disolucion_lenta

        ichika "Y que conste: una tarde libre por Golden Week. Me sale a una al año."

        ichika "No te acostumbres."

        show ichika c2_guino at pj_calla(0.5)
        with disolucion_lenta

        mc_pensamiento "Otra cuenta de cabeza. Esta vez, con ella dentro."

        mc_pensamiento "Se llevó el único papel donde ponía que tenía una tarde para ella."

    elif ichika_beat_cap2 == "tibia":

        show yotsuba c2_radiante at pj_habla(0.70)
        with dissolve

        yotsuba "¿El tutor va a decorar? ¡Yo te enseño a inflar globos!"

        mc "Sé inflar globos."

        yotsuba "¡Pero no como yo!"

        hide yotsuba
        with dissolve

        narrador "Nos reímos todos. Ichika la que más."

        narrador "Cuando llegó el postre, me fijé otra vez en su fila."

        narrador "El 4 por la tarde ya no estaba vacío. Con su letra pequeña: «Ensayo»."

        show ichika c2_guino at pj_habla(0.5)
        with dissolve

        ichika "Ya que me sobraba... Hay que aprovechar."

        show ichika c2_guino at pj_calla(0.5)
        with disolucion_lenta

        mc_pensamiento "Le quité una tarea y en ese hueco puso otra. Tardó lo que tardó el postre."

        mc_pensamiento "Ahora tenía dos ensayos que no le había pedido nadie."

    else:

        narrador "Repartí las cinco servilletas. Cada una se quedó con la suya."

        show itsuki c2_orgullosa at pj_habla(0.70)
        with dissolve

        itsuki "Muy clara. Así da gusto."

        narrador "La dobló y la guardó dentro de su libreta."

        hide itsuki
        with dissolve

        show ichika c2_sonriendo at pj_habla(0.5)
        with dissolve

        ichika "¡Bueno, me voy! Mi ensayo no se va a hacer solo."

        ichika "Gracias por las copias, tutor. Así nadie se equivoca."

        show ichika c2_sonriendo at pj_calla(0.5)
        with disolucion_lenta

        narrador "Se fue antes del postre, con el bolso al hombro y su servilleta en la mano."

        mc_pensamiento "El 3 por la tarde, lleno. En cinco copias y con mi letra."

        mc_pensamiento "Así nadie se equivocaba. Y nadie iba a preguntarle nada."

    hide ichika
    with dissolve

    stop music fadeout 2.0

    mc_pensamiento "11 días. Y Ichika ya los tenía repartidos todos."

    if ichika_beat_cap2 == "calida":

        mc_pensamiento "Todos menos una tarde."

    ## El reloj del capítulo (CAP2_DEFINICION §1). La UI lo enseña («Quedan 11 días»).
    $ tiempo_restante = _("11 días")
    call calendario_hoja(12, 11) from _call_calendario_hoja_ichika

    jump cap2_interconexion_5

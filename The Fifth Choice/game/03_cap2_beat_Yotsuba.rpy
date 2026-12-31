################################################################################
##  03_cap2_beat_Yotsuba.rpy — Beat de Yotsuba · «La cuenta atrás» (G07)
##
##  MOV. 1 · Llegada        La cuenta empieza en 30 y la lista de regalos de las cuatro.
##  MOV. 2 · Grieta         «Yo no voy en la lista. Yo voy en el calendario.»
##  MOV. 3 · Decisión       Sin puntos; escribe yotsuba_beat_cap2.
##  MOV. 4 · Cierre         Esa tarde en la puerta y, al día siguiente, el 29.
##  Pulido final G07 (16/12/2026).
##
##  Se llega desde cap2_interconexion_2 y se sale a cap2_interconexion_3.
##  Lugar: la sala del departamento, el último día de las vacaciones de primavera.
##  Faltan 30 días para el 5 de mayo. Yotsuba empieza la cuenta en 30 todos los
##  años, desde el primer cumpleaños sin su madre (se revela en el Mov. 2).
##
##  Lee:     yotsuba_rama_cap2 / yotsuba_visitada_cap2 (si su cita ya pasó en el hub 1),
##           rama_de("yotsuba") / yotsuba_visitada_cap1 (si no), eco_fechas (eco 13).
##  Escribe: yotsuba_beat_cap2 = "calida" / "tibia" / "fria" (Mov. 3). Sin puntos.
##           Mismos valores que nino_rama_beat, para contar aciertos de los 3 beats
##           (idea pendiente: boost de minijuegos y CG 46).
##           tiempo_restante = "29 días" (Mov. 4): el reloj del capítulo. Lo enseña
##           la UI del Cap. 2 (sesión de interfaz); aquí solo se guarda el valor.
##  Siembra: la decisión (cumpleaños, G12), el llavero de Raiha (Mov. 3A), la lista de
##           regalos (víspera y mesa del cumpleaños) y «la ropa la elijo yo» (Nino, Cap. 3).
##  Menú:    ligero, sin tarjetas. La cálida va en 2.º lugar (en el beat de Nino del
##           Cap. 1 iba 1.ª): la posición se varía a mano en cada beat.
##  Guion:   docs/CAPITULO_2/CAP2_DEFINICION.md §4 (ángulo nuevo: ver nota del G07).
################################################################################

## --- [NUEVO] Assets del beat (rutas propuestas; Code las confirma) -----------

## CG 1 · Llegada (sección de Yotsuba en la Galería). CG individual: solo Yotsuba;
## las líneas de las hermanas suenan fuera de cuadro. Plano POV desde la mesa baja,
## sin el MC. Yotsuba de puntillas sobre una silla, contra la pared, escribe con el
## rotulador un «30» enorme en el cuadro de hoy de un calendario (hoja de abril); el
## número se sale del cuadro. El llavero del tiburón ballena cuelga del bolsillo del
## overol. Mira por encima del hombro hacia la mesa, con una sonrisa enorme.
image cg_yotsuba_calendario = "images/cg/cap2_beats/yotsuba_calendario.webp"

## CG 2 · Grieta (sección de Yotsuba). CG individual, plano POV, sin el MC. Tarde,
## luz baja por la ventana de la sala. Yotsuba sentada en el suelo junto a la mesa
## baja, con las rodillas recogidas y la lista apoyada encima; el rotulador tapado en
## la mano. Mira hacia arriba, fuera de cuadro (al calendario). Sonríe, pero con la
## boca nada más. Detrás, el borde del sofá y una manta (Ichika duerme ahí; no se ve).
image cg_yotsuba_lista = "images/cg/cap2_beats/yotsuba_lista.webp"

## Rama de Yotsuba que marca este beat: la de su cita si ya pasó; si no, la del Cap. 1.
## None si no la ha visitado en ningún capítulo (entonces no hay marca).
default yotsuba_marca_beat = None


label cap2_beat_yotsuba:

    ############################################################################
    ##  MOVIMIENTO 1 · Llegada
    ##  Fin de la última tutoría de las vacaciones. Marca de Yotsuba por rama (un
    ##  gesto, sin recordar nada).
    ##  Arranca la cuenta en 30 (CG 1, ~11 líneas). La lista: pregunta a las cuatro
    ##  en voz alta y nadie se lo pregunta a ella. Él recibe su copia: cuatro renglones.
    ############################################################################

    if yotsuba_visitada_cap2:
        $ yotsuba_marca_beat = yotsuba_rama_cap2
    elif yotsuba_visitada_cap1:
        $ yotsuba_marca_beat = rama_de("yotsuba")
    else:
        $ yotsuba_marca_beat = None

    scene bg_departamento
    with pagina

    play music cotidiano fadein 2.0 volume 0.6

    narrador "Último día de vacaciones. La tutoría terminó 5 minutos antes de la hora."

    narrador "Nadie se levantó de la mesa. Ni siquiera Ichika, que llevaba media hora con los ojos cerrados."

    ## --- Marca de Yotsuba: un gesto, no un recuerdo ---------------------------

    if yotsuba_marca_beat == "calida":

        show yotsuba c2_sonriendo at pj_calla(0.70)
        with dissolve

        narrador "Yotsuba me miró primero la muñeca. Después, la cara."

        mc_pensamiento "No sé si lo hacía a propósito. Pero siempre en ese orden."

    elif yotsuba_marca_beat == "tibia":

        show yotsuba c2_sonriendo at pj_calla(0.70)
        with dissolve

        narrador "Durante la clase se había ido arrimando a mi lado de la mesa, poco a poco."

        narrador "Al terminar, volvió a su sitio sin decir nada."

    elif yotsuba_marca_beat == "fria":

        show yotsuba c2_sonriendo at pj_habla(0.70)
        with dissolve

        yotsuba "¡Gracias por la clase, tutor! ¡Pero todavía no te vayas!"


    ## --- El anuncio ------------------------------------------------------------

    show yotsuba c2_saludando at pj_habla(0.70)
    with dissolve

    yotsuba "¡Reunión de hermanas! ¡Nadie se mueva!"

    show yotsuba c2_saludando at pj_calla(0.70)
    show itsuki c2_neutral at pj_habla(0.25)
    with dissolve

    itsuki "Nadie se ha movido."

    show itsuki c2_neutral at pj_calla(0.25)
    show yotsuba c2_sonriendo at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡Pues sigan así!"

    hide itsuki
    hide yotsuba
    with dissolve

    play sound audio.sfx_silla volume 1.5
    narrador "Arrastró una silla hasta la pared, se subió de un salto y destapó el rotulador."

    scene cg_yotsuba_calendario
    with dissolve

    narrador "En la pared había un calendario. La hoja de abril, todavía en blanco."

    play sound audio.sfx_rotulador volume 0.8
    narrador "En el cuadro de hoy escribió un número enorme. Se le salió del cuadro."

    yotsuba "¡30!"

    nino "Ya empezó."

    ichika "30 días oyéndola contar. Igual que todos los años."

    miku_c2 "No se salta ni uno."

    itsuki "El año pasado lo escribió en el refrigerador. Tardamos un mes en borrarlo."

    yotsuba "¡Este año el cumpleaños lo organizo yo!"

    nino "Lo organizas tú todos los años."

    yotsuba "¡Por eso! ¡Ya tengo experiencia!"

    mc_pensamiento "30 días justos hasta el 5 de mayo."

    if eco_fechas == "dedos":

        narrador "Sin pensarlo, conté con los dedos lo que quedaba de abril."

        yotsuba "¡Te vi! ¡Tú también cuentas!"

        mc "Solo lo estaba comprobando."

        yotsuba "¡Comprobar también es contar! ¡Ya somos dos!"

    ## --- La lista --------------------------------------------------------------

    scene bg_departamento
    with dissolve

    show yotsuba c2_saludando at pj_habla(0.70)
    with dissolve

    yotsuba "Primer paso: ¡la lista de regalos! Para que nada se repita."

    play sound audio.sfx_hoja volume 2.0
    narrador "Arrancó una hoja de mi cuaderno sin pedírmela."

    yotsuba "¡Ichika! ¿Qué quieres?"

    show yotsuba c2_saludando at pj_calla(0.70)
    show ichika c2_sonriendo at pj_habla(0.25)
    with dissolve

    ichika "Dormir hasta el mediodía. Sin que nadie me despierte."

    show ichika c2_sonriendo at pj_calla(0.25)
    show yotsuba c2_sonriendo at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "«Ichika: dormir.» ¡Anotado!"

    show yotsuba c2_sonriendo at pj_calla(0.70)
    show ichika c2_guino at pj_habla(0.25)
    with disolucion_lenta

    ichika "No pensé que lo fueras a escribir."

    show ichika c2_guino at pj_calla(0.25)
    show yotsuba c2_sonriendo at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡Lo que dices, lo escribo! ¡Nino!"

    hide ichika
    show yotsuba c2_sonriendo at pj_calla(0.70)
    show nino c2_neutral at pj_habla(0.25)
    with dissolve

    nino "Un cuchillo de cocina. Japonés, de los buenos. El mío ya no corta ni el pan."

    nino "Y nada de ropa. La ropa la elijo yo."

    hide nino
    show miku c2_neutral at pj_habla(0.25)
    with dissolve

    miku_c2 "Un libro. El de los estandartes del Sengoku."

    miku_c2 "El grande. Es caro."

    show miku c2_neutral at pj_calla(0.25)
    show yotsuba c2_sonriendo at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡Entre cuatro no es caro! ¡Itsuki!"

    hide miku
    show yotsuba c2_sonriendo at pj_calla(0.70)
    show itsuki c2_neutral at pj_habla(0.25)
    with dissolve

    itsuki "Solicito un pastel."

    show itsuki c2_neutral at pj_calla(0.25)
    show yotsuba c2_sonriendo at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡El pastel ya es para todas!"

    show yotsuba c2_sonriendo at pj_calla(0.70)
    show itsuki c2_orgullosa at pj_habla(0.25)
    with disolucion_lenta

    itsuki "Por eso lo solicito. Uno para mí sola."

    hide itsuki
    with dissolve

    narrador "Ninguna le contestó. Todas sabían que lo decía en serio."

    show yotsuba c2_radiante at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡Lista!"

    narrador "La pasó a limpio en otra hoja y me la puso en la mano."

    yotsuba "¡Esta es para ti! Para que no te equivoques de regalo."

    mc "¿Yo también regalo?"

    show yotsuba c2_sonriendo at pj_habla(0.70)
    with disolucion_lenta

    yotsuba "¡Pues claro! ¿O pensabas venir con las manos vacías?"

    show yotsuba c2_sonriendo at pj_calla(0.70)
    with disolucion_lenta

    narrador "Las demás ya se estaban levantando. Nino, a la cocina. Ichika, a terminar su siesta en el sofá."

    narrador "Miku se fue a su cuarto. Itsuki, directa al refrigerador."

    hide yotsuba
    with dissolve

    narrador "Leí la hoja de arriba abajo."

    mc_pensamiento "Ichika. Nino. Miku. Itsuki."

    mc_pensamiento "Las cinco cumplen años el mismo día."

    jump cap2_beat_yotsuba_m2


label cap2_beat_yotsuba_m2:

    ############################################################################
    ##  MOVIMIENTO 2 · Grieta
    ##  La lista solo es el detonante. «Yo no voy en la lista. Yo voy en el
    ##  calendario.» Por qué cuenta: con su madre el cumpleaños se oía un mes
    ##  entero. El primer año sin ella se mudaron aquí y se les pasó a las cinco,
    ##  también a ella. Lo salvó a última hora con cinco pudines y un «¡sorpresa!»;
    ##  las demás creen que lo planeó. Desde entonces cuenta desde 30.
    ##  Madre: solo este recuerdo, sin objetos (la tarjeta sigue siendo de Nino).
    ##  Hablan bajo: Ichika duerme en el sofá (puede servir en la Decisión o el Cierre).
    ##  CG 2 con ~14 líneas.
    ############################################################################

    stop music fadeout 2.0
    play ambiente amb_reloj fadein 2.0 volume 1.0

    scene bg_departamento
    with dissolve

    narrador "Yotsuba volvió a poner la silla en su sitio. Se sentó en el suelo, junto a la mesa."

    show yotsuba c2_sonriendo at pj_calla(0.5)
    with dissolve

    narrador "Tenía la lista original en las rodillas. La mía seguía en mi mano."

    mc "Falta un regalo."

    show yotsuba c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    yotsuba "No falta nada. Lo revisé 2 veces."

    mc "Cuento 4."

    narrador "Señaló la pared con el rotulador tapado."

    yotsuba "Yo no voy en la lista. Yo voy en el calendario."

    mc "Eso no es una respuesta."

    show yotsuba c2_sonriendo at pj_habla(0.5)
    with disolucion_lenta

    yotsuba "¡Shh! Que Ichika está dormida."

    narrador "Bajó la voz. Pero esta vez no cambió de tema."

    hide yotsuba
    with dissolve

    scene cg_yotsuba_lista
    with dissolve

    yotsuba "Con mamá nunca se nos pasaba."

    yotsuba "Un mes antes ya hablaba del cumpleaños. Todo el mes. No había forma de olvidarlo."

    yotsuba "El primer año sin ella nos mudamos aquí."

    yotsuba "Había cajas por todas partes. Nadie sabía en cuál estaban las cucharas."

    yotsuba "Llegó nuestro cumpleaños y nadie dijo nada."

    yotsuba "Yo tampoco."

    narrador "Tenía la vista puesta en el calendario."

    yotsuba "Me di cuenta en la noche, por la fecha de la tele. Quedaban 20 minutos."

    mc "¿Y qué hiciste?"

    yotsuba "Corrí a la tienda de la esquina. Compré 5 pudines. Los últimos que había."

    yotsuba "Los puse en la mesa y grité «¡sorpresa!»."

    narrador "Se rió sin hacer ruido, por Ichika."

    yotsuba "Los comimos con cucharitas de plástico de la tienda. Estaban felices."

    yotsuba "Creen que lo tenía planeado."

    mc "¿Nunca se lo dijiste?"

    yotsuba "¿Para qué? Tuvimos cumpleaños."

    mc_pensamiento "30 días contando en voz alta. Todos los años."

    mc_pensamiento "Yo pensaba que era una manía."

    yotsuba "Si yo cuento, nadie se olvida."

    yotsuba "Y si voy en la lista... ¿quién cuenta?"

    scene bg_departamento
    with dissolve

    show yotsuba c2_sonriendo at pj_habla(0.5)
    with dissolve

    narrador "Se puso de pie y se sacudió el overol. Volvía a sonreír con toda la cara."

    yotsuba "¡Bueno! Mañana empiezan las clases. ¡Quedan 30 días y ya no hay vacaciones!"

    show yotsuba c2_sonriendo at pj_calla(0.5)
    with disolucion_lenta

    jump cap2_beat_yotsuba_m3


label cap2_beat_yotsuba_m3:

    ############################################################################
    ##  MOVIMIENTO 3 · Decisión
    ##  Sin puntos y sin «Hora de decidir», como los beats del Cap. 1.
    ##  Orden en pantalla: fría, cálida, tibia (ver cabecera).
    ##  Cálida: «Este año la cuenta la llevo yo». Le quita el rotulador y le pone
    ##          un quinto renglón, en blanco, que llenarán sus hermanas (sin contarles
    ##          lo de los pudines). Ella pasa de reloj a invitada.
    ##  Tibia:  llevar la cuenta entre los dos. Le quita la mitad del peso; la lista
    ##          sigue con cuatro renglones.
    ##  Fría:   no es su familia; la ayuda con el presupuesto. Las cuentas salen
    ##          redondas porque son cuatro. Solo lo llama «tutor»
    ##          si yotsuba_marca_beat es "fria" (CAP2_DEFINICION §5).
    ############################################################################

    stop ambiente fadeout 2.0
    play music yotsuba fadein 2.0

    ## Siembra: los siete platos (las cinco, él y Raiha). Se cobra en G17 y G13 (SIEMBRAS_CAP2.md).

    narrador "Volvió a destapar el rotulador y anotó: siete platos, globos, velas."

    mc_pensamiento "Hace un minuto me estaba contando lo de los pudines. Y ya iba por las velas."

    menu:

        mc_pensamiento "Mañana toca el 29. Algo tenía que decirle."

        "Respetar su sistema. Ayudarla con el resto del plan.":
            jump cap2_beat_yotsuba_m3c

        "Decirle que este año la cuenta la llevo yo.":
            jump cap2_beat_yotsuba_m3a

        "Pedirle el rotulador. Llevar la cuenta entre los dos.":
            jump cap2_beat_yotsuba_m3b


## ---------------------------------------------------------------
## Movimiento 3A · Rama cálida
## ---------------------------------------------------------------

label cap2_beat_yotsuba_m3a:

    $ yotsuba_beat_cap2 = "calida"

    mc "Este año la cuenta la llevo yo."

    show yotsuba c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    yotsuba "¿Tú?"

    mc "Y tú vas en la lista. Con las otras cuatro."

    yotsuba "¡Pero tú no sabes contar como yo! Te vas a saltar días."

    mc "Llevo semanas corrigiéndote las sumas. Sé contar hasta 30."

    narrador "Le quité el rotulador. Ella no quería soltarlo."

    yotsuba "...Mañana toca el 29."

    mc "Mañana pongo el 29."

    yotsuba "En el calendario. No en el refrigerador."

    mc "En el calendario."

    narrador "Tomé su lista y, debajo de Itsuki, escribí un quinto renglón. Solo el nombre."

    show yotsuba c2_sonrojada at pj_habla(0.5)
    with disolucion_lenta

    yotsuba "...Se ve raro. Mi nombre ahí."

    yotsuba "¡Y está vacío! No sé qué poner."

    mc_pensamiento "El llavero de Raiha le colgaba del overol. Seguía sin saber qué quería."

    mc "No lo pones tú. Tienes cuatro hermanas."

    yotsuba "¡No les cuentes lo de los pudines!"

    mc "De los pudines, nada. Solo les enseño tu renglón."

    narrador "Miró su nombre sin decir nada. Era el único renglón sin regalo."

    yotsuba "...Está bien. Pero el 29 lo escribes grande."

    show yotsuba c2_sonrojada at pj_calla(0.5)
    with disolucion_lenta

    jump cap2_beat_yotsuba_m4


## ---------------------------------------------------------------
## Movimiento 3B · Rama tibia
## ---------------------------------------------------------------

label cap2_beat_yotsuba_m3b:

    $ yotsuba_beat_cap2 = "tibia"

    mc "¿Me prestas el rotulador?"

    show yotsuba c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    yotsuba "¿Para qué?"

    mc "30 días es mucho para ti sola. Llevemos la cuenta entre los dos."

    show yotsuba c2_radiante at pj_habla(0.5)
    with disolucion_lenta

    yotsuba "¿De verdad? ¡Entonces un día tú y un día yo!"

    yotsuba "El 30 ya lo hice yo, así que mañana te toca el 29."

    mc "¿Y si me olvido?"

    show yotsuba c2_sonriendo at pj_habla(0.5)
    with disolucion_lenta

    yotsuba "¡No te vas a olvidar! Me encargo yo de que te acuerdes."

    narrador "Me dio el rotulador. La lista se la quedó ella, doblada en el bolsillo del overol."

    mc_pensamiento "30 días partidos en dos. 15 para cada uno."

    show yotsuba c2_sonriendo at pj_calla(0.5)
    with disolucion_lenta

    jump cap2_beat_yotsuba_m4


## ---------------------------------------------------------------
## Movimiento 3C · Rama fría
## ---------------------------------------------------------------

label cap2_beat_yotsuba_m3c:

    $ yotsuba_beat_cap2 = "fria"

    mc_pensamiento "No es mi familia. Cómo celebran no me toca a mí arreglarlo."

    mc "¿Qué más falta del plan?"

    show yotsuba c2_sonriendo at pj_habla(0.5)
    with disolucion_lenta

    yotsuba "¡Todo! Los globos, la mesa, el pastel..."

    mc "Entonces empecemos por el dinero. Cuánto pone cada una para los regalos."

    if yotsuba_marca_beat == "fria":

        yotsuba "¡Sí, tutor! Contar días se me da bien. Dividir, no tanto."

    else:

        yotsuba "¡Sí! Contar días se me da bien. Dividir, no tanto."

    narrador "Hicimos los números en el reverso de la lista. Salían perfectos."

    mc_pensamiento "Salían perfectos porque eran 4."

    mc_pensamiento "No dije nada. Al fin y al cabo, las cuentas estaban bien."

    show yotsuba c2_sonriendo at pj_calla(0.5)
    with disolucion_lenta

    jump cap2_beat_yotsuba_m4


label cap2_beat_yotsuba_m4:

    ############################################################################
    ##  MOVIMIENTO 4 · Cierre
    ##  4A · Esa tarde, al irse.
    ##       Cálida: Ichika, desde el sofá y sin abrir los ojos. Aquella noche ella
    ##               tampoco dormía: vio salir a Yotsuba y le dejó la puerta sin llave.
    ##               Ninguna se lo dijo a la otra. Él le deja la lista: así se enteran.
    ##               Puente al beat de Ichika (también se deja fuera).
    ##       Tibia:  «29: él» ya escrito en la muñeca de Yotsuba.
    ##       Fría:   la hoja tiene dos caras; él solo miró la de atrás.
    ##  4B · Al día siguiente, primer día de clases: el 29.
    ##       Cálida: lo escribe él, grande; ella mira sin contar. En el refrigerador,
    ##               su renglón y, al lado, la letra de Nino: «Esto es cosa nuestra».
    ##       Tibia:  un día cada uno; la lista sigue en el bolsillo de ella.
    ##       Fría:   el 29 ya está escrito con su letra; ella sigue contando sola.
    ##  Común: «Faltaban 29.» A partir de aquí, el reloj del capítulo tiene voz.
    ############################################################################

    scene bg_departamento_anochecer
    with dissolve

    narrador "Afuera ya estaba oscureciendo. Recogí mis cosas sin hacer ruido."

    if yotsuba_beat_cap2 == "calida":

        narrador "Yotsuba se fue a la cocina con Nino. Antes de salir de la sala se dio la vuelta dos veces."

        narrador "Para llegar a la puerta había que pasar junto al sofá."

        play music descubrimiento fadeout 1.5 fadein 2.0

        ichika "Esa noche yo tampoco estaba dormida."

        narrador "No abrió los ojos. Ni se movió debajo de la manta."

        mc "¿Qué noche?"

        ichika "La de los pudines."

        ichika "La vi salir corriendo. Le dejé la puerta sin llave para que no tuviera que tocar."

        mc "¿Y nunca se lo dijiste?"

        ichika "Ella tampoco me lo dijo a mí."

        narrador "Se tapó la cara con la manta."

        ichika "Déjame ese renglón. Entre las cuatro nos va a costar llenarlo."

        narrador "Dejé la lista de Yotsuba en el sofá. Ichika sacó una mano de la manta y la agarró."

        mc_pensamiento "Años guardando el mismo secreto. Cada una por su lado, en la misma casa."

    elif yotsuba_beat_cap2 == "tibia":

        narrador "En el sofá, Ichika se dio la vuelta hacia la pared."

        show yotsuba c2_saludando at pj_habla(0.5)
        with dissolve

        yotsuba "¡Mañana el 29! ¡Que no se te olvide!"

        mc "Para eso me avisas tú."

        yotsuba "¡Ya lo sé! Lo tengo apuntado."

        narrador "Se señaló la muñeca. Ya estaba escrito: «29: él»."

        show yotsuba c2_saludando at pj_calla(0.5)
        with disolucion_lenta

        mc_pensamiento "Le di la mitad de la cuenta. Y ella ya la tenía apuntada."

    else:

        narrador "En el sofá, Ichika se dio la vuelta hacia la pared."

        show yotsuba c2_sonriendo at pj_habla(0.5)
        with dissolve

        if yotsuba_marca_beat == "fria":

            yotsuba "¡Hasta mañana, tutor! Ya tenemos las cuentas. ¡Mañana, los globos!"

        else:

            yotsuba "¡Hasta mañana! Ya tenemos las cuentas. ¡Mañana, los globos!"

        show yotsuba c2_saludando at pj_habla(0.5)
        with disolucion_lenta

        narrador "Me despidió en la puerta con la lista en la mano. Del lado de los números."

        show yotsuba c2_saludando at pj_calla(0.5)
        with disolucion_lenta

        mc_pensamiento "La hoja tenía dos caras. Yo solo había mirado la de atrás."

    hide yotsuba
    with dissolve

    ## --- Al día siguiente: el 29 ------------------------------------------------

    stop music fadeout 2.0

    scene bg_negro
    with pagina

    narrador "Al día siguiente empezaron las clases."

    scene bg_departamento
    with dissolve

    play music cotidiano fadein 2.0 volume 0.6

    if yotsuba_beat_cap2 == "calida":

        narrador "Por la tarde, antes de abrir el cuaderno, fui directo al calendario."

        play sound audio.sfx_rotulador volume 0.8
        narrador "Escribí un 29. Grande. Se me salió del cuadro."

        show yotsuba c2_sonrojada at pj_habla(0.5)
        with dissolve

        yotsuba "...Te salió torcido."

        mc "Me salió grande. Es lo que pediste."

        narrador "Lo miró desde la mesa, con las manos en las rodillas. No tenía el rotulador."

        mc_pensamiento "Por primera vez en años, el número no lo dijo ella."

        show yotsuba c2_sonrojada at pj_calla(0.5)
        with disolucion_lenta

        narrador "En la puerta del refrigerador estaba su lista, sujeta con un imán."

        narrador "Debajo de Itsuki, su nombre. Y al lado, con letra afilada: «Esto es cosa nuestra»."

        mc_pensamiento "La letra era de Nino. Ichika no había perdido el tiempo."

    elif yotsuba_beat_cap2 == "tibia":

        narrador "Llegué a la tutoría y escribí el 29 en el calendario, como habíamos quedado."

        show yotsuba c2_radiante at pj_habla(0.5)
        with dissolve

        yotsuba "¡Perfecto! ¡Mañana me toca a mí!"

        show yotsuba c2_radiante at pj_calla(0.5)
        with disolucion_lenta

        narrador "Del bolsillo del overol le asomaba la lista, doblada."

        mc_pensamiento "En la lista, su nombre todavía no estaba."

    else:

        narrador "Cuando llegué a la tutoría, el calendario ya decía 29. Con su letra."

        show yotsuba c2_saludando at pj_habla(0.5)
        with dissolve

        if yotsuba_marca_beat == "fria":

            yotsuba "¡29! ¡Buenas tardes, tutor!"

        else:

            yotsuba "¡29! ¡Buenas tardes!"

        show yotsuba c2_saludando at pj_calla(0.5)
        with disolucion_lenta

        narrador "Lo dijo en voz alta, igual que todos los años. Ahora yo también sabía por qué."

        mc_pensamiento "Y ella seguía contando sola."

    hide yotsuba
    with dissolve

    mc_pensamiento "Faltaban 29 días para el 5 de mayo."

    mc_pensamiento "Desde ese día, en esa casa, todos los días tuvieron número."

    ## Siembra: el 15 de abril es el cumpleaños de él. Interconexión 3 y G11, Mov. 7.

    mc_pensamiento "También el 15. De ese no le hablé a nadie."

    ## El reloj del capítulo (CAP2_DEFINICION §1). La UI lo enseña («Quedan 29 días»).
    $ tiempo_restante = _("29 días")

    stop music fadeout 2.0

    call calendario_hoja(30, 29) from _call_calendario_hoja_yotsuba

    jump cap2_interconexion_3

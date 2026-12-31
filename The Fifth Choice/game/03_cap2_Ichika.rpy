################################################################################
##  03_cap2_Ichika.rpy — Cita de Ichika · «La escena» (G03)
##
##  MOV. 1 · Llegada
##  MOV. 2 · La cita (la comedia: él actúa fatal) + menú de gesto
##  MOV. 3 · La Grieta (la línea romántica que no escribió ella)
##  MOV. 4 · La Decisión (decision_peso, 3 ramas)
##  MOV. 5 · Lo que queda de la tarde
##  MOV. 6 · Despedida (CG 5 del salón vacío, solo en la cálida)
##
##  Se llama desde cap2_hub (03_cap2_hubs.rpy) y vuelve con return.
##  Lee:     rama_de("ichika"), ichika_visitada_cap1, e6_domingo, e6_domingo_hermana,
##           ichika_beat_cap2 (si el beat ya pasó, una línea más en el Mov. 2)
##  Escribe: ichika_rama_cap2, ichika_visitada_cap2, desaires_cap2 (Mov. 4),
##           gesto_cap2["ichika"] (Mov. 2) y los puntos con sumar_punto.
##  Guion:   docs/CAPITULO_2/CAP2_DEFINICION.md §5.
##
##  La obra: «El faro de abril», obra original del club, firmada por un chico de
##  tercero. Ichika hace a la que se va; el otro papel, el del MC, es el que se
##  queda esperando y cuida el faro. El estreno es a mediados de mayo, fuera del
##  capítulo.
##  La escena que ensayan son seis líneas, y se oyen enteras en el Mov. 5 en las
##  tres ramas, con tres sentidos distintos. La última, «Por eso me puedo ir», es
##  la de la obra y la del capítulo a la vez: ella puede irse porque él se queda.
##  En pantalla no sale ninguna página del guion, solo lo que se dice en voz alta.
##
##  Términos del texto: «asientos» (nunca «butacas»), «orilla del escenario»,
##  «foco», «luces de la sala», «toma».
################################################################################

## --- [NUEVO] Assets de la cita (rutas propuestas; Code las confirma) ----------

## Fondo: el salón de actos del instituto desde los asientos. Escenario bajo, dos
## sillas y una mesa, telón recogido a los lados, luces de sala encendidas.
image bg_salon_actos = "images/bg/cap2_citas/salon_actos.webp"

## Misma imagen con las luces de sala apagadas y solo el foco del escenario.
## Entra en la Grieta y se queda hasta el final (el club ensaya así).
image bg_salon_actos_una_luz = Transform(
    "images/bg/cap2_citas/salon_actos.webp",
    matrixcolor = BrightnessMatrix(-0.12) * SaturationMatrix(0.85) * TintMatrix("#f0dcc0")
)

## CG 1 · Llegada (sección de Ichika en la Galería). Plano desde la sala, sin el MC.
## Ichika al pie del escenario, de espaldas a la cámara, con un guion abierto en cada
## mano y los brazos separados; la cara de perfil, mirando la silla de la izquierda.
image cg_ichika_guiones = "images/cg/cap2_citas/ichika_guiones.webp"

## CG 2 · La cita (sección de Ichika). Los dos de pie en el escenario, bajo el foco.
## Ichika en tres cuartos, con las dos manos en el hombro del MC, colocándolo donde
## quiere; se ríe. Del MC solo entran el hombro y la manga, desenfocados, por la izquierda.
image cg_ichika_escena = "images/cg/cap2_citas/ichika_escena.webp"

## CG 3 · La Grieta (sección de Ichika). Plano desde el lateral del escenario, donde
## está él, sin el MC. Ichika en tres cuartos, bajo el único foco, con el guion cerrado
## colgando de una mano. La boca entreabierta a media frase y los ojos en ningún sitio.
## La sala, a oscuras.
image cg_ichika_blanco = "images/cg/cap2_citas/ichika_blanco.webp"

## CG 4 · La Decisión (sección de Ichika). Mismo plano y misma tanda que el CG 3, sin
## el MC. Ichika girada hacia la cámara, dentro del foco, con el guion cerrado contra la
## pierna. Mira a quien tiene delante y espera. El resto del salón, en penumbra.
image cg_ichika_esperando = "images/cg/cap2_citas/ichika_esperando.webp"

## CG 5 · Momento cálido (sección de Ichika). Solo en la rama cálida. Tono
## romántico. El salón ya vacío. Ichika abajo, al pie del escenario, y la cámara arriba,
## donde está él (picado leve). Aprieta el guion cerrado contra el pecho con las dos
## manos encima y lo mira a los ojos, sin sonrisa de actriz. Sin el MC en cuadro:
## la cámara es él.
image cg_ichika_salon_vacio = "images/cg/cap2_citas/ichika_salon_vacio.webp"

## Pista nueva de la cita: suena de la Llegada a la Grieta (CAP2_DEFINICION §10).
## Code puede moverla a 00_definiciones.rpy con las demás pistas.
define audio.cita_ichika = "<loop 1.347>audio/bgm/cap2/cita_ichika.ogg"


label cap2_cita_ichika:

    ############################################################################
    ##  MOVIMIENTO 1 · Llegada
    ##  Ella lo llamó: él es el que hace falta, no el que sobra. Tronco común con
    ##  el CG 1 y, después, la marca según el Cap. 1: «Volviste» / no visitada /
    ##  cálida (la tarde sin libros) / tibia (el dragón) / fría.
    ############################################################################

    scene bg_salon_actos
    with pagina

    play music cita_ichika fadein 2.0

    narrador "El salón de actos olía a polvo de un piso recién barrido."

    narrador "Los asientos, vacíos. En el escenario, dos sillas y una mesa."

    mc_pensamiento "Me había escrito a las 11 de la mañana. Cuatro palabras y una dirección."

    mc_pensamiento "«Necesito de tu ayuda.» Ni hola."

    narrador "Entré por detrás. No me oyó."

    scene cg_ichika_guiones
    with dissolve

    narrador "Ahí estaba Ichika al pie del escenario, con un guion abierto en cada mano."

    narrador "Leía las dos partes, cambiando de voz, y se contestaba sola."

    mc_pensamiento "Lleva seis semanas durmiéndose de pie y todavía le sobran dos papeles."

    narrador "Se paró en medio de una frase y se quedó mirando la silla de la izquierda."

    mc_pensamiento "Esa cara no la pone cuando sabe que la miran."

    play sound audio.sfx_manija volume 1.0
    mc_pensamiento "Hice ruido con la puerta antes de dar otro paso."

    narrador "Le sobró tiempo. Cuando se giró, ya estaba sonriendo."

    ichika "¡Ahí estás!"

    mc_pensamiento "Medio segundo. Cada vez tarda menos."

    mc "Me escribiste cuatro palabras."

    ichika "Cuatro bastaron, ¿no?"

    narrador "Me puso uno de los dos guiones en el pecho hasta que lo sujeté."

    scene bg_salon_actos
    with dissolve

    show ichika c2_sonriendo at pj_habla(0.5)
    with dissolve

    if e6_domingo == "promesa" and e6_domingo_hermana == "ichika":

        ## No visitada en el Cap. 1, pero el domingo él fue a verla ensayar.
        ichika "Tres veces en un fin de semana. Esto ya es sospechoso."

        mc "Tú me escribiste."

        ichika "Por eso lo digo. Sabía que ibas a venir."

        narrador "Lo soltó rápido, con el tono de los chistes. No era uno."

        mc_pensamiento "Me escribió a mí. Teniendo cuatro hermanas y un club entero."

    elif not ichika_visitada_cap1:

        ## Nunca le prometió nada en voz alta: la promesa es de la libreta del E6.
        show ichika c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        ichika "Te escribí por si acaso. No pensé que fueras a venir."

        mc "Tenía la tarde libre."

        narrador "Me miró un segundo más de lo normal. Después señaló el guion."

        show ichika c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        ichika "Pues ya que estás, gánate la tarde. Página doce."

        mc_pensamiento "No preguntó dos veces. Prefirió ponerme a trabajar."

    elif rama_de("ichika") == "calida":

        ichika "Que conste que esto no cuenta como la tarde que me debes, tutor terco."

        mc "No dije que contara."

        ichika "Una tarde entera sin libros. Lo dijiste tú."

        mc "Lo dijiste tú. Yo solo no lo negué."

        show ichika c2_guino at pj_habla(0.5)
        with disolucion_lenta

        ichika "O sea que sí, pero haciéndote el digno."

        mc_pensamiento "Fue hace seis semanas, entre dos exámenes. No se le escapa una."

    elif rama_de("ichika") == "tibia":

        ichika "Buenas noticias. El dragón llegó al guion."

        mc "El de los lentes."

        ichika "¡El de los lentes! Lo llevé a la reunión del club. Dije que era idea de los dos."

        narrador "Se rió sola, un poco más fuerte de lo normal."

        ichika "Me lo tumbaron por unanimidad. Cinco votos contra uno."

        mc "Uno."

        ichika "Uno es suficiente."

        mc_pensamiento "Me acordaba del dragón. De que ella lo defendiera en una reunión, no."

    else:

        show ichika c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        ichika "La última vez te pregunté si venías a verme actuar o a regañarme."

        ichika "Ya sé la respuesta. Hoy me ahorro la pregunta."

        mc "Hoy no vengo a regañarte."

        show ichika c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        ichika "Perfecto. Entonces solo lee."

        narrador "Lo dijo con la sonrisa puesta y los ojos en el guion."

        mc_pensamiento "Se contestó sola una pregunta que yo nunca le contesté."

    show ichika c2_sonriendo at pj_habla(0.5)
    with disolucion_lenta

    ichika "El que hacía el papel de mi pareja se fue a un campamento de béisbol. Tres semanas."

    ichika "Y el estreno es en mayo. Haz la cuenta tú, que eres el cerebrito."

    mc "No llega."

    ichika "No llega. Por eso estás aquí."

    narrador "Se subió al escenario de un salto y señaló la silla de la izquierda."

    ichika "Tú te sientas ahí y dices lo que está escrito. Yo hago el resto."

    mc "¿Y si lo hago mal?"

    show ichika c2_guino at pj_habla(0.5)
    with disolucion_lenta

    ichika "Lo vas a hacer mal. Pero mal y a tiempo ya me sirve."

    show ichika c2_sonriendo at pj_calla(0.5)
    with disolucion_lenta

    mc_pensamiento "Esto no entraba en las clases. Ni en el contrato."

    mc_pensamiento "Me senté igual."

    hide ichika
    with dissolve

    jump cap2_ichika_m2


label cap2_ichika_m2:

    ############################################################################
    ##  MOVIMIENTO 2 · La cita
    ##  Solo pasarlo bien. Él actúa fatal: lee las acotaciones en voz alta porque
    ##  están escritas, y después dice la línea con el ritmo de un enunciado.
    ##  Ella lo dirige y se lo pasa bien. Estreno de c2_radiante: lo ven las tres
    ##  ramas. Menú de gesto (sin puntos) → gesto_cap2["ichika"]; eco en G12.
    ##  Nada de romance todavía: ella está contenta, y él se da cuenta de por qué.
    ############################################################################

    scene bg_salon_actos
    with dissolve

    show ichika c2_sonriendo at pj_habla(0.5)
    with dissolve

    ichika "Escena cuatro. Tú entras, yo ya estoy aquí. Empieza por tu línea."

    narrador "Busqué la página. La línea venía con instrucciones delante."

    mc "«Entra por la izquierda. Se queda en la puerta. ¿Sigues despierta?»"

    narrador "Levantó la mano antes de que terminara."

    ichika "Lo de la izquierda no se dice. Eso se hace."

    mc "Está escrito igual que lo demás."

    ichika "Está escrito para ti, no para la gente. Tú solo dices lo que va entre comillas."

    mc "No hay comillas."

    show ichika c2_guino at pj_habla(0.5)
    with disolucion_lenta

    ichika "Pues imagínatelas. Tu primer trabajo de actor: imaginar comillas."

    narrador "Lo intenté otra vez, sin la parte de la izquierda."

    mc "«¿Sigues despierta?»"

    show ichika c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    ichika "Mejor. Pero lo dijiste igual que si leyeras un problema de matemáticas."

    mc "Es una pregunta. Las preguntas se preguntan."

    ichika "No esa. Esa se dice cuando ya sabes la respuesta y te da miedo oírla."

    mc_pensamiento "El tutor era yo. Y lo explicó mejor que cualquier libro."

    scene cg_ichika_escena
    with dissolve

    narrador "Me subió al escenario y me colocó donde quería, con las dos manos en mis hombros."

    ichika "Aquí. Y no te muevas hasta que yo me mueva."

    narrador "Repetimos la entrada seis veces."

    narrador "A la tercera dejé de leer lo de la izquierda. A la quinta ya sabía dónde pararme."

    ichika "¿Ves? Dos horas más y te consigo un papel extra."

    mc "¿Eso es un ascenso?"

    ichika "Es lo más alto que vas a llegar hoy."

    narrador "Y se rió. No de mí: con la risa que no ensaya."

    mc_pensamiento "Esa se le escapa. Ya sé distinguirla de la otra."

    narrador "Entre toma y toma se sentaba en la orilla del escenario a beber agua."

    narrador "Agua de la llave, en un vaso del club."

    mc_pensamiento "Busqué las latas de energizante sin darme cuenta de que las estaba buscando."

    mc_pensamiento "No había ninguna. Hoy solo agua."

    scene bg_salon_actos
    with dissolve

    ## Estreno de c2_radiante: la cara al decir que alguien le contesta. Lo ven las
    ## tres ramas. Se repite una sola vez, en el Mov. 6 de la cálida.
    show ichika c2_radiante at pj_habla(0.5)
    with dissolve

    ichika "No sabes lo bien que se siente decir una línea y que alguien te responda."

    ichika "Llevo tres semanas ensayando contra una pared. Y la pared nunca me sigue el ritmo."

    mc "Yo tampoco te sigo el ritmo."

    ichika "Tú lo pierdes. La pared ni siquiera contesta. No es lo mismo."

    show ichika c2_sonriendo at pj_habla(0.5)
    with disolucion_lenta

    ichika "Dame un minuto. El otro guion se quedó allá abajo."

    show ichika c2_sonriendo at pj_calla(0.5)
    with disolucion_lenta

    narrador "Bajó a buscarlo entre las filas de asientos."

    hide ichika
    with dissolve

    mc_pensamiento "Me quedé solo arriba, con el foco encima y la sala entera encendida."

    ## --- Menú de gesto (sin puntos). Eco en el cumpleaños, G12 -----------------
    menu:

        mc_pensamiento "Tengo un minuto hasta que vuelva."

        "Apagar las luces de la sala y dejar solo el foco.":

            $ gesto_cap2["ichika"] = "luz"

            play sound audio.sfx_interruptor volume 1.0
            narrador "Bajé los interruptores de la puerta uno por uno. Cuando volvió, solo quedaba el foco."

            show ichika c2_neutral at pj_habla(0.5)
            with dissolve

            ichika "...¿Y esto?"

            mc "Dijiste que la pared nunca contesta. Así ya no se ve."

            narrador "Se quedó mirando el foco un segundo de más."

            ichika "Me voy a robar esta idea para la obra."

        "Bajar a sentarme en la fila del medio.":

            $ gesto_cap2["ichika"] = "publico"

            narrador "Bajé del escenario y me senté en el medio de la sala, con el guion encima."

            show ichika c2_sonrojada at pj_habla(0.5)
            with dissolve

            ichika "¿Y tú qué haces ahí?"

            mc "Dijiste que con gente mirando siempre sale."

            ichika "Dije gente. Uno no es gente."

            mc "Yo soy todo lo que hay."

            narrador "Se puso en el centro igual. Y dijo la escena entera para una sola persona."

        "Anotar en el borde de la hoja qué toma le salió bien.":

            $ gesto_cap2["ichika"] = "apunte"

            narrador "Saqué un lápiz y anoté que la quinta toma había sido la buena."

            show ichika c2_neutral at pj_habla(0.5)
            with dissolve

            ichika "¿Me estás dejando tarea en mi propio guion?"

            mc "Es la vez que te salió perfecto. Por si se te olvida cómo lo hiciste."

            narrador "Lo leyó dos veces. Luego dobló la esquina de esa página."

            ichika "Nadie me había dejado una nota por hacer algo bien."

    if ichika_beat_cap2 is not None:

        ## El beat ya pasó: ella repartió la Golden Week y no se guardó ningún hueco.
        show ichika c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        ichika "Por cierto, esta tarde no estaba en el horario que les hice a las cinco."

        mc "Lo sé. Lo repartiste entero y no te dejaste nada."

        ichika "Y mira, me sobró una tarde. Qué mal cálculo."

        mc_pensamiento "Ella no calcula mal. Nunca."

    show ichika c2_sonriendo at pj_habla(0.5)
    with disolucion_lenta

    ichika "Bueno. Ya estás listo. Vamos a la escena de verdad."

    mc "¿Cuál es la de verdad?"

    ichika "La que no me sale."

    narrador "Pasó las páginas casi hasta el final y dobló el guion por ahí."

    show ichika c2_sonriendo at pj_calla(0.5)
    with disolucion_lenta

    mc_pensamiento "Lo dijo con su tono de siempre. Pero no se quedó esperando a que me riera."

    hide ichika
    with dissolve

    jump cap2_ichika_m3


label cap2_ichika_m3:

    ############################################################################
    ##  MOVIMIENTO 3 · La Grieta
    ##  La escena del final de la obra. Llega a la línea romántica —la escribió el
    ##  chico de tercero que firma el texto— y se queda en blanco a mitad. No es
    ##  que se le olvide: es que no sabe si lo que acaba de sentir era del papel o
    ##  era suyo desde antes. La mitad que falta, «Pero déjame la luz prendida», se oye en el
    ##  Mov. 4, pero en boca de ella quejándose del autor, no dicha en la escena.
    ##  Música: silencio al empezar la escena; tregua al quedarse a medias (AU02).
    ##  Fondo: desde aquí, solo el foco. Si el gesto fue «luz», ya estaba así.
    ############################################################################

    scene bg_salon_actos_una_luz
    with obturador

    if gesto_cap2.get("ichika") == "luz":

        narrador "No tocó las luces. La sala se quedó como yo la había dejado."

    else:

        play sound audio.sfx_interruptor volume 1.0
        narrador "Bajó las luces de la sala y dejó solo el foco. La escena era de noche."

    show ichika c2_neutral at pj_habla(0.5)
    with dissolve

    ichika "Aquí tú llegas tarde y yo estoy haciendo la maleta. Me voy al amanecer."

    ichika "Tú no puedes venir conmigo. Tú eres el que se queda cuidando el faro."

    mc "¿Y qué pasa después?"

    ichika "Eso ya es la escena siguiente. Y esa es cosa del autor, no mía."

    stop music fadeout 2.0

    narrador "Se puso en el centro del escenario con el guion cerrado en una mano."

    narrador "No lo necesitaba. Esa parte se la sabía."

    mc "«¿Sigues despierta?»"

    narrador "Contestó sin mirarme. La voz le salió más baja que en todo el ensayo."

    ichika "«No me esperes despierto.»"

    narrador "Y ahí se paró."

    scene cg_ichika_blanco
    with dissolve

    play music tregua fadein 2.0 volume 0.5
    narrador "La frase seguía. Faltaba la mitad."

    narrador "Le vi mover los labios una vez, sin que saliera nada."

    mc_pensamiento "Se sabe el guion entero. Acaba de decirla por dentro."

    narrador "Bajó la vista al guion cerrado. No lo abrió."

    ichika "..."

    ichika "Esta frase no la escribí yo."

    mc "Ninguna la escribiste tú."

    ichika "Ya. Pero las otras me las creo."

    narrador "Lo dijo despacio, y por una vez sin nada encima."

    ichika "Cuando digo esta línea, ya no sé si sigo actuando o no."

    ichika "No sé si es cosa del personaje... o si ya lo sentía desde antes."

    mc_pensamiento "Siempre esquiva las preguntas con una broma."

    mc_pensamiento "Y justo hoy la desarma una línea que ni siquiera escribió ella."

    scene bg_salon_actos_una_luz
    with dissolve

    show ichika c2_neutral at pj_calla(0.5)
    with dissolve

    narrador "Se quedó quieta, esperando. Pero no esperaba la siguiente línea."

    mc_pensamiento "Me esperaba a mí. Y yo tenía el guion abierto en la mano."

    jump cap2_ichika_m4


label cap2_ichika_m4:

    ############################################################################
    ##  MOVIMIENTO 4 · La Decisión
    ##  CG 4 (al menos 10 líneas) → sprite → «Hora de decidir» y tarjetas.
    ##  El tema de Ichika entra aquí (CAP2_DEFINICION §10).
    ##  Aquí se oye la frase entera por primera vez, pero en boca de ella quejándose
    ##  del autor, no dicha en la escena. Dicha en la escena, mirándolo: Mov. 6.
    ##  Las opciones se escriben cálida / tibia / fría; decision_peso las baraja,
    ##  así que la posición en pantalla cambia en cada partida.
    ############################################################################

    play music ichika fadein 2.0

    scene cg_ichika_esperando
    with dissolve

    narrador "Se giró media vuelta hacia mí, sin salirse del foco."

    ichika "Bueno. Esa es la frase."

    narrador "Hizo como si la hubiera dicho de principio a fin, sin trabarse."

    mc_pensamiento "No la terminó. Pero ninguno de los dos lo iba a decir."

    ichika "La escena sigue, ¿eh? Quedan dos páginas después de esto."

    mc "Ya."

    narrador "No pasó la página. Se quedó con el guion cerrado contra la pierna."

    ichika "¿Sabes qué pasa? Que el chico al que reemplazaste tiene dieciocho años."

    ichika "Escribió «déjame la luz prendida» y se quedó tan tranquilo."

    mc "¿Y?"

    ichika "Y a mí me toca decirlo en mayo, delante de todo el mundo."

    ichika "Decirlo bien es que se lo crean ellos. Si me lo creo yo, ya es otra cosa."

    narrador "Habló más rápido de lo que habla siempre. Y ella habla rápido."

    mc_pensamiento "No está nerviosa por lo que pase en mayo. Está nerviosa por esta tarde."

    ichika "Dime algo. Lo que sea, me da igual qué."

    mc_pensamiento "Me lo pidió sin una broma delante. Eso no lo había hecho nunca."

    scene bg_salon_actos_una_luz
    with dissolve

    show ichika c2_neutral at pj_calla(0.5)
    with dissolve

    narrador "Se quedó quieta bajo el foco. No volvió a abrir el guion."

    $ decision_peso("ichika", _("¿Qué le dirás a Ichika?"), _("Se quedó a mitad de una frase de amor que no escribió ella."))

    menu:

        mc_pensamiento "Tengo el guion abierto en la mano. Y ella sigue dentro del foco."

        "Repetirle mi línea y esperar su respuesta.":
            jump cap2_ichika_m4a

        "Bromear con que yo tampoco me creo mi línea.":
            jump cap2_ichika_m4b

        "Recordarle que es un guion y que lo diga tal cual.":
            jump cap2_ichika_m4c


## ---------------------------------------------------------------
## Movimiento 4A · Rama cálida
## ---------------------------------------------------------------

label cap2_ichika_m4a:

    $ ichika_rama_cap2 = "calida"
    $ ichika_visitada_cap2 = True
    $ sumar_punto("ichika", 3)

    narrador "No le contesté nada. Dije mi línea otra vez."

    mc "«¿Sigues despierta?»"

    narrador "Me salió plana, igual que todas. Pero esta vez se la pregunté a ella."

    narrador "Y me callé."

    show ichika c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    ichika "...No es tu turno. Yo todavía no dije nada."

    mc "Por eso espero."

    narrador "El silencio se estiró. Esta vez no fui yo el que lo rompió."

    ichika "...Lo haces malísimo."

    mc "Ya me lo dijiste."

    ichika "No lo digo por eso."

    narrador "Empezó la frase otra vez, en voz baja, y no la subió en ningún momento."

    mc_pensamiento "La dijo mal. Sin exclamación y sin pausa de actriz."

    mc_pensamiento "Fue lo primero que le oí decir sin ensayarlo antes."

    show ichika c2_sonrojada at pj_calla(0.5)
    with disolucion_lenta

    jump cap2_ichika_m5


## ---------------------------------------------------------------
## Movimiento 4B · Rama tibia
## ---------------------------------------------------------------

label cap2_ichika_m4b:

    $ ichika_rama_cap2 = "tibia"
    $ ichika_visitada_cap2 = True
    $ sumar_punto("ichika", 1)

    mc "Si te sirve de algo, yo tampoco me creo mi línea."

    show ichika c2_sonriendo at pj_habla(0.5)
    with disolucion_lenta

    ichika "¡Eso ya lo sabía!"

    mc "Lo digo en serio. ¿Quién deja una luz prendida toda la noche por alguien?"

    ichika "¡El del faro! ¡Es literalmente su trabajo!"

    narrador "Se rió. De verdad, y con eso se le fue el resto."

    narrador "Nos pasamos diez minutos arreglándole la obra al chico que reemplacé."

    show ichika c2_guino at pj_habla(0.5)
    with disolucion_lenta

    ichika "Al final le vamos a tener que poner tu nombre al lado del suyo."

    show ichika c2_sonriendo at pj_calla(0.5)
    with disolucion_lenta

    mc_pensamiento "Diez minutos arreglando una obra que no era de ninguno de los dos."

    mc_pensamiento "Me había preguntado algo en serio. Y le contesté con un chiste."

    jump cap2_ichika_m5


## ---------------------------------------------------------------
## Movimiento 4C · Rama fría
## ---------------------------------------------------------------

label cap2_ichika_m4c:

    $ ichika_rama_cap2 = "fria"
    $ ichika_visitada_cap2 = True
    $ desaires_cap2 += 1

    mc "Es un guion. Dilo como está escrito."

    show ichika c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    ichika "..."

    ichika "Claro. Eso es."

    narrador "Fue la voz más adulta que le había oído."

    show ichika c2_sonriendo at pj_habla(0.5)
    with disolucion_lenta

    ichika "¡Tienes razón! Es texto. El texto se dice y ya."

    play sound audio.sfx_hoja volume 1.5
    narrador "Abrió el guion, buscó la página y dijo la frase entera, de corrido."

    narrador "Le salió perfecta."

    show ichika c2_sonriendo at pj_calla(0.5)
    with disolucion_lenta

    mc_pensamiento "Lo que dije era verdad. Es un guion."

    mc_pensamiento "Y le acababa de dar la excusa que le faltaba para no contestarse."

    jump cap2_ichika_m5


label cap2_ichika_m5:

    ############################################################################
    ##  MOVIMIENTO 5 · Lo que queda de la tarde
    ##  Las tres ramas oyen la escena entera, las seis líneas, con tres sentidos.
    ##  Cálida: sale completa por primera vez y ella dice la última frase hacia la
    ##          silla de la izquierda, la de él. Sale demasiado bien y la corta.
    ##  Tibia:  la hacen con voz de telenovela. El texto suena entero y no pesa.
    ##  Fría:   sale perfecta a la primera, con las pausas medidas, y ella dice la
    ##          última frase al fondo de la sala, donde estará el público en mayo.
    ##  Música: la cálida y la tibia siguen con el tema de Ichika. La fría cambia a
    ##          derrota antes de la escena perfecta (AU02).
    ############################################################################

    if ichika_rama_cap2 == "calida":

        scene bg_salon_actos_una_luz
        with dissolve

        show ichika c2_neutral at pj_habla(0.5)
        with dissolve

        ichika "Otra vez. Desde mi frase. Y no te pares aunque lo hagas mal."

        narrador "Empezamos de nuevo. Y esta vez la escena siguió."

        ichika "«No me esperes despierto. Pero déjame la luz prendida.»"

        mc "«¿Y si no vuelves?»"

        ichika "«Entonces vas a dejar la luz prendida para nadie.»"

        mc "«La dejo prendida igual.»"

        narrador "Ahí la obra se paraba. Solo quedaba la última frase de la escena."

        narrador "Levantó la cara. No había mirado el guion ni una vez."

        show ichika c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        ichika "«Por eso me puedo ir.»"

        narrador "Y no la dijo hacia la sala. La dijo hacia la silla de la izquierda."

        mc_pensamiento "Esa silla era la mía."

        show ichika c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        ichika "Para. Hasta aquí. Ya está."

        mc "Dijiste que quedaban dos páginas."

        ichika "Quedan. Pero no hoy."

        narrador "Cerró el guion con las dos manos y se lo quedó contra el pecho."

        mc_pensamiento "La escena salió. Por primera vez en toda la tarde, completa."

        mc_pensamiento "Y fue lo único que no quiso repetir."

    elif ichika_rama_cap2 == "tibia":

        scene bg_salon_actos_una_luz
        with dissolve

        show ichika c2_sonriendo at pj_habla(0.5)
        with dissolve

        ichika "¿Sabes qué? Vamos a hacerla mal a propósito. Es mucho más fácil."

        narrador "Hizo la escena entera con voz de telenovela de la tarde."

        ichika "«¡No me esperes despierto! ¡Pero déjame la luz prendida!»"

        mc "«¿Y si no vuelves?»"

        ichika "«¡Entonces vas a dejar la luz prendida para nadie!»"

        mc "«La dejo prendida igual.»"

        narrador "Se puso una mano en la frente para la última."

        ichika "«¡Por eso me puedo ir!»"

        narrador "Nos reímos los dos. Sonó a chiste, porque lo era."

        show ichika c2_sonriendo at pj_calla(0.5)
        with disolucion_lenta

        mc_pensamiento "La escena salió completa. Las seis líneas, de principio a fin."

        mc_pensamiento "Era la misma frase que la había dejado muda hace diez minutos."

        mc_pensamiento "Dicha así no pesaba nada. Y por eso la dijo así."

    else:

        stop music fadeout 2.0

        scene bg_salon_actos_una_luz
        with dissolve

        narrador "Abrió el guion en la página y lo dejó en la mesa, abierto, por si acaso."

        show ichika c2_neutral at pj_habla(0.5)
        with dissolve

        ichika "Desde tu entrada. Seguido, sin pararnos."

        play music derrota fadein 2.0
        narrador "Salió completa a la primera."

        ichika "«No me esperes despierto. Pero déjame la luz prendida.»"

        mc "«¿Y si no vuelves?»"

        ichika "«Entonces vas a dejar la luz prendida para nadie.»"

        mc "«La dejo prendida igual.»"

        ichika "«Por eso me puedo ir.»"

        narrador "Las pausas en su sitio. El aire en su sitio. Todo medido."

        mc_pensamiento "Dijo la última frase mirando al fondo de la sala."

        mc_pensamiento "Donde va a estar el público en mayo. No donde estaba yo."

        show ichika c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        ichika "¿Ves? Dicho como está escrito, sale solo."

        show ichika c2_sonriendo at pj_calla(0.5)
        with disolucion_lenta

        mc_pensamiento "Salió, sí."

        mc_pensamiento "Y sonó igual que cuando la ensayaba contra la pared."

    jump cap2_ichika_m6


label cap2_ichika_m6:

    ############################################################################
    ##  MOVIMIENTO 6 · Despedida
    ##  Cálida: el salón ya vacío (CG 5, tono romántico). Dice la frase otra vez,
    ##          sin exclamación y mirándolo. «¿Esa era del guion?» «Adivina.»
    ##          El gesto físico es de ella: le deja el guion del otro papel en las
    ##          manos y se las sostiene un segundo. Él lo sabe, en un pensamiento;
    ##          nadie lo dice en voz alta. Aquí se repite c2_radiante, la única vez
    ##          en toda la cita (CAP2_DEFINICION §10).
    ##  Tibia:  enciende otra vez las luces y hay un «casi» que se corta sola.
    ##          Se va con los dos guiones: a él no le deja ninguno.
    ##  Fría:   el conserje cerrando el edificio y un apretón de manos.
    ##  Las tres ramas siembran el estreno de mayo (gancho del Cap. 3).
    ############################################################################

    if ichika_rama_cap2 == "calida":

        play music cita_ichika fadeout 2.0 fadein 2.0
        scene bg_salon_actos_una_luz
        with dissolve

        play sound audio.sfx_silla volume 1.0
        narrador "Recogimos las dos sillas y la mesa. El salón se quedó más grande."

        if gesto_cap2.get("ichika") == "luz":

            narrador "Las luces de la sala seguían bajadas. Las había bajado yo."

        else:

            narrador "Dejó el foco casi en nada, girando el regulador muy despacio."

        scene cg_ichika_salon_vacio
        with dissolve

        narrador "Bajó del escenario y se paró en la orilla, delante de mí."

        narrador "Desde ahí quedaba un poco más abajo que yo. Era raro verla así."

        ichika "Oye."

        mc "¿Qué?"

        narrador "No contestó enseguida. Y ella siempre contesta enseguida."

        ichika "«No me esperes despierto. Pero déjame la luz prendida.»"

        narrador "Sin exclamación. Sin pausa de actriz. Mirándome a mí."

        mc "¿Esa era del guion?"

        ichika "Adivina."

        narrador "Me puso el otro guion en las manos. Y me las sostuvo un segundo."

        ichika "Guárdalo tú. Lo vas a necesitar."

        mc "El estreno es en mayo."

        ichika "Ya lo sé. Por eso te lo doy hoy."

        mc_pensamiento "Me estaba pidiendo que volviera. Disfrazado de trámite, pero era eso."

        mc_pensamiento "Y la frase no era del guion. Las dos veces que la dijo bien, no lo era."

        mc_pensamiento "La luz la iba a dejar prendida igual. Como en la obra. Pero no por la obra."

        scene bg_salon_actos_una_luz
        with dissolve

        show ichika c2_radiante at pj_habla(0.5)
        with dissolve

        ichika "¡Y el jueves otra vez! Trae esa cara de problema de matemáticas."

        mc "No tengo otra."

        ichika "Por eso me sirve."

        show ichika c2_radiante at pj_calla(0.5)
        with disolucion_lenta

        narrador "Salió primera, con el bolso al hombro y su guion bajo el brazo."

        hide ichika
        with dissolve

        stop music fadeout 2.0

        mc_pensamiento "Me quedé un rato más ahí, con el guion que me dio en la mano."

        mc_pensamiento "Quedaban dos páginas que no ensayamos. No las leí."

        mc_pensamiento "Prefería que me las dijera ella."

    elif ichika_rama_cap2 == "tibia":

        scene bg_salon_actos
        with dissolve

        play sound audio.sfx_interruptor volume 1.0
        narrador "Encendió otra vez las luces de la sala. El salón volvió a parecer un salón."

        show ichika c2_sonriendo at pj_habla(0.5)
        with dissolve

        ichika "Gracias por venir. Me ahorraste una semana de hablar con la pared."

        mc "Cuando quieras."

        narrador "Se colgó el bolso y se quedó con la mano en la correa, sin moverse."

        show ichika c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        ichika "Oye... lo de antes. Lo de la frase."

        mc "¿Qué pasa con la frase?"

        narrador "Cuando quiso contestarme, se rió."

        show ichika c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        ichika "Nada. Que ese chico escribe fatal."

        ichika "Te aviso cuando sea el estreno. Si te acuerdas, vienes."

        show ichika c2_sonriendo at pj_calla(0.5)
        with disolucion_lenta

        narrador "Se fue con los dos guiones. A mí no me dejó ninguno."

        hide ichika
        with dissolve

        stop music fadeout 2.0

        mc_pensamiento "Iba a decirme algo y se le pasó. O la dejé pasar yo."

        mc_pensamiento "«Si te acuerdas.» Lo dijo como si no esperara que me acordara."

    else:

        scene bg_salon_actos
        with dissolve

        play sound audio.sfx_puerta_abre volume 0.8
        narrador "El conserje asomó la cabeza para avisar de que cerraba el edificio."

        show ichika c2_sonriendo at pj_habla(0.5)
        with dissolve

        ichika "Gracias por la tarde. Me adelantaste una semana de ensayo."

        mc "Para eso vine."

        narrador "Sonrió como siempre. Y me estrechó la mano."

        mc_pensamiento "La mano. A mí."

        ichika "El estreno es a mediados de mayo. Te paso el día por el chat del grupo."

        show ichika c2_sonriendo at pj_calla(0.5)
        with disolucion_lenta

        mc_pensamiento "Por el chat del grupo. Con las otras cuatro."

        play sound audio.sfx_interruptor volume 1.0
        narrador "Recogió los dos guiones, apagó el foco y salió antes que yo."

        hide ichika
        with dissolve

        narrador "Salimos con el conserje apagando el pasillo detrás de nosotros."

        stop music fadeout 2.0
        mc_pensamiento "La escena le salió perfecta. Me lo dijo dos veces."

        mc_pensamiento "Y en toda la tarde no volvió a preguntarme nada."

    return

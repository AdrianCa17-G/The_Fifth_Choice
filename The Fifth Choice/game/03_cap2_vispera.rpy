################################################################################
##  03_cap2_vispera.rpy — La víspera del cumpleaños · «Cinco paquetes iguales» (G10)
##
##  MOV. 1 · El papel de boda     Cinco cajas iguales, sin nombre (CG).
##  MOV. 2 · Los dos fáciles      Nino e Ichika. Llaman a la puerta.
##  MOV. 3 · La visita            Yotsuba, la invitación (CG) y el escondite.
##  MOV. 4 · Los tres que faltan  Itsuki, Miku y Yotsuba; la entrada (CG); mc_motivo.
##  MOV. 5 · Cierre               Isanari lee el papel y le toma una foto (CG). «Falta 1».
##  COLLAGES                      Su texto, en bloque propio al final. Los cinco.
##
##  Pulido final G10 (28/12/2026).
##
##  Se llega desde cap2_beat_miku y se sale a cap2_cumpleanos.
##  Lugar: la sala de los Uesugi (el comedor, solo para el refrigerador), la noche del 4 de mayo. Falta 1 día.
##  clima_cap2 NO se calcula aquí (es de C07).
##
##  Lee:     ichika_beat_cap2 (Mov. 1; tibia: él viene de decorar el departamento);
##           marca_beat("yotsuba"), yotsuba_rama_cap2 y yotsuba_beat_cap2 (Mov. 3);
##           mc_motivo (Mov. 4); <h>_visitada_cap2, <h>_rama_cap2, gesto_cap2,
##           nino_rama_beat, eco_almuerzo, ichika_beat_cap2, miku_beat_cap2 y
##           yotsuba_beat_cap2 (collages). Los tres beats, también en el Mov. 5.
##  Escribe: escondite_cap2 (Mov. 3) y vispera_rapida (Mov. 4) [NUEVAS];
##           tiempo_restante = "1 día" (Mov. 5); sala_hora (Mov. 4 y 5), el reloj de la sala.
##  Música:  cena → descubrimiento (adivinar el primer regalo) → extraneza (esconder las cajas) → caos (entra Yotsuba) → cotidiano (el trozo de papel) → cena (Mov. 4) → descubrimiento (la tercera caja) → acuario (la entrada: guiño)
##           → hogar (por qué gasta su sueldo) → cotidiano (Isanari) → hogar (Raiha se duerme y la foto).
##           Collage con cita: suena cita_<h> y al cerrar vuelve cena (el de Yotsuba entra
##           directo con hogar). Sin cita o con vispera_rapida, sigue cena.
##           Sin silencios.
##  Guion:   docs/CAPITULO_2/CAP2_DEFINICION.md §3 (collages) y §8 (secundarios).
################################################################################

## --- Assets de la víspera (A28, 30/12/2026; prompts y composición en FICHAS §2bis) ---

## CG · Mov. 1 (sección «Capítulo 2» de la Galería). Sostiene 22 líneas.
## Raiha detrás de la mesa de la sala, sonriendo con la boca abierta y las palmas en alto,
## con trozos de cinta adhesiva en tres dedos y uno en el pelo. Delante, cinco cajas
## idénticas, planas, en fila, envueltas en papel blanco con campanitas plateadas y mucha
## cinta. A la derecha, el tubo de cartón del rollo, vacío. El papel no lleva letras. Plano
## POV, sin el protagonista. Al fondo, la ventana de noche y la cocina.
image cg_vispera_regalos = "images/cg/cap2_vispera/vispera_regalos.webp"

## CG · Mov. 3. Sostiene 16 líneas. A la derecha, Yotsuba le tiende a Raiha un sobre verde
## con las dos manos, muy seria; en el sobre, un garabato (el nombre) y el tiburón ballena.
## Raiha, a la izquierda, con la boca abierta y un puño en el pecho. Yotsuba, ropa de calle
## (overol verde, camiseta blanca, lazo verde) y el llavero del tiburón ballena colgando de
## la hebilla. Sin el protagonista. No se ve la mesa, ninguna caja ni ningún escondite: vale
## para los tres y para la cuenta agotada.
image cg_vispera_invitacion = "images/cg/cap2_vispera/vispera_invitacion.webp"

## CG · Mov. 4. Sostiene 24 líneas. Raiha detrás de la mesa, indignada, con los cachetes
## inflados, una entrada azul de acuario (un pez dibujado) en alto en una mano y el otro
## brazo alrededor de una caja de campanitas. En la mesa, las otras cuatro, dos a cada lado.
## Plano POV, sin el protagonista. La caja no enseña ningún daño (cambia con el escondite) y
## la entrada no lleva texto legible.
image cg_vispera_entrada = "images/cg/cap2_vispera/vispera_entrada.webp"

## CG · Mov. 5. Sostiene 23 líneas. Plano POV: Isanari, detrás de la mesa y con las gafas de
## sol en la frente, apunta con su cámara directamente a quien mira; se le ven un ojo y media
## sonrisa. A la izquierda, Raiha dormida sobre la mesa, con la mejilla encima del sobre
## verde; delante de Isanari, las cinco cajas en fila. El reloj marca las 9:55. Sin el
## protagonista.
image cg_vispera_camara = "images/cg/cap2_vispera/vispera_camara.webp"

## FONDO · la sala de los Uesugi, de noche. Tatami y madera cálida. Mesa baja en el centro
## con dos cojines morados, una tele pequeña y vieja sobre un mueble, la ventana de noche,
## tres fotos pequeñas en la pared y un reloj a las 8:54. A la izquierda, la puerta de la
## calle con los zapatos; al fondo, la cocina con el refrigerador; a la derecha, dos puertas
## correderas cerradas. Sin personas. También sale en dos escenas del Cap. 1.
## El reloj sigue al texto: sala_hora lo cambia en la víspera (también al cerrar un collage);
## «bg_sala temprano» (6:55) es la llegada a casa del despido temprano del Cap. 1. Los
## recortes salen de herramientas/componer_vispera/relojes.py.
default sala_hora = "8:54"

image bg_sala = ConditionSwitch(
    "sala_hora == '9:35'", Composite((1920, 1080), (0, 0), "images/bg/sala.webp", (899, 247), "images/bg/sala_reloj_935.webp"),
    "sala_hora == '9:55'", Composite((1920, 1080), (0, 0), "images/bg/sala.webp", (899, 247), "images/bg/sala_reloj_955.webp"),
    "True", "images/bg/sala.webp")
image bg_sala temprano = Composite((1920, 1080), (0, 0), "images/bg/sala.webp", (899, 247), "images/bg/sala_reloj_655.webp")


################################################################################
##  MOV. 1 · EL PAPEL DE BODA
################################################################################

label cap2_vispera:

    scene bg_sala
    with pagina

    play music cena fadein 2.0

    narrador "La noche del 4 de mayo, en mi casa se acabó la cinta adhesiva."

    narrador "Estaba en la mesa, en el suelo y en la manga de mi única chaqueta."

    ## --- De dónde viene: la tarde del 4 (beat de Ichika) -----------------------

    if ichika_beat_cap2 == "tibia":

        narrador "Yo venía de decorar el departamento. Todavía me pitaban los oídos."

        mc_pensamiento "Yotsuba infla los globos hasta que explotan. Según ella, así sabe cuánto aguantan."

    else:

        narrador "Yo solo había salido a comprar arroz. Tardé veinte minutos."

        mc_pensamiento "Raiha no necesita más."

    show raiha regano at pj_habla(0.5)
    with dissolve

    raiha "¡No mires! ¡No mires, no mires!"

    show raiha hablando at pj_habla(0.5)
    with disolucion_lenta

    raiha "...Ya. ¡Mira!"

    ## --- CG · los cinco paquetes ------------------------------------------------

    scene cg_vispera_regalos
    with obturador

    narrador "En la mesa había cinco paquetes en fila. Con más cinta que papel."

    raiha "¡Los regalos! ¡Los envolví yo sola!"

    mc "¿Y por qué son todos iguales?"

    raiha "Porque papá tenía cinco cajas de papel de fotos. ¡Cabía todo!"

    narrador "El papel era blanco, con campanitas plateadas. Tenía letras. Me acerqué a leerlas."

    mc_pensamiento "«¡Vivan los novios!» Por los cuatro lados."

    mc "Raiha. Esto es papel de boda."

    raiha "Le sobró a papá de un trabajo. ¡Un rollo entero, gratis!"

    mc "Dice «vivan los novios». Veinte veces."

    raiha "En los cumpleaños también se dice «viva»."

    mc "¿No había otro?"

    raiha "Había uno de «¡Es un niño!»."

    mc "...Este está bien."

    narrador "Levanté uno y le di la vuelta. Campanitas. Le di otra vuelta. Más campanitas."

    mc "¿Cuál es el de Nino?"

    raiha "Ese."

    narrador "Señaló el del medio. Después, el de al lado."

    raiha "O ese."

    mc "¿No les pusiste el nombre?"

    raiha "¡Iba a ponérselo al final! Pero al final ya eran todos iguales."

    mc_pensamiento "Cinco iguales en fila, y yo delante sin saber quién es quién."

    mc_pensamiento "Esto ya me pasó una vez."

    ## --- El problema: no se pueden abrir ---------------------------------------

    scene bg_sala
    show raiha preocupada at pj_habla(0.5)
    with dissolve

    raiha "Podemos abrirlos y envolverlos otra vez."

    show raiha preocupada at pj_calla(0.5)
    with disolucion_lenta

    mc "¿Queda papel?"

    narrador "Raiha levantó el rollo. Era solo el tubo de cartón. Me miró por el agujero."

    mc "¿Y cinta?"

    show raiha preocupada at pj_habla(0.5)
    with disolucion_lenta

    raiha "La que llevo puesta."

    show raiha preocupada at pj_calla(0.5)
    with disolucion_lenta

    narrador "Tenía un trozo en el pelo y otro en el codo."

    narrador "Ya no podíamos abrirlos. Había que adivinar qué había en cada uno."

    ## --- La lista de Yotsuba y lo que compró él --------------------------------

    narrador "La lista de Yotsuba era esta: dormir, un cuchillo japonés, un libro caro y un pastel."

    mc_pensamiento "De esa lista, yo solo podía pagar lo de dormir."

    mc_pensamiento "Así que le compré a cada una algo pequeño que fuera con lo que pidió."

    show raiha hablando at pj_habla(0.5)
    with disolucion_lenta

    raiha "A ver. Un antifaz, una piedra de afilar, una lupa y una caja de almuerzo."

    raiha "Y la bolsita que trajiste tú solo. Venía grapada."

    mc "¿La abriste?"

    show raiha regano at pj_habla(0.5)
    with disolucion_lenta

    raiha "¡No! La sacudí un poco. Eso no es abrir."

    show raiha hablando at pj_habla(0.5)
    with disolucion_lenta

    raiha "Hermanito, tú me contaste que ellas no se parecen en nada."

    mc "Hablaba de ellas. No de cinco cajas."

    raiha "¡Pues es lo mismo! Cierra los ojos y adivina."

    show raiha hablando at pj_calla(0.5)
    with disolucion_lenta

    narrador "Me senté delante de la mesa. Faltaba 1 día para el cumpleaños."

    mc_pensamiento "Si me equivoco, Nino va a abrir un antifaz para dormir. Y va a pensar que es una indirecta."

    jump cap2_vispera_m2


################################################################################
##  MOV. 2 · LOS DOS FÁCILES
################################################################################

label cap2_vispera_m2:

    ## --- Nino: el que más pesa ---------------------------------------------------

    play music descubrimiento fadeout 1.5 fadein 1.5 volume 0.6
    narrador "Levanté el primero. Casi se me cae en el pie."

    mc "Nino."

    show raiha hablando at pj_habla(0.5)
    with disolucion_lenta

    raiha "¡Si ni lo sacudiste!"

    mc "Es una piedra, Raiha. Pesa como una piedra."

    raiha "¿Y de verdad quería una piedra?"

    mc "Quería un cuchillo. Cuesta lo que comemos nosotros en un mes."

    mc "El suyo ya no corta ni el pan. Con esto vuelve a cortar."

    raiha "¿Y si sus hermanas le regalan uno nuevo?"

    mc "Entonces va a tener dos cuchillos que cortan."

    show raiha preocupada at pj_habla(0.5)
    with disolucion_lenta

    raiha "...Eso da un poco de miedo."

    show raiha preocupada at pj_calla(0.5)
    with disolucion_lenta

    mc_pensamiento "Hace dos meses, Nino quería echarme de su casa."

    mc_pensamiento "Y mañana le voy a regalar algo para afilar cuchillos."

    call vispera_collage_nino from _call_vispera_collage_nino

    scene bg_sala
    show raiha hablando at pj_calla(0.5)
    with dissolve

    narrador "Raiha buscó un lápiz y escribió «Nino» dentro de una campanita. Le quedó muy apretado."

    ## --- Ichika: el que no pesa nada ---------------------------------------------

    narrador "Agarré el segundo con la misma fuerza que el primero. Casi lo lanzo contra la lámpara."

    narrador "No pesaba nada. Lo sacudí. Tampoco sonaba."

    show raiha preocupada at pj_habla(0.5)
    with disolucion_lenta

    raiha "¿Está vacío? ¡Yo metí algo! ¡Te lo juro!"

    mc "Es el de Ichika. El antifaz."

    show raiha hablando at pj_habla(0.5)
    with disolucion_lenta

    raiha "¡Ah! ¡El de los ojos pintados! Ese lo elegí yo."

    mc "Había uno liso. Costaba lo mismo."

    raiha "¡Pero con este puede dormir y parece que está despierta!"

    show raiha hablando at pj_calla(0.5)
    with disolucion_lenta

    mc_pensamiento "Raiha solo la vio una vez, en el acuario."

    mc_pensamiento "Y sin saberlo, le compró el regalo perfecto."

    mc "Es lo que pidió: dormir hasta el mediodía, sin que nadie la despierte."

    show raiha hablando at pj_habla(0.5)
    with disolucion_lenta

    raiha "¿Eso se puede pedir de cumpleaños?"

    mc "Parece que sí."

    show raiha regano at pj_habla(0.5)
    with disolucion_lenta

    raiha "Tú debiste pedir eso en el tuyo. Anoche te dormiste encima del arroz."

    mc "Estaba descansando los ojos."

    raiha "¡Tenías un grano de arroz en la frente!"

    show raiha regano at pj_calla(0.5)
    with disolucion_lenta

    narrador "No tenía respuesta para eso. Volví a mirar la caja."

    call vispera_collage_ichika from _call_vispera_collage_ichika

    scene bg_sala
    show raiha hablando at pj_habla(0.5)
    with dissolve

    raiha "¡Listo, ya escribí «Ichika»! ¡Van dos! ¡Te quedan tres!"

    ## --- La puerta -----------------------------------------------------------------

    play sound audio.sfx_toque_puerta volume 1.0

    narrador "Llamaron a la puerta. Raiha y yo miramos el reloj. Eran casi las 9."

    mc_pensamiento "Nadie llama a mi casa a esas horas. Ni siquiera el banco."

    yotsuba "¡¡Raihaaa!! ¡¡Soy yo!!"

    raiha "¡Es Yotsuba! ¡Ya voy!"

    narrador "Dio dos pasos. Se paró. Se dio la vuelta y miró la mesa."

    show raiha preocupada at pj_habla(0.5)
    with disolucion_lenta

    raiha "...Hermanito. Los regalos."

    jump cap2_vispera_m3


################################################################################
##  MOV. 3 · LA VISITA
################################################################################

## Dónde escondió los regalos: "refrigerador" / "mesa" / "cojines". Menú sin puntos;
## una broma en el Mov. 4 y otra en la mesa del cumpleaños (G11). [NUEVA]
## "nada": se acabó la cuenta y no eligió (label cap2_vispera_tarde).
default escondite_cap2 = None

## Cuenta de Yotsuba en tiempo real: del 7 al 20, un número por segundo (14 s). Si llega al
## 20 sin que el jugador elija, salta a cap2_vispera_tarde. No quita puntos: es una rama
## más. Abrir el menú del juego la detiene; cargar una partida la empieza de nuevo. [NUEVA]
## No se vuelve atrás para ganarle segundos: block_rollback antes de la cuenta y al cerrarla.
## Un papel del álbum con la washi de Yotsuba.
screen vispera_cuenta():

    zorder 90

    default quedan = 14
    $ numero = 21 - quedan

    ## modal True: tampoco corre debajo del aviso de salir (screen confirm).
    timer 1.0 repeat True modal True action If(
        quedan > 1,
        SetScreenVariable("quedan", quedan - 1),
        [Hide("vispera_cuenta"), Jump("cap2_vispera_tarde")])

    fixed:
        xysize (320, 190)
        at corcho_colocar((960, 150), -2, 1.0, 1.0)
        add Tile("ui/album/papel.png", size=(320, 190)) pos (6, 9) matrixcolor TintMatrix("#000000") alpha 0.25
        add Tile("ui/album/papel.png", size=(320, 190))
        text _("¡[numero]!"):
            align (0.5, 0.58)
            font gui.libreta_font
            size 110
            color TARJETA_TONO["yotsuba"]
        add "ui/album/washi_yotsuba.png" at corcho_colocar((160, 0), 3, 1.0, 1.0)


label cap2_vispera_m3:

    play music extraneza fadeout 0.5 fadein 0.5
    mc_pensamiento "Cinco cajas en la mesa. Y una era para la que estaba en la puerta."

    raiha "¡Un momento, Yotsuba! ¡Estoy... estoy buscando la puerta!"

    mc "¿Buscando la puerta?"

    show raiha regano at pj_habla(0.5)
    with disolucion_lenta

    raiha "¡Me puse nerviosa!"

    yotsuba "¡Tranquila! ¡Cuento hasta veinte y entro! ¡Uno! ¡Dos!"

    show raiha preocupada at pj_habla(0.5)
    with disolucion_lenta

    raiha "¿Por qué la pusiste a contar?"

    mc "Yo no hice nada. Cuenta sola."

    yotsuba "¡Cinco! ¡Seis!"

    $ renpy.block_rollback()
    show screen vispera_cuenta

    menu:

        mc_pensamiento "Cinco cajas, catorce segundos y una casa muy pequeña."

        "En el refrigerador.":

            hide screen vispera_cuenta
            $ renpy.block_rollback()

            $ escondite_cap2 = "refrigerador"

            scene bg_comedor
            show raiha preocupada at pj_calla(0.5)
            with dissolve

            narrador "Abrí el refrigerador. Raiha sacó la olla del curry con las dos manos."

            narrador "Entraron cuatro cajas. La quinta la metí en el cajón de las verduras, encima de un nabo."

            show raiha preocupada at pj_habla(0.5)
            with disolucion_lenta

            raiha "¡No cierra!"

            mc "Empuja."

            play sound audio.sfx_crujido volume 1.0
            narrador "Empujamos los dos con la espalda. Algo crujió. Cerró."

            raiha "Eso fue el nabo."

            mc_pensamiento "Ojalá haya sido el nabo."

        "Debajo de la mesa.":

            hide screen vispera_cuenta
            $ renpy.block_rollback()

            $ escondite_cap2 = "mesa"

            narrador "Empujé las cinco cajas debajo de la mesa. Se veían desde cualquier parte."

            show raiha preocupada at pj_habla(0.5)
            with disolucion_lenta

            raiha "¡Se ve todo! ¡Tápalas!"

            show raiha preocupada at pj_calla(0.5)
            with disolucion_lenta

            mc "¿Con qué?"

            narrador "Raiha me quitó la chaqueta. Yo todavía estaba dentro."

            narrador "La echó por encima. Quedó un bulto cuadrado, con mangas."

            mc "Parece que escondemos a alguien."

            show raiha regano at pj_habla(0.5)
            with disolucion_lenta

            raiha "¡Pues que no se mueva!"

        "Debajo de los cojines.":

            hide screen vispera_cuenta
            $ renpy.block_rollback()

            $ escondite_cap2 = "cojines"

            narrador "Puse tres cajas debajo de un cojín y dos debajo del otro."

            narrador "Los cojines subieron hasta la altura de la mesa. El de tres se inclinaba un poco."

            show raiha preocupada at pj_habla(0.5)
            with disolucion_lenta

            raiha "Parecen tronos."

            mc "Siéntate en uno."

            narrador "Raiha se subió. Los pies no le llegaban al suelo."

            raiha "Hermanito, me resbalo."

            mc "Aguanta con dignidad."

    yotsuba "¡Diecinueve! ¡Y veinte!"

    jump cap2_vispera_entra


## Se acabó la cuenta: no eligió ningún escondite y las cajas se quedan a la vista.
label cap2_vispera_tarde:

    $ renpy.block_rollback()
    $ escondite_cap2 = "nada"

    narrador "Miré el refrigerador. Miré la mesa. Miré los cojines."

    raiha "¡Hermanito! ¡Elige uno!"

    mc "Estoy calculando."

    yotsuba "¡Diecinueve! ¡Y veinte!"

    mc_pensamiento "Primer puesto en el examen nacional. Y no supe esconder cinco cajas."

    jump cap2_vispera_entra


label cap2_vispera_entra:

    play sound audio.sfx_puerta_abre volume 1.0

    play music caos fadeout 0.5 fadein 1.0

    ## --- Entra Yotsuba ---------------------------------------------------------------

    scene bg_sala
    show raiha hablando at pj_habla(0.25)
    with dissolve

    raiha "¡Pasa! ¡Aquí no hay nada!"

    mc "Raiha."

    raiha "¡Nada raro, quiero decir!"

    show raiha hablando at pj_calla(0.25)
    show yotsuba c2_saludando at pj_habla(0.72)
    with dissolve

    yotsuba "¡Buenas noches! ¡Permiso! ¡Qué bien huele aquí!"

    if ichika_beat_cap2 == "tibia":

        ## Esa tarde decoraron juntos el departamento (Mov. 1: los globos).
        yotsuba "¿Ya se te pasó lo de los oídos?"

        mc "¿Qué?"

        yotsuba "¡¡QUE SI YA SE TE PASÓ LO DE LOS OÍDOS!!"

        mc "...Casi."

    if marca_beat("yotsuba") == "calida":

        show yotsuba c2_sonrojada at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "Hola."

        show yotsuba c2_sonrojada at pj_calla(0.72)
        with disolucion_lenta

        narrador "Ese «hola» fue solo para mí, y sin gritar. Se tocó el lazo, aunque estaba perfecto."

        mc_pensamiento "Yo tenía cinta pegada en la muñeca. Escondí la mano detrás de la espalda."

    elif marca_beat("yotsuba") == "tibia":

        show raiha hablando at pj_calla(0.25)
        show yotsuba c2_sonriendo at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¡Hola! ¡Es raro verte en una casa que no es la mía!"

        mc "Es que vivo aquí."

        yotsuba "¡Por eso es raro!"

    elif marca_beat("yotsuba") == "fria":

        show raiha hablando at pj_calla(0.25)
        show yotsuba c2_sonriendo at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¡Buenas noches, tutor! ¡Hoy no traigo ninguna duda!"

        mc "Menos mal. Hoy no tengo ninguna respuesta."

    else:

        show raiha hablando at pj_calla(0.25)
        show yotsuba c2_sonriendo at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¡Así que aquí vives! Me lo imaginaba con más libros."

        mc "Están en mi cuarto."

        yotsuba "¿Todos?"

        mc "Todos. El que casi no cabe soy yo."

    mc "¿Y cómo sabes dónde vivo?"

    show yotsuba c2_sonriendo at pj_calla(0.72)
    show raiha hablando at pj_habla(0.25)
    with disolucion_lenta

    raiha "Yo le di la dirección. Por tu celular."

    mc "Raiha."

    raiha "Estabas en la ducha. ¡Y sonaba!"

    ## --- El escondite sale mal (según el menú) ---------------------------------------

    if escondite_cap2 == "refrigerador":

        show raiha hablando at pj_calla(0.25)
        show yotsuba c2_sonriendo at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¿Me dan un poco de agua? ¡Es que vine corriendo!"

        narrador "Y se fue directo al comedor. Al refrigerador."

        scene bg_comedor
        show yotsuba c2_sonriendo at pj_calla(0.72)
        show raiha regano at pj_habla(0.25)
        with dissolve

        raiha "¡¡No!!"

        narrador "Raiha llegó antes. Se pegó a la puerta con los brazos abiertos."

        show raiha regano at pj_calla(0.25)
        show yotsuba c2_neutral at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¿No hay agua?"

        show yotsuba c2_neutral at pj_calla(0.72)
        show raiha preocupada at pj_habla(0.25)
        with disolucion_lenta

        raiha "¡Sí hay! ¡Pero no ahí! Es que el refrigerador está... durmiendo."

        show raiha preocupada at pj_calla(0.25)
        show yotsuba c2_neutral at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¿Durmiendo?"

        show yotsuba c2_neutral at pj_calla(0.72)
        show raiha preocupada at pj_habla(0.25)
        with disolucion_lenta

        raiha "Es muy viejo. Si lo despiertas, hace ruido toda la noche."

        play sound audio.sfx_refrigerador volume 0.8
        narrador "Yotsuba miró el refrigerador. El refrigerador hizo un ruido."

        show raiha preocupada at pj_calla(0.25)
        show yotsuba c2_neutral at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "Ay. Perdón, señor refrigerador."

        narrador "Lo dijo susurrando. Aguantó así casi un minuto. Para ella, un récord."

        narrador "Le di agua de la llave. Se la bebió sin hacer ruido."

    elif escondite_cap2 == "mesa":

        play sound audio.sfx_mochila_suelo volume 1.0
        narrador "Yotsuba se sentó a la mesa y estiró las piernas por debajo. Sonó un golpe seco."

        show raiha preocupada at pj_calla(0.25)
        show yotsuba c2_neutral at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¡Ay! Choqué con algo."

        show yotsuba c2_neutral at pj_calla(0.72)
        show raiha preocupada at pj_habla(0.25)
        with disolucion_lenta

        raiha "¡Es mi pie!"

        narrador "Raiha estaba al otro lado de la sala."

        show raiha preocupada at pj_calla(0.25)
        show yotsuba c2_neutral at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¿Tan lejos?"

        show yotsuba c2_neutral at pj_calla(0.72)
        show raiha preocupada at pj_habla(0.25)
        with disolucion_lenta

        raiha "¡Me lo dejé ahí!"

        narrador "Durante un buen rato, nadie habló."

        mc "Es una caja con herramientas de mi padre."

        show raiha preocupada at pj_calla(0.25)
        show yotsuba c2_sonriendo at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¡Ah! ¿Y tienen frío? ¡Llevan puesta tu chaqueta!"

        narrador "Raiha empujó la manga con el pie, el de verdad, hasta que dejó de verse."

    elif escondite_cap2 == "nada":

        narrador "Yotsuba miró la mesa. En la mesa había cinco cajas en fila."

        show raiha hablando at pj_calla(0.25)
        show yotsuba c2_neutral at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¿Y eso?"

        show yotsuba c2_neutral at pj_calla(0.72)
        with disolucion_lenta

        narrador "Raiha me miró. Yo miré a Raiha. Ninguno de los dos tenía una excusa preparada."

        mc "Es... trabajo de mi padre."

        narrador "Me puse delante de las dos cajas que ya tenían nombre."

        narrador "Yotsuba se agachó a leer el papel."

        show yotsuba c2_neutral at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "«¡Vivan los novios!» ¿¡Son cinco bodas!?"

        show yotsuba c2_neutral at pj_calla(0.72)
        show raiha preocupada at pj_habla(0.25)
        with disolucion_lenta

        raiha "¡Sí! ¡Cinco! ¡El mismo día!"

        show raiha preocupada at pj_calla(0.25)
        show yotsuba c2_sonriendo at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¿¡A la vez!? ¿¡Y quiénes se casan!?"

        show yotsuba c2_sonriendo at pj_calla(0.72)
        show raiha preocupada at pj_habla(0.25)
        with disolucion_lenta

        raiha "¡Cinco hermanas!"

        mc "Raiha."

        show raiha preocupada at pj_calla(0.25)
        show yotsuba c2_sonriendo at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¿¡Como nosotras!? ¿¡Y con quién!?"

        narrador "Raiha abrió la boca. Me miró a mí. Por suerte, la volvió a cerrar."

        play sound audio.sfx_llavero volume 0.8
        narrador "Yotsuba levantó una de las cajas y la sacudió junto a la oreja. Tintineó."

        yotsuba "Esta suena a que van a ser muy felices."

    else:

        show yotsuba c2_sonriendo at pj_calla(0.72)
        show raiha preocupada at pj_habla(0.25)
        with disolucion_lenta

        raiha "¡En ese cojín no! ¡Ese es...!"

        narrador "Tarde. Yotsuba ya se había sentado."

        show raiha preocupada at pj_calla(0.25)
        show yotsuba c2_sonriendo at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¡Uy! ¡Qué alto! ¡Desde aquí se ve todo!"

        play sound audio.sfx_crujido volume 1.0
        narrador "Rebotó una vez, para probarlo. Algo hizo «crac»."

        show yotsuba c2_neutral at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¿Qué fue eso?"

        mc "Mi rodilla."

        yotsuba "¿Tu rodilla? ¡Eso es grave! ¡Levántate, que te enseño a estirar!"

        show yotsuba c2_neutral at pj_calla(0.72)
        with disolucion_lenta

        narrador "Me tuvo un minuto entero parado en un solo pie, estirándome la otra pierna."

        mc_pensamiento "Me dejé. Por lo menos ya no estaba sentada encima de los regalos."

    ## --- La invitación -----------------------------------------------------------------

    if escondite_cap2 == "refrigerador":

        narrador "Después dejó el vaso, volvió a la sala y se puso muy seria."

        scene bg_sala

    else:

        narrador "Después se sacudió el overol y se puso muy seria."

    show raiha preocupada at pj_calla(0.25)
    show yotsuba c2_neutral at pj_habla(0.72)
    with disolucion_lenta

    yotsuba "Bueno. Vengo por un asunto oficial."

    ## --- CG · la invitación (el mismo para las tres ramas) -----------------------

    scene cg_vispera_invitacion
    with obturador

    narrador "Se arrodilló delante de Raiha y sacó un sobre verde del bolsillo. Se lo dio muy formal."

    play sound audio.sfx_hoja volume 1.0

    raiha "¿Es para mí?"

    yotsuba "Dice tu nombre."

    narrador "Era verdad. Al lado había dibujado algo gris, alargado y con ojos."

    raiha "¿Es una berenjena?"

    yotsuba "¡Es el tiburón ballena!"

    raiha "¡Ah! ¡Claro! ¡Eso dije!"

    narrador "Raiha abrió el sobre despacio, para no romperlo, y leyó en voz alta."

    raiha "«Para Raiha. Invitada especial. Mañana es nuestro cumpleaños. Hay hamburguesas.»"

    yotsuba "Lo de las hamburguesas lo pidió Itsuki."

    raiha "...¿Invitada especial?"

    yotsuba "Te lo dije en la puerta del acuario. ¿Te acuerdas?"

    raiha "Pensé que era de esas cosas que los mayores dicen por decir."

    yotsuba "No, era en serio. Lo anoté ese mismo día."

    narrador "Raiha volvió a leer la tarjeta. Después la guardó en el sobre y el sobre, debajo del brazo."

    mc_pensamiento "No preguntó cuánto costaba. Es lo primero que pregunta siempre."

    scene bg_sala
    show yotsuba c2_neutral at pj_calla(0.72)
    show raiha emocionada at pj_habla(0.25)
    with dissolve

    raiha "¿Y tengo que llevar algo?"

    show raiha emocionada at pj_calla(0.25)
    show yotsuba c2_sonriendo at pj_habla(0.72)
    with disolucion_lenta

    yotsuba "¡Nada! ¡Solo ven tú!"

    if escondite_cap2 == "refrigerador":

        narrador "Raiha me miró. Después miró el refrigerador. Le puse una mano en el hombro, por si acaso."

    elif escondite_cap2 == "mesa":

        narrador "Raiha me miró. Después miró debajo de la mesa. Le puse una mano en el hombro, por si acaso."

    elif escondite_cap2 == "nada":

        narrador "Raiha me miró. Después miró las cinco cajas. Le puse una mano en el hombro, por si acaso."

    else:

        narrador "Raiha me miró. Después miró los cojines. Le puse una mano en el hombro, por si acaso."

    show yotsuba c2_sonriendo at pj_calla(0.72)
    show raiha preocupada at pj_habla(0.25)
    with disolucion_lenta

    raiha "¡No vamos a llevar nada! ¡Ningún regalo! ¡Ni cinco!"

    narrador "Hubo un silencio."

    show raiha preocupada at pj_calla(0.25)
    show yotsuba c2_sonriendo at pj_habla(0.72)
    with disolucion_lenta

    yotsuba "...¡Perfecto!"

    show yotsuba c2_sonriendo at pj_calla(0.72)
    show raiha hablando at pj_habla(0.25)
    with disolucion_lenta

    raiha "¿Y mi hermano? ¿Él no tiene sobre?"

    show raiha hablando at pj_calla(0.25)
    show yotsuba c2_sonriendo at pj_habla(0.72)
    with disolucion_lenta

    yotsuba "¡A él lo invité hace un mes! ¡Le di la lista y todo!"

    mc "Me dijiste que no fuera con las manos vacías."

    yotsuba "¡Eso es una invitación! La más clara que he hecho."

    ## --- El llavero ---------------------------------------------------------------------

    narrador "Cuando se puso de pie, algo le sonó en el overol: el llavero de Raiha."

    show yotsuba c2_sonriendo at pj_calla(0.72)
    show raiha hablando at pj_habla(0.25)
    with disolucion_lenta

    raiha "¡Todavía lo tienes!"

    show raiha hablando at pj_calla(0.25)
    show yotsuba c2_neutral at pj_habla(0.72)
    with disolucion_lenta

    yotsuba "Quedamos en que te lo devolvía cuando supiera qué quiero."

    show yotsuba c2_neutral at pj_calla(0.72)
    show raiha hablando at pj_habla(0.25)
    with disolucion_lenta

    raiha "¿Y ya sabes?"

    if yotsuba_visitada_cap2 and yotsuba_rama_cap2 == "calida":

        show raiha hablando at pj_calla(0.25)
        show yotsuba c2_sonrojada at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "Una cosa sí. ...Pero esa no te la puedo contar."

        show yotsuba c2_sonrojada at pj_calla(0.72)
        show raiha hablando at pj_habla(0.25)
        with disolucion_lenta

        raiha "¿Por qué no?"

        show raiha hablando at pj_calla(0.25)
        show yotsuba c2_sonrojada at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "Porque está tu hermano delante."

        narrador "Raiha me miró a mí. Yo miré la lámpara. Era una lámpara muy interesante."

        show yotsuba c2_sonrojada at pj_calla(0.72)
        show raiha hablando at pj_habla(0.25)
        with disolucion_lenta

        raiha "¿Entonces me lo devuelves?"

        show raiha hablando at pj_calla(0.25)
        show yotsuba c2_sonriendo at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¡Todavía no! Una cosa sola no es una lista."

    elif yotsuba_visitada_cap2 and yotsuba_rama_cap2 == "tibia":

        show raiha hablando at pj_calla(0.25)
        show yotsuba c2_neutral at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "Casi. El otro día estuve muy cerca."

        show yotsuba c2_neutral at pj_calla(0.72)
        show raiha hablando at pj_habla(0.25)
        with disolucion_lenta

        raiha "¿Y qué pasó?"

        show raiha hablando at pj_calla(0.25)
        show yotsuba c2_sonriendo at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¡Que tuve que irme corriendo! Pero lo estoy pensando, ¿eh?"

        mc_pensamiento "Ese día me quedé cuidándole el algodón de azúcar. Ninguno de los dos lo mencionó."

    else:

        show raiha hablando at pj_calla(0.25)
        show yotsuba c2_sonriendo at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¡Lo estoy pensando! ¡Mucho! Es que es una pregunta muy difícil."

        show yotsuba c2_sonriendo at pj_calla(0.72)
        show raiha hablando at pj_habla(0.25)
        with disolucion_lenta

        raiha "No es difícil. Yo quiero un perro, un horno nuevo y que papá deje de roncar."

        show raiha hablando at pj_calla(0.25)
        show yotsuba c2_neutral at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "...Qué fácil te sale."

    show yotsuba c2_neutral at pj_calla(0.72)
    show raiha hablando at pj_habla(0.25)
    with disolucion_lenta

    raiha "Pues no me lo devuelvas todavía. Te queda bien."

    if escondite_cap2 == "refrigerador":

        narrador "Sin querer, miré el refrigerador. Me acordé de la bolsita grapada."

    elif escondite_cap2 == "mesa":

        narrador "Sin querer, miré debajo de la mesa. Me acordé de la bolsita grapada."

    elif escondite_cap2 == "nada":

        narrador "Sin querer, miré la caja que tintineaba. Me acordé de la bolsita grapada."

    else:

        narrador "Sin querer, miré los cojines. Me acordé de la bolsita grapada."

    mc_pensamiento "Me dieron ganas de dársela ya. Raiha me vio la cara y me pisó el pie."

    ## --- El trozo de papel ---------------------------------------------------------------

    show raiha hablando at pj_calla(0.25)
    show yotsuba c2_sonriendo at pj_habla(0.72)
    with disolucion_lenta

    yotsuba "¡Bueno, me voy! ¡Todavía tengo que inflar siete globos!"

    narrador "Pasó por mi lado, se paró y me miró la espalda."

    show yotsuba c2_neutral at pj_habla(0.72)
    with disolucion_lenta

    yotsuba "Tienes algo ahí."

    play sound audio.sfx_cinta volume 0.8
    narrador "Me despegó un trozo de cinta. En la cinta venía pegado un pedazo de papel blanco."

    narrador "Con una campanita. Y tres palabras."

    yotsuba "«...ivan los novios»."

    play music cotidiano fadeout 1.0 fadein 1.0 volume 0.6

    narrador "Nadie respiró."

    if escondite_cap2 == "nada" and marca_beat("yotsuba") == "calida":

        show yotsuba c2_sonrojada at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¿Y... y esta de quién es? ¿De cuál de las cinco?"

        mc "De ninguna. Sobró."

        yotsuba "Entonces nadie la va a extrañar."

        show yotsuba c2_sonrojada at pj_calla(0.72)
        with disolucion_lenta

        narrador "La dobló por la mitad, muy despacio, y se la guardó en el bolsillo del overol."

        mc_pensamiento "Iba a pedírsela. Pero era un pedacito de boda, y me gustó que lo guardara ella."

    elif escondite_cap2 == "nada" and marca_beat("yotsuba") != "fria":

        show yotsuba c2_sonriendo at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¡Se te cayó un trozo de boda!"

        mc "Se le habrá caído a mi padre."

        yotsuba "¡Pues llévalo tú, que te queda bien!"

        narrador "Me pegó la campanita otra vez en la espalda, en el mismo sitio, y le dio una palmadita."

    elif marca_beat("yotsuba") == "calida":

        show yotsuba c2_sonrojada at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¿Q-quién se casa?"

        mc "Nadie."

        show yotsuba c2_sonrojada at pj_calla(0.72)
        show raiha hablando at pj_habla(0.25)
        with disolucion_lenta

        raiha "¡Todavía nadie!"

        mc "Raiha."

        narrador "Yotsuba miró el papel. Me miró a mí. Se puso roja desde el cuello hasta el lazo."

        show raiha hablando at pj_calla(0.25)
        show yotsuba c2_sonrojada at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "Ah. Qué... qué campanita tan bonita."

        show yotsuba c2_sonrojada at pj_calla(0.72)
        with disolucion_lenta

        narrador "La dobló por la mitad, muy despacio, y se la guardó en el bolsillo del overol."

        mc_pensamiento "Iba a pedírsela. Pero era un pedacito de boda, y me gustó que lo guardara ella."

    elif marca_beat("yotsuba") == "fria":

        show raiha hablando at pj_calla(0.25)
        show yotsuba c2_sonriendo at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¡Felicidades a los novios, tutor!"

        mc "No es... Es un papel que le sobró a mi padre."

        yotsuba "¡Pues felicidades a tu padre!"

        show yotsuba c2_sonriendo at pj_calla(0.72)
        show raiha preocupada at pj_habla(0.25)
        with disolucion_lenta

        raiha "¿Papá se casa?"

        mc "No se casa nadie."

        narrador "Yotsuba me devolvió el trozo de papel con una pequeña reverencia."

    else:

        show raiha preocupada at pj_calla(0.25)
        show yotsuba c2_neutral at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¿Quién se casa?"

        mc "Nadie."

        show yotsuba c2_neutral at pj_calla(0.72)
        show raiha hablando at pj_habla(0.25)
        with disolucion_lenta

        raiha "¡El refrigerador!"

        narrador "La miramos los dos."

        show raiha preocupada at pj_habla(0.25)
        with disolucion_lenta

        raiha "...Es lo primero que se me ocurrió."

        show raiha preocupada at pj_calla(0.25)
        show yotsuba c2_sonriendo at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¡Pues que sea muy feliz!"

        narrador "Me pegó la campanita otra vez en la espalda, en el mismo sitio, y le dio una palmadita."

    ## --- La despedida: Falta 1 -------------------------------------------------------------

    if yotsuba_beat_cap2 == "calida":

        narrador "En la puerta se dio la vuelta. Me señaló con las dos manos y esperó."

        mc "¿Qué?"

        show raiha preocupada at pj_calla(0.25)
        show yotsuba c2_sonriendo at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "El número. Hoy todavía no lo has dicho."

        mc "Falta 1."

        show yotsuba c2_sonrojada at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "...Suena mejor cuando lo dice otro."

    elif yotsuba_beat_cap2 == "tibia":

        show raiha preocupada at pj_calla(0.25)
        show yotsuba c2_neutral at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¡Ah! ¡El número de hoy te toca a ti!"

        mc "Falta 1."

        show yotsuba c2_sonriendo at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¡Perfecto! Y mañana no le toca a nadie. ¡Mañana es el día!"

    else:

        show raiha preocupada at pj_calla(0.25)
        show yotsuba c2_saludando at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¡Falta 1! ¡Que nadie se duerma tarde!"

        show yotsuba c2_saludando at pj_calla(0.72)
        show raiha hablando at pj_habla(0.25)
        with disolucion_lenta

        raiha "¡Falta 1!"

        mc_pensamiento "Ya eran dos contando en voz alta. Y una de las dos vivía en mi casa."

    if escondite_cap2 == "refrigerador":

        show raiha hablando at pj_calla(0.25)
        show yotsuba c2_sonriendo at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "Buenas noches, Raiha. ...Buenas noches, señor refrigerador."

    elif escondite_cap2 == "nada":

        show raiha hablando at pj_calla(0.25)
        show yotsuba c2_saludando at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¡Buenas noches, Raiha! ¡Y felicidades a las cinco hermanas!"

    else:

        show raiha hablando at pj_calla(0.25)
        show yotsuba c2_saludando at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¡Buenas noches, Raiha! ¡Mañana te guardo sitio a mi lado!"

    play sound audio.sfx_puerta_cierra volume 1.0

    hide yotsuba
    show raiha preocupada at pj_calla(0.25)
    with dissolve

    narrador "Se fue corriendo calle abajo. Raiha esperó a dejar de oírla y se sentó en el suelo."

    show raiha preocupada at pj_habla(0.25)
    with disolucion_lenta

    raiha "¿Crees que se dio cuenta de algo?"

    show raiha preocupada at pj_calla(0.25)
    with disolucion_lenta

    narrador "Tenía cinta en el pelo, cinta en el codo y una campanita pegada en el calcetín."

    mc "De nada."

    mc_pensamiento "Yotsuba nota quién durmió mal con solo mirarle la cara. Claro que se dio cuenta."

    mc_pensamiento "Por eso se fue corriendo: para que no se le notara a ella."

    jump cap2_vispera_m4


################################################################################
##  MOV. 4 · LOS TRES QUE FALTAN
################################################################################

## El «cerrar la libreta» del Cap. 1: con dos cajas ya resueltas, el jugador puede ir
## rápido. True: los tres collages que quedan no salen; los diálogos sí. [NUEVA]
default vispera_rapida = False

label cap2_vispera_m4:

    $ sala_hora = "9:35"

    show raiha preocupada at pj_calla(0.5)
    with dissolve

    play music cena fadeout 1.5 fadein 1.5

    ## --- Las cajas vuelven a la mesa (según el escondite) -------------------------------

    if escondite_cap2 == "refrigerador":

        scene bg_comedor
        show raiha preocupada at pj_calla(0.5)
        with dissolve

        narrador "Sacamos las cajas del refrigerador. Estaban heladas. El nabo no se salvó."

        show raiha preocupada at pj_habla(0.5)
        with disolucion_lenta

        raiha "La que iba en el cajón huele a nabo."

        mc "Se le quita antes de mañana."

        raiha "¿Y si no?"

        mc "Entonces es un regalo con nabo."

        scene bg_sala
        show raiha preocupada at pj_habla(0.5)
        with dissolve

    elif escondite_cap2 == "mesa":

        narrador "Recogimos las cajas de debajo de la mesa. Una tenía la marca de un pie."

        show raiha preocupada at pj_habla(0.5)
        with disolucion_lenta

        raiha "¡La pisó!"

        mc "La pateó."

        show raiha regano at pj_habla(0.5)
        with disolucion_lenta

        raiha "¡Eso es peor!"

        mc "Tranquila. Casi parece parte del dibujo."

    elif escondite_cap2 == "nada":

        narrador "Volvimos a sentarnos delante de las cajas. Una había quedado torcida."

        mc "¿Cinco hermanas, Raiha?"

        show raiha regano at pj_habla(0.5)
        with disolucion_lenta

        raiha "¡No se me ocurrió otra cosa! ¡Acabo de envolver cinco regalos para cinco hermanas!"

        mc "Pudiste decir cuatro."

        show raiha preocupada at pj_habla(0.5)
        with disolucion_lenta

        raiha "...No lo pensé."

    else:

        narrador "Levantamos los cojines. Cuatro cajas estaban perfectas. La otra tenía una esquina aplastada."

        show raiha preocupada at pj_habla(0.5)
        with disolucion_lenta

        raiha "¡Se sentó justo encima!"

        narrador "Raiha intentó enderezarla con los dedos. Se hundió la esquina de al lado."

        mc "Déjala así. Que parezca a propósito."

    show raiha preocupada at pj_calla(0.5)
    with disolucion_lenta

    narrador "Apartamos las de Nino e Ichika, que ya tenían nombre. Eran más de las 9:30."

    menu:

        mc_pensamiento "Quedaban tres cajas. Y mañana había que madrugar."

        "Con calma, acordándome de cada una.":

            $ vispera_rapida = False

            narrador "Me volví a sentar. Raiha se puso enfrente, con el lápiz detrás de la oreja."

            show raiha hablando at pj_habla(0.5)
            with disolucion_lenta

            raiha "¡La siguiente!"

        "Rápido, que Raiha tiene sueño.":

            $ vispera_rapida = True

            show raiha regano at pj_habla(0.5)
            with disolucion_lenta

            raiha "¡No tengo sueño!"

            narrador "Bostezó a mitad de la frase."

            show raiha hablando at pj_habla(0.5)
            with disolucion_lenta

            raiha "...Bueno. Pero sin equivocarte."

    ## --- Itsuki: la que suena a hueco -----------------------------------------------------

    play music descubrimiento fadeout 1.5 fadein 1.5 volume 0.6
    play sound audio.sfx_toque_puerta volume 0.6
    narrador "Le di unos golpecitos a la tercera caja con los nudillos. Sonó a hueco."

    mc "Una caja dentro de otra caja. Itsuki."

    show raiha hablando at pj_habla(0.5)
    with disolucion_lenta

    raiha "¡La del almuerzo! ¡Le va a encantar!"

    narrador "Se quedó pensando. La sonrisa se le fue borrando."

    show raiha preocupada at pj_habla(0.5)
    with disolucion_lenta

    raiha "...Pero está vacía."

    mc "Es una caja, Raiha. Las venden vacías."

    raiha "No puedes darle a Itsuki una caja de comida sin comida. Es cruel."

    mc_pensamiento "Me imaginé la escena. Itsuki levantando la tapa. Itsuki mirando el fondo."

    mc "Tienes razón. Es cruel."

    show raiha hablando at pj_habla(0.5)
    with disolucion_lenta

    raiha "¡Yo la lleno! ¡Me levanto a las cinco! ¡Ya dejé el arroz en remojo!"

    mc "Está envuelta."

    narrador "Raiha miró la caja, el tubo vacío y el último trozo de cinta, el que llevaba en el codo."

    show raiha preocupada at pj_habla(0.5)
    with disolucion_lenta

    raiha "...Entonces le llevo la comida en mi caja, y ella la pasa a la suya."

    mc "Itsuki no va a esperar tanto."

    show raiha hablando at pj_habla(0.5)
    with disolucion_lenta

    raiha "¡Pues que se la coma en la mía! ¡Y en la suya, que repita!"

    call vispera_collage_itsuki from _call_vispera_collage_itsuki

    scene bg_sala
    show raiha hablando at pj_habla(0.5)
    with dissolve

    narrador "Raiha escribió «Itsuki». Al lado dibujó una bolita de arroz, para que no hubiera dudas."

    ## --- Miku: la que se desliza ------------------------------------------------------------

    narrador "Incliné la cuarta. Algo se deslizó por dentro, muy despacio, y chocó con el borde."

    raiha "¿Otra piedra?"

    mc "Cristal. Es la lupa de Miku."

    show raiha preocupada at pj_habla(0.5)
    with disolucion_lenta

    raiha "¿Miku ve mal?"

    mc "Ve perfectamente. Pero lee con la nariz pegada a las cosas."

    show raiha hablando at pj_habla(0.5)
    with disolucion_lenta

    raiha "Yo hice eso en el acuario."

    mc "Con un tiburón de doce metros."

    raiha "¡Quería verle las pecas!"

    mc "Pues Miku igual. El libro que pidió trae cientos de estandartes. Así de pequeños."

    raiha "¿Y le vas a decir para qué es?"

    mc "Se va a dar cuenta ella."

    raiha "¿Y si no?"

    mc "Entonces me va a explicar quién inventó la lupa."

    mc_pensamiento "Cualquiera de las dos me parecía bien."

    call vispera_collage_miku from _call_vispera_collage_miku

    scene bg_sala
    show raiha hablando at pj_habla(0.5)
    with dissolve

    narrador "Raiha escribió «Miku» tan pequeño que iba a hacer falta la lupa para leerlo."

    ## --- Yotsuba: la última -------------------------------------------------------------------

    raiha "¡Y queda la de la bolsita!"

    show raiha hablando at pj_calla(0.5)
    with disolucion_lenta

    if escondite_cap2 == "refrigerador":

        narrador "Era la que olía a nabo."

        mc_pensamiento "De cinco cajas, justo la de Yotsuba terminó oliendo a nabo."

    elif escondite_cap2 == "mesa":

        narrador "Era la que tenía la marca del pie."

        mc_pensamiento "De cinco cajas, Yotsuba le dio la patada justo a la suya."

    elif escondite_cap2 == "nada":

        narrador "Era la que había quedado torcida."

        mc_pensamiento "De cinco cajas, Yotsuba levantó justo la suya."

    else:

        narrador "Era la de la esquina aplastada."

        mc_pensamiento "De cinco cajas, Yotsuba se sentó justo encima de la suya."

    mc "Yotsuba."

    show raiha hablando at pj_habla(0.5)
    with disolucion_lenta

    raiha "¡Eso no vale! ¡Es la única que queda! ¿Qué es?"

    mc "Mañana lo ves."

    play sound audio.sfx_llavero volume 0.8
    narrador "Se la puso en la oreja y la sacudió. Tintineó."

    raiha "¿Una campana? ¿Una llave? ¿¡Le compraste una casa!?"

    mc "Con mi sueldo me alcanza para el timbre."

    narrador "Fui a guardar los recibos. Se me cayó un papel azul y Raiha lo recogió antes que yo."

    ## --- CG · la entrada del acuario --------------------------------------------------------------

    play music acuario fadeout 1.5 fadein 1.5
    scene cg_vispera_entrada
    with obturador

    narrador "Era una entrada. Tenía un pez dibujado. Raiha la leyó dos veces."

    raiha "«Acuario. Un adulto.»"

    narrador "Levantó la vista muy despacio."

    raiha "¿Fuiste al acuario sin mí?"

    mc "Solo fui a la tienda."

    raiha "¿¡Pagaste la entrada para ir a la TIENDA!?"

    mc "La tienda está dentro."

    raiha "¿¡Y no miraste los peces!?"

    mc "Miré uno. Me quedaba de camino."

    raiha "¿Cuál?"

    mc "El tiburón ballena. Le di saludos de tu parte."

    narrador "Se le pasó la mitad del enojo. La otra mitad se la guardó para otro día."

    raiha "¿Y qué había en la tienda que no podía esperar?"

    mc "Lo que hay en esa caja."

    narrador "Raiha miró el pez de la entrada. Miró la caja. La sacudió otra vez, más despacio."

    raiha "...El llavero."

    raiha "¡Pero si era el último! ¡Por eso me lo dio a mí!"

    mc "Llamé cada semana hasta que trajeron más."

    raiha "Ella dijo que le daba igual."

    mc "¿Y tú le creíste?"

    raiha "Claro que no. La vi pagarlo."

    mc "Yo tampoco."

    narrador "Raiha dejó de sacudir la caja. La abrazó, con mucho cuidado."

    raiha "Entonces mañana ya puede devolverme el mío. ¡Y así las dos tenemos uno!"

    scene bg_sala
    show raiha hablando at pj_calla(0.5)
    with fade

    narrador "Ya sonreía otra vez. Se le había olvidado que estaba enojada conmigo."

    call vispera_collage_yotsuba from _call_vispera_collage_yotsuba

    ## --- mc_motivo: por qué gasta su sueldo --------------------------------------------------------

    play music hogar fadeout 1.5 fadein 1.5 volume 0.6

    scene bg_sala
    show raiha hablando at pj_calla(0.5)
    with dissolve

    narrador "Raiha escribió «Yotsuba» en la última campanita y volvió a poner las cinco cajas en fila."

    narrador "Mismo papel, mismo tamaño. Ya no se me parecían en nada."

    narrador "Después alisó la entrada con los dedos y le dio la vuelta para ver el precio."

    show raiha preocupada at pj_habla(0.5)
    with disolucion_lenta

    raiha "Hermanito. Esto costó más que el llavero."

    mc "El doble."

    raiha "Tú te coses los calcetines."

    mc "Y me quedan muy bien."

    raiha "Y apagas la luz del pasillo cuando yo todavía estoy en el pasillo."

    mc "Porque ya te sabes el camino."

    raiha "¿Y por qué te gastas el sueldo en ellas?"

    narrador "No era un regaño. Quería saberlo de verdad."

    mc "Primero pagué lo del banco. Esto salió de lo que sobró."

    show raiha hablando at pj_habla(0.5)
    with disolucion_lenta

    raiha "Eso es de dónde salió. Yo te pregunté por qué."

    if mc_motivo == "raiha":

        mc "¿Sabes por qué acepté este trabajo?"

        raiha "Porque papá ya había dicho que sí."

        mc "Aparte de eso. Lo acepté por ti."

        show raiha preocupada at pj_habla(0.5)
        with disolucion_lenta

        raiha "¿Por mí?"

        mc "Hacías las cuentas de la casa en tu cuaderno del colegio. Quería que dejaras de hacerlas."

        narrador "Nunca se lo había contado. Raiha se quedó callada, mirando la entrada."

        raiha "¿Y los regalos también son por mí?"

        mc "No. Los regalos son por ellas."

        narrador "Asintió muy seria. Me preparé para un abrazo."

        show raiha hablando at pj_habla(0.5)
        with disolucion_lenta

        raiha "Entonces a mí me debes uno."

        mc "...Supongo que sí."

        raiha "Quiero un perro."

    elif mc_motivo == "no_rendirse":

        mc "Porque no sé dejar un problema a medias. Y este tenía cinco partes."

        show raiha hablando at pj_habla(0.5)
        with disolucion_lenta

        raiha "¿Qué problema?"

        mc "Qué regalarles. Me llevó tres noches."

        show raiha preocupada at pj_habla(0.5)
        with disolucion_lenta

        raiha "Hermanito... ¿hiciste una tabla?"

        mc "Con columnas. Precio, peso y utilidad."

        raiha "¿Y qué salió?"

        mc "Un paraguas."

        raiha "¿Para quién?"

        show raiha preocupada at pj_calla(0.5)
        with disolucion_lenta

        mc "Para las cinco."

        narrador "Raiha se tapó la cara con las dos manos."

        mc "La rompí. Ya sabía lo que quería cada una. Lo sabía desde antes de hacer la tabla."

        show raiha hablando at pj_habla(0.5)
        with disolucion_lenta

        raiha "O sea que perdiste tres noches."

        mc "Pero las columnas me quedaron muy rectas."

    else:

        mc "Acepté este trabajo por el dinero. Eso ya lo sabes."

        show raiha hablando at pj_habla(0.5)
        with disolucion_lenta

        raiha "Se te notaba en la cara."

        mc "Aquí el dinero siempre se va en lo que falta. El banco, la luz, tus zapatos."

        mc "Este mes sobró un poco. Y por una vez no me puse a buscar qué más faltaba."

        raiha "¿Y qué hiciste?"

        mc "Me acordé de que Nino no tenía con qué cortar el pan."

        raiha "...Eso también es algo que falta."

        mc "Sí. Pero esto lo pagué con ganas."

    show raiha hablando at pj_habla(0.5)
    with disolucion_lenta

    raiha "Papá dice que uno solo gasta dinero en la gente que quiere volver a ver."

    mc "¿Papá dice eso?"

    raiha "Lo digo yo. Pero si lo dice papá, suena mejor."

    show raiha hablando at pj_calla(0.5)
    with disolucion_lenta

    mc_pensamiento "Sonaba bien de las dos maneras."

    play sound audio.sfx_manija volume 1.0

    narrador "Al fondo se abrió una puerta. Mi padre llevaba toda la tarde encerrado con un trabajo."

    narrador "Dio dos pasos, bostezó y vio la mesa. Los cinco paquetes. Las campanitas."

    mc_pensamiento "Dejó el bostezo a la mitad."

    jump cap2_vispera_m5


################################################################################
##  MOV. 5 · CIERRE
################################################################################

label cap2_vispera_m5:

    $ sala_hora = "9:55"

    scene bg_sala
    show raiha hablando at pj_calla(0.25)
    show isanari neutral at pj_calla(0.73)
    with dissolve

    play music cotidiano fadeout 1.5 fadein 1.5 volume 0.6

    narrador "Mi padre se subió las gafas de sol a la frente para leer mejor. Eran casi las 10."

    narrador "Leyó la primera caja. Leyó la segunda. Al final leyó las cinco. Eran todas iguales."

    show isanari neutral at pj_habla(0.73)
    with disolucion_lenta

    isanari "«¡Vivan los novios!»"

    mc "Papá."

    isanari "«¡Vivan los novios!»"

    mc "Era el único papel que había."

    show isanari sonriendo at pj_habla(0.73)
    with disolucion_lenta

    isanari "Cinco cajas. Cinco nombres. Un solo hijo."

    mc "Son regalos de cumpleaños."

    isanari "He fotografiado más de 200 bodas y nunca vi a un novio ahorrar tanto en papel."

    show isanari sonriendo at pj_calla(0.73)
    show raiha regano at pj_habla(0.25)
    with disolucion_lenta

    raiha "¡El papel lo elegí yo!"

    show raiha regano at pj_calla(0.25)
    show isanari sonriendo at pj_habla(0.73)
    with disolucion_lenta

    isanari "Y elegiste muy bien. ¿Cuál es la novia?"

    show isanari sonriendo at pj_calla(0.73)
    show raiha hablando at pj_habla(0.25)
    with disolucion_lenta

    raiha "¡Todavía no sabe!"

    mc "Raiha."

    show raiha hablando at pj_calla(0.25)
    show isanari sonriendo at pj_habla(0.73)
    with disolucion_lenta

    isanari "Entonces por esto salías tanto."

    mc "¿Salía tanto?"

    if contar_ramas_cap("calida", 2) > 0:

        show isanari neutral at pj_habla(0.73)
        with disolucion_lenta

        narrador "Se puso a contar con los dedos."

        if ichika_visitada_cap2 and ichika_rama_cap2 == "calida":

            isanari "La lámpara encendida hasta las dos de la mañana."

        if nino_visitada_cap2 and nino_rama_cap2 == "calida":

            isanari "Una tarde volviste con el cuello de la camisa perfecto. Y tú no sabes doblártelo."

        if miku_visitada_cap2 and miku_rama_cap2 == "calida":

            isanari "Los tambores. Ahora estudias con tambores."

        if yotsuba_visitada_cap2 and yotsuba_rama_cap2 == "calida":

            isanari "Los cuatro días que lavaste los platos con una sola mano."

        if itsuki_visitada_cap2 and itsuki_rama_cap2 == "calida":

            isanari "La cara que pones cuando huele a salsa."

        show isanari neutral at pj_calla(0.73)
        show raiha hablando at pj_habla(0.25)
        with disolucion_lenta

        raiha "¡Eso también lo noté yo!"

        mc "Eran clases."

        show raiha hablando at pj_calla(0.25)
        show isanari sonriendo at pj_habla(0.73)
        with disolucion_lenta

        isanari "Claro. ¿Y de qué materia?"

        narrador "Abrí la boca para contestar. No se me ocurrió nada. Y me sé todas las materias."

    else:

        show raiha hablando at pj_calla(0.25)
        show isanari neutral at pj_habla(0.73)
        with disolucion_lenta

        isanari "Sales con la camisa buena. Vuelves tarde. Y el otro día te reíste solo lavando los platos."

        show isanari neutral at pj_calla(0.73)
        show raiha hablando at pj_habla(0.25)
        with disolucion_lenta

        raiha "¡Yo también lo vi!"

        mc "Me acordé de un chiste."

        show raiha hablando at pj_calla(0.25)
        show isanari sonriendo at pj_habla(0.73)
        with disolucion_lenta

        isanari "Tú no te sabes ningún chiste."

        narrador "Era verdad. No supe qué contestarle."

    ## --- El trabajo de mañana (Maruo lo contrató; él no lo sabe) --------------------------------

    mc "¿Y tú? Llevas toda la tarde encerrado."

    show raiha hablando at pj_calla(0.25)
    show isanari neutral at pj_habla(0.73)
    with disolucion_lenta

    isanari "Limpiando la cámara. Mañana tengo un trabajo."

    mc "Mañana es festivo."

    isanari "Por eso pagan bien."

    show isanari neutral at pj_calla(0.73)
    show raiha hablando at pj_habla(0.25)
    with disolucion_lenta

    raiha "¿Es una boda?"

    show raiha hablando at pj_calla(0.25)
    show isanari sonriendo at pj_habla(0.73)
    with disolucion_lenta

    isanari "Una familia. Muy numerosa. El cliente me debe un favor desde el instituto."

    mc_pensamiento "A mi padre le debe favores medio instituto. No le di más vueltas."

    isanari "¿Y ustedes a qué hora salen?"

    show isanari sonriendo at pj_calla(0.73)
    show raiha hablando at pj_habla(0.25)
    with disolucion_lenta

    raiha "¡Yo me levanto a las cinco!"

    show raiha hablando at pj_calla(0.25)
    show isanari neutral at pj_habla(0.73)
    with disolucion_lenta

    isanari "Qué horror. A esa hora yo todavía estoy roncando."

    show isanari neutral at pj_calla(0.73)
    show raiha hablando at pj_habla(0.25)
    with disolucion_lenta

    raiha "Ya lo sabemos. Se oye en toda la casa."

    if yotsuba_beat_cap2 == "calida" and ichika_beat_cap2 == "calida" and miku_beat_cap2 == "calida":

        ## Siembra de la foto de la madre (premio de 3 de 3, G13). Solo con los tres beats cálidos.

        show isanari neutral at pj_calla(0.73)
        with disolucion_lenta

        narrador "Por la puerta abierta se veía su mesa de trabajo. Había algo plano debajo de un trapo limpio."

        mc "¿Y eso?"

        play sound audio.sfx_puerta_cierra volume 1.0
        narrador "Cerró la puerta con el pie, sin darse la vuelta."

        show isanari neutral at pj_habla(0.73)
        with disolucion_lenta

        isanari "Se está secando."

        mc "¿Es para mañana?"

        isanari "Es de hace muchos años. Pero sí. Es para mañana."

        narrador "Por una vez, no puso ninguna broma detrás."

    ## --- Raiha se duerme -------------------------------------------------------------------------

    hide raiha
    with dissolve

    play music hogar fadeout 2.0 fadein 2.0 volume 0.6
    narrador "Cuando miré a Raiha, se había dormido sentada, con la mejilla encima del sobre verde."

    show isanari neutral at pj_habla(0.73)
    with disolucion_lenta

    isanari "¿Y ese sobre?"

    mc "La invitaron. Invitada especial."

    narrador "Mi padre se agachó a mirar el dibujo."

    isanari "¿Es una berenjena?"

    mc "Es un tiburón ballena."

    show isanari sonriendo at pj_habla(0.73)
    with disolucion_lenta

    isanari "Ah. Claro. Eso iba a decir."

    mc "Raiha dice que uno solo gasta dinero en la gente que quiere volver a ver."

    mc "Y que eso lo dices tú."

    show isanari neutral at pj_habla(0.73)
    with disolucion_lenta

    isanari "¿Yo? Yo digo que no gastes dinero."

    narrador "Miró a Raiha. Después miró las cinco cajas, una por una."

    show isanari sonriendo at pj_habla(0.73)
    with disolucion_lenta

    isanari "Bueno. Desde hoy lo digo yo."

    show isanari neutral at pj_habla(0.73)
    with disolucion_lenta

    isanari "Quédate ahí. No te muevas."

    ## --- CG · la foto de Isanari -------------------------------------------------------------------


    scene cg_vispera_camara
    with obturador

    narrador "Volvió con la cámara. Pensé que era para los regalos, pero me apuntaba a mí."

    mc "¿Qué haces?"

    isanari "Probar el flash. Para mañana."

    mc "Pruébalo con la pared."

    isanari "La pared no tiene cinta adhesiva en la oreja."

    narrador "Me toqué la oreja. Había cinta."

    isanari "Cinco regalos de boda, una niña dormida y mi hijo con cinta en la oreja."

    isanari "Esto no me lo va a pagar nadie."

    mc "Entonces no la tomes."

    isanari "Por eso la tomo."

    narrador "No supe qué cara poner. Puse la de siempre."

    isanari "Esa no. Esa ya la tengo."

    mc "¿Cuál quieres?"

    isanari "La que tienes últimamente."

    mc_pensamiento "No sabía de qué cara me hablaba."

    mc_pensamiento "Me puse a pensar en mañana. En las cinco abriendo cajas y leyendo «vivan los novios»."

    play sound audio.sfx_camara volume 1.5

    narrador "Clic."

    isanari "Esa."

    mc_pensamiento "Hacía años que mi padre no me sacaba una foto que no fuera para un documento."

    mc_pensamiento "Según él, los que toman la foto nunca salen en ella. Hoy me tocó salir."

    mc "¿Me cortaste la cabeza?"

    isanari "¿Por quién me tomas? Sales entero."

    mc_pensamiento "Ya era mejor que la del acuario. En esa salgo sin cabeza."

    ## --- Se van a dormir ------------------------------------------------------------------------------

    scene bg_sala
    show isanari sonriendo at pj_habla(0.5)
    with dissolve

    narrador "Se colgó la cámara al hombro y levantó a Raiha en brazos. Ella no soltó el sobre."

    isanari "Anda, acuéstate. Mañana tienes un día largo."

    mc "Es un cumpleaños."

    isanari "Son cinco."

    hide isanari
    with dissolve

    narrador "Se fue por el pasillo riéndose bajito, para no despertarla. Desde el fondo me llegó su voz."

    isanari "Buenas noches. ¡Y que vivan los novios!"

    mc "Papá."

    ## --- El cuarto · Falta 1 -----------------------------------------------------------------------------

    scene bg_cuarto_mc
    with fade

    narrador "Me llevé las cinco cajas a mi cuarto y las puse en el escritorio, en fila."

    narrador "Nino, Ichika, Itsuki, Miku, Yotsuba. Cada nombre, apretado dentro de su campanita."

    mc_pensamiento "Hace dos meses tuve que apuntar esos cinco nombres en una libreta para no confundirlas."

    mc_pensamiento "Esta noche las reconocí casi con los ojos cerrados."

    narrador "Antes de acostarme abrí el cajón y saqué la copia del contrato. Busqué el 5 de mayo."

    narrador "Ese día estaba en blanco. Ni horario, ni tarifa, ni obligación de ir."

    narrador "Guardé el contrato y cerré el cajón."

    if ichika_visitada_cap2 and ichika_rama_cap2 == "calida":

        narrador "Me acosté y dejé la lámpara encendida. El recibo ya lo discutiría con papá."

    else:

        narrador "Apagué la lámpara. En la oscuridad, el papel de boda todavía brillaba un poco."

    mc_pensamiento "Falta 1."

    ## Falta 1 día. Con un solo día, el calendario necesita «Queda 1 día» (13b_cortinillas_album).
    $ tiempo_restante = _("1 día")

    call calendario_hoja(2, 1) from _call_calendario_hoja_vispera

    jump cap2_cumpleanos


################################################################################
##  TEXTO DE LOS COLLAGES (07b_collage.rpy)
##
##  Un label por hermana, a la escala del beat de casa del Cap. 1. Unas líneas las ven
##  todos (acuario y beat). Con cita en el Cap. 2: 4 fotos fijas y la 5.ª solo en la
##  cálida. Sin cita no hay collage: solo salen sus líneas (en una partida se ven 3 de 5).
##  «## FOTO n» va delante de la línea con la que entra cada foto (CAP2_DEFINICION §3).
##  «## U13» marca dónde se abre y se cierra la página.
##  Itsuki, Miku y Yotsuba se saltan si vispera_rapida es True (menú del Mov. 4).
##  Al volver, el Mov. repone bg_sala y a Raiha.
################################################################################

label vispera_collage_nino:

    ## U13: abrir la página de Nino. Con cita, las 4 fotos (y la 5.ª); sin cita, no se abre: solo sus líneas.
    call collage_album_abrir("nino") from _call_collage_album_abrir_nino

    if nino_visitada_cap2:

        play music cita_nino fadeout 1.5 fadein 1.5

    if nino_rama_beat == "calida":

        mc_pensamiento "Una vez me puso a cortar cebollas con ese cuchillo. No corta: aplasta. Lloré el doble."

    elif nino_rama_beat == "tibia":

        mc_pensamiento "En su cocina, lo único que me dejó tocar fue una taza. Al cuchillo no me dejó ni acercarme."

    else:

        mc_pensamiento "En su cocina no me ha dejado tocar nada. Y menos el cuchillo."

    mc_pensamiento "Cocina para cinco todos los días. Lo mínimo es que el cuchillo también ayude un poco."

    ## FOTO 1 · cg_nino_acuario
    $ collage_album_foto(1)
    mc_pensamiento "La primera vez que la vi sin uniforme fue en el acuario, delante de un tanque de medusas."

    mc_pensamiento "Se arreglaba el pelo en el cristal. Me vio aparecer detrás y juró que miraba las medusas."

    mc_pensamiento "A Raiha le rehízo el moño en dos segundos y le pidió que no se lo contara a nadie."

    mc_pensamiento "Raiha aguantó hasta la cena."

    if nino_visitada_cap2:

        ## FOTO 2 · cg_nino_regateo
        $ collage_album_foto(2)
        mc_pensamiento "Después vino la calle comercial. Me dejó elegir dos tomates. Los dos volvieron a la caja."

        mc_pensamiento "Al verdulero le sacó 70 yenes de descuento. El hombre todavía no entiende cómo."

        mc_pensamiento "Estaba feliz. Ni con las notas de los exámenes se puso así."

        if gesto_cap2.get("nino") == "bolsas":

            mc_pensamiento "Le ordené las bolsas como me enseñó Raiha, con los tomates arriba. Eso no me lo corrigió."

        elif gesto_cap2.get("nino") == "lista":

            mc_pensamiento "Le fui tachando la lista de compras. Según ella, tacho torcido. Sigo practicando."

        elif gesto_cap2.get("nino") == "dulce":

            mc_pensamiento "Le compré una manzana acaramelada. Se quejó de que le faltaba dulce. No dejó ni el palito."

        ## FOTO 3 · cg_nino_mancha
        $ collage_album_foto(3)
        mc_pensamiento "Y entonces dejó de regañarme y me enseñó una tarjeta vieja, con la letra de su madre."

        mc_pensamiento "La última línea no se podía leer. La tapaba una mancha, con la huella de un dedo pequeño."

        mc_pensamiento "Era la receta de las hamburguesas de sus cumpleaños. Quería que le quedaran exactamente igual."

        ## FOTO 4 · cg_nino_toldo
        $ collage_album_foto(4)
        mc_pensamiento "Regañó al tomate, al verdulero y a mí. En cambio, la tarjeta la abrazaba con las dos manos."

        mc_pensamiento "Me pidió una solución. Para algo soy el tutor. Pero yo de hamburguesas solo sé comerlas."

        if nino_rama_cap2 == "calida":

            mc_pensamiento "Así que le pregunté a qué sabían las de su madre. Se puso a recordar y se le olvidó el enojo."

            mc_pensamiento "La huella podía ser de cualquiera de las cinco. «Es nuestra», me explicó."

            mc_pensamiento "«Dulces. Al final, no al principio.» Era miel. La encontró ella sola, frasco por frasco."

            mc_pensamiento "Escribió la receta detrás de la lista de compras: «Una cucharada de miel. La que me salga»."

            ## FOTO 5 · cg_nino_cuello
            $ collage_album_foto(5)
            mc_pensamiento "En la puerta de su casa me agarró de la camisa. Pensé que me iba a pegar."

            mc_pensamiento "Pero solo quería arreglarme el cuello. Y dijo que así me veía guapo."

            mc_pensamiento "Se puso roja. Yo también, pero ella ya no me estaba mirando."

            mc_pensamiento "Cada mañana intento doblarme el cuello como lo hizo ella. No me sale."

            mc_pensamiento "Mañana me pongo esa misma camisa. Y ojalá el cuello me quede mal."

        elif nino_rama_cap2 == "tibia":

            mc_pensamiento "Así que preguntamos puesto por puesto. El verdulero, al vernos volver, se escondió."

            mc_pensamiento "Era miel. Una cucharada rasa. Ella apuntó «rasa» y lo subrayó dos veces."

            mc_pensamiento "Iba tan contenta que empezó a contarme qué hacían las cinco mientras su madre cocinaba."

            mc_pensamiento "Se calló a la mitad. «Olvídalo.»"

            mc_pensamiento "Con lo que me gusta discutirle, y justo ese día le hice caso."

            mc_pensamiento "Mañana se lo pregunto. Si me ve comiendo lo que cocinó, no me va a echar."

        else:

            mc_pensamiento "Así que le recomendé un sobre de condimento. De los que ya traen de todo."

            mc_pensamiento "Leyó los ingredientes en voz alta, en inglés, sin trabarse. Uno era miel."

            mc_pensamiento "Me dio las gracias. «Muy eficiente.» Nino nunca me ha dado las gracias sin insultarme antes."

            mc_pensamiento "Ahí debí sospechar."

            mc_pensamiento "La tarjeta de su madre se fue en una bolsa, entre la leche y los huevos."

            mc_pensamiento "Ahora, en mi casa, hasta los sobres de sopa me caen mal."

    else:

        mc_pensamiento "Nino buscaba a alguien que le cargara las compras. Le dije que no. Y sigo vivo."

        mc_pensamiento "Ayer volvió de comprar, abrió el refrigerador y contó los huevos que faltaban. De un vistazo."

        mc_pensamiento "No preguntó quién había sido. No quiso saber nada y abrió la ventana."

        mc_pensamiento "La abrió para que las demás no notaran el olor. Protestando, pero la abrió."

        mc_pensamiento "Alguien así se merece por lo menos un cuchillo que corte."

        mc_pensamiento "Mañana cocina ella. Me voy a sentar lejos del cuchillo, por si acaso."

    ## U13: cerrar la página de Nino.
    call collage_album_cerrar from _call_collage_album_cerrar_nino

    if nino_visitada_cap2:

        play music cena fadeout 1.5 fadein 1.5

    return


label vispera_collage_ichika:

    ## U13: abrir la página de Ichika. Con cita, las 4 fotos (y la 5.ª); sin cita, no se abre: solo sus líneas.
    call collage_album_abrir("ichika") from _call_collage_album_abrir_ichika

    if ichika_visitada_cap2:

        play music cita_ichika fadeout 1.5 fadein 1.5

    mc_pensamiento "La he visto dormida en tres sitios distintos del instituto. Ninguno era cómodo."

    ## FOTO 1 · cg_ichika_acuario
    $ collage_album_foto(1)
    mc_pensamiento "Por eso en el acuario casi no la reconocí. Estaba en la última grada, sola y bien despierta."

    mc_pensamiento "Miraba ensayar a los delfines. Uno fallaba siempre el salto, y le daban el pescado igual."

    mc_pensamiento "Me explicó que en los ensayos premian por intentarlo. En la función, solo si sale."

    mc_pensamiento "Hablaba del delfín. O eso quiso que creyera."

    ## FOTO 2 · cg_ichika_cuadro (solo con cita)
    $ collage_album_foto(2)
    mc_pensamiento "El sábado del restaurante, yo llevaba tres servilletas intentando cuadrar el horario de las cinco."

    mc_pensamiento "Ella llegó tarde y lo cuadró de cabeza en lo que tarda un postre. Seis días, sin calculadora."

    mc_pensamiento "En medio escondió su única tarde libre, con letra pequeña. Cuando me di cuenta, la tapó con el dedo."

    mc_pensamiento "Le pregunté si estaba cansada. «Dormí siete horas. Siete y media.»"

    if ichika_beat_cap2 == "calida":

        mc_pensamiento "Le taché el ensayo que se había inventado. Esa tarde era ayer. Ojalá no haya hecho nada de nada."

    elif ichika_beat_cap2 == "tibia":

        mc_pensamiento "Decorar le tocaba a ella. Lo hice yo para que descansara, y se puso otro ensayo."

        mc_pensamiento "Hoy me acordé de eso con cada globo que se me explotaba."

    else:

        mc_pensamiento "Y yo copié ese horario cinco veces, con buena letra. Esa tarde era ayer. Le tocó ensayar sola."

    if ichika_visitada_cap2:

        ## FOTO 3 · cg_ichika_escena
        $ collage_album_foto(3)
        mc_pensamiento "Otro día me escribió cuatro palabras. Media hora después, yo estaba encima de un escenario."

        mc_pensamiento "Hice del que se queda cuidando un faro. Leí en voz alta hasta lo de «entra por la izquierda»."

        mc_pensamiento "Me hizo repetir la entrada seis veces. A la quinta ya me salía. La sexta fue por diversión."

        if gesto_cap2.get("ichika") == "luz":

            mc_pensamiento "Le apagué la sala entera y le dejé solo el foco. Me amenazó con robarme la idea."

        elif gesto_cap2.get("ichika") == "publico":

            mc_pensamiento "Me senté en medio de la sala a mirarla. Hizo la escena completa para una sola persona."

        elif gesto_cap2.get("ichika") == "apunte":

            mc_pensamiento "Le anoté en el guion cuál era la toma buena. Lo leyó dos veces y dobló la esquina de la hoja."

        ## FOTO 4 · cg_ichika_esperando
        $ collage_album_foto(4)
        mc_pensamiento "Hasta que llegó a una frase que no le salía. No sabía si la sentía el personaje o ella."

        mc_pensamiento "Se quedó debajo del foco, esperando a que yo hablara. Ella, que siempre habla por los dos."

        if ichika_rama_cap2 == "calida":

            mc_pensamiento "Le repetí mi línea, me callé y esperé."

            mc_pensamiento "Le salió bajito y sin actuar. Fue la única vez en toda la tarde que le creí."

            ## FOTO 5 · cg_ichika_salon_vacio
            $ collage_album_foto(5)
            mc_pensamiento "Después recogimos las sillas y repitió la frase. Esta vez, mirándome a mí."

            mc_pensamiento "«No me esperes despierto. Pero déjame la luz prendida.»"

            mc_pensamiento "Le pregunté si eso era del guion. «Adivina», me contestó."

            mc_pensamiento "Ya lo adiviné. Lo que no sé es qué contestarle."

            mc_pensamiento "Me dejó su otro guion, pero dudo que la respuesta venga ahí."

            mc_pensamiento "Mientras tanto, dejo la lámpara prendida hasta tarde."

            mc_pensamiento "Papá ya preguntó por el recibo de la luz."

        elif ichika_rama_cap2 == "tibia":

            mc_pensamiento "Le confesé que yo tampoco me creía la mía. Se rió, y terminamos la escena con voz de telenovela."

            mc_pensamiento "Al día siguiente todavía me dolía la cara de tanto reírme."

            mc_pensamiento "A la salida quiso contarme algo de la frase. Le dio la risa y se quedó en «nada»."

            mc_pensamiento "Me invitó al estreno. «Si te acuerdas.» Lo apunté esa misma noche, en dos sitios."

            mc_pensamiento "Uno es el refrigerador. Raiha ya me preguntó si en el teatro venden palomitas."

        else:

            mc_pensamiento "Eso lo arreglé yo. Era un guion: solo había que leerla tal como estaba escrita."

            mc_pensamiento "Le salió perfecta. Me lo repitió dos veces, por si no me había quedado claro."

            mc_pensamiento "Al despedirse me estrechó la mano. Hasta el conserje nos miró raro."

            mc_pensamiento "En la tienda había un cronómetro para ensayar. Lo tuve en la mano. Era justo mi estilo."

            mc_pensamiento "Lo dejé en su sitio. Raiha ya venía con el antifaz en la mano."

    else:

        mc_pensamiento "Me ofreció un papel libre en su obra y no fui. Seguro que para la obra fue una suerte."

        mc_pensamiento "Aunque yo ya la he visto actuar: todos los días finge que no está cansada."

        mc_pensamiento "Ese papel se lo sabe de memoria. Seguro que lleva años haciéndolo."

        mc_pensamiento "A ver si con el antifaz me perdona. Cuando se despierte, al mediodía."

    ## U13: cerrar la página de Ichika.
    call collage_album_cerrar from _call_collage_album_cerrar_ichika

    if ichika_visitada_cap2:

        play music cena fadeout 1.5 fadein 1.5

    return


label vispera_collage_itsuki:

    if vispera_rapida:

        return

    if not itsuki_visitada_cap2:

        ## Sin página abierta, Raiha sigue en pantalla y habla solo él.
        show raiha hablando at pj_calla(0.5)
        with disolucion_lenta

    ## U13: abrir la página de Itsuki. Con cita, las 4 fotos (y la 5.ª); sin cita, no se abre: solo sus líneas.
    call collage_album_abrir("itsuki") from _call_collage_album_abrir_itsuki

    if itsuki_visitada_cap2:

        play music cita_itsuki fadeout 1.5 fadein 1.5

    if eco_almuerzo == "curry":

        mc_pensamiento "La primera vez que comimos juntos fue en la azotea. Raiha puso curry. Itsuki no dejó ni la salsa."

    elif eco_almuerzo == "cafe":

        mc_pensamiento "La primera vez que comimos juntos fue en la azotea."

        mc_pensamiento "Yo solo había pedido un café. Menos mal que Raiha no me hizo caso."

    elif eco_almuerzo == "nada":

        mc_pensamiento "La primera vez que comimos juntos fue en la azotea. Raiha puso doble porción. Me tocó media."

    else:

        mc_pensamiento "La primera vez que comimos juntos fue en la azotea, de la caja de Raiha. A mí me tocó mirar."

    mc_pensamiento "Iba a ser un bocado. Fueron cuatro. Ninguno de los dos lo mencionó."

    ## FOTO 1 · cg_itsuki_acuario
    $ collage_album_foto(1)
    mc_pensamiento "En el acuario estaba en la cafetería. Juraba que era el mejor ángulo para ver los atunes."

    mc_pensamiento "Tenía un plato vacío y otro empezado. Observación científica, según ella."

    mc_pensamiento "Empezamos a hablar a la vez y nos callamos a la vez. Así llevábamos desde el primer día."

    if itsuki_visitada_cap2:

        ## FOTO 2 · cg_itsuki_puestos
        $ collage_album_foto(2)
        mc_pensamiento "Un sábado quedamos para que me pagara aquellos cuatro bocados. Cuatro. Ni uno más."

        mc_pensamiento "Paramos en seis puestos. Según ella, casi todo fue investigación."

        mc_pensamiento "En el de las bolitas de pulpo la saludaron por su nombre. Ella se puso a mirar la plancha."

        if gesto_cap2.get("itsuki") == "bebida":

            mc_pensamiento "Le llevé un té frío. Me explicó que las bebidas no se apuntan, porque son líquidas."

        elif gesto_cap2.get("itsuki") == "servilleta":

            mc_pensamiento "Tenía salsa en la mejilla desde el primer puesto. No me perdona que tardara en decírselo."

        elif gesto_cap2.get("itsuki") == "bandeja":

            mc_pensamiento "Le sostuve una bandeja para que comiera tranquila. Me vigiló por si le robaba los fideos."

        ## FOTO 3 · cg_itsuki_tachado
        $ collage_album_foto(3)
        mc_pensamiento "Lo que debe, lo escribe en una libreta. Lo que paga, lo tacha. Esa tarde ya estaba todo tachado."

        mc_pensamiento "Todo menos una línea: «Disculpa». La del primer día. La nuestra."

        ## FOTO 4 · cg_itsuki_taburete
        $ collage_album_foto(4)
        mc_pensamiento "No quería tacharla. Si la tachaba, se quedaba sin excusa para volver a verme."

        mc_pensamiento "No terminó la frase. Y ella nunca deja nada a la mitad, ni siquiera mi almuerzo."

        if itsuki_rama_cap2 == "calida":

            mc_pensamiento "Así que empecé yo. Le pedí perdón por lo del asiento. Me costó más que el examen nacional."

            mc_pensamiento "Ella también me pidió perdón, con reverencia incluida. La línea la taché yo, y me salió torcida."

            mc_pensamiento "Ya no nos debíamos nada. Me quedé esperando a que se fuera. No se fue."

            ## FOTO 5 · cg_itsuki_pincho
            $ collage_album_foto(5)
            mc_pensamiento "Me hizo sitio a su lado y me dio el último pincho. Estaba frío."

            mc_pensamiento "Fui a apuntarlo por costumbre. Ella puso su mano encima de la mía y cerró la libreta."

            mc_pensamiento "«Esto no lo apuntes.» No lo apunté. No hizo falta: me lo sé de memoria."

            mc_pensamiento "Raiha ya notó que, cuando huele a salsa, pongo cara de tonto."

            mc_pensamiento "Yo le digo que es hambre."

        elif itsuki_rama_cap2 == "tibia":

            mc_pensamiento "Le ofrecí el último pincho a cambio de la disculpa. Se rió. «La disculpa no se vende.»"

            mc_pensamiento "El pincho se lo comió igual. En dos bocados."

            mc_pensamiento "Después me dio un pastelito y tardó en soltarlo. Yo también tardé. Hablamos de farolillos."

            mc_pensamiento "La línea sigue sin tachar. Itsuki todavía no sabe con qué se paga una disculpa."

            mc_pensamiento "Ojalá tarde en averiguarlo. Me gusta que nos quede algo pendiente."

        else:

            mc_pensamiento "Yo pagué los seis puestos, para quedar a mano. Me pareció todo un detalle."

            mc_pensamiento "Me devolvió el precio exacto de cuatro pinchos. En monedas, puestas en fila."

            mc_pensamiento "Y escribió «saldado» en toda la página, también encima de la disculpa."

            mc_pensamiento "Ahora es mi alumna más puntual. Llega a la hora, aprende y se va a la hora."

            mc_pensamiento "Este regalo no es para quedar a mano. Al contrario: quiero que me vuelva a deber algo."

    else:

        mc_pensamiento "Me quiso devolver esos cuatro bocados y lo dejé para otro día. Ese día todavía no ha llegado."

        mc_pensamiento "En el restaurante lo dejó muy claro: las horas de comer no se tocan."

        mc_pensamiento "Y de regalo pidió un pastel entero para ella sola. Nadie se rió. Sabíamos que iba en serio."

        mc_pensamiento "Ahora que va a tener su propia caja, la mía por fin va a estar a salvo."

        mc_pensamiento "Aunque ya me había acostumbrado a llevar cuatro bocados de más."

    ## U13: cerrar la página de Itsuki.
    call collage_album_cerrar from _call_collage_album_cerrar_itsuki

    if itsuki_visitada_cap2:

        play music cena fadeout 1.5 fadein 1.5

    return


label vispera_collage_miku:

    if vispera_rapida:

        return

    if not miku_visitada_cap2:

        ## Sin página abierta, Raiha sigue en pantalla y habla solo él.
        show raiha hablando at pj_calla(0.5)
        with disolucion_lenta

    ## U13: abrir la página de Miku. Con cita, las 4 fotos (y la 5.ª); sin cita, no se abre: solo sus líneas.
    call collage_album_abrir("miku") from _call_collage_album_abrir_miku

    if miku_visitada_cap2:

        play music cita_miku fadeout 1.5 fadein 1.5

    ## FOTO 1 · cg_miku_acuario
    $ collage_album_foto(1)
    mc_pensamiento "En el acuario estaba sola con el pez más feo. Llevaba media hora leyendo el mismo cartel."

    mc_pensamiento "Me contó que todos lo creían extinguido y que a él le daba igual. Creo que por eso le cae bien."

    mc_pensamiento "Raiha preguntó si era más viejo que papá. «Un poco más.» Miku se tapó la boca para reírse."

    ## FOTO 2 · cg_miku_tenedor (solo con cita)
    $ collage_album_foto(2)
    mc_pensamiento "Ayer me sentó en su cocina, delante de un pastel quemado. «Pruébalo tú.»"

    mc_pensamiento "Había dos frascos iguales, uno de azúcar y otro de sal. Estaba muy segura. Y le echó la sal."

    mc_pensamiento "Ella no lo había probado. «Mientras no lo pruebe, todavía puede estar bueno.»"

    if miku_beat_cap2 == "calida":

        mc_pensamiento "Le puse un trozo delante y lo probó. Nunca había visto a nadie reírse así de algo tan malo."

        mc_pensamiento "Después hizo otro pastel. Le quedó torcido, pero muy rico. Me dio a mí el primer trozo."

    elif miku_beat_cap2 == "tibia":

        mc_pensamiento "Me comí mi trozo entero y me callé lo de la sal. Hoy a mediodía todavía tenía sed."

    else:

        mc_pensamiento "Le expliqué qué falló y cómo arreglarlo. El segundo le salió perfecto, pero no quiso probarlo."

    mc_pensamiento "No se lo he contado a nadie. Raiha me olió la camisa y me preguntó si me había quemado."

    if miku_visitada_cap2:

        ## FOTO 3 · cg_miku_armadura
        $ collage_album_foto(3)
        mc_pensamiento "Antes de lo del pastel, me invitó a un museo. Según ella, le sobraba una entrada. No le creí."

        mc_pensamiento "Alquilé una audioguía. Me duró un minuto. Miku la corrigió antes de que terminara la frase."

        mc_pensamiento "El pelo del casco es de yak. No me sirve para nada saberlo, y no se me va a olvidar nunca."

        if gesto_cap2.get("miku") == "silencio":

            mc_pensamiento "Leímos juntos una carta de hace más de 400 años. No entendí ni una letra, pero me quedé a su lado."

        elif gesto_cap2.get("miku") == "mapa":

            mc_pensamiento "Le numeré en el mapa lo que me fue explicando. No lo guardó en el bolso: se lo llevó en el bolsillo."

        elif gesto_cap2.get("miku") == "foto":

            mc_pensamiento "Le saqué una foto hablando sola con una vitrina. Me pidió que la borrara. Solo una vez."

        ## FOTO 4 · cg_miku_mirada
        $ collage_album_foto(4)
        mc_pensamiento "Delante del estandarte se le juntó gente a escuchar. Vio tantas caras que se quedó sin voz."

        mc_pensamiento "Le faltaba una palabra. No la buscó en el estandarte. Me buscó a mí."

        if miku_rama_cap2 == "calida":

            mc_pensamiento "Le bajé la mano de los audífonos. La tenía helada. Tardé en soltársela."

            mc_pensamiento "Le hice una pregunta y me contestó solo a mí. Al rato ya era la guía de todo el grupo."

            ## FOTO 5 · cg_miku_banco
            $ collage_album_foto(5)
            mc_pensamiento "Afuera se sentó en un banco, se puso los audífonos y apoyó la cabeza en mi hombro."

            mc_pensamiento "«No te muevas. Así se oye.» Sonaban tambores. No me moví en tres canciones."

            mc_pensamiento "Se me durmió el brazo entero. Ni se me ocurrió decírselo."

            mc_pensamiento "Ella la escucha para sentir que va a caballo. Ahora yo la pongo para estudiar."

            mc_pensamiento "No estudio nada. Pero voy a caballo."

        elif miku_rama_cap2 == "tibia":

            mc_pensamiento "Me inventé que nos estaban esperando y la saqué de ahí. Acabamos en una sala llena de platos."

            mc_pensamiento "Estuvimos un buen rato mirando platos. A ninguno de los dos nos interesan los platos."

            mc_pensamiento "A la salida se quitó los audífonos y casi me los da. «Nada. Otro día.»"

            mc_pensamiento "Cada vez que se toca los audífonos, dejo lo que esté haciendo. A lo mejor ese día me los presta."

        else:

            mc_pensamiento "Contesté yo por ella. «En 1561.» Un señor lo apuntó en su libreta, muy agradecido."

            mc_pensamiento "El señor se fue contento. Miku no volvió a contarme nada en toda la tarde."

            mc_pensamiento "Esa noche busqué lo del yak. Tenía razón ella. Me dieron ganas de llamar al museo."

            mc_pensamiento "Si con la lupa vuelve a explicarme algo, me callo."

    else:

        mc_pensamiento "Le sobraba una entrada para el museo y no la acepté. No sé si fue sola. No me lo ha contado."

        mc_pensamiento "Pero ayer, con la cocina oliendo a quemado, me contó que la castella llegó en barco."

        mc_pensamiento "Los portugueses, Takeda, 400 años. Y detrás de ella, el horno ya echaba humo."

        mc_pensamiento "Me gustaría oírla hablar así de algo que no se esté quemando."

    ## U13: cerrar la página de Miku.
    call collage_album_cerrar from _call_collage_album_cerrar_miku

    if miku_visitada_cap2:

        play music cena fadeout 1.5 fadein 1.5

    return


label vispera_collage_yotsuba:

    if vispera_rapida:

        return

    if not yotsuba_visitada_cap2:

        ## Sin página abierta, Raiha sigue en pantalla y habla solo él.
        show raiha hablando at pj_calla(0.5)
        with disolucion_lenta

    ## U13: abrir la página de Yotsuba. Con cita, las 4 fotos (y la 5.ª); sin cita, no se abre: solo sus líneas.
    call collage_album_abrir("yotsuba") from _call_collage_album_abrir_yotsuba

    if yotsuba_visitada_cap2:

        play music cita_yotsuba fadeout 1.5 fadein 1.5

    ## FOTO 1 · cg_yotsuba_acuario
    $ collage_album_foto(1)
    mc_pensamiento "El domingo del acuario nos esperó 43 minutos en la entrada, para que alguien nos recibiera."

    mc_pensamiento "No los contó a propósito. Según ella, se cuentan solos."

    mc_pensamiento "Diez minutos después iba de la mano de Raiha, y las dos me habían dejado atrás."

    ## FOTO 2 · cg_yotsuba_lista (solo con cita)
    $ collage_album_foto(2)
    mc_pensamiento "Hace un mes hizo la lista de regalos de las cinco. Solo había cuatro nombres. Faltaba el suyo."

    mc_pensamiento "«Yo no voy en la lista. Yo voy en el calendario.»"

    mc_pensamiento "Cuenta los días para que a ninguna se le vuelva a olvidar el cumpleaños."

    if yotsuba_beat_cap2 == "calida":

        mc_pensamiento "Este año los días los conté yo. Los 29. Y ella los revisó todos, uno por uno."

        mc_pensamiento "También puse su nombre en la lista. Nino escribió al lado: «Esto es cosa nuestra»."

    elif yotsuba_beat_cap2 == "tibia":

        mc_pensamiento "Nos repartimos los días. Ella se acordó de todos los suyos, y también de los míos."

    else:

        mc_pensamiento "Yo la ayudé con el presupuesto. Quedó perfecto. Pero los días los siguió contando ella sola."

    if yotsuba_visitada_cap2:

        ## FOTO 3 · cg_yotsuba_montana_rusa
        $ collage_album_foto(3)
        mc_pensamiento "Otro día me llevó a un parque de diversiones. Yo no había ido nunca. Me lo notó en la cara."

        mc_pensamiento "Ella contaba los escalones, la fila y los ruidos del carrito. Yo, las veces que la pillaba."

        mc_pensamiento "En la segunda curva de la montaña rusa dejé de contar. Y de ver."

        mc_pensamiento "Me desperté en una banca, con ella echándome aire."

        if gesto_cap2.get("yotsuba") == "aire":

            mc_pensamiento "Después le eché aire yo a ella, con el mismo mapa. Protestó mucho, pero no se movió de ahí."

        elif gesto_cap2.get("yotsuba") == "boleto":

            mc_pensamiento "Apunté las tres veces detrás de mi boleto. Me pidió que lo guardara. Sigue en mi cajón."

        elif gesto_cap2.get("yotsuba") == "reloj":

            mc_pensamiento "Me quité el reloj y le pedí que me avisara ella de la hora. Por una vez, se quedó sin palabras."

        ## FOTO 4 · cg_yotsuba_enviar
        $ collage_album_foto(4)
        mc_pensamiento "El club le pidió ayuda para una carrera de relevos. Escribió «¡Yo voy!» sin terminar de leer."

        mc_pensamiento "Ya estaba con el celular en alto, lista para irse. Pero antes me preguntó si me parecía bien."

        if yotsuba_rama_cap2 == "calida":

            mc_pensamiento "Le pregunté qué quería hacer ella. Resulta que eso nunca se lo pregunta."

            mc_pensamiento "Al final eligió la rueda de la fortuna. En toda la subida no contó nada."

            ## FOTO 5 · cg_yotsuba_rueda
            $ collage_album_foto(5)
            mc_pensamiento "Arriba me pidió la muñeca y me dibujó un corazón. Era lo único que quería para ella."

            mc_pensamiento "El corazón me duró cuatro días. Lavé los platos con una sola mano para no borrarlo."

            mc_pensamiento "Ya se borró, pero todavía me miro esa muñeca. Y el reloj lo llevo en la otra."

            mc_pensamiento "Así que sí: pagué una entrada del acuario solo para comprarle un llavero."

            mc_pensamiento "Habría pagado dos."

        elif yotsuba_rama_cap2 == "tibia":

            mc_pensamiento "Le dije que fuera tranquila. Se fue corriendo y me dejó cuidando su algodón de azúcar."

            mc_pensamiento "Lo cuidé una hora. Después me comí la mitad. Con mucho remordimiento."

            mc_pensamiento "Volvió al atardecer, despeinada. Sacó el rotulador y me pidió la muñeca. Y le vibró el celular."

            mc_pensamiento "Miró la pantalla, tapó el rotulador y me soltó la mano. «Mejor otro día.»"

            mc_pensamiento "Cuando saca el rotulador, yo me subo la manga. Por ahora, solo lo usa para hacer listas."

        else:

            mc_pensamiento "Le busqué el bus más rápido. Salía en ocho minutos. Soy muy bueno buscando buses."

            mc_pensamiento "Corrió, quedaron segundas y me escribió para darme las gracias. Por el bus."

            mc_pensamiento "Yo volví a casa con el boleto que ella me había regalado. Casi no lo usé."

            mc_pensamiento "Para comprarle el llavero, el viaje lo hice yo. Y ni miré el horario del tren."

    else:

        mc_pensamiento "Me ofreció una entrada para el parque. Le dije que no. Me dio las gracias por contestar."

        mc_pensamiento "Y siguió sonriendo. Igual que cuando le dio a Raiha el último llavero."

        mc_pensamiento "Yotsuba también sonríe cuando se queda con las ganas de algo. Tardé dos meses en notarlo."

        mc_pensamiento "Por eso esta vez no le voy a preguntar si lo quiere. Se lo doy y ya."

    ## U13: cerrar la página de Yotsuba. Aquí no vuelve «cena»: el Mov. 4 entra directo con «hogar».
    call collage_album_cerrar from _call_collage_album_cerrar_yotsuba

    return

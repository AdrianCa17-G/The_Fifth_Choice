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
##  BORRADOR G10 (24/12/2026). Pulido: lunes 28.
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
##           tiempo_restante = "1 día" (Mov. 5).
##  Música:  cena → caos (entra Yotsuba) → cotidiano (el trozo de papel) → cena (Mov. 4)
##           → hogar (por qué gasta su sueldo) → cotidiano (Isanari) → hogar (la foto).
##           Sin silencios.
##  Guion:   docs/CAPITULO_2/CAP2_DEFINICION.md §3 (collages) y §8 (secundarios).
################################################################################

## --- [NUEVO] Assets de la víspera (rutas propuestas; Code las confirma) -------

## CG · Mov. 1 (sección «Capítulo 2» de la Galería, A28). Sostiene 22 líneas.
## Raiha de rodillas ante la mesa baja de la sala, orgullosa, con trozos de cinta
## adhesiva en los dedos y uno en el pelo. Delante de ella, cinco cajas idénticas,
## planas, en fila, envueltas en papel blanco con campanitas plateadas y demasiada
## cinta. A un lado, el tubo de cartón del rollo, vacío. Sin texto legible en el
## papel. Plano POV: del protagonista, como mucho, una mano en el borde. Luz de noche,
## la lámpara de la sala.
image cg_vispera_regalos = "images/cg/cap2_vispera/vispera_regalos.webp"

## CG · Mov. 3. Sostiene 16 líneas. Yotsuba arrodillada en el tatami, a la altura de
## Raiha, le entrega un sobre verde con las dos manos, muy seria; Raiha lo mira con la
## boca abierta. Yotsuba, ropa de calle (overol verde, camiseta blanca, lazo verde) y el
## llavero del tiburón ballena colgando del overol. Sala de los Uesugi, de noche. Sin
## el protagonista. No se ve ninguna caja ni ningún escondite: vale para los tres.
image cg_vispera_invitacion = "images/cg/cap2_vispera/vispera_invitacion.webp"

## CG · Mov. 4. Sostiene 25 líneas. Raiha de rodillas ante la mesa baja, indignada, con
## una entrada azul de acuario (un pez dibujado) en alto en una mano y el otro brazo
## alrededor de una caja envuelta en papel blanco con campanitas. En la mesa, las otras
## cuatro. Plano POV, sin el protagonista. La caja no enseña ningún daño (cambia con el
## escondite) y la entrada no lleva texto legible.
image cg_vispera_entrada = "images/cg/cap2_vispera/vispera_entrada.webp"

## CG · Mov. 5. Sostiene 21 líneas. Plano POV: Isanari, con una rodilla en el tatami y las
## gafas de sol en la frente, apunta con su cámara directamente a quien mira; se le ve
## media sonrisa por debajo. A un lado, Raiha dormida sobre la mesa baja, con la mejilla
## encima de un sobre verde, junto a las cinco cajas de campanitas. Sin el protagonista.
## Isanari no tiene LoRA: misma fórmula que en sus sprites (GUIA_ARTE).
image cg_vispera_camara = "images/cg/cap2_vispera/vispera_camara.webp"

## FONDO · la sala de los Uesugi, de noche. Pegada al comedor y de la misma casa: tatami,
## puertas correderas y madera cálida. Mesa baja en el centro con dos cojines morados (los
## del comedor), una tele pequeña y vieja, un mueble con la cámara y los rollos de papel de
## Isanari, fotos pequeñas en la pared sin caras legibles. A un lado, la puerta de la calle;
## al otro, una puerta corredera abierta por la que se adivina el comedor. Sin personas.
## Hueco libre a izquierda y derecha para dos sprites. 1920×1080.
## PROVISIONAL: el comedor, hasta que exista images/bg/sala.webp (A28); entonces, esa ruta.
image bg_sala = "images/bg/comedor.webp"


################################################################################
##  MOV. 1 · EL PAPEL DE BODA
################################################################################

label cap2_vispera:

    scene bg_sala
    with pagina

    play music cena fadein 2.0

    narrador "La noche del 4 de mayo, en mi casa se acabó la cinta adhesiva."

    narrador "Había en la mesa, en el suelo y en la manga de mi única chaqueta."

    ## --- De dónde viene: la tarde del 4 (beat de Ichika) -----------------------

    if ichika_beat_cap2 == "tibia":

        narrador "Yo venía de decorar el departamento. Todavía me pitaban los oídos."

        mc_pensamiento "Yotsuba infla los globos hasta que explotan. Dice que así sabe cuánto aguantan."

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

    mc "Dice «vivan los novios». Cinco veces."

    raiha "En los cumpleaños también se dice «viva»."

    mc "¿No había otro?"

    raiha "Había uno que decía «¡Es un niño!»."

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

    narrador "Tenía un trozo en el pelo y otro en el codo."

    ## --- La lista de Yotsuba y lo que compró él --------------------------------

    narrador "En la lista de Yotsuba decía: dormir, un cuchillo japonés, un libro caro y un pastel."

    mc_pensamiento "Mi sueldo no daba para tanto. Dio para algo que les hiciera compañía."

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

    raiha "Hermanito, tú me dijiste que ellas no se parecen en nada."

    mc "Hablaba de ellas. No de cinco cajas."

    raiha "¡Pues es lo mismo! Cierra los ojos y adivina."

    narrador "Me senté delante de la mesa. Faltaba 1 día para el cumpleaños."

    mc_pensamiento "Si me equivoco, Nino va a abrir un antifaz para dormir. Y va a pensar que es una indirecta."

    jump cap2_vispera_m2


################################################################################
##  MOV. 2 · LOS DOS FÁCILES
################################################################################

label cap2_vispera_m2:

    ## --- Nino: el que más pesa ---------------------------------------------------

    narrador "Levanté el primero. Casi se me cae en el pie."

    mc "Nino."

    show raiha hablando at pj_habla(0.5)
    with disolucion_lenta

    raiha "¡Si ni lo sacudiste!"

    mc "Es una piedra, Raiha. Pesa como una piedra."

    raiha "¿Y de verdad quería una piedra?"

    mc "Quería un cuchillo. Cuesta lo que comemos nosotros en un mes."

    mc "El suyo ya no corta ni el pan. Con esto, va a cortar."

    raiha "¿Y si sus hermanas le regalan el nuevo?"

    mc "Entonces va a tener dos que cortan."

    show raiha preocupada at pj_habla(0.5)
    with disolucion_lenta

    raiha "...Eso da un poco de miedo."

    show raiha preocupada at pj_calla(0.5)
    with disolucion_lenta

    mc_pensamiento "Hace dos meses, Nino quería echarme de su casa."

    mc_pensamiento "Y yo le voy a regalar algo para afilar cuchillos."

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

    mc "Pidió eso. Dormir hasta el mediodía, sin que nadie la despierte."

    show raiha hablando at pj_habla(0.5)
    with disolucion_lenta

    raiha "¿Eso se puede pedir de cumpleaños?"

    mc "Se ve que sí."

    show raiha regano at pj_habla(0.5)
    with disolucion_lenta

    raiha "Pues pídelo tú en el tuyo. El lunes te dormiste encima del arroz."

    mc "Estaba descansando los ojos."

    raiha "¡Tenías un grano en la frente!"

    narrador "No tenía respuesta para eso. Volví a mirar la caja, que no pesaba nada."

    call vispera_collage_ichika from _call_vispera_collage_ichika

    scene bg_sala
    show raiha hablando at pj_habla(0.5)
    with dissolve

    raiha "¡Ichika, listo! ¡Van dos! ¡Te quedan tres!"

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
## Aspecto provisional: Code la viste de álbum.
screen vispera_cuenta():

    zorder 90

    default quedan = 14
    $ numero = 21 - quedan

    ## modal True: tampoco corre debajo del aviso de salir (screen confirm).
    timer 1.0 repeat True modal True action If(
        quedan > 1,
        SetScreenVariable("quedan", quedan - 1),
        [Hide("vispera_cuenta"), Jump("cap2_vispera_tarde")])

    text "¡[numero]!":
        xalign 0.5
        ypos 60
        size 110
        color "#58D68D"
        outlines [(5, "#FFFFFF", 0, 0)]


label cap2_vispera_m3:

    mc_pensamiento "Cinco cajas en la mesa. Y una era para la que estaba en la puerta."

    raiha "¡Un momento, Yotsuba! ¡Estoy... estoy buscando la puerta!"

    mc "¿Buscando la puerta?"

    show raiha regano at pj_habla(0.5)
    with disolucion_lenta

    raiha "¡Me puse nerviosa!"

    yotsuba "¡Tranquila! ¡Cuento hasta veinte y entro! ¡Uno! ¡Dos!"

    show raiha preocupada at pj_habla(0.5)
    with disolucion_lenta

    raiha "¿Por qué hiciste que contara?"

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

            narrador "Empujamos los dos con la espalda. Algo crujió. Cerró."

            raiha "Eso fue el nabo."

            mc_pensamiento "Ojalá fuera el nabo."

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

    if marca_beat("yotsuba") == "calida":

        show yotsuba c2_sonrojada at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "Hola."

        narrador "Eso último me lo dijo solo a mí, y sin gritar. Se tocó el lazo, que estaba perfecto."

        mc_pensamiento "Yo tenía un trozo de cinta en el codo. Lo escondí detrás de la espalda. Me pareció urgente."

    elif marca_beat("yotsuba") == "tibia":

        show raiha hablando at pj_calla(0.25)
        show yotsuba c2_sonriendo at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¡Hola! ¡Es raro verte en una casa que no es la mía!"

        mc "Yo aquí vivo."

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

        mc "Por eso no los ves."

    mc "¿Y cómo sabes dónde vivo?"

    show yotsuba c2_sonriendo at pj_calla(0.72)
    show raiha hablando at pj_habla(0.25)
    with disolucion_lenta

    raiha "Se lo dije yo. Por tu celular."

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

        narrador "Yotsuba miró el refrigerador. El refrigerador hizo un ruido."

        show raiha preocupada at pj_calla(0.25)
        show yotsuba c2_neutral at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "Ay. Perdón, señor refrigerador."

        narrador "Lo dijo en susurros. Y siguió hablando en susurros todo el resto de la visita."

        narrador "Le di agua de la llave. En mi casa nadie había hablado nunca tan bajito."

    elif escondite_cap2 == "mesa":

        narrador "Yotsuba se sentó a la mesa y estiró las piernas por debajo. Sonó un golpe seco."

        show raiha preocupada at pj_calla(0.25)
        show yotsuba c2_neutral at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¡Ay! Le di a algo."

        show yotsuba c2_neutral at pj_calla(0.72)
        show raiha preocupada at pj_habla(0.25)
        with disolucion_lenta

        raiha "¡Es mi pie!"

        narrador "Raiha estaba de pie, al otro lado de la sala."

        show raiha preocupada at pj_calla(0.25)
        show yotsuba c2_neutral at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¿Tan lejos?"

        show yotsuba c2_neutral at pj_calla(0.72)
        show raiha preocupada at pj_habla(0.25)
        with disolucion_lenta

        raiha "¡Me lo dejé ahí!"

        narrador "Nadie dijo nada durante un momento largo."

        mc "Es una caja con herramientas de mi padre."

        show raiha preocupada at pj_calla(0.25)
        show yotsuba c2_sonriendo at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¡Ah! ¡Pues dile que las herramientas llevan chaqueta!"

        narrador "Raiha empujó la manga con el pie, el de verdad, hasta que dejó de verse."

    elif escondite_cap2 == "nada":

        narrador "Yotsuba miró la mesa. En la mesa había cinco cajas en fila."

        show raiha hablando at pj_calla(0.25)
        show yotsuba c2_neutral at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¿Y eso?"

        show yotsuba c2_neutral at pj_calla(0.72)
        with disolucion_lenta

        narrador "Raiha me miró. Yo miré a Raiha. Ninguno de los dos traía nada preparado."

        mc "Es... trabajo de mi padre."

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

        narrador "Rebotó una vez, para probarlo. Algo hizo «crac»."

        show yotsuba c2_neutral at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¿Qué fue eso?"

        mc "Mi rodilla."

        yotsuba "¿Tu rodilla? ¡Eso es grave! ¡Levántate, que te enseño a estirar!"

        narrador "Me tuvo un minuto entero con una pierna agarrada por detrás."

        mc_pensamiento "Me dejé. Mientras me estiraba a mí, no estaba sentada encima de los regalos."

    ## --- La invitación -----------------------------------------------------------------

    if escondite_cap2 == "refrigerador":

        narrador "Después dejó el vaso y se puso muy seria."

    else:

        narrador "Después se levantó, se sacudió el overol y se puso muy seria."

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

    narrador "Era verdad. Al lado había un dibujo gris, con ojos, muy hecho a mano."

    raiha "¿Es una berenjena?"

    yotsuba "¡Es el tiburón ballena!"

    raiha "¡Ah! ¡Claro! ¡Eso dije!"

    narrador "Raiha abrió el sobre despacio, para no romperlo, y leyó en voz alta."

    raiha "«Para Raiha. Invitada especial. Mañana es nuestro cumpleaños. Hay hamburguesas.»"

    yotsuba "Lo de las hamburguesas lo hizo poner Itsuki."

    raiha "...¿Invitada especial?"

    yotsuba "Te lo dije en la puerta del acuario. ¿Te acuerdas?"

    raiha "Pensé que era de esas cosas que dicen los mayores."

    yotsuba "No. Era en serio. Lo apunté ese día."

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

    narrador "Al ponerse de pie, algo le sonó en el overol. El llavero de Raiha."

    show yotsuba c2_sonriendo at pj_calla(0.72)
    show raiha hablando at pj_habla(0.25)
    with disolucion_lenta

    raiha "¡Todavía lo tienes!"

    show raiha hablando at pj_calla(0.25)
    show yotsuba c2_neutral at pj_habla(0.72)
    with disolucion_lenta

    yotsuba "Te dije que te lo devolvía cuando supiera qué quiero."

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

        mc_pensamiento "Sabía perfectamente qué cosa era. La llevé dibujada en la muñeca hasta que se borró sola."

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

        mc_pensamiento "Aquel día yo le cuidé el algodón de azúcar. De eso no hablamos ninguno de los dos."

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

        yotsuba "...Qué rápido lo haces."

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

    narrador "Me despegó de la camisa un trozo de cinta. Pegado a la cinta venía un trozo de papel blanco."

    narrador "Con una campanita. Y tres palabras."

    yotsuba "«...ivan los novios»."

    play music cotidiano fadeout 1.0 fadein 1.0

    narrador "Nadie respiró."

    if escondite_cap2 == "nada" and marca_beat("yotsuba") == "calida":

        show yotsuba c2_sonrojada at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¿Y... y esta de quién es? ¿De cuál de las cinco?"

        mc "De ninguna. Sobró."

        yotsuba "Entonces no la echa de menos nadie."

        narrador "La dobló por la mitad, muy despacio, y se la guardó en el bolsillo del overol."

        mc_pensamiento "Fui a pedírsela. Y descubrí que prefería que la tuviera ella."

    elif escondite_cap2 == "nada" and marca_beat("yotsuba") == "fria":

        show yotsuba c2_sonriendo at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¡Se te cayó un trozo de boda, tutor!"

        mc "No es mía."

        yotsuba "¡Pues felicidades igual!"

        narrador "Me lo devolvió con una pequeña reverencia."

    elif escondite_cap2 == "nada":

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

        narrador "La dobló por la mitad, muy despacio, y se la guardó en el bolsillo del overol."

        mc_pensamiento "Fui a pedírsela. Y descubrí que prefería que la tuviera ella."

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

        yotsuba "¡Ah! Hoy es impar. Te toca a ti."

        mc "Falta 1."

        show yotsuba c2_sonriendo at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¡Perfecto! Y mañana no le toca a nadie. ¡Mañana es!"

    else:

        show raiha preocupada at pj_calla(0.25)
        show yotsuba c2_saludando at pj_habla(0.72)
        with disolucion_lenta

        yotsuba "¡Falta 1! ¡Que nadie se duerma tarde!"

        show yotsuba c2_saludando at pj_calla(0.72)
        show raiha hablando at pj_habla(0.25)
        with disolucion_lenta

        raiha "¡Falta 1!"

        mc_pensamiento "Ya eran dos contando en voz alta. Y a una la tenía viviendo en casa."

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

    mc_pensamiento "Yotsuba sabe quién ha dormido mal con mirarle la cara. Claro que se dio cuenta."

    mc_pensamiento "Y se fue corriendo para que no se le notara."

    jump cap2_vispera_m4


################################################################################
##  MOV. 4 · LOS TRES QUE FALTAN
################################################################################

## El «cerrar la libreta» del Cap. 1: con dos cajas ya resueltas, el jugador puede ir
## rápido. True: los tres collages que quedan no salen; los diálogos sí. [NUEVA]
default vispera_rapida = False

label cap2_vispera_m4:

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

        narrador "Recogimos las cajas de debajo de la mesa. Una tenía la marca de una zapatilla."

        show raiha preocupada at pj_habla(0.5)
        with disolucion_lenta

        raiha "¡La pisó!"

        mc "La pateó."

        show raiha regano at pj_habla(0.5)
        with disolucion_lenta

        raiha "¡Eso es peor!"

        mc "Tranquila. Casi parece una campanita más."

    elif escondite_cap2 == "nada":

        narrador "Volvimos a sentarnos delante de las cajas. Una había quedado torcida."

        mc "¿Cinco hermanas, Raiha?"

        show raiha regano at pj_habla(0.5)
        with disolucion_lenta

        raiha "¡No se me ocurrió otra cosa! ¡Llevo toda la tarde envolviéndoles regalos!"

        mc "Le pudiste decir cuatro."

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

    narrador "Apartamos las de Nino e Ichika, que ya tenían nombre. Eran más de las nueve y media."

    menu:

        mc_pensamiento "Quedaban tres cajas. Y mañana había que madrugar."

        "Con calma. Una por una.":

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

    narrador "Le di unos golpecitos a la tercera caja con los nudillos. Sonó a hueco."

    mc "Una caja dentro de otra caja. Itsuki."

    show raiha hablando at pj_habla(0.5)
    with disolucion_lenta

    raiha "¡La del almuerzo! ¡Le va a encantar!"

    narrador "Se quedó pensando. La sonrisa se le fue torciendo."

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

    narrador "Raiha miró la caja. Miró el tubo de cartón. Miró el trozo de cinta que llevaba en el codo."

    show raiha preocupada at pj_habla(0.5)
    with disolucion_lenta

    raiha "...Le llevo la comida en la mía, y que la cambie ella de caja."

    mc "Itsuki no va a esperar a cambiarla de caja."

    show raiha hablando at pj_habla(0.5)
    with disolucion_lenta

    raiha "¡Pues que se la coma en la mía! ¡Mejor! ¡Así repite!"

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

    if escondite_cap2 == "refrigerador":

        narrador "Era la que olía a nabo."

        mc_pensamiento "De cinco cajas, el nabo tuvo que aplastarlo justo la de Yotsuba."

    elif escondite_cap2 == "mesa":

        narrador "Era la de la marca de zapatilla."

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

    narrador "Se la puso en la oreja y la sacudió. Tintineó."

    raiha "¿Una campana? ¿Una llave? ¿¡Le compraste una casa!?"

    mc "Con mi sueldo me alcanza para el timbre."

    narrador "Fui a guardar los recibos. Se me cayó un papel azul y Raiha lo recogió antes que yo."

    ## --- CG · la entrada del acuario --------------------------------------------------------------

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

    raiha "Entonces mañana ya puede devolverme el mío. Y tenemos las dos el mismo."

    scene bg_sala
    show raiha hablando at pj_calla(0.5)
    with fade

    narrador "Lo dijo muy contenta. Se le había olvidado que estaba enojada conmigo."

    call vispera_collage_yotsuba from _call_vispera_collage_yotsuba

    ## --- mc_motivo: por qué gasta su sueldo --------------------------------------------------------

    play music hogar fadeout 1.5 fadein 1.5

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

    narrador "No me estaba regañando. Lo quería saber."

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

        raiha "O sea que hiciste trampa."

        mc "Tres noches de trampa."

    else:

        mc "Acepté este trabajo por el dinero. Eso ya lo sabes."

        show raiha hablando at pj_habla(0.5)
        with disolucion_lenta

        raiha "Se te notaba en la cara."

        mc "Aquí el dinero siempre ha sido para tapar agujeros. El banco, la luz, tus zapatos."

        mc "Este mes sobró un poco. Y no me puse a buscar el siguiente agujero."

        raiha "¿Y qué hiciste?"

        mc "Me acordé de que Nino no tenía con qué cortar el pan."

        raiha "...Eso también es un agujero."

        mc "Sí. Pero este me dio gusto taparlo."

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

    scene bg_sala
    show raiha hablando at pj_calla(0.25)
    show isanari neutral at pj_calla(0.73)
    with dissolve

    play music cotidiano fadeout 1.5 fadein 1.5

    narrador "Mi padre se subió las gafas de sol a la frente para leer mejor. Eran casi las diez."

    narrador "Leyó la primera caja. Leyó la segunda. Las leyó las cinco. Todas decían lo mismo."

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

    isanari "Entonces a esto venían tantas salidas."

    mc "¿Qué salidas?"

    if contar_ramas_cap("calida", 2) > 0:

        show isanari neutral at pj_habla(0.73)
        with disolucion_lenta

        narrador "Se puso a contar con los dedos."

        if ichika_visitada_cap2 and ichika_rama_cap2 == "calida":

            isanari "La lámpara encendida hasta las dos de la mañana."

        if nino_visitada_cap2 and nino_rama_cap2 == "calida":

            isanari "El cuello de la camisa. Una tarde volviste con él perfecto. Tú no sabes doblarte el cuello."

        if miku_visitada_cap2 and miku_rama_cap2 == "calida":

            isanari "Los tambores. Ahora estudias con tambores."

        if yotsuba_visitada_cap2 and yotsuba_rama_cap2 == "calida":

            isanari "La semana que lavaste los platos con una sola mano."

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

        narrador "Intenté decir algo. No se me ocurrió nada. Y me sé todas las materias."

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

    isanari "Limpiando los lentes. Mañana tengo un trabajo."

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

    mc_pensamiento "Tendría que habérselas dado."

    isanari "¿Y ustedes a qué hora salen?"

    show isanari sonriendo at pj_calla(0.73)
    show raiha hablando at pj_habla(0.25)
    with disolucion_lenta

    raiha "¡Yo me levanto a las cinco!"

    show raiha hablando at pj_calla(0.25)
    show isanari neutral at pj_habla(0.73)
    with disolucion_lenta

    isanari "Qué horror. Yo salgo un poco después. A lo mejor nos cruzamos."

    narrador "Lo dijo mirando al techo. Mi padre solo mira al techo cuando está muy contento con algo."

    if yotsuba_beat_cap2 == "calida" and ichika_beat_cap2 == "calida" and miku_beat_cap2 == "calida":

        ## Siembra de la foto de la madre (premio de 3 de 3, G13). Solo con los tres beats cálidos.

        show isanari neutral at pj_calla(0.73)
        with disolucion_lenta

        narrador "Por la puerta abierta se veía su mesa de trabajo. Había algo plano debajo de un trapo limpio."

        mc "¿Y eso?"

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

    mc "Papá. ¿Tú dices que uno solo gasta dinero en la gente que quiere volver a ver?"

    show isanari neutral at pj_habla(0.73)
    with disolucion_lenta

    isanari "¿Yo? Yo digo que no gastes dinero."

    mc "Raiha dice que lo dices tú."

    narrador "Miró a Raiha. Después miró las cinco cajas, una por una."

    show isanari sonriendo at pj_habla(0.73)
    with disolucion_lenta

    isanari "Entonces lo digo yo."

    show isanari neutral at pj_habla(0.73)
    with disolucion_lenta

    isanari "Quédate ahí. No te muevas."

    ## --- CG · la foto de Isanari -------------------------------------------------------------------

    play music hogar fadeout 1.5 fadein 1.5

    scene cg_vispera_camara
    with obturador

    narrador "Volvió con la cámara. Pensé que iba a fotografiar los regalos. Me estaba apuntando a mí."

    mc "¿Qué haces?"

    isanari "Probar el flash. Para mañana."

    mc "Pruébalo con la pared."

    isanari "La pared no tiene cinta adhesiva en la oreja."

    narrador "Me toqué la oreja. Había cinta."

    isanari "Cinco regalos de boda, una niña dormida y mi hijo con cinta en la oreja. Esto no lo paga nadie."

    mc "Pues no la tomes."

    isanari "Por eso la tomo."

    narrador "No supe qué cara poner. Puse la de siempre."

    isanari "Esa no. Esa ya la tengo."

    mc "¿Cuál quieres?"

    isanari "La que traes últimamente."

    mc_pensamiento "No sabía de qué cara me hablaba."

    mc_pensamiento "Me puse a pensar en mañana. En las cinco abriendo cajas y leyendo «vivan los novios»."

    play sound audio.sfx_camara volume 1.5

    narrador "Clic."

    isanari "Esa."

    mc_pensamiento "Hacía años que mi padre no me sacaba una foto que no fuera para un documento."

    mc "¿Me cortaste la cabeza?"

    isanari "¿Por quién me tomas? Sales entero."

    mc_pensamiento "Era más de lo que podía decir la del acuario."

    ## --- Se van a dormir ------------------------------------------------------------------------------

    scene bg_sala
    show isanari sonriendo at pj_habla(0.5)
    with dissolve

    narrador "Se colgó la cámara al hombro y levantó a Raiha en brazos. Ella no soltó el sobre."

    isanari "Anda, acuéstate. Mañana tienes un día largo."

    mc "Es un cumpleaños."

    isanari "Son cinco."

    narrador "Se fue por el pasillo riéndose bajito, para no despertarla. Desde el fondo todavía se le oyó."

    isanari "Buenas noches, señor encantador."

    mc "Papá."

    ## --- El cuarto · Falta 1 -----------------------------------------------------------------------------

    scene bg_cuarto_mc
    with fade

    narrador "Me llevé las cinco cajas a mi cuarto y las puse en el escritorio, en fila."

    narrador "Nino, Ichika, Itsuki, Miku, Yotsuba. Cada nombre, apretado dentro de su campanita."

    mc_pensamiento "Hace dos meses tuve que apuntar esos cinco nombres en una libreta para no confundirlas."

    mc_pensamiento "Esta noche las reconocí con los ojos cerrados."

    narrador "Antes de acostarme abrí el cajón y saqué la copia del contrato. Busqué el 5 de mayo."

    narrador "No decía nada. Ni horario, ni tarifa, ni obligación de ir."

    mc_pensamiento "Lo volví a guardar."

    mc_pensamiento "Así que mañana iba porque quería."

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
##  TEXTO DE LOS COLLAGES (para U13)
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

    if nino_rama_beat == "calida":

        mc_pensamiento "Una vez me puso a cortar cebollas con ese cuchillo. No corta: aplasta. Lloré el doble."

    elif nino_rama_beat == "tibia":

        mc_pensamiento "En su cocina, lo único que me dejó tocar fue una taza. Al cuchillo no me dejó ni acercarme."

    else:

        mc_pensamiento "En su cocina no me ha dejado tocar nada. Y menos el cuchillo."

    mc_pensamiento "Cocina para cinco todos los días. Lo justo es que el cuchillo también ponga algo de su parte."

    ## FOTO 1 · cg_nino_acuario
    mc_pensamiento "La primera vez que la vi sin uniforme, estaba a oscuras, delante de un tanque de medusas."

    mc_pensamiento "Se arreglaba el pelo en el cristal. Me vio aparecer detrás y juró que miraba las medusas."

    mc_pensamiento "A Raiha le rehízo el moño en dos segundos y le pidió que no se lo contara a nadie."

    mc_pensamiento "Raiha aguantó hasta la cena."

    if nino_visitada_cap2:

        ## FOTO 2 · cg_nino_regateo
        mc_pensamiento "Después vino la calle comercial. Me dejó elegir dos tomates. Los dos volvieron a la caja."

        mc_pensamiento "Al verdulero le sacó 70 yenes de descuento. El hombre todavía se estará preguntando cómo."

        mc_pensamiento "Y ella tan contenta. Con las notas de los exámenes no se puso así."

        if gesto_cap2.get("nino") == "bolsas":

            mc_pensamiento "Le ordené las bolsas como me enseñó Raiha, con los tomates arriba. Eso no me lo corrigió."

        elif gesto_cap2.get("nino") == "lista":

            mc_pensamiento "Le fui tachando la lista de compras. Me dijo que tachaba torcido. Sigo practicando."

        elif gesto_cap2.get("nino") == "dulce":

            mc_pensamiento "Le compré una manzana acaramelada. Dijo que le faltaba dulce. No dejó ni el palito."

        ## FOTO 3 · cg_nino_mancha
        mc_pensamiento "Y entonces dejó de regañarme y me enseñó una tarjeta vieja, con la letra de su madre."

        mc_pensamiento "La última línea no se podía leer. Encima había una mancha, y en la mancha, un dedo pequeño."

        mc_pensamiento "Cinco niñas metiendo la mano donde no debían. Cualquiera de las cinco pudo ser."

        ## FOTO 4 · cg_nino_toldo
        mc_pensamiento "Había regañado al tomate, al verdulero y a mí. A la tarjeta la agarraba con dos dedos."

        mc_pensamiento "Me pidió una respuesta. «Eres el tutor.» Y yo de hamburguesas solo sé comerlas."

        if nino_rama_cap2 == "calida":

            mc_pensamiento "Así que le pregunté a qué sabían. Se puso a recordar y se le olvidó estar enojada."

            mc_pensamiento "«Dulces. Al final, no al principio.» Era miel. La encontró ella sola, frasco por frasco."

            mc_pensamiento "Escribió la receta detrás de la lista de compras: «Una cucharada de miel. La que me salga»."

            ## FOTO 5 · cg_nino_cuello
            mc_pensamiento "En la puerta de su casa me agarró del cuello de la camisa. Pensé que me iba a pegar."

            mc_pensamiento "Me lo estaba arreglando. Y dijo que así me veía guapo."

            mc_pensamiento "Se puso roja. Yo también, pero ella estaba ocupada mirando para otro lado."

            mc_pensamiento "Desde entonces intento doblarme el cuello igual que ella. No me sale."

            mc_pensamiento "Mañana me pongo esa camisa. Y espero que me salga fatal."

        elif nino_rama_cap2 == "tibia":

            mc_pensamiento "Así que preguntamos puesto por puesto. El verdulero, al vernos volver, se escondió."

            mc_pensamiento "Era miel. Una cucharada rasa. Ella apuntó «rasa» y lo subrayó dos veces."

            mc_pensamiento "Iba tan contenta que empezó a contarme qué hacían las cinco mientras su madre cocinaba."

            mc_pensamiento "Se calló a la mitad. «Olvídalo», dijo."

            mc_pensamiento "Con lo que me gusta discutirle, y justo ese día le hice caso."

            mc_pensamiento "Mañana se lo pregunto. Si tengo la boca llena de su comida, no me puede echar."

        else:

            mc_pensamiento "Así que le dije que comprara un sobre de condimento. De los que ya traen de todo."

            mc_pensamiento "Leyó los ingredientes en voz alta, en inglés, sin trabarse. Uno era miel."

            mc_pensamiento "Me dio las gracias. «Muy eficiente.» Nino nunca me ha dado las gracias sin insultarme antes."

            mc_pensamiento "Tendría que haber sospechado ahí."

            mc_pensamiento "La tarjeta de su madre se fue en una bolsa, entre la leche y los huevos."

            mc_pensamiento "Desde ese día, los sobres de sopa de mi casa me caen mal."

    else:

        mc_pensamiento "Cuando buscaba a alguien que le cargara las bolsas, le dije que no. A Nino. Y sigo vivo."

        mc_pensamiento "Ayer volvió de comprar, abrió el refrigerador y contó los huevos que faltaban. De un vistazo."

        mc_pensamiento "No preguntó quién había sido. Dijo que no quería saber nada y abrió la ventana."

        mc_pensamiento "La abrió para que las demás no lo olieran. Protestando, pero la abrió."

        mc_pensamiento "Alguien así se merece por lo menos un cuchillo que corte."

        mc_pensamiento "Mañana por fin pruebo su comida. Me voy a sentar lejos del cuchillo, por si acaso."

    ## U13: cerrar la página de Nino.

    return


label vispera_collage_ichika:

    ## U13: abrir la página de Ichika. Con cita, las 4 fotos (y la 5.ª); sin cita, no se abre: solo sus líneas.

    mc_pensamiento "La he visto dormida en tres sitios distintos del instituto. Ninguno era cómodo."

    ## FOTO 1 · cg_ichika_acuario
    mc_pensamiento "Por eso en el acuario casi no la reconozco. Estaba en la última grada, sola y bien despierta."

    mc_pensamiento "Miraba ensayar a los delfines. Había uno que fallaba el salto y le daban el pescado igual."

    mc_pensamiento "Dijo que en los ensayos premian por intentarlo. En la función, solo si sale."

    mc_pensamiento "Hablaba del delfín. O eso quiso que creyera."

    if ichika_visitada_cap2:

        ## FOTO 2 · cg_ichika_escena
        mc_pensamiento "Un día me escribió cuatro palabras, y media hora después yo estaba encima de un escenario."

        mc_pensamiento "Hice del que se queda cuidando un faro. Leí en voz alta hasta lo de «entra por la izquierda»."

        mc_pensamiento "Me hizo repetir la entrada seis veces. Con dos bastaba. Se estaba divirtiendo."

        if gesto_cap2.get("ichika") == "luz":

            mc_pensamiento "Le apagué la sala entera y le dejé solo el foco. Dijo que me iba a robar la idea."

        elif gesto_cap2.get("ichika") == "publico":

            mc_pensamiento "Me senté en medio de la sala a mirarla. Hizo la escena completa para una sola persona."

        elif gesto_cap2.get("ichika") == "apunte":

            mc_pensamiento "Le anoté en el guion cuál era la toma buena. Lo leyó dos veces y dobló la esquina de la hoja."

        ## FOTO 3 · cg_ichika_esperando
        mc_pensamiento "Hasta que llegó a una frase que no le salía. No sabía si era del personaje o suya."

        mc_pensamiento "Se quedó debajo del foco y me pidió que dijera algo. Ella, que habla por los dos."

    ## FOTO 4 · cg_ichika_cuadro (solo con cita)
    mc_pensamiento "En el restaurante llegó tarde. Yo iba por la tercera servilleta y todavía no cuadraba nada."

    mc_pensamiento "Seis días, cinco hermanas y ni una sola calculadora. Lo cuadró en lo que tarda un postre."

    mc_pensamiento "Y en medio escondió su única tarde libre, con letra pequeña, para que nadie la viera."

    mc_pensamiento "Le pregunté si estaba cansada. «Dormí siete», me dijo. «Siete y media.»"

    if ichika_beat_cap2 == "calida":

        mc_pensamiento "Esa tarde se la taché. Fue ayer. Ojalá no haya hecho absolutamente nada."

    elif ichika_beat_cap2 == "tibia":

        mc_pensamiento "Le quité lo de decorar, y en ese hueco puso otro ensayo. Hoy lo pensé con cada globo."

    else:

        mc_pensamiento "Se la pasé a limpio cinco veces, con buena letra. Fue ayer. Le tocó ensayar sola, claro."

    if ichika_visitada_cap2:

        if ichika_rama_cap2 == "calida":

            mc_pensamiento "Pero yo me quedo con la tarde del escenario. Le repetí mi línea, me callé y esperé."

            mc_pensamiento "La dijo mal. Bajito, sin voz de actriz. De toda la tarde, fue la única que me creí."

            ## FOTO 5 · cg_ichika_salon_vacio
            mc_pensamiento "Y cuando ya no quedaba nadie, la volvió a decir. Mirándome a mí."

            mc_pensamiento "«No me esperes despierto. Pero déjame la luz prendida.»"

            mc_pensamiento "Le pregunté si eso era del guion. «Adivina», me dijo."

            mc_pensamiento "Ya lo adiviné. Lo que no sé es cómo se contesta a eso sin un guion en la mano."

            mc_pensamiento "Mientras tanto, dejo la lámpara encendida hasta tarde."

            mc_pensamiento "Papá ya preguntó por el recibo de la luz."

        elif ichika_rama_cap2 == "tibia":

            mc_pensamiento "Aquella frase la salvamos riéndonos. Le dije que yo tampoco me creía la mía."

            mc_pensamiento "Hicimos la escena con voz de telenovela. Al día siguiente me dolía la cara."

            mc_pensamiento "A la salida quiso decirme algo de la frase. Le dio la risa y dijo que no era nada."

            mc_pensamiento "Me invitó al estreno. «Si te acuerdas.» Lo apunté esa misma noche, en dos sitios."

            mc_pensamiento "Uno es el refrigerador. Raiha ya me preguntó si en el teatro venden palomitas."

        else:

            mc_pensamiento "Aquella frase la arreglé yo. Le dije que era un guion y que lo dijera como estaba escrito."

            mc_pensamiento "Le salió perfecta. Me lo dijo dos veces, por si no me había quedado claro."

            mc_pensamiento "Al despedirse me estrechó la mano. Hasta el conserje nos miró raro."

            mc_pensamiento "En la tienda había un cronómetro para ensayar. Lo tuve en la mano. Era justo mi estilo."

            mc_pensamiento "Lo dejé en su sitio y volví por el antifaz."

    else:

        mc_pensamiento "Me ofreció un papel libre en su obra y no fui. Seguro que para la obra fue una suerte."

        mc_pensamiento "Así que no sé cómo actúa de verdad. Solo la he visto hacer de persona descansada."

        mc_pensamiento "Ese papel se lo sabe muy bien. Seguro que lleva años con él."

        mc_pensamiento "A ver si con esto me perdona. Al mediodía."

    ## U13: cerrar la página de Ichika.

    return


label vispera_collage_itsuki:

    if vispera_rapida:

        return

    ## U13: abrir la página de Itsuki. Con cita, las 4 fotos (y la 5.ª); sin cita, no se abre: solo sus líneas.

    if eco_almuerzo == "curry":

        mc_pensamiento "La primera vez que comimos juntos fue en la azotea. Raiha puso curry. No dejó ni la salsa."

    elif eco_almuerzo == "cafe":

        mc_pensamiento "La primera vez que comimos juntos fue en la azotea. Yo solo quería un café. Raiha acertó."

    elif eco_almuerzo == "nada":

        mc_pensamiento "La primera vez que comimos juntos fue en la azotea. Era doble porción. Me tocó media."

    else:

        mc_pensamiento "La primera vez que comimos juntos fue en la azotea, de la caja de Raiha. A mí me tocó mirar."

    mc_pensamiento "«Un bocado», dijo. Fueron cuatro. Ninguno de los dos lo mencionó."

    ## FOTO 1 · cg_itsuki_acuario
    mc_pensamiento "En el acuario estaba en la cafetería. Decía que era el mejor ángulo para ver los atunes."

    mc_pensamiento "Tenía un plato vacío, otro empezado y la vista fija en los peces. Todo muy científico."

    mc_pensamiento "Quisimos decirnos algo a la vez y nos callamos a la vez. Así llevábamos dos meses."

    if itsuki_visitada_cap2:

        ## FOTO 2 · cg_itsuki_puestos
        mc_pensamiento "Un sábado me citó para pagarme aquellos cuatro bocados. Cuatro. Ni uno más."

        mc_pensamiento "Paramos en seis puestos. Según sus cuentas, el resto fue investigación."

        mc_pensamiento "En el de las bolitas de pulpo la saludaron por su nombre. Ella se puso a mirar la plancha."

        if gesto_cap2.get("itsuki") == "bebida":

            mc_pensamiento "Le llevé un té frío. Me explicó que las bebidas no se apuntan, porque son líquidas."

        elif gesto_cap2.get("itsuki") == "servilleta":

            mc_pensamiento "Tenía salsa en la mejilla desde el primer puesto. No me perdona que tardara en decírselo."

        elif gesto_cap2.get("itsuki") == "bandeja":

            mc_pensamiento "Le sostuve una bandeja para que comiera tranquila. Me vigiló los fideos todo el rato."

        ## FOTO 3 · cg_itsuki_tachado
        mc_pensamiento "Lo que debe, lo escribe en una libreta. Lo que paga, lo tacha. Esa noche estaba todo tachado."

        mc_pensamiento "Todo menos una línea: «Disculpa». La del primer día. La nuestra."

        ## FOTO 4 · cg_itsuki_taburete
        mc_pensamiento "No la tachaba porque, si la tachaba, se le acababan los motivos para volver a citarme."

        mc_pensamiento "Eso no lo dijo. Se calló a la mitad. Y ella no deja nada a la mitad, ni siquiera lo mío."

        if itsuki_rama_cap2 == "calida":

            mc_pensamiento "Así que empecé yo. Le pedí perdón por lo del asiento. Me costó más que el examen nacional."

            mc_pensamiento "Ella también me pidió perdón, con reverencia. Taché yo la línea. Me salió torcida."

            mc_pensamiento "Ya no nos debíamos nada. Me quedé esperando a que se fuera. No se fue."

            ## FOTO 5 · cg_itsuki_pincho
            mc_pensamiento "Me hizo sitio a su lado y me dio el último pincho. Estaba frío."

            mc_pensamiento "Fui a apuntarlo por costumbre. Me cerró la libreta con su mano encima de la mía."

            mc_pensamiento "«Esto no lo apuntes.» No lo apunté. No hizo falta: me lo sé de memoria."

            mc_pensamiento "Raiha dice que, desde ese sábado, cada vez que huele a salsa pongo cara de tonto."

            mc_pensamiento "Le he dicho que es hambre."

        elif itsuki_rama_cap2 == "tibia":

            mc_pensamiento "Le ofrecí el último pincho a cambio de la disculpa. Se rió. La disculpa no se vende, dijo."

            mc_pensamiento "El pincho se lo comió igual. En dos bocados."

            mc_pensamiento "Después me dio un pastelito y no lo soltó. Yo tampoco. Terminamos hablando de farolillos."

            mc_pensamiento "La línea sigue abierta. Dice que hasta que sepa con qué se paga."

            mc_pensamiento "Espero que no le sirva una caja de almuerzo. Me gusta que todavía me deba algo."

        else:

            mc_pensamiento "Yo pagué los seis puestos, para quedar a mano. Me pareció todo un detalle."

            mc_pensamiento "Me devolvió el precio exacto de cuatro pinchos. En monedas, puestas en fila."

            mc_pensamiento "Y escribió «saldado» cruzando la página entera, con la disculpa debajo."

            mc_pensamiento "Desde entonces es mi alumna más puntual. Llega a la hora, aprende y se va a la hora."

            mc_pensamiento "La caja no es para quedar a mano. Al contrario. A ver si así me vuelve a deber algo."

    else:

        mc_pensamiento "Me quiso devolver esos cuatro bocados y le dije que otro día. Todavía no ha llegado otro día."

        mc_pensamiento "En el restaurante puso una sola condición: que nadie tocara las horas de comer."

        mc_pensamiento "Y de regalo pidió un pastel entero para ella sola. Nadie se rió. Sabíamos que iba en serio."

        mc_pensamiento "Con caja propia, por lo menos, la mía va a estar a salvo."

        mc_pensamiento "Aunque ya me había acostumbrado a llevar cuatro bocados de más."

    ## U13: cerrar la página de Itsuki.

    return


label vispera_collage_miku:

    if vispera_rapida:

        return

    ## U13: abrir la página de Miku. Con cita, las 4 fotos (y la 5.ª); sin cita, no se abre: solo sus líneas.

    ## FOTO 1 · cg_miku_acuario
    mc_pensamiento "En el acuario estaba sola con el pez más feo. Llevaba media hora leyendo el mismo cartel."

    mc_pensamiento "Me contó que lo daban por extinguido y que al pez le daba igual. Por eso le cae bien."

    mc_pensamiento "Raiha preguntó si era más viejo que papá. «Un poco más», dijo Miku. Y se tapó la risa."

    if miku_visitada_cap2:

        ## FOTO 2 · cg_miku_armadura
        mc_pensamiento "Después me invitó al museo. Le sobraba una entrada. La había comprado para que sobrara."

        mc_pensamiento "Alquilé una audioguía. Me duró un minuto. Miku la corrigió antes de que terminara la frase."

        mc_pensamiento "El pelo del casco es de yak. Nunca me va a servir para nada y no se me va a olvidar jamás."

        if gesto_cap2.get("miku") == "silencio":

            mc_pensamiento "Leímos juntos una carta de hace más de 400 años. Yo no entendí ni una letra. Me quedé igual."

        elif gesto_cap2.get("miku") == "mapa":

            mc_pensamiento "Le numeré en el mapa todo lo que me explicó. No lo guardó en el bolso. Fue al bolsillo."

        elif gesto_cap2.get("miku") == "foto":

            mc_pensamiento "Le saqué una foto hablando sola con una vitrina. Me pidió que la borrara. Solo una vez."

        ## FOTO 3 · cg_miku_mirada
        mc_pensamiento "Delante del estandarte se le juntó gente a escuchar. Vio tantas caras que se quedó sin voz."

        mc_pensamiento "Le faltaba una palabra. No la buscó en el estandarte. Me buscó a mí."

    ## FOTO 4 · cg_miku_tenedor (solo con cita)
    mc_pensamiento "Y ayer me sentó en la cocina delante de un pastel negro. «Pruébalo tú.»"

    mc_pensamiento "Había dos frascos iguales, uno de azúcar y otro de sal. Eligió con mucha seguridad."

    if miku_beat_cap2 == "calida":

        mc_pensamiento "Le puse un trozo delante y lo probó. Nunca había visto a nadie reírse así de algo tan malo."

    elif miku_beat_cap2 == "tibia":

        mc_pensamiento "Me comí el trozo entero sin decir nada. Hoy a mediodía todavía tenía sed."

    else:

        mc_pensamiento "Le dije los grados y los minutos. El segundo le salió perfecto. No quiso probarlo."

    mc_pensamiento "No se lo he contado a nadie. Raiha me olió la camisa y me preguntó si me había quemado."

    if miku_visitada_cap2:

        if miku_rama_cap2 == "calida":

            mc_pensamiento "En el museo le bajé la mano de los audífonos. La tenía helada. Tardé en soltársela."

            mc_pensamiento "Le hice una pregunta y me contestó a mí. Después, a todos. Terminó de guía y con aplausos."

            ## FOTO 5 · cg_miku_banco
            mc_pensamiento "Afuera se sentó en un banco, se puso los audífonos y apoyó la cabeza en mi hombro."

            mc_pensamiento "«No te muevas. Así se oye.» Sonaban tambores. No me moví en tres canciones."

            mc_pensamiento "Se me durmió el brazo entero. Ni se me ocurrió decírselo."

            mc_pensamiento "Ahora pongo esa música para estudiar. No estudio nada."

            mc_pensamiento "Pero voy a caballo."

        elif miku_rama_cap2 == "tibia":

            mc_pensamiento "En el museo me inventé que nos esperaban y la saqué de ahí. Nos esperaba una sala de platos."

            mc_pensamiento "Estuvimos un buen rato mirando platos. A ninguno de los dos nos interesan los platos."

            mc_pensamiento "A la salida se quitó los audífonos y casi me los da. «Nada. Otro día.»"

            mc_pensamiento "Desde entonces, cada vez que se los toca, dejo lo que esté haciendo. Por si hoy es otro día."

        else:

            mc_pensamiento "En el museo contesté yo por ella. «En 1561.» Un señor lo apuntó, muy agradecido."

            mc_pensamiento "El señor se fue contento. A mí Miku no volvió a contarme nada en toda la tarde."

            mc_pensamiento "Esa noche busqué lo del yak. Tenía razón ella. Me dieron ganas de llamar al museo."

            mc_pensamiento "A ver si con la lupa vuelve a explicarme algo. Y esta vez no pienso saberme la fecha."

    else:

        mc_pensamiento "Le sobraba una entrada para el museo y no la acepté. No sé si fue sola. No me lo ha dicho."

        mc_pensamiento "Pero ayer, con la cocina oliendo a quemado, me contó que la castella llegó en barco."

        mc_pensamiento "Los portugueses, Takeda, 400 años. Y detrás, el horno empezando a echar humo."

        mc_pensamiento "Me gustaría oírla hablar así de algo que no se esté quemando."

    ## U13: cerrar la página de Miku.

    return


label vispera_collage_yotsuba:

    if vispera_rapida:

        return

    ## U13: abrir la página de Yotsuba. Con cita, las 4 fotos (y la 5.ª); sin cita, no se abre: solo sus líneas.

    ## FOTO 1 · cg_yotsuba_acuario
    mc_pensamiento "Aquel domingo nos esperó 43 minutos en la puerta, para que no llegáramos y no hubiera nadie."

    mc_pensamiento "No los contó a propósito. Dice que se cuentan solos."

    mc_pensamiento "Diez minutos después, Raiha iba de su mano y a mí me habían dejado atrás a los dos."

    if yotsuba_visitada_cap2:

        ## FOTO 2 · cg_yotsuba_montana_rusa
        mc_pensamiento "Otro día me llevó a un parque de diversiones. Yo no había ido nunca. Me lo notó en la cara."

        mc_pensamiento "Ella contaba los escalones, la fila y los «clac». Yo contaba las veces que la pillaba."

        mc_pensamiento "En la segunda curva dejé de contar. Y de ver. Me desperté en una banca. Ella me daba aire."

        if gesto_cap2.get("yotsuba") == "aire":

            mc_pensamiento "Después le di aire yo a ella, con el mismo mapa. Protestó mucho y no se movió de ahí."

        elif gesto_cap2.get("yotsuba") == "boleto":

            mc_pensamiento "Le apunté las tres veces detrás del boleto. «¡Guárdalo!», me dijo. Está en mi cajón."

        elif gesto_cap2.get("yotsuba") == "reloj":

            mc_pensamiento "Me quité el reloj y le dije que la hora la llevaba ella. No supo qué decir. Yotsuba."

        ## FOTO 3 · cg_yotsuba_enviar
        mc_pensamiento "Y entonces le escribió el club. Dijo que sí antes de terminar de leer el mensaje."

        mc_pensamiento "Se quedó con el dedo encima de «Enviar» y me preguntó a mí si me parecía bien."

    ## FOTO 4 · cg_yotsuba_lista (solo con cita)
    mc_pensamiento "Hace un mes hizo la lista de los regalos. Cuatro nombres. El suyo no estaba."

    mc_pensamiento "«Yo voy en el calendario», me dijo. Y me contó por qué había empezado a contar."

    if yotsuba_beat_cap2 == "calida":

        mc_pensamiento "Así que este año el calendario lo llevé yo. 29 números. Ella los revisó todos, uno por uno."

    elif yotsuba_beat_cap2 == "tibia":

        mc_pensamiento "Nos repartimos los días. Se acordó siempre de los suyos. De los míos también."

    else:

        mc_pensamiento "Yo le hice el presupuesto. Quedó muy bien. Lo del calendario lo siguió haciendo sola."

    if yotsuba_visitada_cap2:

        if yotsuba_rama_cap2 == "calida":

            mc_pensamiento "En el parque le pregunté qué quería hacer ella. Se quedó sin saber dónde poner las manos."

            mc_pensamiento "Quiso subir a la rueda de la fortuna. En toda la subida no dijo ni un número."

            ## FOTO 5 · cg_yotsuba_rueda
            mc_pensamiento "Arriba me pidió la muñeca y me dibujó un corazón. Era lo único que quería ese día para ella."

            mc_pensamiento "Me duró cuatro días. En esos cuatro días me lavé las manos de una manera muy rara."

            mc_pensamiento "Cuando se borró, todavía me miraba la muñeca para saber la hora. Llevaba el reloj en la otra."

            mc_pensamiento "Así que sí. Pagué una entrada entera para comprar un llavero."

            mc_pensamiento "Habría pagado dos."

        elif yotsuba_rama_cap2 == "tibia":

            mc_pensamiento "Le dije que fuera tranquila, y me dejó a cargo de un algodón de azúcar."

            mc_pensamiento "Lo cuidé una hora. Después me comí la mitad. Con mucho remordimiento."

            mc_pensamiento "Volvió de noche, despeinada, sacó el rotulador y me pidió la muñeca. Y le vibró el celular."

            mc_pensamiento "«Mejor otro día.» Me tapó el rotulador en la cara."

            mc_pensamiento "Desde entonces, cuando saca un rotulador, me remango. Por ahora solo ha escrito fechas."

        else:

            mc_pensamiento "Le busqué el bus más rápido. Ocho minutos. Se me dan muy bien los buses."

            mc_pensamiento "Ella corrió, quedó segunda y me escribió para darme las gracias por el bus."

            mc_pensamiento "Yo volví a casa con un boleto que era suyo y que casi no usé."

            mc_pensamiento "Esta vez hice yo el viaje. Y ni miré a qué hora salía el tren."

    else:

        mc_pensamiento "Me ofreció una entrada para el parque. Le dije que no. Me dio las gracias por contestar."

        mc_pensamiento "Y siguió sonriendo. Con el llavero hizo exactamente lo mismo."

        mc_pensamiento "Yotsuba sonríe igual cuando algo le da igual que cuando no. Tardé dos meses en verlo."

        mc_pensamiento "Por eso esta vez no le voy a preguntar si lo quiere. Se lo doy y ya."

    ## U13: cerrar la página de Yotsuba.

    return

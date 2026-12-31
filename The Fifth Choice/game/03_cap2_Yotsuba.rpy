################################################################################
##  03_cap2_Yotsuba.rpy — Cita de Yotsuba · «Un día sin cuenta» (G02)
##
##  MOV. 1 · Llegada
##  MOV. 2 · La cita (las pilladas y la montaña rusa) + menú de gesto
##  MOV. 3 · La Grieta (el mensaje del club)
##  MOV. 4 · La Decisión (decision_peso, 3 ramas)
##  MOV. 5 · Lo que queda de la tarde
##  MOV. 6 · Despedida (CG 5 de la rueda de la fortuna, solo en la cálida)
##
##  Se llama desde cap2_hub (03_cap2_hubs.rpy) y vuelve con return.
##  Lee:     rama_de("yotsuba"), yotsuba_visitada_cap1, e6_domingo, e6_domingo_hermana,
##           yotsuba_beat_cap2 (si el beat ya pasó, una pillada más en el Mov. 2)
##  Escribe: yotsuba_rama_cap2, yotsuba_visitada_cap2, desaires_cap2 (Mov. 4),
##           gesto_cap2["yotsuba"] (Mov. 2) y los puntos con sumar_punto
##           (cálida 3, tibia 1, fría 0). El menú de gesto no suma puntos.
##  Guion:   docs/CAPITULO_2/CAP2_DEFINICION.md §5.
##
##  Términos del texto: «parque de diversiones», «rueda de la fortuna», «overol»,
##  «fila». «Rotulador» se mantiene porque es el término ya publicado en el Cap. 1.
##  Números: los largos van en cifras (104, 360, 1:14); las pilladas del MC, en letras.
################################################################################

## --- [NUEVO] Assets de la cita (rutas propuestas; Code las confirma) ----------

## Fondo: dentro del parque de diversiones, de día. Puestos, la montaña rusa y la
## rueda de la fortuna al fondo. Sirve para toda la cita (la entrada sale en el CG 1).
image bg_parque_diversiones = "images/bg/cap2_citas/parque_diversiones.webp"

## CG 1 · Llegada (sección de Yotsuba en la Galería). Plano POV, sin el MC.
## Yotsuba delante del arco de la entrada, con un boleto en alto en cada mano y una
## sonrisa enorme. El llavero del tiburón ballena colgando de la hebilla del tirante.
## La rueda de la fortuna al fondo, a la derecha.
image cg_yotsuba_entradas = "images/cg/cap2_citas/yotsuba_entradas.webp"

## CG 2 · La cita (sección de Yotsuba). El carrito pasando la cima, visto desde la
## cámara de la atracción: Yotsuba con los brazos arriba, riéndose a carcajadas. El MC
## a su lado, cortado por el borde izquierdo: solo el brazo (manga corta azul marino).
## Sin cara ni pelo.
image cg_yotsuba_montana_rusa = "images/cg/cap2_citas/yotsuba_montana_rusa.webp"

## CG 3 · La Grieta (sección de Yotsuba). Plano POV, sin el MC. Yotsuba en la fila
## de las tazas, mirando el celular con las dos manos; el llavero cuelga del celular.
## La sonrisa, más pequeña. Detrás, las tazas y la rueda de la fortuna.
image cg_yotsuba_celular = "images/cg/cap2_citas/yotsuba_celular.webp"

## CG 4 · La Decisión (sección de Yotsuba). Plano POV, sin el MC. Yotsuba ya fuera de
## la fila, con el brazo estirado y el celular en alto; el llavero cuelga como el
## cronómetro de cg_yotsuba_cronometro (Cap. 1). Sonrisa entera.
image cg_yotsuba_enviar = "images/cg/cap2_citas/yotsuba_enviar.webp"

## CG 5 · Momento cálido (sección de Yotsuba). Solo en la rama cálida. Tono romántico.
## Dentro de la cabina de la rueda de la fortuna, arriba del todo, al atardecer; luz
## naranja por la ventana. Yotsuba, sonrojada hasta las orejas, le sujeta la mano al MC
## con una mano y con la otra le dibuja un corazón en la muñeca derecha (sin reloj),
## mirando la muñeca. Del MC solo se ven el antebrazo y la mano, entrando por la
## esquina del cuadro.
image cg_yotsuba_rueda = "images/cg/cap2_citas/yotsuba_rueda.webp"

## Fondo del atardecer (misma imagen, tono de tarde; igual que la pista del Cap. 1).
image bg_parque_diversiones_atardecer = Transform(
    "images/bg/cap2_citas/parque_diversiones.webp",
    matrixcolor = BrightnessMatrix(-0.05) * SaturationMatrix(0.9) * TintMatrix("#f2d2b8")
)

## Pista nueva de la cita: suena de la Llegada a la Grieta (CAP2_DEFINICION §10).
## Code puede moverla a 00_definiciones.rpy con las demás pistas.
define audio.cita_yotsuba = "<loop 27.887>audio/bgm/cap2/cita_yotsuba.ogg"


label cap2_cita_yotsuba:

    ############################################################################
    ##  MOVIMIENTO 1 · Llegada
    ##  Las entradas son suyas: él es el invitado. Tronco común con el CG 1 y,
    ##  después, la marca según el Cap. 1: «Volviste» / no visitada / cálida /
    ##  tibia / fría.
    ############################################################################

    scene bg_parque_diversiones
    with pagina

    play music cita_yotsuba fadein 2.0

    narrador "El parque de diversiones abría a las diez, pero la fila ya estaba llena de gente."

    narrador "Detrás de la entrada se veía la rueda de la fortuna. Todavía no giraba."

    mc_pensamiento "Nunca había entrado a uno. Siempre había algo más barato que hacer."

    scene cg_yotsuba_entradas
    with dissolve

    narrador "Yotsuba esperaba en la entrada, con un boleto en cada mano."

    yotsuba "¡Mira! ¡Dos! ¡De verdad!"

    mc "¿De dónde los sacaste?"

    yotsuba "¡De un sorteo en la calle comercial! ¡Me tocaron a la primera!"

    yotsuba "Bueno, a la tercera. En las dos primeras me salieron pañuelos."

    mc "¿Y por qué me invitas a mí?"

    yotsuba "Primero contéstame algo. ¿Alguna vez has ido a un parque de diversiones?"

    mc "...No."

    yotsuba "¡Lo sabía! ¡Se te nota!"

    mc "¿Cómo que se me nota?"

    yotsuba "¡Miras la rueda de la fortuna igualito que Raiha miraba al tiburón!"

    mc_pensamiento "Raiha dejó la nariz marcada en el cristal. Yo disimulaba mejor. O eso creía."

    narrador "Me dio un boleto. El otro lo guardó en el bolsillo del overol, junto al llavero."

    scene bg_parque_diversiones
    with dissolve

    show yotsuba c2_sonriendo at pj_habla(0.5)
    with dissolve

    if e6_domingo == "promesa" and e6_domingo_hermana == "yotsuba":

        ## No visitada en el Cap. 1, pero él cumplió la promesa el domingo.
        yotsuba "¡Volviste!"

        mc "Te dije que iba a venir."

        yotsuba "¡Las dos vueltas ya me las pagaste el domingo!"

        yotsuba "Así que hoy invito yo. ¡Y sin cronómetro!"

    elif not yotsuba_visitada_cap1:

        ## No visitada en el Cap. 1: cobra la promesa del E6 (e6_promesas).
        yotsuba "Me debes dos vueltas. ¡Hoy te las cobro!"

        mc "¿Y cómo se cobran dos vueltas?"

        yotsuba "¡En la montaña rusa! Dos seguidas, sin bajarte."

        mc_pensamiento "Para ella era un premio. Para mí, un castigo."

    elif rama_de("yotsuba") == "calida":

        show yotsuba c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "Dame la muñeca."

        narrador "Me la volteó antes de que pudiera decir nada. Del «100» ya no quedaba nada."

        narrador "Sacó el rotulador del bolsillo. Lo destapó. Y lo volvió a tapar."

        show yotsuba c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "Hoy no. Hoy no cuento nada."

        mc "¿Nada de nada?"

        yotsuba "¡Nada! Hoy es un día sin cuenta. ¡Vas a ver qué fácil!"

        mc_pensamiento "Le di diez minutos antes de que se le olvidara."

    elif rama_de("yotsuba") == "tibia":

        yotsuba "¡1:14!"

        mc "¿Qué?"

        narrador "Levantó el cronómetro. Lo llevaba colgado del cuello, encima del overol."

        yotsuba "Desde que bajaste del bus hasta aquí. ¡Igual que mi mejor vuelta!"

        mc "¿Me estabas cronometrando?"

        yotsuba "¡Es la costumbre! ¡Las piernas me avisan!"

    else:

        yotsuba "¡Buenos días, tutor! ¡Puntual, como siempre!"

        narrador "Me saludó muy educada. Igual que en clase."

        mc "Fuera de clase no hace falta que me digas así."

        yotsuba "¡Pero eso es lo que eres! Además, hoy también se aprende. ¡La física de la montaña rusa!"

        mc_pensamiento "Me invitó a un parque de diversiones y lo convirtió en una clase."

    show yotsuba c2_saludando at pj_habla(0.5)
    with disolucion_lenta

    yotsuba "¡Vamos, que ya abren!"

    yotsuba "¡Si no corremos, la fila de la montaña rusa va a ser eterna!"

    show yotsuba c2_saludando at pj_calla(0.5)
    with disolucion_lenta

    narrador "Se fue directo a la entrada sin esperarme. Como siempre."

    mc_pensamiento "Un día libre entero. Y lo iba a pasar en una montaña rusa."

    hide yotsuba
    with dissolve

    jump cap2_yotsuba_m2


label cap2_yotsuba_m2:

    ############################################################################
    ##  MOVIMIENTO 2 · La cita
    ##  Solo pasarlo bien: ella manda y él la sigue. La pilla contando tres veces
    ##  (escalones, fila, subida de la montaña rusa) y lo dice en voz alta.
    ##  Después de la montaña rusa, ella lo cuida a él. La cuarta pillada la corta
    ##  el mensaje del club (Mov. 3).
    ##  Menú de gesto (sin puntos): mientras ella moja un pañuelo en la fuente, él
    ##  hace algo pequeño. gesto_cap2["yotsuba"] = "aire" / "boleto" / "reloj".
    ##  Eco en el cumpleaños (G12). Las tres opciones vuelven a la misma línea.
    ############################################################################

    scene bg_parque_diversiones
    with dissolve

    narrador "Para llegar a las atracciones había que subir una escalera. Yotsuba la subió de dos en dos."

    show yotsuba c2_sonriendo at pj_habla(0.5)
    with dissolve

    yotsuba "...diecinueve, veinte, ¡veintiuno! ¡Y veintidós!"

    mc "Una."

    yotsuba "¿Una qué?"

    mc "Estabas contando los escalones."

    show yotsuba c2_sonrojada at pj_habla(0.5)
    with disolucion_lenta

    yotsuba "¡Eso no vale! ¡Los escalones se cuentan solos!"

    if rama_de("yotsuba") == "calida":

        mc "Dijiste que hoy no ibas a contar nada."

        yotsuba "¡Es que el día todavía no empezaba! ¡Estábamos en la escalera!"

        mc_pensamiento "Le había dado diez minutos. Aguantó cuatro."

    show yotsuba c2_saludando at pj_habla(0.5)
    with disolucion_lenta

    yotsuba "¡Primero la montaña rusa! ¡Antes de que se llene!"

    hide yotsuba
    with dissolve

    narrador "Llegamos tarde. La fila ya le daba dos vueltas a la reja."

    show yotsuba c2_neutral at pj_habla(0.5)
    with dissolve

    narrador "Yotsuba miraba subir el carrito y movía los labios sin hacer ruido."

    yotsuba "...104, 105..."

    mc "Dos."

    show yotsuba c2_sonrojada at pj_habla(0.5)
    with disolucion_lenta

    yotsuba "¡Ay! ¡Es que si la cuentas, la espera se hace más corta!"

    mc "¿Y cuánto falta?"

    yotsuba "Seis minutos y medio. ...Lo calculé. No lo conté. ¡No es lo mismo!"

    mc "Es exactamente lo mismo."

    show yotsuba c2_sonriendo at pj_habla(0.5)
    with disolucion_lenta

    yotsuba "Oye... ¿te da miedo?"

    mc "No."

    yotsuba "Te tiemblan las rodillas."

    mc "Hace frío."

    yotsuba "¡Si hace sol!"

    hide yotsuba
    with dissolve

    play music caos fadeout 0.5 fadein 0.5 volume 0.5
    scene cg_yotsuba_montana_rusa
    with dissolve

    narrador "El carrito empezó a subir. Despacio. Muy despacio."

    play sound audio.sfx_clac volume 0.8
    narrador "Cada pocos metros sonaba un «clac» debajo de los asientos."

    yotsuba "...dieciséis, diecisiete..."

    mc "...Tres."

    yotsuba "¡Es para saber cuándo baja!"

    mc "No quiero saber cuándo baja."

    yotsuba "¡Veinte! ¡Ahí vamos!"

    ## La bajada suena hasta que él se despierta en la banca.
    play ambiente amb_montana_rusa fadein 0.2 volume 1.0
    narrador "Y bajamos."

    narrador "Yotsuba levantó los brazos y gritó de felicidad todo el camino."

    narrador "Yo también grité. Pero no de felicidad."

    mc_pensamiento "En la segunda curva me rendí y eché la cabeza para atrás."

    mc_pensamiento "Lo último que vi fue el cielo dando vueltas."

    yotsuba "¡¡Otra vez!! ¡¡Quiero otra vez!!"

    stop ambiente fadeout 1.5
    play music cita_yotsuba fadeout 1.5 fadein 2.0
    scene bg_parque_diversiones
    with obturador

    narrador "Cuando reaccioné, estaba acostado en una banca."

    show yotsuba c2_sonriendo at pj_habla(0.5)
    with dissolve

    narrador "Yotsuba me echaba aire con el mapa del parque. Me había comprado una botella de agua."

    yotsuba "¡Bienvenido de vuelta! Tómatela despacito."

    mc "¿Cuánto tiempo estuve así?"

    yotsuba "Poquito. ...Dos minutos y doce segundos."

    mc "Esa no te la cuento. No estoy en condiciones."

    if not yotsuba_visitada_cap1 and not (e6_domingo == "promesa" and e6_domingo_hermana == "yotsuba"):

        yotsuba "Oye... me debías dos vueltas."

        mc "Ni lo pienses."

        yotsuba "¡Tranquilo! La segunda te la perdono. ...Por hoy."

    show yotsuba c2_sonrojada at pj_habla(0.5)
    with disolucion_lenta

    yotsuba "Perdón. No sabía que te ibas a poner así."

    mc "Yo tampoco."

    narrador "Se sentó en el borde de la banca, al lado de mi cabeza."

    yotsuba "¿Te arrepientes de haber venido?"

    mc "...No."

    ## Estreno de c2_radiante: su cara al oír el «no». Lo ven las tres ramas.
    show yotsuba c2_radiante at pj_habla(0.5)
    with disolucion_lenta

    mc_pensamiento "Me dolía hasta el pelo. Pero no, no me arrepentía."

    if yotsuba_beat_cap2 is not None:

        ## El beat ya pasó: ella lleva la cuenta del cumpleaños.
        show yotsuba c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "¡Y hoy ya falta un día menos para el cumpleaños!"

        mc "Eso también es contar."

        yotsuba "¡Eso es organizar! Esa no te la acepto."

        mc_pensamiento "Se la dejé pasar. Igual iba ganando yo."

    ## --- Menú de gesto (sin puntos). Eco en el cumpleaños, G12 -----------------
    show yotsuba c2_sonriendo at pj_habla(0.5)
    with disolucion_lenta

    yotsuba "¡Espérame aquí! Voy a mojar un pañuelo en la fuente."

    yotsuba "¡Los pañuelos del sorteo! Ya sabía yo que iban a servir para algo."

    show yotsuba c2_sonriendo at pj_calla(0.5)
    with disolucion_lenta

    narrador "Dejó el mapa en la banca y se fue corriendo. Hasta para buscar agua corría."

    hide yotsuba
    with dissolve

    menu:

        mc_pensamiento "Le devolveré el favor."

        "Abanicarla con el mapa en cuanto regrese.":

            $ gesto_cap2["yotsuba"] = "aire"

            narrador "Me dejé caer en el suelo y tomé el mapa." 
            
            narrador "Ya estaba hecho un acordeón de tanto usarlo, pero serviría para devolverle el favor."

            narrador "Volvió corriendo, con el pañuelo mojado y casi sin aliento."

            show yotsuba c2_sonriendo at pj_habla(0.5)
            with dissolve

            yotsuba "¡Ya está! Póntelo en la frente y no te muevas."

            narrador "Me lo puse. Y empecé a echarle aire a ella."

            show yotsuba c2_sonrojada at pj_habla(0.5)
            with disolucion_lenta

            yotsuba "¡Oye! ¡El mareado eres tú, no yo!"

            mc "Viniste corriendo. Te ves cansada. Ahora te toca a ti."

            yotsuba "¡Yo siempre voy corriendo a todos lados!" 
            
            yotsuba "Si me echaras aire cada vez, te pasarías todo el día así."

            narrador "Igual se sentó a mi lado y cerró los ojos."

            yotsuba "...Un poquito más fuerte. Así no me llega ni al flequillo."

            mc "Hace cinco minutos el que estaba acostado era yo."

            show yotsuba c2_sonriendo at pj_habla(0.5)
            with disolucion_lenta

            yotsuba "¡Y mírate ahora! Eso es lo bueno de hacer turnos: nadie se queda debiendo nada."

        "Apuntar en el boleto las veces que la pillé.":

            $ gesto_cap2["yotsuba"] = "boleto"

            narrador "Saqué un lápiz y, por detrás del boleto, le hice tres rayitas."

            narrador "Volvió corriendo, con el pañuelo mojado en la mano."

            show yotsuba c2_sonriendo at pj_habla(0.5)
            with dissolve

            yotsuba "¡Ya está! Póntelo en la frente y... ¿qué estás escribiendo?"

            mc "Las veces que te pillé. Para que después no me las discutas."

            show yotsuba c2_sonrojada at pj_habla(0.5)
            with disolucion_lenta

            yotsuba "¡Eso es trampa! ¡Ahora el que está contando eres tú!"

            mc "Yo cuento lo tuyo. No es lo mismo."

            yotsuba "¡Es exactamente lo mismo!"

            narrador "Me quitó el boleto y miró las rayitas de cerca."

            yotsuba "Escalones, fila, subida... ¡Ay, no! Son tres de verdad."

            narrador "Me lo devolvió."

            show yotsuba c2_sonriendo at pj_habla(0.5)
            with disolucion_lenta

            yotsuba "Bueno, está bien. Pero la próxima me la avisas antes de dibujarla."

            yotsuba "¡Y guárdalo! Ese boleto me costó tres intentos y dos paquetes de pañuelos."

        "Quitarme el reloj y guardarlo en el bolsillo.":

            $ gesto_cap2["yotsuba"] = "reloj"

            narrador "Me quité el reloj y lo guardé en el bolsillo del pantalón."

            narrador "Volvió corriendo, con el pañuelo mojado en la mano."

            show yotsuba c2_sonriendo at pj_habla(0.5)
            with dissolve

            yotsuba "¡Ya está! Póntelo en la frente. ¿Cuánto tardé? ¿Menos de un minuto?"

            narrador "Me miró la muñeca para saberlo. No había nada que mirar."

            show yotsuba c2_neutral at pj_habla(0.5)
            with disolucion_lenta

            yotsuba "¿Y tu reloj? ¿Se te cayó? ¿Se te rompió en la montaña rusa?"

            mc "En el bolsillo. Tú ya llevas la hora por los dos."

            yotsuba "¿Y si se nos hace tarde?"

            mc "Me avisas tú. Siempre sabes qué hora es."

            show yotsuba c2_sonrojada at pj_habla(0.5)
            with disolucion_lenta

            yotsuba "...Siempre me dicen que deje de contar. Nadie me había dicho «avísame»."

            yotsuba "¡Pues te aviso! ...Pero solo si de verdad se hace tarde."

            narrador "Se quedó mirándome la muñeca vacía."

    narrador "Con el pañuelo frío en la frente, el parque por fin dejó de dar vueltas."

    show yotsuba c2_saludando at pj_habla(0.5)
    with disolucion_lenta

    yotsuba "¡Entonces vamos a algo más tranquilo! ¡Las tazas!"

    mc "¿Las que dan vueltas?"

    yotsuba "¡Pero despacito! ...Casi siempre."

    show yotsuba c2_saludando at pj_calla(0.5)
    with disolucion_lenta

    narrador "Me ayudó a levantarme de la banca. No me soltó el brazo hasta que pude caminar derecho."

    hide yotsuba
    with dissolve

    jump cap2_yotsuba_m3


label cap2_yotsuba_m3:

    ############################################################################
    ##  MOVIMIENTO 3 · La Grieta
    ##  La cuarta pillada se corta con el mensaje del club. Torneo de relevos esa
    ##  tarde; la de primero se lastimó y piden a cualquiera. Ella escribe «¡Yo voy!»
    ##  antes de terminar de leer. No lo envía: el pulgar queda encima de «Enviar».
    ##  Música: la pista de la cita se apaga y entra tregua con el mensaje (AU02).
    ############################################################################

    scene bg_parque_diversiones
    with dissolve

    narrador "La fila de las tazas era corta. Desde ahí se veía la rueda de la fortuna, ya girando."

    show yotsuba c2_sonriendo at pj_habla(0.5)
    with dissolve

    yotsuba "¡Mira esa taza verde! Gira más rápido que las otras. Lleva nueve, diez..."

    mc "Cuat..."

    stop music fadeout 0.5
    play sound audio.sfx_celular volume 1.5

    narrador "Le vibró el celular en el bolsillo del overol."

    show yotsuba c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    yotsuba "Es del club. Perdón, un segundito."

    hide yotsuba
    with dissolve

    scene cg_yotsuba_celular
    with dissolve

    play music tregua fadein 2.0 volume 0.5
    narrador "Leyó la primera línea. Y la sonrisa se le fue apagando."

    yotsuba "Hoy hay carrera de relevos. Una chica de primer año se torció el tobillo."

    yotsuba "Les falta alguien para el tercer tramo."

    narrador "Ya estaba escribiendo. Los pulgares se le movían solos."

    yotsuba "«¡Yo voy!»"

    mc "¿Y el resto del mensaje?"

    yotsuba "¿Qué resto?"

    narrador "Bajó la vista. El mensaje seguía. No lo había terminado de leer."

    yotsuba "«Es a las cuatro. ¿Alguien puede?»"

    mc_pensamiento "No se lo pedían a ella. Se lo pedían a cualquiera."

    yotsuba "¡Bueno! Si me necesitan, voy. Para eso estoy, ¿no?"

    narrador "Tenía el pulgar encima de «Enviar». Todavía no lo había apretado."

    jump cap2_yotsuba_m4


label cap2_yotsuba_m4:

    ############################################################################
    ##  MOVIMIENTO 4 · La Decisión
    ##  CG 4 (al menos 10 líneas) → sprite → «Hora de decidir» y tarjetas.
    ##  El tema de Yotsuba entra aquí (CAP2_DEFINICION §10).
    ##  Las opciones se escriben cálida / tibia / fría; decision_peso las baraja.
    ############################################################################

    play music yotsuba fadein 2.0

    scene cg_yotsuba_enviar
    with dissolve

    narrador "Salió de la fila de un salto. Ya miraba hacia la salida."

    narrador "Tenía el celular en alto, con el brazo estirado. Igual que un cronómetro."

    yotsuba "¡Es solo un tramo! Corro, ganamos y vuelvo."

    yotsuba "¡Ni te vas a dar cuenta!"

    mc "La pista está a una hora de aquí."

    yotsuba "¡Pues corro más rápido!"

    narrador "Se rió. Ya estaba sonriendo otra vez, como si nada."

    mc_pensamiento "En un minuto pasó de contar vueltas a calcular cuánto tardaba en irse."

    yotsuba "¿Qué pasa? ¿Por qué me miras así?"

    narrador "El pulgar seguía encima de «Enviar». No lo apretaba."

    yotsuba "...¿Te parece bien?"

    scene bg_parque_diversiones
    with dissolve

    show yotsuba c2_sonriendo at pj_calla(0.5)
    with dissolve

    mc_pensamiento "Me lo estaba preguntando a mí. Como si yo tuviera que darle permiso."

    $ decision_peso("yotsuba", _("¿Qué le dirás a Yotsuba?"), _("Escribió «¡Yo voy!» antes de terminar de leer. Todavía no lo envía."))

    menu:

        mc_pensamiento "El mensaje ya está escrito. Solo falta que yo conteste."

        "Pedirle un minuto antes de que lo envíe.":
            jump cap2_yotsuba_m4a

        "Decirle que vaya tranquila. La espero aquí.":
            jump cap2_yotsuba_m4b

        "Buscarle el bus más rápido para que llegue a tiempo.":
            jump cap2_yotsuba_m4c


## ---------------------------------------------------------------
## Movimiento 4A · Rama cálida
## ---------------------------------------------------------------

label cap2_yotsuba_m4a:

    $ yotsuba_rama_cap2 = "calida"
    $ yotsuba_visitada_cap2 = True
    $ sumar_punto("yotsuba", 3)

    mc "Espera. Antes de que lo envíes."

    show yotsuba c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    yotsuba "¿Qué?"

    mc "¿Y tú qué quieres hacer hoy?"

    yotsuba "Pues... me necesitan."

    mc "No te pregunté eso."

    narrador "Quiso decirme algo, pero no le salió nada."

    narrador "Miró el celular. Después las tazas. Después a mí."

    yotsuba "...Quiero subirme a las tazas."

    yotsuba "Y a todo lo demás. Quiero quedarme."

    narrador "Borró el «¡Yo voy!». Escribió otra cosa, despacito, y la leyó en voz alta."

    yotsuba "«Hoy no puedo. ¡Mucha suerte, equipo!»"

    play sound audio.sfx_celular volume 1.0

    narrador "Al minuto contestó otra chica del club: «¡Yo voy!»."

    show yotsuba c2_sonrojada at pj_habla(0.5)
    with disolucion_lenta

    yotsuba "...Alguien más dijo que sí."

    yotsuba "Es la primera vez que le digo que no al club."

    narrador "Guardó el celular. Lo volvió a sacar. Lo volvió a guardar."

    show yotsuba c2_sonrojada at pj_calla(0.5)
    with disolucion_lenta

    jump cap2_yotsuba_m5


## ---------------------------------------------------------------
## Movimiento 4B · Rama tibia
## ---------------------------------------------------------------

label cap2_yotsuba_m4b:

    $ yotsuba_rama_cap2 = "tibia"
    $ yotsuba_visitada_cap2 = True
    $ sumar_punto("yotsuba", 1)

    mc "Ve tranquila. Yo te espero aquí."

    show yotsuba c2_sonriendo at pj_habla(0.5)
    with disolucion_lenta

    yotsuba "¿De verdad? ¡Gracias! ¡Eres el mejor!"

    narrador "Apretó «Enviar» al momento."

    narrador "Compró un algodón de azúcar en el puesto de al lado y me lo puso en la mano."

    yotsuba "¡Cuídamelo! ¡Vuelvo antes de que se acabe!"

    show yotsuba c2_saludando at pj_habla(0.5)
    with disolucion_lenta

    yotsuba "¡No te subas a nada sin mí!"

    hide yotsuba
    with dissolve

    narrador "Salió corriendo hacia la salida. No miró atrás."

    mc_pensamiento "Pero no le pregunté si quería irse. Solo le dije que podía."

    jump cap2_yotsuba_m5


## ---------------------------------------------------------------
## Movimiento 4C · Rama fría
## ---------------------------------------------------------------

label cap2_yotsuba_m4c:

    $ yotsuba_rama_cap2 = "fria"
    $ yotsuba_visitada_cap2 = True
    $ desaires_cap2 += 1

    mc "Espera. Te busco cómo llegar."

    narrador "Saqué el celular y busqué la ruta."

    mc "El bus 12 sale en ocho minutos. La parada está a la salida. Si te vas ya, llegas."

    show yotsuba c2_sonriendo at pj_habla(0.5)
    with disolucion_lenta

    yotsuba "¡Gracias, tutor! ¡Qué rápido eres!"

    narrador "Apretó «Enviar» sin mirar la pantalla."

    mc "Te acompaño a la parada."

    yotsuba "¡Ocho minutos! ¡Sobra tiempo!"

    show yotsuba c2_sonriendo at pj_calla(0.5)
    with disolucion_lenta

    mc_pensamiento "Era lo más útil que podía hacer. Y lo hice bien."

    mc_pensamiento "Entonces, ¿por qué dejó de mirar las tazas tan rápido?"

    jump cap2_yotsuba_m5


label cap2_yotsuba_m5:

    ############################################################################
    ##  MOVIMIENTO 5 · Lo que queda de la tarde
    ##  Cálida: la cita sigue y ahora elige ella (le cuesta). El llavero.
    ##  Tibia:  él solo con el algodón; ella vuelve al atardecer y hay un «casi».
    ##  Fría:   la parada del bus; ella cuenta y él no le dice la cuarta.
    ############################################################################

    if yotsuba_rama_cap2 == "calida":

        scene bg_parque_diversiones
        with dissolve

        show yotsuba c2_sonriendo at pj_habla(0.5)
        with dissolve

        narrador "Nos subimos a las tazas. Yotsuba giró el volante con tantas ganas que le ganamos a la verde."

        mc_pensamiento "No contó ni una vuelta. Estaba muy ocupada riéndose."

        mc "¿Y ahora?"

        yotsuba "¡Ahora...!"

        narrador "Miró alrededor. Señaló la casa del terror."

        yotsuba "A Nino le encantaría esa. Para gritarles a los fantasmas."

        mc "¿Y a ti?"

        yotsuba "...A Itsuki le gustarían los puestos de comida."

        mc "Ya van dos hermanas. Te pregunté por ti."

        show yotsuba c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "¡Es que no sé! Raiha me preguntó lo mismo, y todavía lo estoy pensando."

        narrador "Se quedó un buen rato mirando el parque. Esta vez no tenía prisa."

        narrador "Al final levantó la vista. La rueda de la fortuna giraba despacio por encima de todo."

        show yotsuba c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "Esa. Quiero subirme a esa."

        mc "¿Por qué esa?"

        yotsuba "Porque ahí no hay nada que contar. Solo subes y miras."

        narrador "Se tocó el llavero del bolsillo sin darse cuenta."

        yotsuba "Creo que ya casi sé qué decirle a Raiha."

        mc "¿Qué le vas a decir?"

        show yotsuba c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "¡Todavía no! Por eso dije «casi»."

        show yotsuba c2_sonriendo at pj_calla(0.5)
        with disolucion_lenta

        mc_pensamiento "Por lo larga que era la fila, calculé que llegaríamos arriba con el atardecer."

        mc_pensamiento "Eso no se lo dije. Hoy la que no contaba era ella."

    elif yotsuba_rama_cap2 == "tibia":

        stop music fadeout 2.0

        scene bg_parque_diversiones
        with obturador

        play ambiente amb_silencio_exterior fadein 2.0 volume 2.0

        narrador "Me senté en una banca cerca de la salida, con el algodón de azúcar."

        narrador "Al principio solo lo cuidaba. Una hora después, ya me había comido la mitad."

        mc_pensamiento "No me subí a nada. Me lo había pedido."

        narrador "Las familias empezaron a irse. Se encendieron las luces de las atracciones."

        scene bg_parque_diversiones_atardecer
        with obturador

        stop ambiente fadeout 1.5
        play music yotsuba fadein 2.0

        show yotsuba c2_sonriendo at pj_habla(0.5)
        with dissolve

        narrador "Yotsuba llegó corriendo, despeinada y sin aire."

        yotsuba "¡Quedamos segundas! ¡Casi ganamos!"

        mc "Felicidades."

        yotsuba "¡Y todavía queda la mitad! ¡Lo cuidaste!"

        mc "Más o menos."

        show yotsuba c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        narrador "Se sentó a mi lado y sacó el rotulador del bolsillo."

        yotsuba "Dame la muñeca. Te voy a..."

        narrador "Me tomó la mano. Destapó el rotulador."

        play sound audio.sfx_celular volume 1.0

        narrador "Le vibró el celular. El club estaba mandando fotos del podio."

        show yotsuba c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        narrador "Miró la pantalla. Tapó el rotulador y me soltó la mano."

        yotsuba "Mejor otro día. ¡Ya es tardísimo!"

        show yotsuba c2_sonriendo at pj_calla(0.5)
        with disolucion_lenta

        mc_pensamiento "No sé qué me iba a escribir. Y no se lo pregunté."

    else:

        stop music fadeout 2.0

        scene bg_parque_diversiones
        with dissolve

        narrador "La parada estaba justo a la salida del parque. No había nadie más esperando."

        show yotsuba c2_neutral at pj_habla(0.5)
        with dissolve

        play music derrota fadein 2.0
        narrador "Yotsuba miraba la esquina por donde tenía que aparecer el bus."

        yotsuba "...58, 59. Un minuto."

        yotsuba "Quedan 6. 360 segundos."

        mc_pensamiento "Cuatro."

        mc_pensamiento "Esta vez no se lo dije en voz alta."

        show yotsuba c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "¡Gracias por buscarme el bus! Llego justo."

        mc "Corre bien."

        yotsuba "¡Siempre!"

        narrador "El bus llegó a la hora exacta. Ella ya lo sabía: había contado hasta el último segundo."

        hide yotsuba
        with dissolve

        narrador "Subió de un salto y me dijo adiós por la ventana, con la sonrisa de siempre."

        mc_pensamiento "Todavía tenía el boleto en la mano. El parque cerraba a las nueve."

    jump cap2_yotsuba_m6


label cap2_yotsuba_m6:

    ############################################################################
    ##  MOVIMIENTO 6 · Despedida
    ##  Cálida: la rueda de la fortuna al atardecer (CG 5, tono romántico). Ella no
    ##          cuenta nada en toda la subida. Le pide la muñeca y le dibuja un
    ##          corazón recto (cobra el «todavía no me sale recto» del E6 si su rama
    ##          del Cap. 1 fue cálida). Él lo sabe en un pensamiento; nadie lo dice.
    ##  Tibia:  la salida del parque; la rueda queda para «otro día».
    ##  Fría:   en casa, por la noche; un mensaje de ella que le da las gracias al
    ##          tutor por el bus.
    ############################################################################

    if yotsuba_rama_cap2 == "calida":

        scene bg_parque_diversiones_atardecer
        with obturador

        narrador "La cabina subía despacio. Yotsuba iba con la frente casi pegada a la ventana."

        narrador "No dijo un solo número en toda la subida."

        mc_pensamiento "Cero. Eso sí lo conté yo."

        scene cg_yotsuba_rueda
        with dissolve

        narrador "Arriba del todo, la cabina se detuvo un momento."

        narrador "Se veía todo el parque. Y detrás, la ciudad poniéndose naranja."

        yotsuba "Oye..."

        narrador "Sacó el rotulador del bolsillo. No me miró."

        yotsuba "¿Me dejas la muñeca? Es lo único que quiero hoy para mí."

        narrador "Le di la mano. Me la sostuvo con las dos suyas, con mucho cuidado."

        play sound audio.sfx_rotulador volume 0.8
        narrador "Dibujó despacio. Ni corriendo la había visto tan concentrada."

        narrador "Era un corazón. Y esta vez, recto."

        if rama_de("yotsuba") == "calida":

            yotsuba "...Me salió recto."

            yotsuba "Lo estuve practicando, ¿sabes?"

        else:

            yotsuba "...No lo mires tanto."

            yotsuba "Me da vergüenza."

        narrador "No me soltó la mano enseguida. Se quedó mirando por la ventana, roja hasta las orejas."

        mc_pensamiento "No quería que la cabina volviera a bajar. Y no era por la vista."

        yotsuba "¡No te lo borres, eh! ...Por lo menos hasta mañana."

        mc "Hasta mañana."

        scene bg_parque_diversiones_atardecer
        with dissolve

        show yotsuba c2_sonrojada at pj_habla(0.5)
        with dissolve

        narrador "A la salida, Yotsuba caminaba un paso delante de mí. Cada tanto se daba la vuelta."

        yotsuba "Hoy no conté nada. ...Bueno, casi nada."

        mc "Tres y media."

        yotsuba "¿Qué?"

        mc "Las veces que te pillé. La cuarta no la terminé."

        show yotsuba c2_radiante at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "¡Entonces no cuenta! ¡Ganas tú, pero por poquito!"

        show yotsuba c2_saludando at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "¡Gracias por venir! ¡Nos vemos!"

        hide yotsuba
        with dissolve

        narrador "Se fue corriendo a la parada. A medio camino se volteó y me saludó con los dos brazos."

        stop music fadeout 2.0

        mc_pensamiento "Esa noche me lavé las manos con mucho cuidado."

        mc_pensamiento "La muñeca, no."

    elif yotsuba_rama_cap2 == "tibia":

        scene bg_parque_diversiones_atardecer
        with dissolve

        show yotsuba c2_sonriendo at pj_habla(0.5)
        with dissolve

        narrador "Caminamos hasta la salida. Me fue contando el relevo, tramo por tramo."

        yotsuba "¡La próxima vez me subo contigo a todo! Te lo prometo."

        mc "¿A la rueda de la fortuna también?"

        narrador "Miró hacia arriba. Ya estaba toda iluminada."

        yotsuba "¡Esa también! ...Otro día."

        show yotsuba c2_saludando at pj_habla(0.5)
        with disolucion_lenta

        yotsuba "¡Gracias por esperarme! ¡Nos vemos en clase!"

        hide yotsuba
        with dissolve

        narrador "Se fue corriendo a la parada, con el celular en la mano."

        stop music fadeout 2.0

        mc_pensamiento "Tiré el palito del algodón en la basura de la salida."

        mc_pensamiento "«Otro día», dijo. Le creí. Más o menos."

    else:

        scene bg_cuarto_mc
        with obturador

        play music hogar fadein 2.0 volume 0.6

        narrador "Volví a casa en el bus siguiente. No me subí a nada más."

        play sound audio.sfx_celular volume 1.0

        narrador "En la noche me llegó un mensaje de Yotsuba."

        narrador "«¡Llegamos segundas! ¡Gracias por lo del bus, tutor!»"

        mc_pensamiento "Ella me invitó al parque. Y encima me daba las gracias."

        play sound audio.sfx_papel_mesa volume 0.8
        narrador "Dejé el boleto en el escritorio."

        stop music fadeout 2.0

    return

################################################################################
##  03_cap2_Itsuki.rpy — Cita de Itsuki · «La deuda» (G06)
##
##  MOV. 1 · Llegada (la entrada de la calle de puestos y la libreta)
##  MOV. 2 · La cita (la ruta de los puestos) + menú de gesto
##  MOV. 3 · La Grieta (la última línea de la libreta)
##  MOV. 4 · La Decisión (decision_peso, 3 ramas)
##  MOV. 5 · Lo que queda de la tarde
##  MOV. 6 · Despedida (CG 5 del último pincho, solo en la cálida)
##
##  Se llama desde cap2_hub (03_cap2_hubs.rpy) y vuelve con return.
##  Lee:     rama_de("itsuki"), itsuki_visitada_cap1, e6_domingo, e6_domingo_hermana,
##           e6_disculpa_pendiente, eco_almuerzo (Mov. 1), eco_rendirse (Mov. 3),
##           eco_azotea (Mov. 4, solo cálida)
##  Escribe: itsuki_rama_cap2, itsuki_visitada_cap2, desaires_cap2 (Mov. 4),
##           itsuki_disculpa_cap2 (Mov. 4, para el Cap. 3),
##           gesto_cap2["itsuki"] (Mov. 2) y los puntos con sumar_punto
##           (cálida 3, tibia 1, fría 0). El menú de gesto no suma puntos.
##  Guion:   docs/CAPITULO_2/CAP2_DEFINICION.md §5.
##
##  La libreta: pequeña, de bolsillo. Desde el E6 («Esta vez sí lo anoto») Itsuki
##  apunta en ella lo que debe y lo que le deben. Todo está tachado menos dos
##  líneas: los cuatro bocados y la disculpa.
##  La herida (Grieta): al saldar la comida, solo le queda la disculpa. Si también
##  la paga, ya no le deberá nada y no tendrá ninguna razón para verlo. Por eso la
##  deja pendiente a propósito: es el último hilo. Ella lo empieza a decir y se
##  corta; él lo entiende en un pensamiento.
##  Disculpas (solo cálida): las del día 1. Él, el «No» sin pensarlo; ella, haberlo
##  llamado arrogante y carente de empatía.
##  CG 5: le da el último pincho sin apuntarlo. Es lo primero que le da gratis.
##
##  Voz: registro formal de siempre (frases completas, sin muletillas juveniles).
##  Glotona, pero no científica: sus razones son de sentido común dichas con
##  seriedad, no datos técnicos.
##  Términos del texto: «puestos», «bolitas de pulpo», «bollos al vapor»,
##  «fideos chinos», «maíz asado», «pastelitos con forma de pez», «pinchos de
##  pollo», «farolillos», «taburete».
################################################################################

## --- [NUEVO] Assets de la cita (rutas propuestas; Code las confirma) ----------

## Fondo: una calle estrecha de puestos de comida, a media tarde. Toldos de colores,
## humo de las planchas, carteles escritos a mano, farolillos de papel colgados
## (todavía apagados) y, a un lado, un par de mesas altas con taburetes.
## Sirve para toda la cita (la entrada de la calle sale en el CG 1).
image bg_calle_puestos = "images/bg/cap2_citas/calle_puestos.webp"

## La misma calle al anochecer, con los farolillos encendidos (Mov. 5 y 6).
image bg_calle_puestos_noche = Transform(
    "images/bg/cap2_citas/calle_puestos.webp",
    matrixcolor = BrightnessMatrix(-0.10) * SaturationMatrix(0.92) * TintMatrix("#f4d2b0")
)

## CG 1 · Llegada (sección de Itsuki en la Galería). Plano POV, sin el MC. Itsuki
## bajo el cartel de la entrada de la calle de puestos, con la libreta pequeña
## abierta en una mano y un lápiz en la otra. Muy seria, como quien pasa lista.
## Detrás, los toldos y el humo de los puestos.
image cg_itsuki_libreta = "images/cg/cap2_citas/itsuki_libreta.webp"

## CG 2 · La cita (sección de Itsuki). Itsuki de pie junto a un puesto, con una
## bandeja de bolitas de pulpo en una mano y un palillo en la otra, las mejillas
## llenas y los ojos brillando. Del MC solo se ve un brazo por el borde del cuadro,
## sosteniendo otras dos bandejas.
image cg_itsuki_puestos = "images/cg/cap2_citas/itsuki_puestos.webp"

## CG 3 · La Grieta (sección de Itsuki). Plano cerrado, sin el MC. La libreta
## abierta sobre una mesa alta: una página llena de líneas tachadas y una sola sin
## tachar. La mano de Itsuki sostiene el lápiz encima, sin bajarlo.
image cg_itsuki_tachado = "images/cg/cap2_citas/itsuki_tachado.webp"

## CG 4 · La Decisión (sección de Itsuki). Plano POV, sin el MC. Itsuki sentada en
## el único taburete de la mesa alta, con la libreta cerrada entre las manos y una
## bandeja con un solo pincho de pollo. Mira a quien tiene delante y espera.
image cg_itsuki_taburete = "images/cg/cap2_citas/itsuki_taburete.webp"

## CG 5 · Momento cálido (sección de Itsuki). Solo en la rama cálida. Tono
## romántico. La calle de noche, con los farolillos encendidos. Los dos sentados
## juntos en dos taburetes de la mesa alta, hombro con hombro, sonriendo. Itsuki,
## con la cara sonrojada, sostiene el último pincho de pollo entre los dos. Al MC
## se le ve de lado y de espaldas, con la cara fuera de cuadro o tapada por el
## farolillo en primer plano.
image cg_itsuki_pincho = "images/cg/cap2_citas/itsuki_pincho.webp"

## Pista nueva de la cita: suena de la Llegada a la Grieta (CAP2_DEFINICION §10).
## Code puede moverla a 00_definiciones.rpy con las demás pistas.
define audio.cita_itsuki = "audio/bgm/cap2/cita_itsuki.ogg"

## Hablante nuevo de una sola escena. Sin sprite: solo voz y placa.
## La señora del puesto de bolitas de pulpo (Mov. 2, todas las ramas): conoce a
## Itsuki de sobra. Code puede moverla a 00_definiciones.rpy con los secundarios.
define puestera = ui_personaje(_("Puestera"), "#A08C7A")

## Variable nueva para el Cap. 3: cómo quedó la disculpa del día 1.
## "saldada" (cálida: se dijeron las dos) / "pendiente" (tibia: la línea sigue
## abierta) / "tachada" (fría: se tachó sin decirse). None si no hubo cita.
## Code puede moverla a 00_definiciones.rpy con las demás del Cap. 2.
default itsuki_disculpa_cap2 = None


label cap2_cita_itsuki:

    ############################################################################
    ##  MOVIMIENTO 1 · Llegada
    ##  Ella lo cita para saldar la deuda. Tronco común con el CG 1 (la libreta);
    ##  la primera línea de ella cambia según el Cap. 1: «Volviste» / no visitada
    ##  (la comida para dos, sin cuaderno) / cálida (dónde mirar) / tibia (decir
    ##  que no antes de oír) / fría (la libreta). Después, el eco 12: qué había en
    ##  los cuatro bocados (eco_almuerzo). Si es None, una versión neutra.
    ##  Esta es la única vez que el Cap. 2 nombra la rama fría de Itsuki.
    ############################################################################

    scene bg_calle_puestos
    with pagina

    play music cita_itsuki fadein 2.0

    if not itsuki_visitada_cap1 and not (e6_domingo == "promesa" and e6_domingo_hermana == "itsuki"):

        ## No visitada: él cumple la promesa del E6 (comida para dos, sin cuaderno).
        narrador "Le escribí a Itsuki para invitarla a comer. Comida para dos, con una condición: sin cuaderno."

        narrador "Contestó en un minuto."

        narrador "«Acepto. Puestos de comida, sábado a las cinco. Te debo cuatro bocados: los pago yo.»"

    else:

        narrador "El mensaje de Itsuki llegó el jueves por la noche."

        narrador "«Tengo una deuda pendiente contigo. Sábado, a las cinco, en los puestos de comida.»"

        narrador "Y debajo, un segundo mensaje: «No llegues tarde.»"

    narrador "La calle de puestos tenía comida de todo tipo, un puesto pegado al otro."

    narrador "Y en medio, gente comiendo sentada, de pie, como podía."

    scene cg_itsuki_libreta
    with dissolve

    narrador "Itsuki me esperaba bajo el cartel de la entrada, con una libreta pequeña abierta en la mano."

    narrador "Pasaba las hojas con el lápiz, muy seria. No miraba los puestos. Bueno, casi no."

    if e6_domingo == "promesa" and e6_domingo_hermana == "itsuki":

        ## No visitada en el Cap. 1, pero el domingo él subió a la azotea con
        ## comida para dos (03_cap2_apertura.rpy, cap2_ap_promesa_itsuki).
        itsuki "Volviste."

        mc "En la azotea dijiste que era una sola vez."

        itsuki "En la azotea. Esto es una calle. Son cuentas distintas."

        mc_pensamiento "Lo tenía todo pensado. Seguramente desde el domingo."

    elif not itsuki_visitada_cap1:

        narrador "Al verme, abrió el bolso y me lo enseñó. Unas llaves, la cartera y nada más."

        itsuki "Sin cuaderno. Cumplí la condición."

        mc "Yo prometí comida para dos."

        itsuki "La comida para dos la pones tú. Los cuatro bocados, yo."

        itsuki "Así queda claro quién debe qué."

        mc_pensamiento "Había venido a invitarla. Y de algún modo ya me estaba invitando ella."

    elif rama_de("itsuki") == "calida":

        itsuki "Llegas a tiempo. Bien."

        itsuki "Hoy te digo yo dónde mirar."

        narrador "Levantó el lápiz y señaló la calle entera, de punta a punta."

        itsuki "Ahí. Todo eso."

        mc_pensamiento "La última vez fui yo quien le señaló algo. Una línea de un cuaderno."

        mc_pensamiento "Ella me señalaba una calle. Me pareció un buen cambio."

    elif rama_de("itsuki") == "tibia":

        itsuki "Antes de que digas nada: hoy no voy a decir que no antes de oírte."

        mc "¿Y eso?"

        itsuki "Me lo propuse. Es una norma nueva."

        itsuki "Pero el recorrido lo elijo yo. Esa norma es vieja."

    else:

        ## La única vez que el Cap. 2 nombra la rama fría de Itsuki en el Cap. 1.
        itsuki "Una cosa antes de empezar. La cuenta la llevo yo."

        narrador "Apretó la libreta contra el pecho."

        itsuki "No toques mi libreta."

        mc "No pensaba hacerlo."

        itsuki "Por si acaso."

        mc_pensamiento "Me lo había ganado. Una vez le quité un cuaderno de las manos."

    mc "¿Y esa libreta?"

    itsuki "Aquí apunto lo que debo. Y lo que me deben."

    itsuki "Lo que se paga, se tacha. Es muy sencillo."

    narrador "Me la giró un segundo. Casi todas las líneas estaban tachadas con una raya recta."

    narrador "Antes de que pudiera leer nada, la volvió a girar hacia ella."

    itsuki "Tu línea es esta. «Cuatro bocados del almuerzo de su hermana.»"

    if eco_almuerzo == "curry":

        ## Eco 12: él pidió «lo que sea, menos curry». Raiha no le hizo caso.
        itsuki "Curry con arroz. Tu hermana te lo puso aunque no lo querías."

        mc "¿Cómo sabes que no lo quería?"

        itsuki "Lo mirabas como a un enemigo. Yo me lo comí con mucho gusto."

    elif eco_almuerzo == "cafe":

        ## Eco 12: él pidió solo café para llevar. Raiha le preparó comida igual.
        itsuki "Arroz, tortilla y una salchicha cortada en forma de pulpo."

        mc "Ese día yo solo le pedí un café."

        itsuki "Pues tu hermana no te hizo caso. Por suerte para mí."

    elif eco_almuerzo == "nada":

        ## Eco 12: él no quiso desayunar y Raiha le preparó doble porción.
        itsuki "Era doble porción de todo. Por eso no se notó lo que me comí."

        mc "Yo sí lo noté."

        itsuki "Tú no cuentas. Tú no ibas a decir nada."

    else:

        ## Partida vieja (eco_almuerzo = None): versión neutra.
        itsuki "Arroz, tortilla y algo frito que no supe identificar. Estaba muy bueno."

    itsuki "Hoy la saldo. Cuatro bocados. Ni uno más."

    scene bg_calle_puestos
    with dissolve

    show itsuki c2_neutral at pj_habla(0.5)
    with dissolve

    mc "No hace falta que me pagues nada."

    show itsuki c2_orgullosa at pj_habla(0.5)
    with disolucion_lenta

    itsuki "Sí hace falta. Una deuda sin pagar es una promesa sin cumplir."

    itsuki "Y yo cumplo lo que prometo."

    narrador "Guardó la libreta en el bolsillo de la falda. Con cuidado, como si fuera un documento importante."

    narrador "Pasó a nuestro lado un señor con una bandeja de algo frito. Itsuki olfateó la comida."

    mc_pensamiento "Cuatro bocados. Ni uno más."

    mc_pensamiento "Ya no me lo creía."

    show itsuki c2_neutral at pj_calla(0.5)
    with disolucion_lenta

    hide itsuki
    with dissolve

    jump cap2_itsuki_m2


label cap2_itsuki_m2:

    ############################################################################
    ##  MOVIMIENTO 2 · La cita
    ##  Solo pasarlo bien. La comedia: «cuatro bocados» se vuelve una ruta por
    ##  los puestos, y cada puesto tiene su razón de sentido común para no contar
    ##  (un bocado de casa vale más que uno de puesto; quemaba; era postre).
    ##  La puestera la conoce de sobra: Itsuki viene mucho más de lo que admite.
    ##  CG 2: las bolitas de pulpo, con las mejillas llenas.
    ##  Estreno de c2_radiante: el primer mordisco al pastelito con forma de pez.
    ##  Lo ven las tres ramas.
    ##  Menú de gesto (sin puntos): mientras ella hace malabares con las bandejas,
    ##  él hace algo pequeño. gesto_cap2["itsuki"] = "bebida" / "servilleta" /
    ##  "bandeja". Eco en el cumpleaños (G12). Las tres vuelven a la misma línea.
    ############################################################################

    scene bg_calle_puestos
    with obturador

    show itsuki c2_neutral at pj_habla(0.5)
    with dissolve

    itsuki "Antes de empezar, hay que fijar el valor de la deuda."

    mc "¿El valor?"

    itsuki "Un bocado hecho en casa no vale lo mismo que un bocado de puesto."

    itsuki "Tu hermana se levantó temprano a cocinarlo. Eso hay que compensarlo."

    mc "¿Y cómo se compensa?"

    itsuki "Probando. No se puede comparar lo que uno no ha probado."

    mc_pensamiento "Lo dijo tan seria que casi me pareció lógico. Casi."

    show itsuki c2_neutral at pj_calla(0.5)
    with disolucion_lenta

    narrador "El primer puesto era de bolitas de pulpo. Fue directo, sin mirar los demás."

    hide itsuki
    with dissolve

    puestera "¡Itsuki! ¿Lo de siempre?"

    narrador "Itsuki se quedó quieta. Yo la miré a ella. Ella miró la plancha."

    show itsuki c2_sonrojada at pj_habla(0.5)
    with dissolve

    itsuki "...Una bandeja. La normal, por favor."

    puestera "¿La normal? ¿Te encuentras bien, niña?"

    itsuki "Perfectamente. Hoy vengo acompañada."

    puestera "Ah, por eso. Entonces te pongo dos palillos."

    show itsuki c2_sonrojada at pj_calla(0.5)
    with disolucion_lenta

    mc_pensamiento "«Lo de siempre». Venía tanto que ya tenía un pedido con nombre."

    hide itsuki
    with dissolve

    scene cg_itsuki_puestos
    with dissolve

    narrador "Le dio la bandeja. Itsuki se comió la primera bolita sin soplarla."

    itsuki "Uno."

    narrador "Y abrió mucho los ojos. Quemaba."

    itsuki "...Ese no cuenta. Estaba demasiado caliente. No lo pude saborear bien."

    mc "Te lo comiste igualmente."

    itsuki "Comer no es saborear. Son cosas distintas."

    narrador "Sopló la segunda con mucho cuidado y se la comió despacio, con los ojos cerrados."

    itsuki "Uno. Este sí."

    mc "¿Y cuánto vale comparado con lo de Raiha?"

    itsuki "Todavía no lo sé. Me falta probar más."

    narrador "Se comió la tercera. Y la cuarta. Ya no las contaba en voz alta."

    mc_pensamiento "Tenía las mejillas llenas. Y aun así parecía muy seria."

    itsuki "Esta bandeja era de prueba. No cuenta para la deuda."

    scene bg_calle_puestos
    with dissolve

    narrador "Siguió hasta el puesto de bollos al vapor. Compró dos y me dio uno."

    show itsuki c2_neutral at pj_habla(0.5)
    with dissolve

    itsuki "Dos. Este sí cuenta."

    mc "Pero me diste uno a mí."

    itsuki "Por eso cuenta. Esta vez compartimos, como aquel día en la azotea."

    mc_pensamiento "Tenía su lógica. Una lógica que siempre terminaba con ella comiendo."

    show itsuki c2_neutral at pj_calla(0.5)
    with disolucion_lenta

    hide itsuki
    with dissolve

    narrador "Después vinieron los fideos chinos. Luego, el maíz asado."

    narrador "Ninguno contó. Uno llevaba demasiada salsa. El otro, no tenía suficiente."

    narrador "Al llegar al puesto de pastelitos con forma de pez, Itsuki se paró en seco."

    show itsuki c2_neutral at pj_habla(0.5)
    with dissolve

    itsuki "Estos rellenos de dulce son los mejores de la calle."

    mc "¿No era la primera vez que venías?"

    itsuki "Yo no dije eso. Tú lo supusiste."

    narrador "Compró uno. Lo miró un segundo y le dio un mordisco."

    ## Estreno de c2_radiante: el primer mordisco. Lo ven las tres ramas.
    show itsuki c2_radiante at pj_habla(0.5)
    with disolucion_lenta

    itsuki "...Mmm."

    mc_pensamiento "No dijo nada más. No hacía falta."

    mc_pensamiento "Era la primera vez que la veía sonreír con toda la cara."

    show itsuki c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    itsuki "Este no cuenta. Es postre. Los postres van aparte."

    mc "¿Desde cuándo?"

    itsuki "Desde siempre. Es sentido común."

    narrador "Para entonces llevaba una bandeja en cada mano y el pastelito entre los dientes."

    narrador "Intentaba sacar la libreta del bolsillo de la falda sin soltar nada."

    show itsuki c2_neutral at pj_calla(0.5)
    with disolucion_lenta

    ## --- Menú de gesto (sin puntos). Eco en el cumpleaños, G12 -----------------
    menu:

        mc_pensamiento "Está a punto de tirarlo todo. Debo hacer algo."

        "Ir a comprarle algo de beber.":

            $ gesto_cap2["itsuki"] = "bebida"

            narrador "Llevaba toda la tarde comiendo y no había pedido agua ni una vez."

            narrador "Fui al puesto de bebidas y volví con un té frío. Se lo dejé delante."

            itsuki "Yo no te lo pedí."

            mc "Por eso te lo traje."

            narrador "Se lo bebió de un trago. Medio vaso, por lo menos."

            show itsuki c2_sonriendo at pj_habla(0.5)
            with disolucion_lenta

            itsuki "...Ese no lo apunto. Las bebidas tampoco cuentan."

        "Pasarle una servilleta. Tiene salsa en la mejilla.":

            $ gesto_cap2["itsuki"] = "servilleta"

            narrador "Tenía una mancha de salsa en la mejilla. No se había dado cuenta."

            narrador "Saqué una servilleta del puesto y se la tendí, sin decir nada."

            itsuki "¿Para qué es eso?"

            mc "Límpiate la mejilla izquierda."

            narrador "Se limpió tan rápido que casi se le cae el pastelito."

            show itsuki c2_sonrojada at pj_habla(0.5)
            with disolucion_lenta

            itsuki "¿Cuánto tiempo llevaba ahí?"

            mc "Desde las bolitas de pulpo."

            itsuki "...Y no dijiste nada. Eso es grave."

        "Sostenerle una bandeja para que coma tranquila.":

            $ gesto_cap2["itsuki"] = "bandeja"

            narrador "Le quité una de las bandejas de la mano. La de los fideos, que ya se inclinaba."

            itsuki "Puedo con las dos."

            mc "Ya lo sé. Pero así comes tranquila."

            narrador "Lo pensó. Le dio otro mordisco al pastelito."

            show itsuki c2_sonriendo at pj_habla(0.5)
            with disolucion_lenta

            itsuki "Está bien. Pero no te comas nada de esa bandeja."

            itsuki "Te estoy vigilando."

    show itsuki c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    narrador "Por fin sacó la libreta. Miró la cuenta y luego la calle."

    narrador "Faltaba un solo puesto. El de los pinchos de pollo."

    itsuki "Dos bocados contados. Faltan dos."

    itsuki "Los pinchos son el final. Ahí se salda."

    mc_pensamiento "Llevábamos cinco puestos. Y según ella, dos bocados."

    show itsuki c2_neutral at pj_calla(0.5)
    with disolucion_lenta

    hide itsuki
    with dissolve

    jump cap2_itsuki_m3


label cap2_itsuki_m3:

    ############################################################################
    ##  MOVIMIENTO 3 · La Grieta
    ##  El puesto de pinchos y las mesas altas. Queda un solo taburete libre y van
    ##  los dos a la vez: el asiento del día 1, sin que nadie lo nombre.
    ##  Tercer y cuarto bocado: la deuda de comida queda saldada y se tacha.
    ##  CG 3: en la página solo queda una línea sin tachar, la disculpa. Si
    ##  e6_disculpa_pendiente está activa: «Lo anoté».
    ##  Eco 9 (eco_rendirse): ella le devuelve su respuesta del prólogo.
    ##  La herida, a medias: si tacha también esa línea, ya no le debe nada y no
    ##  queda ninguna razón para verlo. Ella, que siempre termina sus frases, deja
    ##  esta sin terminar. Él lo entiende en un pensamiento.
    ##  Música: la pista de la cita se apaga al tachar; luego, silencio.
    ############################################################################

    scene bg_calle_puestos
    with obturador

    narrador "El puesto de pinchos estaba al fondo de la calle."

    narrador "Itsuki pidió una bandeja de cuatro pinchos. Ni uno más."

    narrador "En las mesas altas de al lado quedaba un solo taburete libre. Fuimos hacia él a la vez."

    narrador "Y a la vez nos paramos, con la mano a medio camino."

    mc_pensamiento "Ya me había pasado. Con otro asiento, el primer día."

    mc "Siéntate tú."

    show itsuki c2_neutral at pj_habla(0.5)
    with dissolve

    itsuki "...Gracias."

    narrador "Se sentó. Dejó la bandeja en la mesa y se comió el primer pincho sin decir nada."

    itsuki "Tres."

    narrador "Me ofreció la bandeja. Tomé uno. Ella tomó el siguiente."

    itsuki "Cuatro."

    show itsuki c2_orgullosa at pj_habla(0.5)
    with disolucion_lenta

    itsuki "La deuda queda saldada. Cuatro bocados, tal como prometí."

    mc "Y cinco puestos de propina."

    itsuki "Eso fue investigación. No cuenta."

    show itsuki c2_neutral at pj_calla(0.5)
    with disolucion_lenta

    hide itsuki
    with dissolve

    stop music fadeout 2.0

    scene cg_itsuki_tachado
    with dissolve

    narrador "Abrió la libreta sobre la mesa y tachó mi línea con una raya recta."

    narrador "Esta vez no giró la página. La dejó ahí, entre los dos."

    narrador "Todo estaba tachado. Las deudas con sus hermanas y la mía."

    narrador "Todo menos una línea, al final."

    mc_pensamiento "«Disculpa.» Sin cantidad. Sin fecha."

    if e6_disculpa_pendiente:

        ## Cobra el E6 (e6_intento): «Esta vez sí lo anoto».
        itsuki "Lo anoté."

        itsuki "Dije que esta vez lo anotaría. Y lo anoté."

    else:

        itsuki "Esa la escribí hace tiempo. Nunca la taché."

    narrador "Tenía el lápiz encima de esa línea. No lo bajaba."

    if eco_rendirse == "pagan":

        ## Eco 9: «Porque me pagan.»
        itsuki "El primer día me dijiste que no te rendías porque te pagaban."

        itsuki "Hoy nadie te paga. Y viniste igual."

    elif eco_rendirse == "problemas":

        ## Eco 9: «Porque no dejo problemas sin resolver.»
        itsuki "El primer día me dijiste que nunca dejabas un problema sin resolver."

        itsuki "Hoy no hay ningún problema. Y viniste igual."

    elif eco_rendirse == "silencio":

        ## Eco 9: él no contestó y recogió los cuadernos.
        itsuki "El primer día no me contestaste. Te pusiste a recoger los cuadernos."

        itsuki "Hoy no hay nada que recoger. Y viniste igual."

    else:

        ## Partida vieja (eco_rendirse = None): versión neutra.
        itsuki "Hoy nadie te obliga a estar aquí. Y viniste igual."

    mc "Me citaste tú."

    itsuki "Por la deuda. Y la deuda ya está pagada."

    itsuki "Si tacho esta también, ya no te debo nada. Y entonces ya no hay ninguna razón para que—"

    narrador "Se calló. Cerró la libreta despacio, con la mano encima."

    scene bg_calle_puestos
    with dissolve

    show itsuki c2_neutral at pj_calla(0.5)
    with dissolve

    mc_pensamiento "Itsuki siempre termina sus frases. Esa no la terminó."

    mc_pensamiento "La comida estaba pagada. Entre los dos solo quedaba esa línea."

    mc_pensamiento "Si la tachaba, ya no tendría por qué volver a verme. Por eso no la tachaba."

    jump cap2_itsuki_m4


label cap2_itsuki_m4:

    ############################################################################
    ##  MOVIMIENTO 4 · La Decisión
    ##  CG 4 (al menos 10 líneas) → sprite → «Hora de decidir» y tarjetas.
    ##  El tema de Itsuki entra aquí (CAP2_DEFINICION §10).
    ##  En la bandeja queda un pincho: el de la tibia y el del CG 5.
    ##  Las opciones se escriben cálida / tibia / fría; decision_peso las baraja.
    ##  Las tres cierran la cuenta entre los dos: con la verdad (cálida), con una
    ##  broma (tibia) o con dinero (fría).
    ##  Cálida: él se disculpa primero, sin adornos; eco 10 (eco_azotea): ella
    ##  lleva la cuenta de quién empezó; después, su disculpa, formal. Ella le
    ##  pasa el lápiz y él tacha la línea.
    ##  Tibia: el último pincho como pago en broma. A mano con la comida; la
    ##  disculpa sigue abierta.
    ##  Fría: él paga todo lo de la tarde. Ella escribe «saldado» sobre la página
    ##  entera, disculpa incluida, y la cierra. Gana el orgullo de los dos.
    ############################################################################

    play music itsuki fadein 2.0

    scene cg_itsuki_taburete
    with dissolve

    narrador "Se quedó sentada en el taburete, con la libreta cerrada entre las manos."

    narrador "En la bandeja quedaba un pincho. Ninguno de los dos lo tocaba."

    itsuki "Olvida lo último que dije. Hablaba de cuentas, nada más."

    mc "No dije nada."

    itsuki "Lo estabas pensando. Se te nota."

    narrador "Pasó el pulgar por el borde de la libreta, de arriba abajo."

    itsuki "La comida es fácil. Se pide, se paga y se tacha."

    itsuki "Una disculpa no tiene precio. No sé con qué se paga."

    mc "¿Y por eso la dejas ahí?"

    itsuki "La dejo ahí porque es mía. Y porque todavía no estoy lista para tacharla."

    narrador "Me miró sin apartar la vista."

    itsuki "Ahora te toca a ti. Di algo."

    scene bg_calle_puestos
    with dissolve

    show itsuki c2_neutral at pj_calla(0.5)
    with dissolve

    $ decision_peso("itsuki", _("¿Qué le dirás a Itsuki?"), _("La comida ya está pagada. Queda una línea sin tachar, y ella no quiere tacharla."))

    menu:

        mc_pensamiento "Tiene la libreta cerrada entre las manos. Y en la bandeja queda un pincho."

        "Decir lo de aquel día, sin adornos.":
            jump cap2_itsuki_m4a

        "Romper el hielo con una broma y el último pincho.":
            jump cap2_itsuki_m4b

        "Pagar la cuenta entera. Así quedamos a mano.":
            jump cap2_itsuki_m4c


## ---------------------------------------------------------------
## Movimiento 4A · Rama cálida
## ---------------------------------------------------------------

label cap2_itsuki_m4a:

    $ itsuki_rama_cap2 = "calida"
    $ itsuki_visitada_cap2 = True
    $ itsuki_disculpa_cap2 = "saldada"
    $ sumar_punto("itsuki", 3)

    mc "El primer día me pediste ayuda y te dije que no. Sin pensarlo."

    mc "Te dije que aprender era un proceso personal. Me equivoqué. Perdón."

    show itsuki c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    narrador "No dijo nada. Abrió la libreta y la volvió a cerrar."

    if eco_azotea == "explicar":

        ## Eco 10: en la azotea del prólogo él le explicó por qué fue tan seco.
        itsuki "Empezaste tú. Aunque en la azotea ya me diste una explicación."

        itsuki "Era media disculpa. Hoy la terminaste."

    elif eco_azotea == "apuntes":

        ## Eco 10: en la azotea del prólogo él sacó los apuntes y no habló.
        itsuki "En la azotea, sacaste los apuntes y no dijiste nada."

        itsuki "Hoy empezaste tú. Lo cuento."

    else:

        ## Partida vieja (eco_azotea = None): versión neutra.
        itsuki "Empezaste tú. Lo cuento."

    narrador "Se bajó del taburete y se puso de pie, delante de mí."

    itsuki "Yo te llamé arrogante y carente de empatía. Delante de toda la clase."

    itsuki "Fue injusto. No te conocía. Te pido disculpas."

    narrador "Inclinó la cabeza, muy recta. Como si estuviera en una ceremonia."

    mc_pensamiento "No le tenía miedo a la disculpa. Le tenía miedo a lo que venía después."

    mc_pensamiento "A no tener ninguna excusa para volver a verme."

    show itsuki c2_sonrojada at pj_habla(0.5)
    with disolucion_lenta

    narrador "Abrió la libreta en la última línea y me tendió el lápiz."

    itsuki "Tachas tú. Es tu disculpa también."

    narrador "Hice una raya recta. No me salió tan recta como las suyas."

    show itsuki c2_sonrojada at pj_calla(0.5)
    with disolucion_lenta

    jump cap2_itsuki_m5


## ---------------------------------------------------------------
## Movimiento 4B · Rama tibia
## ---------------------------------------------------------------

label cap2_itsuki_m4b:

    $ itsuki_rama_cap2 = "tibia"
    $ itsuki_visitada_cap2 = True
    $ itsuki_disculpa_cap2 = "pendiente"
    $ sumar_punto("itsuki", 1)

    narrador "Tomé el último pincho de la bandeja y se lo ofrecí."

    mc "Propongo un trato. Este pincho por la disculpa. Y quedamos en paz."

    show itsuki c2_orgullosa at pj_habla(0.5)
    with disolucion_lenta

    itsuki "¿Me estás pagando una disculpa con mi propio pincho?"

    mc "Técnicamente ya es mío. Me lo ofreciste."

    narrador "Se le escapó una risa. Se cubrió con la mano."

    show itsuki c2_sonriendo at pj_habla(0.5)
    with disolucion_lenta

    itsuki "Acepto el pincho. Con la comida estamos a mano."

    itsuki "La disculpa no se vende. Se queda donde está."

    narrador "Se comió el pincho y guardó la libreta en el bolsillo, sin abrirla."

    show itsuki c2_sonriendo at pj_calla(0.5)
    with disolucion_lenta

    mc_pensamiento "Me reí con ella. Y la línea se quedó ahí, sin tachar."

    mc_pensamiento "Pude preguntarle por qué no la tachaba. Preferí no hacerlo."

    jump cap2_itsuki_m5


## ---------------------------------------------------------------
## Movimiento 4C · Rama fría
## ---------------------------------------------------------------

label cap2_itsuki_m4c:

    $ itsuki_rama_cap2 = "fria"
    $ itsuki_visitada_cap2 = True
    $ itsuki_disculpa_cap2 = "tachada"
    $ desaires_cap2 += 1

    narrador "Saqué la billetera."

    mc "Todo lo de hoy lo pago yo."

    mc "Así quedamos a mano. Ninguno le debe nada al otro."

    show itsuki c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    itsuki "Eso no era lo que..."

    narrador "No terminó. Me miró la billetera, después la libreta."

    show itsuki c2_orgullosa at pj_habla(0.5)
    with disolucion_lenta

    itsuki "Muy generoso. Entonces ya no hay deudas."

    narrador "Abrió la libreta y escribió «saldado» en grande, sobre la página entera."

    narrador "También sobre la última línea. Después la cerró y la guardó."

    show itsuki c2_neutral at pj_calla(0.5)
    with disolucion_lenta

    mc_pensamiento "Tachó la disculpa sin leerla. Lo vi."

    mc_pensamiento "Lo anoté y fui a pagar. Era lo más justo para los dos."

    jump cap2_itsuki_m5


label cap2_itsuki_m5:

    ############################################################################
    ##  MOVIMIENTO 5 · Lo que queda de la tarde
    ##  Cálida: se encienden los farolillos. Por primera vez no le debe nada a
    ##          nadie, y no sabe qué hacer con eso. El último pincho sigue en la
    ##          bandeja. El tema de Itsuki sigue sonando.
    ##  Tibia:  salen de la calle; ella apunta los puestos «para otro día». Un
    ##          «casi» con la línea de la disculpa que se corta.
    ##  Fría:   él paga puesto por puesto; ella espera con las bandejas vacías.
    ##  Tibia y fría: la música se corta al empezar (CAP2_DEFINICION §10).
    ##  Corto a propósito en la tibia y la fría: el peso va al CG 5 de la cálida.
    ############################################################################

    if itsuki_rama_cap2 == "calida":

        scene bg_calle_puestos_noche
        with obturador

        narrador "Mientras tanto, se fueron encendiendo los farolillos de la calle, uno detrás de otro."

        show itsuki c2_neutral at pj_habla(0.5)
        with dissolve

        narrador "Itsuki miraba la libreta abierta. La página entera, tachada."

        itsuki "Es la primera vez que no le debo nada a nadie."

        mc "¿Y qué se siente?"

        itsuki "Es raro. Como haber terminado un examen antes de tiempo."

        itsuki "No sé qué hacer con las manos."

        narrador "Cerró la libreta y la guardó. Esta vez, en el fondo del bolso."

        show itsuki c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Y tengo hambre otra vez. Eso no es raro."

        mc_pensamiento "Sin la libreta en la mano se veía más tranquila."

        narrador "En la bandeja seguía el último pincho. Ya frío. Ella lo miraba de reojo."

        show itsuki c2_sonriendo at pj_calla(0.5)
        with disolucion_lenta

    elif itsuki_rama_cap2 == "tibia":

        stop music fadeout 2.0

        scene bg_calle_puestos_noche
        with obturador

        show itsuki c2_neutral at pj_habla(0.5)
        with dissolve

        narrador "Salimos de la calle con los farolillos ya encendidos."

        itsuki "Sobre la última línea..."

        narrador "Se detuvo. Se tocó el bolsillo donde llevaba la libreta."

        itsuki "Nada. Otro día."

        show itsuki c2_neutral at pj_calla(0.5)
        with disolucion_lenta

        mc_pensamiento "Otro día. No le pregunté cuál."

    else:

        stop music fadeout 2.0

        scene bg_calle_puestos_noche
        with obturador

        narrador "Pagué en cada puesto. Itsuki me esperaba con las bandejas vacías."

        show itsuki c2_neutral at pj_habla(0.5)
        with dissolve

        itsuki "Gracias por la tarde. Fue muy correcta."

        show itsuki c2_neutral at pj_calla(0.5)
        with disolucion_lenta

        mc_pensamiento "Correcta. Así llamó al almuerzo de Raiha. No sonó igual."

    jump cap2_itsuki_m6


label cap2_itsuki_m6:

    ############################################################################
    ##  MOVIMIENTO 6 · Despedida
    ##  Las tres ramas, en la misma calle de puestos, de noche.
    ##  Cálida: CG 5, tono romántico. Se libera el taburete de al lado y ella lo
    ##          hace sentarse junto a ella (el gesto físico: le tira de la manga).
    ##          Le da el último pincho sin apuntarlo: «Esto no lo apuntes». Es lo
    ##          primero que le da gratis. Él sabe en un pensamiento que va a volver
    ##          sin ninguna excusa; nadie lo dice en voz alta. Aquí se repite
    ##          c2_radiante, la única vez de la cita (CAP2_DEFINICION §10).
    ##  Tibia:  bajo el cartel de la entrada. Ella se despide con la libreta en
    ##          el bolsillo y la línea todavía abierta.
    ##  Fría:   bajo el cartel de la entrada. La libreta ya no tiene ninguna línea
    ##          abierta. Él se va con las cuentas claras.
    ############################################################################

    if itsuki_rama_cap2 == "calida":

        narrador "Los de la mesa de al lado se fueron. Quedó libre el taburete junto al suyo."

        show itsuki c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        narrador "Antes de que pudiera decir nada, me tiró de la manga."

        itsuki "Siéntate. Hay sitio para los dos."

        hide itsuki
        with dissolve

        scene cg_itsuki_pincho
        with dissolve

        narrador "Me senté. Los taburetes estaban tan juntos que nuestros hombros se tocaban."

        narrador "Ella no se apartó."

        narrador "Tomó el último pincho de la bandeja. Lo miró un rato."

        itsuki "Este era para ti. Desde el principio."

        mc "¿No ibas a apuntarlo?"

        itsuki "Esto no lo apuntes."

        narrador "Lo dijo sin mirarme. Tenía la cara tan roja como los farolillos."

        itsuki "No es un pago. Tampoco es una deuda."

        itsuki "Es un pincho. Y te lo doy porque quiero."

        mc "Está frío."

        itsuki "Ya lo sé. Cómetelo igual."

        narrador "Le di un mordisco. Ella se rio, despacio, con toda la cara."

        mc "¿Y tú?"

        itsuki "Yo ya comí suficiente por hoy. Por primera vez."

        narrador "Le devolví la mitad. Se la comió sin protestar."

        mc_pensamiento "Ya no había ninguna línea que nos uniera. Ni deuda, ni disculpa."

        mc_pensamiento "Y aun así supe que iba a volver a esta calle. Sin excusa. Solo para verla."

        mc_pensamiento "Ella también lo sabía. Por eso no apartó el hombro."

        scene bg_calle_puestos_noche
        with dissolve

        show itsuki c2_radiante at pj_habla(0.5)
        with dissolve

        narrador "Nos quedamos ahí hasta que la puestera empezó a recoger."

        itsuki "La próxima vez invito yo."

        itsuki "Y no lo voy a apuntar."

        mc "Claro, sin apuntarlo."

        hide itsuki
        with dissolve

        stop music fadeout 2.0

        mc_pensamiento "Esa noche no hubo cuentas pendientes."

        mc_pensamiento "Pero los dos ya estábamos pensando en la próxima vez."

    elif itsuki_rama_cap2 == "tibia":

        scene bg_calle_puestos_noche
        with dissolve

        show itsuki c2_sonriendo at pj_habla(0.5)
        with dissolve

        narrador "Bajo el cartel de la entrada, se paró y me hizo una pequeña reverencia."

        itsuki "Gracias por la tarde. Lo pasé bien."

        itsuki "El 5, ven con el estomago vacio. Nino va a cocinar para todos."

        hide itsuki
        with dissolve

        stop music fadeout 2.0

        mc_pensamiento "Se fue con la mano en el bolsillo, encima de la libreta."

        mc_pensamiento "Quedamos a mano con la comida. Con lo demás, seguíamos igual."

    else:

        scene bg_calle_puestos_noche
        with dissolve

        show itsuki c2_neutral at pj_habla(0.5)
        with dissolve

        narrador "Bajo el cartel de la entrada, se paró y me hizo una reverencia muy correcta."

        itsuki "Hasta el lunes. Llega puntual."

        hide itsuki
        with dissolve

        narrador "Se fue sin mirar atrás."

        mc_pensamiento "Ya no había ninguna línea con mi nombre. Ni pagada ni pendiente."

        mc_pensamiento "Las cuentas estaban claras. Eso era lo que quería, ¿no?"

    return

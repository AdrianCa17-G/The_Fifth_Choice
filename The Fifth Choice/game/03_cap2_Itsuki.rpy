################################################################################
##  03_cap2_Itsuki.rpy — Cita de Itsuki · «La deuda» (G06, pulida el 12/12/2026)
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
##           e6_disculpa_pendiente (Mov. 3), eco_almuerzo (Mov. 1),
##           eco_rendirse (Mov. 3), eco_azotea (Mov. 4, solo cálida)
##  Escribe: itsuki_rama_cap2, itsuki_visitada_cap2, desaires_cap2 (Mov. 4),
##           itsuki_disculpa_cap2 (Mov. 4, para el Cap. 3),
##           gesto_cap2["itsuki"] (Mov. 2) y los puntos con sumar_punto
##           (cálida 3, tibia 1, fría 0). El menú de gesto no suma puntos.
##  Guion:   docs/CAPITULO_2/CAP2_DEFINICION.md §5.
##
##  La libreta: pequeña, de bolsillo; la lleva metida en el fajín. Desde el E6
##  («Esta vez sí lo anoto») Itsuki apunta lo que debe y lo que le deben. Lo que se
##  paga, se tacha. Al empezar la cita solo quedan dos líneas abiertas: los cuatro
##  bocados y la disculpa.
##  Semillas del Mov. 2 (las dos se cobran sin explicarlas):
##    - «Compañera de laboratorio: un libro de química». Tachada el último día del
##      colegio anterior; no han vuelto a hablar. Es lo que pasa cuando se tacha
##      la última línea → la Grieta.
##    - «Ichika no presta. Regala. Eso no se puede apuntar.» → el CG 5.
##  La herida (Grieta): al saldar la comida, solo queda la disculpa. Si también la
##  paga, ya no le deberá nada y no tendrá ninguna razón para verlo. Por eso la
##  deja pendiente: es el último hilo. Ella lo empieza a decir y se corta; él lo
##  entiende en un pensamiento.
##  Disculpas (solo cálida): las del día 1. Él, el «No» sin pensarlo y el asiento;
##  ella, haberlo llamado arrogante y carente de empatía.
##  CG 5: le da el último pincho y le cierra la libreta con la mano encima de la
##  de él: «Esto no lo apuntes». Es lo primero que le regala.
##
##  Voz: registro formal de siempre (frases completas, sin muletillas juveniles).
##  Glotona y torpe con el afecto; el humor es de contable (valor de la deuda,
##  columnas, firmas), con razones de sentido común dichas con toda seriedad.
##  Nunca dice el nombre del protagonista (doblaje).
##  Términos del texto: «puestos», «bolitas de pulpo», «bollos al vapor»,
##  «fideos chinos», «maíz asado», «pastelitos con forma de pez», «pinchos de
##  pollo», «farolillos», «taburete», «fajín».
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
## abierta en una mano y un lápiz en la otra. Muy seria, repasando la página.
## Detrás, los toldos y el humo de los puestos.
image cg_itsuki_libreta = "images/cg/cap2_citas/itsuki_libreta.webp"

## CG 2 · La cita (sección de Itsuki). Itsuki de pie junto a un puesto, con una
## bandeja de bolitas de pulpo en una mano y un palillo en la otra, las mejillas
## llenas y los ojos brillando. Del MC solo se ve un brazo por el borde del cuadro.
image cg_itsuki_puestos = "images/cg/cap2_citas/itsuki_puestos.webp"

## CG 3 · La Grieta (sección de Itsuki). Plano cerrado, sin el MC. La libreta
## abierta sobre una mesa alta: una página llena de líneas tachadas y una sola sin
## tachar. La mano de Itsuki sostiene el lápiz encima, sin bajarlo.
image cg_itsuki_tachado = "images/cg/cap2_citas/itsuki_tachado.webp"

## CG 4 · La Decisión (sección de Itsuki). Plano POV, sin el MC. Itsuki sentada en
## el único taburete libre de la mesa alta, con la libreta cerrada entre las manos y
## una bandeja con un solo pincho de pollo. Mira a quien tiene delante y espera.
image cg_itsuki_taburete = "images/cg/cap2_citas/itsuki_taburete.webp"

## CG 5 · Momento cálido (sección de Itsuki). Solo en la rama cálida. Tono
## romántico. La calle de noche, con los farolillos encendidos. Los dos sentados
## en dos taburetes de la mesa alta, hombro con hombro. Itsuki, muy sonrojada y sin
## mirarlo, le acerca el último pincho de pollo con una mano; la otra descansa sobre
## la libreta cerrada, encima de la mano de él. Al MC se le ve de lado y de espaldas,
## con la cara fuera de cuadro o tapada por un farolillo en primer plano.
image cg_itsuki_pincho = "images/cg/cap2_citas/itsuki_pincho.webp"

## Pista nueva de la cita: suena de la Llegada a la Grieta (CAP2_DEFINICION §10).
## Code puede moverla a 00_definiciones.rpy con las demás pistas.
define audio.cita_itsuki = "audio/bgm/cap2/cita_itsuki.ogg"

## Hablante nuevo de una sola escena. Sin sprite: solo voz y placa.
## La señora del puesto de bolitas de pulpo (Mov. 2, todas las ramas): conoce a
## Itsuki de sobra. Code puede moverla a 00_definiciones.rpy con los secundarios.
define puestera = ui_personaje(_("Puestera"), "#A08C7A")

## Variable nueva para el Cap. 3: cómo quedó la disculpa del día 1.
## "saldada"  (cálida: se dicen las dos disculpas y él tacha la línea)
## "pendiente" (tibia: la línea sigue abierta; ella la guarda «hasta que sepa con
##             qué se paga»)
## "tachada"  (fría: ella escribe «saldado» sobre la página entera, disculpa
##             incluida, sin que nadie la diga)
## None si no hubo cita. Code puede moverla a 00_definiciones.rpy con las del Cap. 2.
default itsuki_disculpa_cap2 = None


label cap2_cita_itsuki:

    ############################################################################
    ##  MOVIMIENTO 1 · Llegada
    ##  Ella lo cita para saldar la deuda. Tronco común con el CG 1 (la libreta);
    ##  la primera línea de ella cambia según el Cap. 1: «Volviste» / no visitada
    ##  (la comida para dos, sin cuaderno: la libreta «mide la mitad») / cálida
    ##  (dónde mirar) / tibia (decir que no antes de oír) / fría (su propio lápiz).
    ##  Después, el eco 12: qué había en los cuatro bocados (eco_almuerzo). Si es
    ##  None, una versión neutra.
    ##  Esta es la única vez que el Cap. 2 nombra la rama fría de Itsuki.
    ############################################################################

    scene bg_calle_puestos
    with pagina

    play music cita_itsuki fadein 2.0

    if not itsuki_visitada_cap1 and not (e6_domingo == "promesa" and e6_domingo_hermana == "itsuki"):

        ## No visitada: él cumple la promesa del E6 (comida para dos, sin cuaderno).
        narrador "Le escribí a Itsuki: comida para dos, con una condición. Sin cuaderno."

        narrador "Contestó en un minuto."

        narrador "«Acepto. Sábado a las cinco, en los puestos. Los cuatro bocados los pago yo.»"

    else:

        narrador "El mensaje de Itsuki llegó el jueves por la noche."

        narrador "«Tengo una deuda contigo. Sábado a las cinco, en la calle de los puestos.»"

        narrador "Y debajo, un segundo mensaje: «No llegues tarde.»"

    narrador "La calle olía a plancha caliente y a salsa dulce. La gente comía de pie, como podía."

    scene cg_itsuki_libreta
    with dissolve

    narrador "Itsuki me esperaba bajo el cartel de la entrada, con una libreta pequeña abierta."

    narrador "Pasaba las hojas con el lápiz, muy seria. No miraba los puestos. Bueno, casi no."

    if e6_domingo == "promesa" and e6_domingo_hermana == "itsuki":

        ## No visitada en el Cap. 1, pero el domingo él subió a la azotea con
        ## comida para dos (03_cap2_apertura.rpy, cap2_ap_promesa_itsuki).
        itsuki "Volviste."

        mc "En la azotea dijiste que era una sola vez."

        itsuki "En la azotea. Esto es una calle. Son cuentas distintas."

        mc_pensamiento "Lo tenía todo pensado. Seguramente desde el domingo."

    elif not itsuki_visitada_cap1:

        narrador "Al verme, levantó las dos manos: la libreta en una, el lápiz en la otra."

        itsuki "Sin cuaderno. Cumplí la condición."

        mc_pensamiento "Una libreta es un cuaderno pequeño. Decidí no discutirlo todavía."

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

        mc_pensamiento "Ella me señalaba una calle entera. Salía ganando yo."

    elif rama_de("itsuki") == "tibia":

        itsuki "Antes de que digas nada: hoy no voy a decir que no antes de oírte."

        mc "¿Y eso?"

        itsuki "Me lo propuse. Es una norma nueva."

        itsuki "Pero el recorrido lo elijo yo. Esa norma es vieja."

    else:

        ## La única vez que el Cap. 2 nombra la rama fría de Itsuki en el Cap. 1.
        itsuki "Antes de empezar: la cuenta la llevo yo."

        narrador "Apretó la libreta contra el pecho."

        itsuki "Y el lápiz también es mío. Que quede claro."

        mc "No pensaba quitártelo."

        itsuki "Por si acaso."

        mc_pensamiento "Me lo había ganado. Una vez le resolví un ejercicio con su propio lápiz."

    mc "¿Y esa libreta?"

    itsuki "Aquí apunto lo que debo. Y lo que me deben."

    itsuki "Lo que se paga, se tacha. Así no queda nada pendiente con nadie."

    narrador "Me la giró un segundo. Casi todas las líneas estaban tachadas con una raya recta."

    narrador "Antes de que pudiera leer nada, la volvió a girar."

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

    narrador "Se guardó la libreta en el fajín. Con cuidado, igual que un documento oficial."

    narrador "Pasó un señor con una bandeja de algo frito. Itsuki lo siguió con la nariz."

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
    ##  los puestos, y cada puesto tiene su razón de contable para no contar
    ##  (el valor de la deuda; quemaba; era postre; las bebidas son líquidas).
    ##  La puestera la conoce de sobra: Itsuki pide tres bandejas cuando va sola.
    ##  CG 2: las bolitas de pulpo, con las mejillas llenas.
    ##  Estreno de c2_radiante: el primer mordisco al pastelito con forma de pez.
    ##  Lo ven las tres ramas.
    ##  Menú de gesto (sin puntos): mientras ella hace malabares con las bandejas,
    ##  él hace algo pequeño. gesto_cap2["itsuki"] = "bebida" / "servilleta" /
    ##  "bandeja". Eco en el cumpleaños (G12). Las tres vuelven a la misma línea.
    ##  Después, la libreta abierta siembra lo que se cobra más tarde: la línea
    ##  tachada de la compañera de laboratorio (Grieta) y «Ichika regala» (CG 5).
    ############################################################################

    scene bg_calle_puestos
    with obturador

    show itsuki c2_neutral at pj_habla(0.5)
    with dissolve

    itsuki "Primero hay que fijar el valor de la deuda."

    mc "¿El valor?"

    itsuki "Un bocado hecho en casa no vale lo mismo que un bocado de puesto."

    itsuki "Para saber cuánto vale lo de tu hermana, hay que comparar."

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

    puestera "¿Una? Si tú siempre pides tres."

    itsuki "Hoy vengo acompañada. Hay que dar buena imagen."

    puestera "Ah, por eso. Entonces te pongo dos palillos."

    show itsuki c2_sonrojada at pj_calla(0.5)
    with disolucion_lenta

    mc_pensamiento "Tres bandejas. Venía tanto que su pedido ya tenía nombre."

    hide itsuki
    with dissolve

    scene cg_itsuki_puestos
    with dissolve

    narrador "Itsuki se comió la primera bolita sin soplarla."

    itsuki "Uno."

    narrador "Y abrió mucho los ojos. Quemaba."

    itsuki "...Ese no cuenta. No lo pude saborear."

    mc "Te lo comiste igualmente."

    itsuki "Comer no es saborear. Son cosas distintas."

    narrador "Sopló la segunda y se la comió despacio, con los ojos cerrados."

    itsuki "Uno. Este sí."

    mc "¿Y cuánto vale comparado con lo de Raiha?"

    itsuki "Todavía no lo sé. Me falta probar más."

    narrador "Se comió la tercera. Y la cuarta. Ya no las contaba en voz alta."

    mc_pensamiento "Tenía las mejillas llenas. Y aun así parecía muy seria."

    itsuki "Esta bandeja era de prueba. No cuenta para la deuda."

    scene bg_calle_puestos
    with dissolve

    narrador "En el de bollos al vapor compró dos y me dio uno."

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

    narrador "En el puesto de pastelitos con forma de pez, Itsuki se paró en seco."

    show itsuki c2_neutral at pj_habla(0.5)
    with dissolve

    itsuki "Estos rellenos de dulce son los mejores de la calle."

    narrador "Compró uno. Lo miró un segundo y le dio un mordisco."

    ## Estreno de c2_radiante: el primer mordisco. Lo ven las tres ramas.
    show itsuki c2_radiante at pj_habla(0.5)
    with disolucion_lenta

    itsuki "...Mmm."

    mc_pensamiento "Era la primera vez que la veía sonreír con toda la cara."

    show itsuki c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    itsuki "Este no cuenta. Es postre. Los postres van aparte."

    mc "¿Desde cuándo?"

    itsuki "Desde siempre. Es sentido común."

    narrador "Ya llevaba una bandeja en cada mano y el pastelito entre los dientes."

    narrador "Intentaba sacar la libreta del fajín sin soltar nada."

    show itsuki c2_neutral at pj_calla(0.5)
    with disolucion_lenta

    ## --- Menú de gesto (sin puntos). Eco en el cumpleaños, G12 -----------------
    menu:

        mc_pensamiento "No le alcanzan las manos. Algo puedo hacer."

        "Ir a comprarle algo de beber.":

            $ gesto_cap2["itsuki"] = "bebida"

            narrador "Llevaba toda la tarde comiendo y no había bebido nada."

            narrador "Fui al puesto de bebidas y le traje un té frío."

            itsuki "¿Cuánto te debo?"

            mc "Nada."

            itsuki "Todo cuesta algo."

            narrador "Se bebió medio vaso de un trago."

            show itsuki c2_sonriendo at pj_habla(0.5)
            with disolucion_lenta

            itsuki "...Está bien. Las bebidas no se apuntan. Son líquidas."

        "Pasarle una servilleta. Tiene salsa en la mejilla.":

            $ gesto_cap2["itsuki"] = "servilleta"

            narrador "Tenía salsa en la mejilla y no se había dado cuenta."

            narrador "Le tendí una servilleta del puesto, sin decir nada."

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

            narrador "Le quité la bandeja de los fideos, que ya se inclinaba."

            itsuki "Puedo con las dos."

            mc "Ya lo sé. Pero así comes tranquila."

            narrador "Lo pensó. Le dio otro mordisco al pastelito."

            show itsuki c2_sonriendo at pj_habla(0.5)
            with disolucion_lenta

            itsuki "Está bien. Pero no te comas nada de esa bandeja."

            itsuki "Te estoy vigilando."

    show itsuki c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    narrador "Por fin sacó la libreta. Se leían líneas tachadas: «Nino: un paraguas». «Yotsuba: 300 yenes»."

    mc "¿Y de Ichika no hay nada?"

    itsuki "Ichika no presta. Regala. Eso no se puede apuntar."

    narrador "Más arriba, otra tachada: «Compañera de laboratorio: un libro de química»."

    mc "¿Y esa?"

    itsuki "Del colegio de antes. Se lo devolví el último día y lo taché."

    itsuki "No hemos vuelto a hablar. Ya no quedaba nada pendiente."

    mc_pensamiento "Lo dijo sin darle ninguna importancia."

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
    ##  El puesto de pinchos y las mesas altas. Queda un solo taburete libre: el
    ##  asiento del día 1, sin que nadie lo nombre. Esta vez él se lo deja.
    ##  Tercer y cuarto bocado: la deuda de comida queda saldada y se tacha.
    ##  CG 3: en la página solo queda una línea sin tachar, la disculpa. Si
    ##  e6_disculpa_pendiente está activa: «Lo anoté».
    ##  Eco 9 (eco_rendirse): ella le devuelve su respuesta del prólogo.
    ##  La herida, a medias: si tacha también esa línea, ya no le debe nada y no
    ##  queda ninguna razón para verlo. Ella, que siempre termina sus frases, deja
    ##  esta sin terminar. Él lo entiende en un pensamiento, por la línea de la
    ##  compañera de laboratorio (Mov. 2).
    ##  Música: la pista de la cita se apaga al tachar; luego, silencio.
    ############################################################################

    scene bg_calle_puestos
    with obturador

    narrador "Al fondo de la calle, en el puesto de pinchos, Itsuki pidió una bandeja de cuatro. Ni uno más."

    narrador "En las mesas altas quedaba un solo taburete libre. Itsuki lo miró. Después, a mí."

    mc_pensamiento "Un asiento libre y dos personas. Ya habíamos estado aquí. El primer día."

    mc "Siéntate tú."

    show itsuki c2_neutral at pj_habla(0.5)
    with dissolve

    itsuki "...Gracias."

    narrador "Se sentó y se comió el primer pincho sin decir nada."

    itsuki "Tres."

    narrador "Me ofreció la bandeja. Tomé uno. Ella tomó el siguiente."

    itsuki "Cuatro."

    show itsuki c2_orgullosa at pj_habla(0.5)
    with disolucion_lenta

    itsuki "La deuda queda saldada. Cuatro bocados, tal como prometí."

    mc "Y cinco puestos de propina."

    itsuki "Eso fue investigación. Va en otra columna."

    show itsuki c2_neutral at pj_calla(0.5)
    with disolucion_lenta

    hide itsuki
    with dissolve

    stop music fadeout 2.0

    scene cg_itsuki_tachado
    with dissolve

    narrador "Abrió la libreta sobre la mesa y tachó mi línea con una raya recta."

    narrador "Esta vez no giró la página. La dejó ahí, entre los dos."

    narrador "Todo estaba tachado. Sus hermanas, el libro de química y ahora la mía."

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

    mc_pensamiento "Me acordé del libro de química. Una raya recta, y nunca más una palabra."

    mc_pensamiento "Por eso no tachaba la mía."

    jump cap2_itsuki_m4


label cap2_itsuki_m4:

    ############################################################################
    ##  MOVIMIENTO 4 · La Decisión
    ##  CG 4 (12 líneas) → sprite → «Hora de decidir» y tarjetas.
    ##  El tema de Itsuki entra aquí (CAP2_DEFINICION §10).
    ##  En la bandeja queda un pincho: el de la tibia y el del CG 5.
    ##  Las opciones se escriben cálida / tibia / fría; decision_peso las baraja
    ##  al azar, así que la cálida no sale siempre en la misma posición.
    ##  Las tres cierran la cuenta entre los dos: con la verdad (cálida), con una
    ##  broma (tibia) o con dinero (fría).
    ##  Cálida: él se disculpa primero, sin adornos (el «No» y el asiento); eco 10
    ##  (eco_azotea): ella lleva la cuenta de quién empezó; después, su disculpa,
    ##  formal. Le pasa el lápiz y él tacha la línea. Ella no corrige la raya.
    ##  Tibia: el último pincho como pago en broma, con las normas de ella. A mano
    ##  con la comida; la disculpa no se vende y sigue abierta.
    ##  Fría: él le devuelve todo lo de la tarde; ella le devuelve a él el precio
    ##  exacto de sus cuatro pinchos y escribe «saldado» sobre la página entera,
    ##  disculpa incluida. Gana el orgullo de los dos.
    ############################################################################

    play music itsuki fadein 2.0

    scene cg_itsuki_taburete
    with dissolve

    narrador "Se quedó sentada en el taburete, con la libreta cerrada entre las manos."

    narrador "En la bandeja quedaba un pincho. Ninguno de los dos lo tocaba."

    itsuki "Olvida lo último que dije. Hablaba de cuentas, nada más."

    mc "No dije nada."

    itsuki "Lo estabas pensando. Se te nota."

    narrador "Daba golpecitos con el lápiz en la libreta. Uno por segundo."

    itsuki "La comida es fácil. Se pide, se paga y se tacha."

    itsuki "Una disculpa no tiene precio. No sé con qué se paga."

    mc "¿Y por eso la dejas ahí?"

    itsuki "La dejo ahí porque es mía. Y porque todavía no estoy lista para tacharla."

    narrador "Dejó el lápiz quieto y me miró."

    itsuki "Ahora tú. Una cuenta no se cierra con una sola firma."

    scene bg_calle_puestos
    with dissolve

    show itsuki c2_neutral at pj_calla(0.5)
    with dissolve

    $ decision_peso("itsuki", _("¿Qué le dirás a Itsuki?"), _("La comida ya está pagada. Queda una línea sin tachar, y ella no quiere tacharla."))

    menu:

        mc_pensamiento "Una línea sin tachar y un pincho sin dueño."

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

    mc "Y encima te pedí el asiento. No tenía mi nombre."

    mc "Me equivoqué. Perdón."

    show itsuki c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    narrador "No dijo nada. Abrió la libreta y la volvió a cerrar."

    if eco_azotea == "explicar":

        ## Eco 10: en la azotea del prólogo él le explicó por qué fue tan seco.
        itsuki "En la azotea ya me diste una explicación. Eso cuenta como media disculpa."

        itsuki "Hoy pagaste el resto. Y empezaste tú."

    elif eco_azotea == "apuntes":

        ## Eco 10: en la azotea del prólogo él sacó los apuntes y no habló.
        itsuki "En la azotea sacaste los apuntes y no me dijiste nada."

        itsuki "Hoy empezaste tú. Eso lo cuento."

    else:

        ## Partida vieja (eco_azotea = None): versión neutra.
        itsuki "Empezaste tú. Eso lo cuento."

    narrador "Se bajó del taburete y se puso delante de mí."

    itsuki "Yo te llamé arrogante y carente de empatía. Sin conocerte de nada."

    itsuki "Fue injusto. Te pido disculpas."

    narrador "Inclinó la cabeza, muy recta. Igual que en una ceremonia."

    show itsuki c2_sonrojada at pj_habla(0.5)
    with disolucion_lenta

    narrador "Abrió la libreta en la última línea y me tendió el lápiz."

    itsuki "Tachas tú. Esa disculpa también era tuya."

    narrador "Hice una raya. Me salió un poco torcida. Ella no la corrigió."

    mc_pensamiento "Ahora sí, ya no me debía nada."

    mc_pensamiento "Y no se movió del sitio."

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

    mc "Te propongo un trato: este pincho por la disculpa."

    show itsuki c2_orgullosa at pj_habla(0.5)
    with disolucion_lenta

    itsuki "¿Me estás pagando una disculpa con mi propio pincho?"

    mc "Me ofreciste la bandeja. Según tus normas, ya es mío."

    narrador "Se le escapó una risa y se tapó la boca."

    show itsuki c2_sonriendo at pj_habla(0.5)
    with disolucion_lenta

    itsuki "Acepto el pincho. Con la comida, estamos a mano."

    itsuki "La disculpa no se vende. Se queda donde está."

    narrador "Se comió el pincho en dos bocados. La libreta volvió al fajín sin abrirse."

    show itsuki c2_sonriendo at pj_calla(0.5)
    with disolucion_lenta

    mc_pensamiento "Me reí con ella. Y la línea se quedó ahí, sin tachar."

    mc_pensamiento "Sabía por qué no la tachaba. Me pareció más fácil hacerla reír que decírselo."

    jump cap2_itsuki_m5


## ---------------------------------------------------------------
## Movimiento 4C · Rama fría
## ---------------------------------------------------------------

label cap2_itsuki_m4c:

    $ itsuki_rama_cap2 = "fria"
    $ itsuki_visitada_cap2 = True
    $ itsuki_disculpa_cap2 = "tachada"
    $ desaires_cap2 += 1

    mc "Lo de hoy corre de mi cuenta. Te devuelvo los seis puestos."

    mc "Así quedamos a mano. Nadie debe nada."

    narrador "Dejé el dinero sobre la mesa."

    show itsuki c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    itsuki "Los cuatro pinchos no. Esos eran míos."

    narrador "Me devolvió unas monedas, en fila: el precio exacto de cuatro pinchos."

    show itsuki c2_orgullosa at pj_habla(0.5)
    with disolucion_lenta

    itsuki "Lo demás lo acepto. Muy generoso."

    narrador "Abrió la libreta y escribió «saldado» en grande, cruzando la página entera."

    narrador "También encima de la última línea. Después la cerró."

    show itsuki c2_neutral at pj_calla(0.5)
    with disolucion_lenta

    mc_pensamiento "La disculpa quedó debajo, sin leerse. Lo vi."

    mc_pensamiento "Un error de redondeo. Lo dejé pasar y guardé la billetera."

    jump cap2_itsuki_m5


label cap2_itsuki_m5:

    ############################################################################
    ##  MOVIMIENTO 5 · Lo que queda de la tarde
    ##  Cálida: se encienden los farolillos. Por primera vez no le debe nada a
    ##          nadie: como entregar un examen antes de tiempo. Deja la libreta
    ##          abierta en la mesa, con el lápiz encima (la cierra en el CG 5).
    ##          El último pincho sigue en la bandeja. El tema de Itsuki sigue.
    ##  Tibia:  salen de la calle. En el puesto de pastelitos ella compra dos; el
    ##          «casi»: tarda un segundo de más en soltar el papel y se pone a
    ##          elogiar los farolillos.
    ##  Fría:   vuelven a la entrada; ella lleva las bandejas vacías, apiladas.
    ##          «Correcta», como el almuerzo de Raiha en el acuario.
    ##  Tibia y fría: la música se corta al empezar (CAP2_DEFINICION §10).
    ##  Corto a propósito en la tibia y la fría: el peso va al CG 5 de la cálida.
    ############################################################################

    if itsuki_rama_cap2 == "calida":

        scene bg_calle_puestos_noche
        with obturador

        narrador "Se fueron encendiendo los farolillos de la calle, uno detrás de otro."

        show itsuki c2_neutral at pj_habla(0.5)
        with dissolve

        narrador "Itsuki miraba la libreta, abierta sobre la mesa con el lápiz encima. Toda tachada."

        itsuki "Es la primera vez que no le debo nada a nadie."

        mc "¿Y qué tal se siente?"

        itsuki "Raro. Como entregar un examen antes de tiempo."

        itsuki "Me quedo mirando la hoja, por si me equivoqué en algo."

        show itsuki c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        itsuki "Y tengo hambre otra vez. Eso no es raro."

        mc_pensamiento "Se la veía más tranquila sin la libreta en la mano."

        narrador "En la bandeja seguía el último pincho. Ya frío. Ella lo miraba de reojo."

        show itsuki c2_sonriendo at pj_calla(0.5)
        with disolucion_lenta

    elif itsuki_rama_cap2 == "tibia":

        stop music fadeout 2.0

        scene bg_calle_puestos_noche
        with obturador

        narrador "Salimos con los farolillos ya encendidos. En el puesto de pastelitos, Itsuki compró dos."

        show itsuki c2_sonriendo at pj_habla(0.5)
        with dissolve

        itsuki "Uno para ti. Es postre: no cuenta."

        narrador "Me lo dio. Por un segundo no soltó el papel. Yo tampoco."

        show itsuki c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        narrador "Lo soltó de golpe y miró los farolillos."

        itsuki "Están muy bien colgados. Todos a la misma altura."

        show itsuki c2_sonrojada at pj_calla(0.5)
        with disolucion_lenta

        mc_pensamiento "Nunca había oído a nadie elogiar cómo estaba colgado un farolillo."

    else:

        stop music fadeout 2.0

        scene bg_calle_puestos_noche
        with obturador

        narrador "Volvimos hacia la entrada. Itsuki llevaba las bandejas vacías, apiladas."

        show itsuki c2_neutral at pj_habla(0.5)
        with dissolve

        itsuki "Ha sido una tarde muy correcta."

        show itsuki c2_neutral at pj_calla(0.5)
        with disolucion_lenta

        mc_pensamiento "Correcta. Así llamó en el acuario al almuerzo de Raiha."

        mc_pensamiento "Raiha se lo tomó como un elogio. Yo no supe cómo tomármelo."

    jump cap2_itsuki_m6


label cap2_itsuki_m6:

    ############################################################################
    ##  MOVIMIENTO 6 · Despedida
    ##  Las tres ramas, en la misma calle de puestos, de noche.
    ##  Cálida: CG 5, tono romántico. Se libera el taburete de al lado y ella le
    ##          tira de la manga para que se siente. Le da el último pincho; él,
    ##          por costumbre, va a por el lápiz, y ella cierra la libreta con la
    ##          mano encima de la de él: «Esto no lo apuntes». Es un regalo (la
    ##          semilla de Ichika); nadie lo explica. Muerden del mismo pincho.
    ##          Él sabe lo que siente en un pensamiento; nadie lo dice en voz alta.
    ##          Aquí se repite c2_radiante, la única vez de la cita (§10).
    ##  Tibia:  bajo el cartel de la entrada. La línea sigue abierta «hasta que
    ##          sepa con qué se paga». Él lo sabe y se lo calla: también le conviene.
    ##  Fría:   bajo el cartel de la entrada. Él se va con la cuenta cuadrada al yen.
    ############################################################################

    if itsuki_rama_cap2 == "calida":

        narrador "La mesa de al lado se vació. Quedó libre el taburete junto al suyo."

        show itsuki c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        narrador "Antes de que dijera nada, me tiró de la manga."

        itsuki "Siéntate. Hay sitio para los dos."

        hide itsuki
        with dissolve

        scene cg_itsuki_pincho
        with dissolve

        narrador "Me senté. Los taburetes estaban tan juntos que nuestros hombros se tocaban."

        narrador "Ella no se apartó."

        narrador "Tomó el último pincho y me lo acercó. No lo soltó."

        itsuki "Este era para ti. Desde el principio."

        narrador "Por costumbre, mi otra mano fue a por el lápiz."

        narrador "Ella puso su mano encima de la mía y cerró la libreta."

        itsuki "Esto no lo apuntes."

        narrador "Lo dijo bajito, sin mirarme. Tenía la cara tan roja como los farolillos."

        mc_pensamiento "«Ichika no presta. Regala.»"

        mc "Está frío."

        itsuki "Ya lo sé. Muerde igual."

        narrador "Mordí sin quitárselo de la mano. Su mano seguía sobre la mía."

        narrador "Después mordió ella, del mismo lado. Se dio cuenta tarde."

        itsuki "...Eso tampoco."

        mc_pensamiento "El primer día se comió el último bocado a la fuerza, por mi culpa. Hoy me daba el suyo."

        mc_pensamiento "Ya no hacía falta ninguna línea para volver a esta calle. Quería volver por ella."

        mc_pensamiento "Si eso era una deuda, era la primera que no tenía ganas de saldar."

        scene bg_calle_puestos_noche
        with dissolve

        ## Segunda y última vez de c2_radiante en la cita.
        show itsuki c2_radiante at pj_habla(0.5)
        with dissolve

        narrador "Nos quedamos hasta que el señor de los pinchos empezó a recoger."

        itsuki "La próxima vez invito yo."

        mc "¿Y lo vas a apuntar?"

        itsuki "No. Esta vez me lo voy a acordar."

        show itsuki c2_radiante at pj_calla(0.5)
        with disolucion_lenta

        hide itsuki
        with dissolve

        stop music fadeout 3.0

    elif itsuki_rama_cap2 == "tibia":

        scene bg_calle_puestos_noche
        with dissolve

        show itsuki c2_neutral at pj_habla(0.5)
        with dissolve

        narrador "Bajo el cartel de la entrada, me hizo una pequeña reverencia."

        itsuki "Ha sido una buena tarde."

        itsuki "La última línea sigue abierta. Que conste."

        mc "¿Hasta cuándo?"

        itsuki "Hasta que sepa con qué se paga."

        show itsuki c2_neutral at pj_calla(0.5)
        with disolucion_lenta

        hide itsuki
        with dissolve

        narrador "Se fue con la mano en el fajín, encima de la libreta."

        mc_pensamiento "Yo sí sabía con qué se pagaba. Lo había entendido en la mesa alta."

        mc_pensamiento "No se lo dije. Que la línea siguiera abierta también me venía bien a mí."

    else:

        scene bg_calle_puestos_noche
        with dissolve

        show itsuki c2_neutral at pj_habla(0.5)
        with dissolve

        narrador "Bajo el cartel de la entrada, me hizo una reverencia muy correcta."

        itsuki "Nos vemos en la próxima clase. Puntual."

        show itsuki c2_neutral at pj_calla(0.5)
        with disolucion_lenta

        hide itsuki
        with dissolve

        narrador "Se fue con el paso firme de un día de examen."

        mc_pensamiento "Esa noche hice la cuenta de la tarde. Cuadraba al yen."

        mc_pensamiento "Era la primera cuenta en mucho tiempo que me cuadraba y no me dejaba tranquilo."

    return

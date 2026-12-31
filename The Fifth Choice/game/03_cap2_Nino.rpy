################################################################################
##  03_cap2_Nino.rpy — Cita de Nino · «La receta» (G05)
##
##  MOV. 1 · Llegada (la tiendita de importados de la calle comercial)
##  MOV. 2 · La cita (ella regatea, él elige mal y carga) + menú de gesto
##  MOV. 3 · La Grieta (la línea borrosa de la tarjeta)
##  MOV. 4 · La Decisión (decision_peso, 3 ramas)
##  MOV. 5 · Lo que queda de la tarde
##  MOV. 6 · Despedida (CG 5 del cuello en la puerta de su casa, solo en la cálida)
##
##  Se llama desde cap2_hub (03_cap2_hubs.rpy) y vuelve con return.
##  Lee:     rama_de("nino"), nino_visitada_cap1, nino_rama_beat, e6_domingo,
##           e6_domingo_hermana, ichika_beat_cap2 (si el beat ya pasó, una línea
##           más en el Mov. 1)
##  Escribe: nino_rama_cap2, nino_visitada_cap2, desaires_cap2 (Mov. 4),
##           gesto_cap2["nino"] (Mov. 2) y los puntos con sumar_punto
##           (cálida 3, tibia 1, fría 0). El menú de gesto no suma puntos.
##  Guion:   docs/CAPITULO_2/CAP2_DEFINICION.md §5.
##
##  La tarjeta: es de su madre. En el Cap. 1 solo se insinuaba (letra redonda,
##  tinta gastada, «si dejo de mirarla, se me olvida cómo era la letra»); aquí se
##  confirma, y solo en esta cita. No se añaden más datos de la madre.
##  El plato: hamburguesas caseras. Nino se sabe la tarjeta de memoria menos una
##  línea: «una cucharada de...», tapada por una mancha vieja y pegajosa, la huella
##  de un dedo de niña. Puede ser de cualquiera de las cinco. Lo que falta es miel.
##  Siempre las cocinó sin ella y nunca le supieron igual.
##  Tibia: un vendedor viejo da con la miel y la medida exacta. Cálida: la misma
##  miel, pero a ojo, la que recuerda ella. Ese plato ya es suyo.
##  No sale ninguna cocina: el plato llega a la mesa del cumpleaños (G11).
##
##  Doblaje: el MC no tiene voz y nadie dice [mc] en esta cita. En el CG 5 lo que
##  se le escapa a Nino es un elogio («Así te ves guapo»), no el nombre: la línea
##  funciona igual en cualquier idioma y con cualquier nombre.
##  Ropa (FICHAS_VESTUARIO_CAP2): blusa con lazo lila, pichi lila y torera
##  ciruela abierta. En el texto, «pichi» y «torera»; nunca «vestido» ni «chaqueta».
##  La posición de la cálida en el menú la baraja decision_peso (07_ui.rpy).
################################################################################

## --- Assets de la cita -------------------------------------------------------

## Fondo: calle comercial de barrio, de mañana. Toldos de colores, una verdulería,
## una carnicería y, a un lado, una tiendita de importados con su estante en la
## acera (frascos, latas con etiquetas en otros idiomas). Es el único fondo nuevo:
## la tiendita y el puesto de especias viven dentro de este mismo fondo.
image bg_calle_comercial = "images/bg/cap2_citas/calle_comercial.webp"

## La misma calle a media tarde (tono de tarde, como el parque de Yotsuba).
image bg_calle_comercial_tarde = Transform(
    "images/bg/cap2_citas/calle_comercial.webp",
    matrixcolor = BrightnessMatrix(-0.05) * SaturationMatrix(0.9) * TintMatrix("#f2dcc4")
)

## CG 1 · Llegada (sección de Nino en la Galería). Plano POV, sin el MC. Nino en la
## puerta de la tiendita de importados, tendiendo hacia la cámara dos bolsas de
## tela, una crema y otra marrón; la otra mano, en la cadera. Ni lista ni tarjeta.
## Cara de «llegas tarde» aunque no sea verdad.
image cg_nino_bolsas = "images/cg/cap2_citas/nino_bolsas.webp"

## CG 2 · La cita (sección de Nino). En la verdulería: Nino regateando con una
## mano en alto y un tomate en la otra, muy seria. Del MC solo entra un brazo con
## las bolsas, por el borde derecho; del verdulero, solo el delantal.
image cg_nino_regateo = "images/cg/cap2_citas/nino_regateo.webp"

## CG 3 · La Grieta (sección de Nino). Plano cerrado, sin el MC. Las manos de Nino
## sostienen la tarjeta: letra redonda, tinta gastada y, en una línea, una mancha
## vieja con la huella de un dedo pequeño. Arriba, su cara mirando la mancha.
image cg_nino_mancha = "images/cg/cap2_citas/nino_mancha.webp"

## CG 4 · La Decisión (sección de Nino). Plano POV, sin el MC. Nino bajo el toldo
## de un puesto, con la tarjeta apretada contra el pecho con las dos manos. Sin
## bolsas a sus pies: las lleva él. Mira a quien tiene delante y espera, con los
## labios apretados.
image cg_nino_toldo = "images/cg/cap2_citas/nino_toldo.webp"

## CG 5 · Momento cálido (sección de Nino). Solo en la rama cálida. Tono romántico.
## En la puerta de su edificio, al atardecer. De lado, los dos de pie: Nino agarra
## al MC de la pechera de la camisa con una mano, roja y con la mirada baja. Él
## entra por el borde izquierdo (cuello, hombro y pecho), sin barbilla ni pelo.
image cg_nino_cuello = "images/cg/cap2_citas/nino_cuello.webp"

## Pista nueva de la cita: suena de la Llegada a la Grieta (CAP2_DEFINICION §10).
## Code puede moverla a 00_definiciones.rpy con las demás pistas.
define audio.cita_nino = "<loop 1.393>audio/bgm/cap2/cita_nino.ogg"


label cap2_cita_nino:

    ############################################################################
    ##  MOVIMIENTO 1 · Llegada
    ##  Quedan en la tiendita de importados de la calle comercial. Tronco común
    ##  con el CG 1; la primera línea de ella cambia según el Cap. 1: «Volviste» /
    ##  no visitada (el «pasillo» de importados es un estante) / cálida (el tiempo)
    ##  / tibia (cargar callado) / fría (durar). Después, el eco del beat (el
    ##  táper) y, si ya pasó, el del beat de Ichika (el horario).
    ############################################################################

    scene bg_calle_comercial
    with pagina

    play music cita_nino fadein 2.0

    narrador "La calle comercial abría temprano. Las personas iban y venían haciendo sus compras."

    narrador "Los vendedores gritaban precios de un lado a otro."

    mc_pensamiento "Pasaba por aquí cada día camino a la estación. Nunca me había parado."

    narrador "Nino me había citado en la tiendita de importados, a mitad de la calle."

    scene cg_nino_bolsas
    with dissolve

    narrador "Me esperaba delante, con dos bolsas de tela vacías en la mano. Me las tendió antes de saludar."

    if e6_domingo == "promesa" and e6_domingo_hermana == "nino":

        ## No visitada en el Cap. 1, pero el domingo él cumplió la promesa.
        nino "Volviste."

        mc "Dije que cargaría cualquier cesta."

        nino "El domingo cargaste una sin verme la cara."

        nino "Hoy la ves desde el principio. No te acostumbres."

    elif not nino_visitada_cap1:

        ## No visitada en el Cap. 1: cobra la promesa del E6 (el pasillo de importados).
        nino "¿Y esa sonrisa?"

        mc "Prometí venir a buscarte al pasillo de importados."

        narrador "Miró la tiendita. Cabían un estante y la caja. Nada más."

        nino "Esto no es un pasillo. Es un estante."

        mc "Me vale."

    elif rama_de("nino") == "calida":

        nino "Sigues viniendo."

        mc "Dije que solo el tiempo lo iba a demostrar."

        nino "No te emociones. Todavía no has demostrado nada."

        mc_pensamiento "Pero lo había contado. Se le notaba."

    elif rama_de("nino") == "tibia":

        narrador "No me dijo nada más. Me dejó las bolsas en las manos y ya."

        nino "Ya sabes cómo va esto."

        mc "¿Cargar sin decir nada?"

        nino "Hoy puedes hablar. Un poco."

    else:

        nino "Llegaste. Dijiste que ibas a durar, ¿no?"

        nino "Pues hoy lo compruebo. Con estas bolsas."

    mc "¿Y para qué tantas bolsas?"

    nino "Para el cumpleaños. El 5 cocino yo."

    nino "Necesito a alguien que cargue las compras y que lo pruebe todo antes."

    mc "¿Por qué yo?"

    nino "Porque mis hermanas se comen la mitad antes de llegar a casa."

    nino "Y tú no tienes cara de comerte nada sin permiso."

    mc_pensamiento "Lo tomé como un cumplido. Ella no lo dijo como uno."

    narrador "Sacó la lista de compras del bolsillo. Detrás, doblada, asomaba otra cosa."

    mc_pensamiento "La tarjeta de la cocina. Letra redonda, tinta gastada."

    narrador "La metió de vuelta en el bolsillo, rápido."

    mc "¿Y qué vas a cocinar?"

    nino "Hamburguesas caseras. De las de verdad, nada de comida procesada."

    nino "Y calcula cinco solo para Itsuki."

    scene bg_calle_comercial
    with dissolve

    show nino c2_neutral at pj_habla(0.5)
    with dissolve

    if nino_rama_beat == "calida":

        ## Eco del beat del Cap. 1: él le devuelve el táper y ella, la pregunta.
        narrador "Antes de que echara a andar, saqué el táper de la mochila. Lavado."

        mc "Te lo debía."

        show nino c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        nino "¿Todavía lo tenías?"

        mc "No era mío."

        nino "Y lo lavaste tú."

        narrador "Lo giró y lo observó, como si buscara una mancha para quejarse. No había ninguna."

        show nino c2_neutral at pj_habla(0.5)
        with disolucion_lenta

        nino "Siempre igual. Juntas los pedazos de todos. Hoy, hasta mis bolsas."

        nino "¿Y quién junta los tuyos?"

        mc_pensamiento "Esa fue mi pregunta. Me la devolvía entera, semanas después."

        mc_pensamiento "No tenía respuesta. Ella tampoco la tuvo aquel día."

        nino "¿Ves? No es tan fácil de contestar."

    elif nino_rama_beat == "tibia":

        ## Eco del beat del Cap. 1: la taza que él llevó al fregadero sin preguntar.
        nino "Y hoy no me quites nada de las manos sin preguntar."

        mc "¿Como la taza?"

        nino "Como la taza."

    if ichika_beat_cap2 is not None:

        ## El beat de Ichika ya pasó: en su horario le dio la cocina a Nino.
        nino "Ichika me dio la cocina el 4, toda la tarde. Lo calculó de cabeza."

        nino "Me molesta que tenga razón tan rápido."

    nino "Primero, la verdulería. Y tú no eliges nada."

    mc "¿Entonces para qué vengo?"

    nino "Para cargar. Elegir es cosa mía."

    show nino c2_neutral at pj_calla(0.5)
    with disolucion_lenta

    narrador "Echó a andar calle abajo. A los tres pasos se dio la vuelta para ver si la seguía."

    mc_pensamiento "Lo comprobó dos veces más antes de llegar a la esquina."

    hide nino
    with dissolve

    jump cap2_nino_m2


label cap2_nino_m2:

    ############################################################################
    ##  MOVIMIENTO 2 · La cita
    ##  Solo pasarlo bien. Tres comedias: él elige mal (la prueba del tomate),
    ##  ella regatea (CG 2) y él es la mula (cada «¿ya está?» suma una compra).
    ##  Estreno de c2_radiante: su cara al ganar el regateo. Lo ven las tres ramas.
    ##  Menú de gesto (sin puntos): mientras ella pelea el precio en la carnicería,
    ##  él hace algo pequeño. gesto_cap2["nino"] = "bolsas" / "lista" / "dulce".
    ##  Eco en el cumpleaños (G12). Las tres opciones vuelven a la misma línea.
    ############################################################################

    scene bg_calle_comercial
    with obturador

    narrador "La verdulería exhibía sus cajones llenos, cada uno con carteles de sus precios."

    show nino c2_neutral at pj_habla(0.5)
    with dissolve

    nino "A ver. Elígeme un tomate. Solo uno."

    mc "¿No era que yo no elegía nada?"

    nino "Es una prueba. Elige."

    narrador "Agarré el más rojo de la caja. Me pareció algo sencillo."

    nino "Este tiene más años que tú."

    narrador "Lo devolvió a la caja. Agarré otro, más firme."

    nino "Este tiene un golpe. Míralo bien. Está aplastado por ese lado."

    narrador "Antes de que tocara el tercero, me lo quitó de la mano y eligió el de al lado."

    mc "¿Y para qué me hiciste elegir?"

    nino "Para saber si te dejaba elegir el resto."

    mc "¿Y?"

    nino "No."

    show nino c2_neutral at pj_calla(0.5)
    with disolucion_lenta

    narrador "Eligió cinco más en menos de un minuto, sin mirarlos casi. Luego llamó al verdulero."

    hide nino
    with dissolve

    scene cg_nino_regateo
    with dissolve

    verdulero "¡Ah, eres tú! Todavía no me acostumbro a verte con el pelo corto."

    nino "Pues ya va siendo hora. ¿Cuánto es?"

    mc_pensamiento "¿Corto? Yo siempre la había visto así."

    verdulero "Un kilo de tomates y otro de cebollas. Son 480."

    nino "400."

    verdulero "Niña, el tomate subió esta semana."

    nino "Este tomate no subió. Está igual que el lunes. Lo vi el lunes."

    verdulero "...450."

    nino "400, y el mes que viene le traigo a mis cuatro hermanas."

    verdulero "¿Y las cuatro comen como tú?"

    nino "Una come por tres."

    narrador "El verdulero me miró a mí, como si yo pudiera ayudarlo. No pude."

    verdulero "420. Y es mi última palabra."

    nino "410."

    verdulero "...Llévatelos. Y llévate también al muchacho, que se le van a caer las bolsas."

    mc_pensamiento "Era verdad. Ya no sentía los dedos."

    scene bg_calle_comercial
    with dissolve

    ## Estreno de c2_radiante: la cara al ganar el regateo. Lo ven las tres ramas.
    show nino c2_radiante at pj_habla(0.5)
    with dissolve

    nino "70 yenes menos. ¿Viste cómo se hace?"

    mc "Lo vi. Das miedo."

    nino "Esa es la parte bonita."

    mc_pensamiento "Nunca la había visto tan contenta. Y por 70 yenes."

    show nino c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    mc "¿Ya está?"

    nino "Falta la carne."

    hide nino
    with dissolve

    play sound audio.sfx_bolsa volume 1.0
    narrador "Camino a la carnicería pasamos por la panadería. Salí con una bolsa más."

    show nino c2_neutral at pj_habla(0.5)
    with dissolve

    mc "¿Ahora sí ya está?"

    nino "Falta la leche. Y huevos."

    mc "Hace un minuto faltaba solo la carne."

    show nino c2_sonrojada at pj_habla(0.5)
    with disolucion_lenta

    nino "¡Deja de preguntar! Cada vez que preguntas, me acuerdo de algo."

    hide nino
    with dissolve

    narrador "En la carnicería había fila. Nino se plantó delante del mostrador y pidió la carne molida."

    narrador "Cuando le dijeron el precio, se cruzó de brazos. Esa pelea iba para largo."

    show nino c2_neutral at pj_habla(0.5)
    with dissolve

    nino "Espérame aquí. Y no sueltes nada."

    show nino c2_neutral at pj_calla(0.5)
    with disolucion_lenta

    hide nino
    with dissolve

    ## --- Menú de gesto (sin puntos). Eco en el cumpleaños, G12 -----------------
    menu:

        mc_pensamiento "La carnicera todavía no sabe lo que le espera."

        "Ordenar las bolsas: lo que pesa abajo y los tomates arriba.":

            $ gesto_cap2["nino"] = "bolsas"

            narrador "Saqué todo y lo volví a meter en orden. Los tomates, arriba de todo."

            narrador "Nino volvió con la carne y cara de haber ganado otra vez."

            show nino c2_neutral at pj_habla(0.5)
            with dissolve

            nino "¿Qué hiciste con mis bolsas?"

            mc "Si se aplasta un tomate en el camino, en mi casa es un drama."

            nino "¿Quién te enseñó eso?"

            mc "Raiha."

            show nino c2_sonriendo at pj_habla(0.5)
            with disolucion_lenta

            nino "...Tu hermana sabe lo que hace."

        "Tachar en su lista lo que ya llevamos.":

            $ gesto_cap2["nino"] = "lista"

            narrador "Me había dejado la lista. Fui tachando con un bolígrafo."

            narrador "Nino volvió con la carne y cara de haber ganado otra vez."

            show nino c2_neutral at pj_habla(0.5)
            with dissolve

            nino "¿Me estás rayando la lista?"

            mc "Para que no compres dos veces lo mismo."

            nino "Tachas torcido."

            mc "Pero tacho."

            narrador "Me quitó el bolígrafo y escribió algo al final."

            show nino c2_sonriendo at pj_habla(0.5)
            with disolucion_lenta

            nino "Te faltó la sal. Se apunta aunque haya en casa. Así no se olvida."

        "Comprarle algo del puesto de al lado.":

            $ gesto_cap2["nino"] = "dulce"

            narrador "Al lado de la carnicería vendían manzanas acarameladas recién hechas. Compré una."

            narrador "Nino volvió con la carne y cara de haber ganado otra vez."

            show nino c2_neutral at pj_habla(0.5)
            with dissolve

            nino "Yo no te pedí nada."

            mc "Llevas toda la mañana eligiendo para otros. Esta es para ti."

            narrador "La miró un rato. Le dio un mordisco pequeño."

            nino "Le falta un poco de dulce."

            show nino c2_sonrojada at pj_habla(0.5)
            with disolucion_lenta

            narrador "Se comió todo. Para faltarle dulce, no dejó nada."

    show nino c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    nino "Listo. Ya está todo."

    mc "¿Todo de verdad?"

    narrador "Sacó la tarjeta del bolsillo. Esta vez no la escondió."

    nino "Todo menos una cosa."

    show nino c2_neutral at pj_calla(0.5)
    with disolucion_lenta

    jump cap2_nino_m3


label cap2_nino_m3:

    ############################################################################
    ##  MOVIMIENTO 3 · La Grieta
    ##  De vuelta en la tiendita de importados. Repasa la tarjeta de memoria,
    ##  bolsa por bolsa, hasta la última línea: «una cucharada de...», tapada por
    ##  una mancha vieja con la huella de un dedo de niña. Las respuestas de sus
    ##  hermanas son el último chiste. Luego se confirma: la letra es de su madre,
    ##  y Nino quiere que el cumpleaños sepa exactamente igual que entonces.
    ##  La huella se ve aquí, pero lo que significa («es nuestra») solo llega en
    ##  la cálida.
    ##  Música: la pista de la cita se apaga con «¿Igual a qué?»; tregua desde «La letra es suya» (AU02).
    ############################################################################

    scene bg_calle_comercial
    with obturador

    narrador "Volvimos a la tiendita de importados. Nino se paró delante del estante."

    show nino c2_neutral at pj_habla(0.5)
    with dissolve

    nino "Carne molida. Cebolla. Pan rallado. Leche. Huevo. Nuez moscada."

    narrador "No miraba la tarjeta. La sabía de memoria, tocando cada bolsa que yo cargaba."

    nino "Tomate para la salsa."

    mc "Te sabes toda la lista."

    nino "Casi todo."

    hide nino
    with dissolve

    scene cg_nino_mancha
    with dissolve

    narrador "Me enseñó la tarjeta. Era la primera vez que me dejaba verla de cerca."

    narrador "Letra redonda. En la última línea decía «una cucharada de...». Lo demás no se leía."

    mc_pensamiento "Una mancha vieja, oscura, todavía un poco pegajosa."

    mc_pensamiento "Y en medio, la huella de un dedo. Muy pequeño."

    nino "Esa línea no se lee desde que tengo memoria."

    mc "¿Les preguntaste a tus hermanas?"

    nino "A las cuatro. Ichika dijo pimienta. Itsuki dijo «más carne»."

    nino "Miku dijo miso. Y Yotsuba, que lo importante es el cariño."

    mc "¿Y tú qué crees?"

    nino "Yo las hago sin eso. Las he hecho muchas veces. Y nunca saben igual."

    mc "¿Igual a qué?"

    stop music fadeout 2.0

    narrador "Tardó en contestar."

    nino "A las de mi madre."

    narrador "Acercó el pulgar a la mancha y se detuvo antes de tocarla."

    play music tregua fadein 2.0 volume 0.5
    nino "La letra es suya. Las hacía para nuestro cumpleaños."

    nino "Este año las hago yo. Y tienen que quedar igual. Exactamente igual."

    scene bg_calle_comercial
    with dissolve

    show nino c2_neutral at pj_calla(0.5)
    with dissolve

    narrador "Se quedó mirando el estante. Frascos con etiquetas en otros idiomas, y ninguno con la respuesta."

    mc_pensamiento "No quería cocinar para un cumpleaños."

    mc_pensamiento "Quería un cumpleaños que supiera a los de antes."

    mc_pensamiento "Y le faltaba justo la línea que nadie podía leer."

    jump cap2_nino_m4


label cap2_nino_m4:

    ############################################################################
    ##  MOVIMIENTO 4 · La Decisión
    ##  CG 4 (al menos 10 líneas) → sprite → «Hora de decidir» y tarjetas.
    ##  El tema de Nino entra aquí (CAP2_DEFINICION §10).
    ##  Las opciones se escriben cálida / tibia / fría; decision_peso las baraja.
    ##  Las tres son formas de resolver la línea que falta: por el sabor que
    ##  recuerda ella (cálida), por el mercado (tibia) o por lo práctico (fría).
    ############################################################################

    play music nino fadein 2.0

    scene cg_nino_toldo
    with dissolve

    narrador "Salimos bajo el toldo de la tiendita. Nino seguía con la tarjeta en la mano."

    nino "Ya les dije a todas que este año las hago yo."

    nino "Itsuki ya hizo la cuenta de cuántas se va a comer."

    mc "¿Y si no aparece esa línea?"

    nino "Entonces van a ser unas hamburguesas cualquiera."

    nino "Y para eso, mejor las compramos hechas."

    narrador "Apretó la tarjeta contra el pecho. Con cuidado, para no doblarla."

    mc_pensamiento "Lo dijo con rabia. Pero la rabia no era conmigo."

    nino "...No me mires así. Di algo."

    nino "Tú siempre tienes una respuesta para todo, ¿no? Eres el tutor."

    mc_pensamiento "Me estaba pidiendo una solución. O eso parecía."

    scene bg_calle_comercial
    with dissolve

    show nino c2_neutral at pj_calla(0.5)
    with dissolve

    $ decision_peso("nino", _("¿Qué le dirás a Nino?"), _("La receta es de su madre. Y la línea que falta, nadie la puede leer."))

    menu:

        mc_pensamiento "Tiene la tarjeta contra el pecho. Y espera que yo diga algo."

        "Buscarlo en el sabor: preguntarle a qué sabían cuando las hacía su madre.":
            jump cap2_nino_m4a

        "Buscarlo en el mercado: preguntar puesto por puesto hasta dar con él.":
            jump cap2_nino_m4b

        "Buscarlo en el súper: seguir la tarjeta y comprar hecho lo que no se lee.":
            jump cap2_nino_m4c


## ---------------------------------------------------------------
## Movimiento 4A · Rama cálida
## ---------------------------------------------------------------

label cap2_nino_m4a:

    $ nino_rama_cap2 = "calida"
    $ nino_visitada_cap2 = True
    $ sumar_punto("nino", 3)

    mc "¿A qué sabían? Cuando las hacía ella."

    show nino c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    nino "¿Y eso qué tiene que ver?"

    mc "Si la tarjeta no lo dice, a lo mejor te acuerdas tú."

    narrador "Se quedó callada. Miró la mancha un buen rato."

    nino "...Eran dulces. Al final, no al principio."

    nino "La salsa brillaba. Y se te pegaba a los dedos."

    nino "Itsuki siempre repetía. Yotsuba se manchaba la cara entera."

    narrador "Lo dijo sin pensarlo. Después se quedó mirando la huella."

    show nino c2_sonrojada at pj_habla(0.5)
    with disolucion_lenta

    nino "Puede ser de cualquiera. Las cinco metíamos el dedo donde no debíamos."

    nino "...Es nuestra."

    mc_pensamiento "No buscaba un ingrediente. Buscaba una tarde que ya no se podía repetir."

    show nino c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    nino "Pero no sé qué era. Y si me equivoco, ya no es su receta."

    mc "Ponle lo que recuerdes tú."

    narrador "Me miró como si le hubiera dicho una tontería. Y después, como si no."

    show nino c2_neutral at pj_calla(0.5)
    with disolucion_lenta

    jump cap2_nino_m5


## ---------------------------------------------------------------
## Movimiento 4B · Rama tibia
## ---------------------------------------------------------------

label cap2_nino_m4b:

    $ nino_rama_cap2 = "tibia"
    $ nino_visitada_cap2 = True
    $ sumar_punto("nino", 1)

    mc "Alguien en esta calle tiene que saberlo. Preguntemos puesto por puesto."

    show nino c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    nino "¿Puesto por puesto? Son como treinta."

    mc "Tenemos toda la tarde. Y yo ya cargo con todo."

    show nino c2_sonriendo at pj_habla(0.5)
    with disolucion_lenta

    nino "...Está bien. Pero las preguntas las hago yo. Tú preguntas mal."

    narrador "Guardó la tarjeta en el bolsillo y echó a andar. Con la misma prisa que en la verdulería."

    show nino c2_sonriendo at pj_calla(0.5)
    with disolucion_lenta

    mc_pensamiento "Era un buen plan. Ordenado y útil."

    mc_pensamiento "De su madre no le pregunté nada. Me pareció que eso no me tocaba."

    jump cap2_nino_m5


## ---------------------------------------------------------------
## Movimiento 4C · Rama fría
## ---------------------------------------------------------------

label cap2_nino_m4c:

    $ nino_rama_cap2 = "fria"
    $ nino_visitada_cap2 = True
    $ desaires_cap2 += 1

    mc "Sigue la tarjeta en todo lo demás. Lo que no se lee, lo compramos hecho."

    show nino c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    nino "¿Hecho?"

    mc "En el súper venden sobres de condimento para hamburguesas. Ya traen de todo."

    nino "...Un sobre."

    mc "Es lo más seguro. Así no arriesgas el resto de la receta."

    narrador "Lo pensó un segundo. Después dobló la tarjeta y la guardó."

    nino "Tienes razón. Es lo práctico."

    show nino c2_neutral at pj_calla(0.5)
    with disolucion_lenta

    mc_pensamiento "Era la respuesta correcta. Lo supe por cómo guardó la tarjeta: rápido, sin mirarla."

    mc_pensamiento "Me cambié las bolsas de mano y seguí."

    jump cap2_nino_m5


label cap2_nino_m5:

    ############################################################################
    ##  MOVIMIENTO 5 · Lo que queda de la tarde
    ##  Cálida: ella encuentra la miel en el estante por lo que recuerda, se la da
    ##          a probar y reescribe la receta con su letra: «La que me salga».
    ##          La tarjeta vuelve al bolsillo; las hamburguesas ya son suyas.
    ##          El tema de Nino sigue sonando.
    ##  Tibia:  puesto por puesto hasta el vendedor de especias, que da con la miel
    ##          y la medida exacta. El tema vuelve al encontrarla. Un «casi» que se
    ##          corta y él no tira del hilo.
    ##  Fría:   el sobre del supermercado. Lleva miel entre otras once cosas; él lo
    ##          ve, lo dice una vez y lo archiva.
    ##  Tibia y fría: la música se corta al empezar; tibia, viento; fría, derrota (AU02).
    ############################################################################

    if nino_rama_cap2 == "calida":

        scene bg_calle_comercial
        with dissolve

        narrador "Volvió a entrar en la tiendita. Esta vez no dijo nada de memoria."

        narrador "Fue recorriendo el estante con el dedo, frasco por frasco. Se paró en uno."

        show nino c2_neutral at pj_habla(0.5)
        with dissolve

        nino "Brillaba. Se pegaba a los dedos. Era dulce al final."

        narrador "Era un frasco de miel, con la etiqueta en inglés. Para ella, nunca fue problema."

        nino "Miel. Tenía que ser miel."

        mc "¿Y cuánta?"

        nino "La cucharada de ella no la sé."

        nino "La mía, sí."

        narrador "En el mostrador había un frasco abierto para probar. Mojó una cucharita."

        nino "Toma. Para eso viniste, ¿no? Para probar."

        mc "...Es dulce."

        nino "Al final. Espera."

        mc_pensamiento "Tenía razón. Al principio no sabía a nada. Y después se quedaba."

        show nino c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        narrador "Pagó el frasco. Después sacó la lista de compras y le dio la vuelta."

        narrador "Por detrás, con su letra, escribió la receta entera. Sin mirar la tarjeta ni una vez."

        nino "«Una cucharada de miel. La que me salga.»"

        mc "¿Así se escribe una receta?"

        nino "La mía, sí."

        narrador "Guardó la tarjeta en el bolsillo, con cautela. La lista se la quedó en la mano."

        mc_pensamiento "La tarjeta seguía siendo de su madre."

        mc_pensamiento "Pero las hamburguesas de este año ya eran suyas."

        scene bg_calle_comercial_tarde
        with obturador

        show nino c2_neutral at pj_habla(0.5)
        with dissolve

        narrador "Ya anochecía detrás de los toldos."

        nino "Lleva todo hasta mi casa. No te lo estoy pidiendo: vas en la misma dirección."

        mc "Mi casa está al otro lado."

        show nino c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        nino "...Entonces sí te lo estoy pidiendo."

        show nino c2_sonrojada at pj_calla(0.5)
        with disolucion_lenta

    elif nino_rama_cap2 == "tibia":

        stop music fadeout 2.0

        scene bg_calle_comercial
        with obturador

        play ambiente amb_silencio_exterior fadein 1.0 volume 2.0
        narrador "Preguntamos en la panadería, en la carnicería y otra vez en la verdulería."

        narrador "El panadero dijo azúcar; la carnicera, salsa inglesa. El verdulero se nos escondió."

        mc_pensamiento "Ella hacía las preguntas. Yo cargaba y anotaba las respuestas en la lista."

        narrador "Al final de la calle había un puesto de especias. Lo atendía un señor mayor, con lentes."

        show nino c2_neutral at pj_habla(0.5)
        with dissolve

        vendedor "A ver esa tarjeta, niña."

        narrador "Rascó la mancha con la uña, sin ningún cuidado."

        vendedor "Esto es miel. Nunca se seca del todo; por eso sigue pegando."

        vendedor "Con esa carne, una cucharada rasa. Ni más ni menos."

        stop ambiente fadeout 1.5
        play music nino fadein 2.0

        show nino c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        nino "¡Miel! ¡Claro que era miel!"

        narrador "Compró el frasco y anotó la medida en la lista. «Rasa», subrayado dos veces."

        nino "Ahora sí. Van a quedar exactamente igual."

        mc_pensamiento "Iban a quedar perfectas. De eso no tuve ninguna duda."

        scene bg_calle_comercial_tarde
        with obturador

        show nino c2_neutral at pj_habla(0.5)
        with dissolve

        narrador "De vuelta por la calle, la vi mirar la mancha otra vez."

        nino "Cuando ella las hacía, nosotras siempre..."

        narrador "Se calló a la mitad y guardó la tarjeta."

        nino "Nada. Olvídalo."

        show nino c2_neutral at pj_calla(0.5)
        with disolucion_lenta

        mc_pensamiento "Estuve a punto de preguntarle qué hacían siempre. No lo hice."

        mc_pensamiento "Encontramos la línea que faltaba. Lo que ella iba a decir, no."

    else:

        stop music fadeout 2.0

        scene bg_calle_comercial
        with obturador

        narrador "En la esquina había un supermercado pequeño. Los sobres estaban junto a la caja."

        show nino c2_neutral at pj_habla(0.5)
        with dissolve

        play music derrota fadein 2.0
        narrador "Nino eligió uno sin dudar y le dio la vuelta. Los ingredientes venían en inglés."

        nino "Sal, azúcar, ajo, cebolla en polvo, pimienta, miel en polvo..."

        mc "Lleva miel."

        nino "Y otras once cosas."

        narrador "Lo dejó en la bolsa, encima de todo lo demás. Era lo más liviano de la compra."

        nino "Listo. Con esto ya no falta nada."

        show nino c2_neutral at pj_calla(0.5)
        with disolucion_lenta

        mc_pensamiento "Miel. A lo mejor era eso lo que faltaba. O a lo mejor no."

        mc_pensamiento "No le di más vueltas. El sobre iba a funcionar igual."

    jump cap2_nino_m6


label cap2_nino_m6:

    ############################################################################
    ##  MOVIMIENTO 6 · Despedida
    ##  Cálida: la puerta de su edificio (bg_entrada_edificio_tarde). Él no
    ##          sube: arriba están las cuatro. CG 5, tono romántico: antes de
    ##          llevarse las bolsas, ella le arregla el cuello de la camisa («No
    ##          vas a venir así al cumpleaños»), siembra la moda para el Cap. 3 y
    ##          se le escapa un elogio («Así te ves guapo»). Antes decía su nombre;
    ##          se cambió por el doblaje (el MC no tiene voz y [mc] no se graba).
    ##          Si su rama del Cap. 1 fue cálida, cobra el E6: allí dijo su nombre
    ##          «como una orden»; esto no lo es. Él sabe lo que ella siente, en un
    ##          pensamiento; nadie lo dice en voz alta. Aquí entran c2_arreglandose y la repetición de c2_radiante,
    ##          la única de la cita (CAP2_DEFINICION §10).
    ##  Tibia:  el arco de la calle comercial. Ella se lleva las bolsas sola.
    ##  Fría:   la misma calle, a la salida del supermercado. La tarjeta pasa del
    ##          bolsillo a una bolsa de la compra; él lo ve y lo deja ahí.
    ############################################################################

    if nino_rama_cap2 == "calida":

        scene bg_entrada_edificio_tarde
        with obturador

        narrador "Dejé las bolsas en la entrada de su edificio. Arriba estaban las otras cuatro."

        show nino c2_neutral at pj_habla(0.5)
        with dissolve

        nino "Hasta aquí. No quiero preguntas."

        narrador "Se agachó por las bolsas y se paró."

        nino "Espera. ¿Anduviste así toda la mañana?"

        hide nino
        with dissolve

        scene cg_nino_cuello
        with dissolve

        narrador "De pronto me agarró de la camisa, tiró de mí y empezó a arreglarme el cuello."

        nino "No vas a venir así al cumpleaños."

        mc "Es mi única camisa buena."

        nino "Por eso. La única buena se lleva bien."

        mc_pensamiento "Tenía las manos tibias. Olían un poco a miel."

        nino "Un día de estos te arreglo entero. De la cabeza a los pies."

        nino "Ya está. Así te ves guapo."

        narrador "Lo dijo bajito. Y se oyó a sí misma."

        if rama_de("nino") == "calida":

            ## Cobra el E6 (e6_nino_puerta_calida): en la puerta del aula dijo su
            ## nombre por primera vez, «como una orden». Esto no es una orden.
            narrador "En la puerta del aula me dio una orden. Esto no lo era."

        else:

            narrador "Nunca me había dicho nada bonito. Ni por equivocación."

        narrador "Bajó la mirada, totalmente roja."

        nino "...Para el cumpleaños. Digo. No dije nada."

        mc_pensamiento "A Nino no se le escapa nada. Esto sí, y era verdad."

        mc_pensamiento "Sabía lo que ella sentía. Y no me miraba para no ver que yo lo había entendido."

        scene bg_entrada_edificio_tarde
        with dissolve

        show nino c2_arreglandose at pj_habla(0.5)
        with dissolve

        narrador "Se apartó y se tocó el lazo, aunque no le hacía falta."

        show nino c2_radiante at pj_habla(0.5)
        with disolucion_lenta

        nino "El 5, la primera hamburguesa es tuya. Para eso viniste, ¿no?"

        hide nino
        with dissolve

        stop music fadeout 2.0

        mc_pensamiento "En casa, Raiha me preguntó quién me arregló la camisa."

        mc_pensamiento "Le dije que nadie. No me creyó."

    elif nino_rama_cap2 == "tibia":

        scene bg_calle_comercial_tarde
        with dissolve

        show nino c2_neutral at pj_habla(0.5)
        with dissolve

        play sound audio.sfx_bolsa volume 1.0
        narrador "Al salir a la calle, me quitó las bolsas de las manos, una por una."

        nino "Desde aquí puedo sola."

        show nino c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        nino "El 5 no comas nada antes. Van a quedar exactamente igual."

        hide nino
        with dissolve

        stop music fadeout 2.0

        mc_pensamiento "Iban a saber igual que las de su madre. Lo había conseguido."

        mc_pensamiento "Entonces, ¿por qué se calló a la mitad?"

    else:

        scene bg_calle_comercial
        with dissolve

        show nino c2_neutral at pj_habla(0.5)
        with dissolve

        play sound audio.sfx_bolsa volume 1.0
        narrador "A la salida del supermercado, me pidió las bolsas."

        nino "Gracias por cargar. Fuiste muy eficiente."

        narrador "Al acomodarlas, pasó la tarjeta del bolsillo a una bolsa, entre la leche y los huevos."

        mc_pensamiento "Ya no iba en el bolsillo. Lo vi y no pregunté."

        hide nino
        with dissolve

        narrador "Se fue. Esta vez no se dio la vuelta para ver si la seguía."

        stop music fadeout 2.0
        mc_pensamiento "Me quedé con las manos vacías. Hice todo lo que me pidió."

    return

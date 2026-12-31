################################################################################
##  03_cap2_beat_Miku.rpy — Beat de Miku · «El pastel» (G09)
##
##  MOV. 1 · Llegada        Una castella a escondidas. Sale quemada y hundida (CG 1).
##  MOV. 2 · Grieta         Dos tenedores: el de ella sigue limpio (CG 2).
##  MOV. 3 · Decisión       Sin puntos; escribe miku_beat_cap2.
##  MOV. 4 · Cierre         Vuelve Nino. Cómo queda el pastel para el día 5.
##  Pulido final G09 (23/12/2026).
##
##  Se llega desde cap2_interconexion_6 y se sale a cap2_vispera.
##  Lugar: la cocina del departamento, la mañana del 3 de mayo (festivo).
##  Faltan 2 días para el 5 de mayo. Están solos hasta las 12:30.
##
##  Lee:     marca_beat("miku") (17_continuidad.rpy),
##           hub_visitadas_cap2 + rama_cap() (celos de la interc. 6),
##           miku_visitada_cap2 (el guiño al estandarte de su cita),
##           miku_visitada_cap1 (la sal de Takeda, Mov. 2).
##  Escribe: miku_marca_beat, miku_celos_beat y nombre_celos (Mov. 1);
##           miku_beat_cap2 = "calida" / "tibia" / "fria" (Mov. 3). Sin puntos;
##           tiempo_restante = "2 días" (Mov. 4).
##  Siembra: los dos frascos blancos sin etiqueta (se cobran al probar), los 230
##           grados (minijuego de Miku, M01b) y «cree que voy a comprarlo»
##           (cumpleaños, G12). «Ni que está malo, ni que está rico» (Mov. 2) se cobra
##           en la tibia y en la fría.
##  Cumpleaños (G12), cómo llega el pastel:
##           cálida, el segundo: torcido y bueno; ella dice que lo hizo ella. Le faltan
##                   dos trozos (el de Miku y el del MC).
##           tibia, el primero: quemado, crudo y salado bajo el azúcar; nadie lo sabe.
##           fría, el segundo: perfecto y entero (él solo probó un borde); parece
##                 comprado y ella no los corrige.
##  Música:  cotidiano → caos (desde el humo hasta probarlo) → tregua (CG 2) → tema
##           de Miku (Mov. 3) → cotidiano (llega Nino). Sin silencios.
##  Voz:     las líneas de Miku van con miku_c2, sin «...» delante: lo añade el
##           hablante. Los silencios puros, con miku "...".
##  Guion:   docs/CAPITULO_2/CAP2_DEFINICION.md §4 (Beat 3) y §7 (celos).
################################################################################

## --- [NUEVO] Assets del beat (rutas propuestas; Code las confirma) -----------

## CG 1 · Llegada (sección de Miku en la Galería). CG individual, plano POV, sin el
## MC. Sostiene ~14 líneas. Miku de pie junto al horno abierto, con guantes de cocina
## y un molde rectangular en las manos. El pastel, negro por arriba y hundido en el
## centro, echa humo gris. Ella lo mira muy seria, como si fuera una pieza de museo.
## Ropa de calle, audífonos al cuello, un poco de harina en la mejilla.
image cg_miku_quemado = "images/cg/cap2_beats/miku_quemado.webp"

## CG 2 · Grieta (sección de Miku). CG individual, plano POV desde el otro lado de la
## mesa, sin el MC. Sostiene ~22 líneas. Miku sentada enfrente, con las manos juntas
## al borde de la mesa y un poco de harina en los dedos. En medio, el pastel quemado,
## ya cortado, en su molde. Delante de ella, un tenedor limpio y brillante, muy recto.
## Mira a cámara: tranquila, pero atenta. Luz de mañana por la ventana abierta.
image cg_miku_tenedor = "images/cg/cap2_beats/miku_tenedor.webp"

## Rama de Miku que marca este beat (ver marca_beat).
default miku_marca_beat = None

## Hermana de la cita cálida del hub 3 si se activaron los celos de la interc. 6
## (§7); None si no.
default miku_celos_beat = None


label cap2_beat_miku:

    ############################################################################
    ##  MOVIMIENTO 1 · Llegada
    ##  El mensaje: con celos llegó la noche de la cita cálida con otra hermana; sin
    ##  celos, el sábado del restaurante. El nombre lo dice el narrador, nunca ella
    ##  (doblaje). Marca: por qué lo eligió a él. La casa está vacía e Ichika la
    ##  cubre. La castella, los dos frascos blancos y el malentendido con Yotsuba.
    ##  CG 1: el pastel quemado. Sale con un solo trozo y dos tenedores.
    ##  Música: caos entra con el humo y sigue hasta el CG 2.
    ############################################################################

    $ miku_marca_beat = marca_beat("miku")

    ## Celos (§7). G15 tiene que usar esta misma condición en la interc. 6,
    ## llamando a marca_beat("miku").
    $ miku_celos_beat = None
    if len(hub_visitadas_cap2) >= 3:
        if hub_visitadas_cap2[2] != "miku" and rama_cap(hub_visitadas_cap2[2], 2) == "calida":
            if miku_marca_beat != "fria":
                $ miku_celos_beat = hub_visitadas_cap2[2]

    scene bg_entrada_edificio
    with pagina

    play music cotidiano fadein 2.0 volume 0.6

    narrador "3 de mayo, festivo. El mensaje de Miku tenía tres frases."

    narrador "«El 3 a las nueve. En la cocina. No se lo digas a nadie.»"

    if miku_celos_beat is not None:

        $ nombre_celos = miku_celos_beat.capitalize()

        narrador "Me llegó a las 11 de la noche, el mismo día que salí con [nombre_celos!t]."

        mc_pensamiento "Miku nunca escribía a esas horas."

    else:

        narrador "Me llegó el sábado del restaurante, una hora después de que Ichika le diera la cocina."

        mc_pensamiento "Miku llevaba más de una semana planeando esta mañana."

    play sound audio.sfx_puerta_abre volume 1.0

    narrador "Olía a quemado desde el ascensor. Miku abrió antes de que tocara el timbre."

    ## --- Marca de rama: por qué lo eligió a él ---------------------------------

    scene bg_departamento
    with obturador

    show miku c2_neutral at pj_habla(0.5)
    with dissolve

    if miku_marca_beat == "calida":

        miku_c2 "Quería que fueras tú."

        narrador "Lo dijo antes que un «hola». Después se acordó de dejarme pasar."

    elif miku_marca_beat == "tibia":

        miku_c2 "Necesito una opinión."

        mc "¿Sobre qué?"

        miku_c2 "Sobre lo que huele. Pasa."

    elif miku_marca_beat == "fria":

        miku_c2 "Tú corriges. Corrige esto."

        narrador "Miré si traía un cuaderno. Solo traía olor a quemado."

    else:

        miku_c2 "Eras el único libre."

        mc "Tienes cuatro hermanas."

        miku_c2 "Ellas no pueden. Es para ellas."

    show miku c2_neutral at pj_calla(0.5)
    with disolucion_lenta

    narrador "El departamento estaba en silencio. En esa casa, eso no pasaba nunca."

    mc "¿Y las demás?"

    show miku c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    miku_c2 "Nino, de compras. Yotsuba, entrenando."

    miku_c2 "Ichika se llevó a Itsuki a desayunar fuera. No le pedí nada. Me guiñó un ojo y ya."

    miku_c2 "Vuelven a las 12:30. Tenemos tiempo hasta entonces."

    hide miku
    with dissolve

    ## --- La cocina ---------------------------------------------------------------

    scene bg_cocina
    with dissolve

    narrador "Había harina en la mesa, en el suelo y en el interruptor de la luz."

    narrador "Las cáscaras de huevo, en cambio, estaban en fila. Ordenadas por tamaño."

    show miku c2_neutral at pj_habla(0.5)
    with dissolve

    miku_c2 "Es el pastel del cumpleaños."

    mc "¿Lo estás haciendo tú?"

    miku_c2 "Le dije a Yotsuba que del pastel me encargaba yo. Cree que voy a comprarlo."

    mc "¿Y no se lo aclaraste?"

    miku_c2 "No preguntó."

    show miku c2_sonriendo at pj_habla(0.5)
    with disolucion_lenta

    miku_c2 "Es una castella. La trajeron los portugueses en barco, hace más de 400 años."

    miku_c2 "En la época de Takeda. Mientras él peleaba en las montañas, en la costa ya olía a esto."

    mc_pensamiento "Esperaba que en la costa oliera un poco mejor."

    mc "Hay pasteles más fáciles."

    miku_c2 "Sí. Pero esos no vinieron en barco."

    narrador "Me fue señalando los ingredientes de la mesa, uno por uno."

    miku_c2 "Harina. Azúcar. Seis huevos. Nada más. Sube solo con los huevos, si los bates bien."

    narrador "Junto a la harina había dos frascos blancos, idénticos. Ninguno tenía etiqueta."

    mc "¿Y esos dos?"

    miku_c2 "Son de Nino. No les pone nombre porque se los sabe."

    miku_c2 "Usé el que estaba más lleno."

    show miku c2_sonriendo at pj_calla(0.5)
    with disolucion_lenta

    play music caos fadeout 0.5 fadein 1.0

    narrador "Por la puerta del horno empezó a salir un rastro de humo."

    show miku c2_escondida at pj_habla(0.5)
    with disolucion_lenta

    miku_c2 "Eso es nuevo."

    hide miku
    with dissolve

    ## --- CG 1 · El pastel quemado ------------------------------------------------

    scene cg_miku_quemado
    with dissolve

    narrador "Abrió el horno y salió una nube gris. Del medio de la nube, Miku sacó el molde."

    narrador "El pastel estaba negro por arriba y hundido por el centro."

    narrador "Ella lo sostuvo en alto, muy seria, con harina en la mejilla."

    miku_c2 "La castella es oscura por arriba."

    mc "¿Tan oscura?"

    miku_c2 "Un poco menos."

    play sound audio.sfx_crujido volume 1.0
    narrador "Algo crujió. El centro bajó otro dedo mientras lo mirábamos."

    miku_c2 "Eso no salía en la foto."

    mc "¿A cuánto pusiste el horno?"

    miku_c2 "La receta decía 160 grados, una hora."

    mc "¿Y tú?"

    miku_c2 "230. Para que tardara menos."

    if miku_visitada_cap2:

        mc_pensamiento "Feroz como el fuego. El estandarte no hablaba de repostería."

    narrador "Movió un poco el molde. Por fuera era carbón. Por dentro, temblaba."

    miku_c2 "Por dentro no se ve. Puede estar bien."

    ## --- El trozo ------------------------------------------------------------------

    scene bg_cocina
    with dissolve

    narrador "Abrimos la ventana. Miku esperó a que dejara de humear y tomó el cuchillo."

    narrador "Al cortar, sonó a pan tostado. Después, a nada."

    play sound audio.sfx_taza_mesa volume 1.0

    narrador "Cortó un trozo, uno solo, y lo puso en un plato. Al lado dejó dos tenedores."

    show miku c2_neutral at pj_habla(0.5)
    with dissolve

    play sound audio.sfx_silla volume 1.0

    narrador "Se sentó enfrente y me acercó el plato."

    miku_c2 "Pruébalo tú."

    show miku c2_neutral at pj_calla(0.5)
    with disolucion_lenta

    jump cap2_beat_miku_m2


label cap2_beat_miku_m2:

    ############################################################################
    ##  MOVIMIENTO 2 · Grieta
    ##  Él lo prueba: carbón, crudo y sal. Entiende lo de los frascos y se lo calla.
    ##  Ella pregunta por todo menos por el sabor (comedia, sigue caos). CG 2: su
    ##  tenedor sigue limpio. «Mientras no lo pruebe, todavía puede estar bueno.»
    ##  Por qué le importa: siempre enseña cosas que hizo otra gente; esto es suyo.
    ##  No se deja fuera de nada: es lo primero que ofrece. No pide que le mienta ni
    ##  que le diga la verdad.
    ############################################################################

    narrador "El tenedor no entró a la primera. A la segunda, crujió."

    narrador "Lo probé. Miku dejó de parpadear."

    mc_pensamiento "Primero, carbón. Después, algo tibio que todavía se movía."

    mc_pensamiento "Y al final, sal. Toda la que cabía."

    narrador "Miré los dos frascos blancos de Nino. El que estaba más lleno ya no lo estaba tanto."

    if miku_visitada_cap1:

        mc_pensamiento "Una vez me explicó una guerra entera a partir de la sal. Hoy no la reconoció."

    show miku c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    miku_c2 "¿Cruje?"

    mc "Cruje."

    miku_c2 "Tiene que crujir un poco. Por los bordes."

    mc "Cruje por todas partes."

    miku_c2 "¿Y por dentro está húmedo?"

    mc "Mucho."

    show miku c2_sonriendo at pj_habla(0.5)
    with disolucion_lenta

    miku_c2 "Eso es bueno. ¿Y se parece al de la foto?"

    mc "De lejos."

    miku_c2 "¿Cuánto de lejos?"

    mc "Desde el ascensor."

    show miku c2_sonriendo at pj_calla(0.5)
    with disolucion_lenta

    narrador "Asintió, como si lo estuviera apuntando todo en la cabeza."

    mc_pensamiento "Me preguntó por los bordes, por el centro y por la foto. Por el sabor, no."

    narrador "Fui a pinchar otro pedazo para ganar tiempo. Y entonces vi su tenedor."

    hide miku
    with dissolve

    ## --- CG 2 · El tenedor limpio -------------------------------------------------

    play music tregua fadeout 1.5 fadein 1.5

    scene cg_miku_tenedor
    with dissolve

    narrador "Seguía donde lo había puesto. Brillante, sin una miga."

    mc "¿Y a ti qué te parece?"

    miku_c2 "No lo he probado."

    mc "¿Ni la masa?"

    miku_c2 "Nada."

    mc "¿Por qué?"

    narrador "Tardó en contestar. Fuera pasó un bus, y después otro."

    miku_c2 "Mientras no lo pruebe, todavía puede estar bueno."

    narrador "Lo dijo tranquila, como si fuera un dato de historia."

    mc "Yo ya lo probé."

    miku_c2 "Ya. Pusiste una cara rara."

    mc "¿Rara buena o rara mala?"

    miku_c2 "No quise preguntarte."

    mc "Podías comprar uno. Nadie te iba a decir nada."

    miku_c2 "Ya. Ni que está malo, ni que está rico."

    miku_c2 "Siempre explico cosas que hizo otra gente. Libros, cascos, castillos."

    miku_c2 "Si a alguien no le gustan, no es culpa mía. No los hice yo."

    narrador "Se miró las manos. Tenía harina seca entre los dedos."

    miku_c2 "El pastel sí lo hice yo. Es lo primero que les voy a dar hecho por mí."

    mc "¿Y por qué un pastel?"

    miku_c2 "En casa, mis libros solo me gustan a mí. El pastel es para las cinco."

    miku_c2 "Y quiero que les guste."

    ## --- Vuelta a la cocina --------------------------------------------------------

    scene bg_cocina
    with dissolve

    show miku c2_neutral at pj_calla(0.5)
    with dissolve

    narrador "Escondió las manos debajo de la mesa y esperó."

    mc_pensamiento "No me preguntó nada más. Y a mí todavía me sabía la boca a sal."

    jump cap2_beat_miku_m3


label cap2_beat_miku_m3:

    ############################################################################
    ##  MOVIMIENTO 3 · Decisión
    ##  Sin puntos y sin «Hora de decidir», como los otros beats.
    ##  Orden en pantalla: cálida, tibia, fría (Yotsuba: 2.ª; Ichika: 3.ª).
    ##  Cálida: le sirve un trozo a ella. Lo prueba, dice ella misma que está
    ##          malísimo, descubre la sal y se ríe. Quiere hacer otro porque sus
    ##          hermanas se lo comerían igual.
    ##  Tibia:  se come el suyo entero. Parece lo más tierno, pero ella sigue sin
    ##          saber a qué sabe. Él le cambia el frasco sin decir por qué.
    ##  Fría:   le corrige los tres fallos. Todo es verdad y todo sirve; ella
    ##          obedece y deja de hablar de los barcos.
    ##  Quedan cinco huevos: con los seis de antes, los once que cuenta Nino (Mov. 4).
    ############################################################################

    play music miku fadeout 1.5 fadein 1.5

    narrador "En el molde quedaba pastel para diez personas. O para ninguna."

    narrador "Miku no dejaba de mirarme la cara. Intenté no poner ninguna."

    menu:

        mc_pensamiento "Me queda casi todo el trozo en el plato. Y Miku está esperando."

        "Cortar otro trozo y ponérselo delante.":
            jump cap2_beat_miku_m3a

        "Comerme mi trozo entero, sin dejar nada.":
            jump cap2_beat_miku_m3b

        "Decirle qué falló y cómo se arregla.":
            jump cap2_beat_miku_m3c


## ---------------------------------------------------------------
## Movimiento 3A · Rama cálida
## ---------------------------------------------------------------

label cap2_beat_miku_m3a:

    $ miku_beat_cap2 = "calida"

    play audio audio.sfx_crujido volume 1.0
    narrador "Corté otro trozo. El pastel crujió igual que la primera vez."

    play sound audio.sfx_taza_mesa volume 1.0

    narrador "Lo puse en un plato y se lo dejé delante, al lado del tenedor limpio."

    show miku c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    miku_c2 "Ese trozo es más grande que el tuyo."

    mc "Es tu pastel."

    miku_c2 "Dime tú cómo está."

    mc "Si te lo digo yo, vas a saber lo que pienso yo. Nada más."

    narrador "Lo pensó un momento. Tomó el tenedor con las dos manos, como una espada."

    miku_c2 "Si me desmayo, sigo queriendo el libro de los estandartes."

    mc "Le aviso a Yotsuba."

    narrador "Cerró los ojos y se lo comió."

    show miku c2_neutral at pj_calla(0.5)
    with disolucion_lenta

    narrador "Crujió. Masticó una vez. Masticó otra. Abrió los ojos."

    miku "..."

    show miku c2_escondida at pj_habla(0.5)
    with disolucion_lenta

    miku_c2 "Está malísimo."

    mc "Sí."

    miku_c2 "Está salado."

    mc "Mucho."

    narrador "Giró la cabeza, muy despacio, hacia los dos frascos blancos."

    miku_c2 "Era el otro."

    mc "Era el otro."

    miku_c2 "Me sé de memoria por dónde le llegaba la sal a Takeda. Y la tenía delante."

    narrador "Agachó la cabeza y se quedó callada. Pensé lo peor."

    show miku c2_radiante at pj_habla(0.5)
    with disolucion_lenta

    narrador "Se echó a reír. Con los dientes negros de carbón."

    mc_pensamiento "En el acuario se tapó la boca para reírse. Hoy se le olvidó."

    miku_c2 "Es lo peor que he comido en mi vida."

    mc "Yo llevo un buen rato con ese sabor en la boca."

    miku_c2 "¿Y te lo comiste sin decir nada?"

    mc "No preguntaste."

    narrador "Se rió todavía más. Tuvo que agarrarse a la mesa. Y me contagió a mí."

    narrador "Cuando se le pasó, pinchó otro pedacito. Nadie se lo había pedido."

    show miku c2_sonriendo at pj_habla(0.5)
    with disolucion_lenta

    miku_c2 "Para estar segura."

    mc "¿Y?"

    miku_c2 "Igual de malo. Qué raro. Me siento mejor."

    narrador "Le dio la vuelta al trozo con el tenedor. Por abajo también estaba negro."

    miku_c2 "¿Sabes qué? Ellas se lo comerían. Las cuatro, hasta la última miga."

    miku_c2 "Itsuki repetiría. Y todas me dirían que está rico."

    mc "¿Y eso es malo?"

    show miku c2_sonrojada at pj_habla(0.5)
    with disolucion_lenta

    miku_c2 "No. Por eso tiene que estar rico de verdad."

    mc_pensamiento "Lo dijo con carbón en los dientes. Y yo no supe qué contestarle."

    narrador "Se levantó de golpe, abrió el refrigerador y contó con el dedo."

    show miku c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    miku_c2 "Quedan cinco huevos. Y dos horas y media."

    mc "¿A cuánto el horno?"

    miku_c2 "A 160. Una hora entera. Sin prisa."

    narrador "Metió un dedo en cada frasco y lo probó. Con el primero hizo una mueca."

    miku_c2 "Este no. Este."

    mc "¿Te ayudo?"

    miku_c2 "Con el horno. No me dejes ponerlo a 230."

    show miku c2_neutral at pj_calla(0.5)
    with disolucion_lenta

    narrador "Se remangó y empezó a batir los huevos. No me preguntó si lo hacía bien."

    jump cap2_beat_miku_m4


## ---------------------------------------------------------------
## Movimiento 3B · Rama tibia
## ---------------------------------------------------------------

label cap2_beat_miku_m3b:

    $ miku_beat_cap2 = "tibia"

    narrador "Seguí comiendo. Un bocado, y otro, y otro. Sin agua."

    narrador "El último fue el peor. Era el del centro, y todavía se movía."

    play sound audio.sfx_taza_mesa volume 1.0

    narrador "Dejé el plato vacío en la mesa."

    show miku c2_sonrojada at pj_habla(0.5)
    with disolucion_lenta

    miku_c2 "Te lo comiste todo."

    mc "Todo."

    miku_c2 "¿Quieres más?"

    mc "Estoy lleno."

    miku_c2 "Itsuki nunca dice eso."

    show miku c2_sonriendo at pj_habla(0.5)
    with disolucion_lenta

    narrador "Sonrió. Se quedó mirando el plato vacío un buen rato."

    miku_c2 "Entonces sirve. Lo negro lo tapo con azúcar y no se nota."

    narrador "Estiró la mano hacia el mismo frasco de antes. Le acerqué el otro sin decir nada."

    narrador "Tampoco me preguntó por qué. Guardó el tenedor limpio en el cajón."

    show miku c2_sonriendo at pj_calla(0.5)
    with disolucion_lenta

    mc_pensamiento "Estaba contenta. Y yo no le había dicho lo de la sal."

    jump cap2_beat_miku_m4


## ---------------------------------------------------------------
## Movimiento 3C · Rama fría
## ---------------------------------------------------------------

label cap2_beat_miku_m3c:

    $ miku_beat_cap2 = "fria"

    mc "Tiene arreglo. El horno, a 160. Con 230 se quema por fuera y queda crudo por dentro."

    mc "Los huevos, batirlos más. Y el frasco que usaste no es de azúcar. Es de sal."

    show miku c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    miku_c2 "Sal."

    mc "El azúcar es el otro. Si quedan huevos, da tiempo a hacer otro. Te va a salir bien."

    narrador "Asintió. Llevó los dos tenedores al fregadero. El suyo seguía limpio."

    miku_c2 "¿Cuánto rato los bato?"

    mc "Diez minutos."

    miku_c2 "¿Así?"

    mc "Más rápido."

    show miku c2_neutral at pj_calla(0.5)
    with disolucion_lenta

    narrador "Hizo todo lo que le dije, en el orden en que se lo dije."

    narrador "No volvió a hablar de los barcos."

    mc_pensamiento "Me dio su pastel para que lo probara. Y yo se lo devolví con correcciones."

    jump cap2_beat_miku_m4


label cap2_beat_miku_m4:

    ############################################################################
    ##  MOVIMIENTO 4 · Cierre
    ##  Cálida: esperan la hora frente al horno. Sale torcido y dorado. «Primero yo.»
    ##          Está bueno. El primer trozo que da es para él. Gesto: le quita una
    ##          miga y le deja harina. Celos (si los hubo): él entiende el mensaje.
    ##  Tibia:  tapa lo negro con azúcar. Por fuera, precioso.
    ##  Fría:   sale perfecto y ella no lo prueba. «Quedó mejor que el mío.»
    ##  Nino:   su única línea. Once huevos (seis en la tibia, sin segundo pastel):
    ##          son dos tomas para el fandub. En la cálida y la fría, el pastel
    ##          quemado está en la basura y ella lo ve.
    ##  Común:  el pastel reposa en el cuarto de Miku. Vuelve la frase del mensaje,
    ##          «No se lo digas a nadie»; en la cálida, porque quiere decirlo ella.
    ############################################################################

    scene bg_cocina
    with obturador

    if miku_beat_cap2 == "calida":

        narrador "Pasamos la hora sentados en el suelo, delante de la puerta del horno."

        show miku c2_neutral at pj_habla(0.5)
        with dissolve

        miku_c2 "¿Y si lo abro un poquito?"

        mc "Se hunde."

        miku_c2 "Un poquito."

        mc "Se hunde un poquito."

        if miku_visitada_cap2:

            mc_pensamiento "Inmóvil como la montaña. Aguantó cuatro minutos."

        narrador "Lo sacó a las 11:20. Torcido y con el centro algo hundido. Pero dorado."

        narrador "Cortó un trozo. Fui a tomar el tenedor y me lo quitó de la mano."

        miku_c2 "Primero yo."

        narrador "Esta vez no cerró los ojos."

        miku "..."

        show miku c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        miku_c2 "Está bueno."

        narrador "Lo dijo sorprendida. Volvió a probarlo, por si se había equivocado."

        miku_c2 "Lo hice yo. Y está bueno."

        narrador "Cortó otro trozo, el doble de grande, y me lo puso delante."

        miku_c2 "El primer trozo bueno que doy es para ti. Después, ellas."

        narrador "Era dulce y esponjoso. Comparado con el anterior, se me salían las lágrimas."

        mc "Itsuki va a pedir doble. Y esta vez, con razón."

        show miku c2_sonrojada at pj_habla(0.5)
        with disolucion_lenta

        narrador "Miku estiró la mano y me quitó una miga de la cara. Despacio, con el pulgar."

        miku_c2 "Te dejé harina."

        mc "Ya lo sé."

        narrador "Ninguno de los dos hizo nada por quitarla."

        if miku_celos_beat is not None:

            mc_pensamiento "Me acordé de su mensaje. A las 11 de la noche, el día que salí con [nombre_celos!t]."

            mc_pensamiento "No fue casualidad. Y no se lo pregunté."

        show miku c2_sonrojada at pj_calla(0.5)
        with disolucion_lenta

    elif miku_beat_cap2 == "tibia":

        narrador "Miku lo dejó enfriar y lo cubrió de azúcar hasta que no quedó nada negro a la vista."

        show miku c2_sonriendo at pj_habla(0.5)
        with dissolve

        miku_c2 "Parece nieve."

        miku_c2 "Les va a gustar. A ti te gustó."

        narrador "Le dije que sí con la cabeza. Todavía tenía carbón entre los dientes."

        show miku c2_sonriendo at pj_calla(0.5)
        with disolucion_lenta

        mc_pensamiento "Para la foto era perfecto. Para comerlo, íbamos a necesitar mucha agua."

    else:

        narrador "El segundo salió a las 11:20. Dorado, recto, igual que el de la foto."

        show miku c2_neutral at pj_habla(0.5)
        with dissolve

        mc "Pruébalo."

        miku_c2 "No hace falta. Si tú dices que está bien, está bien."

        narrador "Probé un borde. Estaba bien."

        miku_c2 "Quedó mejor que el mío."

        mc "Este también es tuyo."

        show miku c2_neutral at pj_calla(0.5)
        with disolucion_lenta

        narrador "No me contestó. Ya estaba lavando el molde."

        mc_pensamiento "Parecía comprado. Justo lo que todas esperaban."

    ## --- Vuelve Nino ----------------------------------------------------------------

    play music cotidiano fadeout 1.0 fadein 1.0 volume 0.6

    play sound audio.sfx_puerta_abre volume 1.0

    narrador "A las 12:20 se oyó la puerta. Miku agarró el pastel y desapareció por el pasillo."

    hide miku
    with dissolve

    play sound audio.sfx_bolsa volume 1.5

    show nino c2_neutral at pj_calla(0.5)
    with dissolve

    narrador "Nino soltó las bolsas, olió el aire y abrió el refrigerador. Después miró los dos frascos."

    if miku_beat_cap2 != "tibia":

        narrador "Luego, la basura. Asomaba un trozo de pastel negro."

    if miku_beat_cap2 == "calida":

        narrador "Y por último, la harina de mi cara."

    show nino c2_neutral at pj_habla(0.5)
    with disolucion_lenta

    if miku_beat_cap2 == "tibia":

        nino "Faltan seis huevos. No quiero saber nada."

    else:

        nino "Faltan once huevos. No quiero saber nada."

    show nino c2_neutral at pj_calla(0.5)
    with disolucion_lenta

    narrador "Y abrió la otra ventana, para que se fuera el olor antes de que llegaran las demás."

    hide nino
    with dissolve

    ## --- La entrada -----------------------------------------------------------------

    scene bg_departamento
    with dissolve

    show miku c2_neutral at pj_habla(0.5)
    with dissolve

    narrador "Miku me acompañó a la puerta con las manos vacías."

    miku_c2 "Está en mi cuarto, entre los libros. Tiene que reposar dos días."

    if miku_beat_cap2 == "calida":

        show miku c2_sonriendo at pj_habla(0.5)
        with disolucion_lenta

        miku_c2 "No se lo digas a nadie. Quiero decírselo yo."

        show miku c2_sonriendo at pj_calla(0.5)
        with disolucion_lenta

    else:

        miku_c2 "No se lo digas a nadie."

        show miku c2_neutral at pj_calla(0.5)
        with disolucion_lenta

    mc_pensamiento "Faltaban 2 días. El pastel los iba a pasar durmiendo al lado de Takeda."

    hide miku
    with dissolve

    ## El reloj del capítulo (CAP2_DEFINICION §1). La UI lo enseña («Quedan 2 días»).
    $ tiempo_restante = _("2 días")

    stop music fadeout 2.0

    call calendario_hoja(3, 2) from _call_calendario_hoja_miku

    jump cap2_vispera

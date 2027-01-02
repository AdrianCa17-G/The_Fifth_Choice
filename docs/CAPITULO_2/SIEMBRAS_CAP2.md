# Siembras del Capítulo 2

Qué tiene que recoger cada escena que falta por escribir y qué no debe contradecir. Ordenado por
escena futura. Lo leen los chats de G13, G14, G15 y G17 antes de escribir.

- **Empezado en RV1 (Yotsuba, 30/12/2026).** RV2 a RV6 añaden sus filas en cada escena.
- **Son intenciones, no guion.** Solo hay una línea suelta cuando aclara la idea.
- **Si algo choca:** manda el `.rpy`; después, CAP2_DEFINICION; después, este documento.
- **Los números de línea** son los de los archivos del 02/01/2027, con el borrador de G13. Si no cuadran, buscar el texto.
- **Archivos:** «beat Y», «beat I» y «beat M» son `03_cap2_beat_Yotsuba.rpy`, `03_cap2_beat_Ichika.rpy`
  y `03_cap2_beat_Miku.rpy`. «Cumple» es `03_cap2_cumpleanos.rpy`.

---

## 1. Reglas para todas las interconexiones

### Quién habla y cuándo

| Interconexión | Reacción de la visitada | Celos (§7) | Reclamo de las no visitadas |
|---|---|---|---|
| 1 | No | No | No |
| 2 | Sí, la de la cita 1 | Yotsuba | No |
| 3 | No | No | No |
| 4 | Sí, la de la cita 2 | Ichika | No |
| 5 | No | No | No |
| 6 | Sí, la de la cita 3 | Miku | **Sí, las dos que se quedaron sin cita** |

- **La reacción** cambia según la rama de la cita, como en el Cap. 1 (`reaccion_hermana_visitada`).
  Conviene el mismo montaje: un label por hermana, llamado desde la 2, la 4 y la 6.
- **El reclamo** se mantiene del Cap. 1 (`queja_<hermana>`), porque gustó. Va una vez por hermana y solo
  en la 6. El resto del capítulo no lo repite: las quejas constantes cansaban.
- El reclamo del Cap. 2 no copia el del Cap. 1. Tiene que doler o hacer gracia por algo nuevo: lo que ella
  había preparado para esa cita.
- Si la hermana tampoco tuvo tarde en el Cap. 1, el reclamo lo tiene en cuenta en una línea.
- En el final malo no se llega a todo: la variante A se salta la 4, la 5 y la 6; la B, la 6.
- **La reacción fría** ocurre en la interconexión. En el beat siguiente va, como mucho, la línea de eco ya
  prevista (C08).

### La cuenta atrás: quién dice el número

| Beat de Yotsuba | Quién | Ejemplos |
|---|---|---|
| Cálido | Él, todos los días. Ella los revisa | 29, 20, 12, 11, 3, 2 y 1: él |
| Tibio | Impares él, pares ella | 29, 11, 3 y 1: él. 20, 12 y 2: ella |
| Frío | Ella sola, en voz alta | Todos: ella |

Siempre en cifras. El 1 ya está escrito en la víspera (1200-1260).

### Fechas

| Fecha | Qué pasa | Número |
|---|---|---|
| Lun 5 de abril | Beat de Yotsuba. Último día de vacaciones | 30 |
| Mar 6 de abril | Empiezan las clases | 29 |
| Jue 15 de abril | Cumpleaños de él. Nadie lo sabe | 20 |
| Vie 23 de abril | Yotsuba manda la convocatoria al chat | 12 |
| Sáb 24 de abril | Beat de Ichika | 11 |
| **Jue 29 o vie 30 de abril** | **Cita 3** (decidido en RV1) | 6 o 5 |
| Dom 2 de mayo | Torneo de Yotsuba | 3 |
| Lun 3 de mayo | Beat de Miku | 2 |
| Mar 4 de mayo | Víspera | 1 |
| Mié 5 de mayo | Cumpleaños | — |

La cita 3 no puede ser el 1 de mayo: el corazón de la muñeca dura cuatro días (víspera, 2857) y el 4 ya
se borró. **Para RV5:** el collage de Itsuki dice «Un sábado quedamos» (víspera, 2535) y no vale si su cita
es la tercera.

### Yotsuba: no cansar con la cuenta (RV1)
- Contar ya sale en casi todas sus escenas. En las interconexiones, el número del día va en una línea y sin
  chiste, salvo que la escena trate de eso (el 15 de abril y el torneo).
- Fuera del número del día, no cuenta nada más.

---

## 2. Interconexión 1 · Del acuario al primer mapa (G14)

### Yotsuba (RV1)
- **Qué hace:** escribe a Raiha todos los días, al celular de él. Lleva el llavero a la vista.
- **Según su rama del Cap. 1:**
  - Cálida: entre los mensajes para Raiha se le escapa uno para él.
  - Tibia: a él le manda sus tiempos de la pista.
  - Fría: a Raiha le escribe con confianza y a él, como al tutor.
  - Sin visita: le recuerda las vueltas que le debe, solo si es una promesa pendiente (`e6_promesas`).
- **Cobra:** el trato del llavero (apertura, 2046) y «¿La próxima vez puedo venir?» (apertura, 2190).
- **Prepara:** que Raiha le dé la dirección por ese celular (víspera, 641).
- **No debe:** contar los días, anunciar el sorteo de las entradas ni decir qué quiere.

---

## 3. Interconexión 2 · De la cita 1 al beat de Yotsuba (G14)

### Yotsuba, si la cita 1 fue la suya
Ver «La reacción de Yotsuba a su cita», en la sección 8. Aquí no hay celos.

### Yotsuba, sus celos (RV1)
- **Condición:** la cita 1 fue cálida con otra hermana y `marca_beat("yotsuba")` no es `"fria"`. Con
  `None` (nunca la visitó) también se activan.
- **Qué hace:** ve la foto o el mensaje, se alegra demasiado rápido e infla un número suyo. Se oye y lo
  corrige ella misma, en voz alta.
- **Según su rama:**
  - Cálida: se mira la muñeca vacía.
  - Tibia: se sienta más cerca de él y no lo explica.
  - Fría: sin celos. Reacciona como las demás.
  - Sin visita: solo el número.
- **Lo recoge** el beat, sin variable nueva: la muñeca (beat Y, 84) y la silla (beat Y, 88-95).
- **Cobra:** el «100» de la muñeca, si fue cálida en el Cap. 1.
- **No debe:** quitarle el momento a su hermana, quedarse triste (el beat abre con ella animada) ni hablar
  de listas o cumpleaños.
- Con Miku cálida, todo pasa por el chat, en `bg_cuarto_mc` (CAP2_DEFINICION §7).

---

## 4. Interconexión 3 · La cuenta en marcha y el 15 de abril (G14)

### Yotsuba (RV1)
- **Según su beat:**
  - Cálido: él escribe el número y ella lo revisa. Sus hermanas se callan cuando ella se acerca al
    refrigerador: están pensando cómo llenar su renglón.
  - Tibio: se turnan. Le recuerda también los días de él.
  - Frío: lo grita sola, con la lista en el bolsillo.
- **El 15 de abril va aquí** (decidido en RV1). Es jueves, hay clase con las cinco y toca el 20.
  - Beat cálido: el 20 lo escribe él, y le queda bastante recto.
  - Beat tibio y frío: ella abre la puerta gritando que faltan 20.
  - En todas: él les avisa de que el ejercicio 4 está mal, no cuenta qué día es y nadie lo sabe.
  - El jugador no se entera: basta con un gesto o un silencio de él.
- **Según su rama:**
  - Cálida: le nota algo en la cara, pero no pregunta.
  - Tibia: lo mira un momento y sigue con la clase.
  - Fría y sin cita: nada.
- **Cobra:** «También el 15. De ese no le hablé a nadie.» (beat Y, 766), «Déjame ese renglón» (beat Y,
  621), «Esto es cosa nuestra» (beat Y, 715).
- **Tiene que cuadrar con:** cumple, 4685-4782 (el huevo frito, el ejercicio 4 y las dos versiones del 20) y
  víspera, 2805 y 2811.
- **No debe:** nombrar el cumpleaños de él, su edad ni los pudines.

---

## 5. Interconexión 4 · La convocatoria (G15)

### Yotsuba (RV1)
- **Qué hace:** el viernes 23 cita a todas por el chat y manda lo que pide cada una para la Golden Week,
  con la fecha del torneo mal puesta (el 1 en vez del 2).
- **Tiene que cuadrar con el beat de Ichika:** «Reunión de organización. ¡Obligatoria!» (102), Itsuki
  contesta que sí al leer «menú del día» (104), Ichika se acomoda a lo que sobre, y «Lo escribí mal en el
  chat» (385).
- **Según su beat:** solo cambia quién pone el 12.
- **No debe:** corregir la fecha ni notar los celos, que aquí son de Ichika.
- Si la cita 2 fue la suya, además reacciona (sección 8).

---

## 6. Interconexión 5 · Hacia la Golden Week (G15)

### Yotsuba (RV1)
- **Qué hace:** tres o cuatro líneas. Comprueba varias veces que de verdad van a ir a verla.
- **Cobra:** «¿Todas? ¿En la grada? ¿Por mí?» (beat I, 402) y, si cabe, «¡Una tarde libre! ¡Yo quiero una!»
  (beat I, 765; solo con el beat de Ichika cálido).
- **No debe:** ocupar la escena. Yotsuba ya sale en la víspera ella sola. Este es el mejor sitio para dar
  líneas a Itsuki y Nino.

---

## 7. Interconexión 6 · Las que se quedaron fuera y el torneo (G15)

Orden propuesto: reacción de la visitada → primer reclamo → torneo del 2 de mayo. Si Yotsuba no tuvo cita, su
reclamo va después de la carrera.

### Yotsuba, el torneo (RV1, en todas las partidas)
- **Qué hace:** corre con sus cuatro hermanas y él en la grada. Deja el pastel en manos de Miku y da por
  hecho que lo va a comprar.
- **Según su rama:**
  - Cálida: antes de salir lo busca a él en la grada. Si su cita fue la tercera, lleva él el corazón en la
    muñeca.
  - Tibia: él ve por fin una carrera como la que ella le contó tramo por tramo.
  - Fría: le extraña que haya venido, porque no hay clase. Lo llama «tutor».
  - Sin cita: corre mejor porque alguien mira.
- **Según su beat:** toca el 3 y el calendario está en casa. En el cálido y el tibio lo dice él, desde la
  grada. En el frío lo dice ella, en la salida.
- **Cobra:** la grada (beat I, 395 y 402), la chica del club que corrió por ella (cita, 714; solo cálida),
  el relevo contado (cita, 1091; solo tibia) y «¡Soy más rápida cuando alguien mira!» (Cap. 1, evento de
  Yotsuba, 255).
- **Prepara:** «Le dije a Yotsuba que del pastel me encargaba yo. Cree que voy a comprarlo.» (beat M, 182).
- **No debe:** quedar segunda otra vez (ya pasó en la cita), notar los celos de Miku ni convertirse en otra
  cita. «Anoche» no vale para el mensaje de Miku (CAP2_DEFINICION §7).

### Yotsuba, su reclamo (RV1, solo sin cita)
- **El del Cap. 1:** «¡No pasa nada!», los minutos de más que se quedó entrenando, las vueltas de ventaja y
  la salida corriendo para que no se le note.
- **El del Cap. 2:** las dos entradas del parque. Siguen sin usar y las está regalando, muy contenta. Llega
  después de la carrera, y esta vez no puede salir corriendo: está sin piernas.
- **Según su beat:**
  - Cálido: la deja en evidencia una hermana, que sabe cuánto tiempo llevaban las entradas en la mesa.
    Yotsuba intenta taparla.
  - Tibio: lo cuenta ella, como si fuera una anécdota.
  - Frío: solo regala las entradas. Lo demás lo ve él y no pregunta.
- **Si tampoco tuvo tarde en el Cap. 1:** una línea sobre las vueltas que él le sigue debiendo.
- **Tiene que cuadrar con:** «Me ofreció una entrada para el parque. Le dije que no. Me dio las gracias por
  contestar.» y «Yotsuba también sonríe cuando se queda con las ganas de algo. Tardé dos meses en notarlo.»
  (víspera, 2889 y 2893). Él ve la sonrisa, pero todavía no la entiende.
- **No debe:** reconocer que quería ir. Admitir que algo no le da igual lo hace por primera vez en el
  cumpleaños (cumple, 4516). Tampoco debe repetir «no pasa nada» como remate ni reprocharle a la hermana
  elegida.

---

## 8. La reacción de Yotsuba a su cita (interconexión 2, 4 o 6)

- **Cálida:** él protege el corazón, y ella le mira la muñeca antes que la cara. Dura cuatro días.
- **Tibia:** ella saca el rotulador para otra cosa y él ya se está subiendo la manga.
- **Fría:** «tutor», otra vez cuenta en voz alta, y el boleto sigue en el escritorio de él. Una línea, sin
  reproche.
- **Según su beat, si ya pasó:** se respeta quién dice el número (sección 1).
- **Tiene que cuadrar con:** los platos lavados con una mano (víspera, 1910 y 2857), la manga (víspera, 2875)
  y el boleto (cita, 1135).
- **No debe:** contarles la cita a sus hermanas. Ni Raiha ni ellas saben qué es el dibujo de la muñeca: si se
  enteran, se rompen la escena de la lámpara (víspera, 998-1000) y la lista privada (cumple, 4396-4414).
- En la cálida no repite la escena del Cap. 1 (él recibe un número y un corazón torcido).

---

## 9. G13 · La foto, la madre y el chat

**Escrito en borrador el 02/01/2027.** Cobrado todo lo de esta lista; lo que queda para el Cap. 3, en §11.

### Yotsuba (RV1)
**La foto que llena el hueco del álbum**
- En «invitado», la foto coincide con la página: el nombre de él está en el medio y él también.
- En «amigo», su nombre está en el medio y él sale en el borde. Que se vea, sin comentarlo mucho.
- Según su beat: cálido, deja que la organice otro; tibio, coloca a la mitad y luego se deja colocar; frío,
  dirige y cuenta hasta tres.
- Sale nítida por primera vez, porque nadie corre desde el temporizador.
- **Cobra:** los siete nombres (cumple, 2717-2721), sus fotos movidas (cumple, 2683-2699 y 7647).

**Maruo**
- Contó siete platos (beat Y, 420) y ninguno era para su padre (cumple, 4106). Que lo note ella y vaya por el
  octavo. Ojo: ya no queda comida (cumple, 9670).

**La escena de la madre** (solo con los tres beats cálidos, así que el de Yotsuba siempre lo es)
- La carpa de tela de la foto le dice que es 5 de mayo.
- Entiende de dónde le viene contar un mes antes: su madre hablaba del cumpleaños todo el mes.
- **Cobra:** «Con mamá nunca se nos pasaba.» (beat Y, 343-345).

**El chat**
- Lo creó ella y es quien sube la foto.
- Pasada la medianoche, el número que manda es el de él: 344 (cumple, 8113).

**No debe:**
- Nombrar los pudines ni descubrir que Ichika lo sabía (cumple, 8278).
- Decir quién es quién en la foto vieja.
- Llamarlo «tutor»: lo tachó en el Mov. 10 (cumple, 8037).
- **Pendiente de Adrian (PC2):** CRONOGRAMA §8 bis propone una línea de reclamo por cada hermana sin cita en
  este chat. RV1 recomienda no hacerlo, porque el reclamo ya va en la interconexión 6.
- Buscar la lágrima con ella en la foto, en la escena de la madre y en el chat. Sus cierres ya están en
  G11 y G12 (el llavero, la lista y los 30 días). Con uno basta.
- Hablar mucho en la escena de la madre: un gesto y, como mucho, una o dos líneas.

---

## 10. G17 · Final malo

Cada variante remata distinto (CAP2_DEFINICION §2, 30/12): la A, sin foto; la B, con la foto de las cinco con Raiha.

### Yotsuba (RV1)
- **Punto de partida:** lo invitó hace un mes, en el beat (beat Y, 259-265), en todas las rutas. También apuntó
  siete platos (beat Y, 420). A Raiha la invita ella, en persona.
- **Variante A:** pregunta una vez en qué tarde lo pone. Él contesta que con las clases basta.
- **Variante B:** se entera de que él rechazó la invitación de Maruo. Lo acepta demasiado rápido, como cuando
  regaló el llavero.
- **Según su beat:**
  - Cálido: él escribe todos los números, también el 1, y no va.
  - Tibio: él cumple su último turno, el 1, y no va.
  - Frío: el 1 lo grita ella sola.
- **Según su rama:**
  - Cálida (solo en la B, con las otras dos citas frías): es el momento en que no le sale la sonrisa.
  - Tibia: el «otro día» de la rueda no llega.
  - Fría: «tutor» hasta el final.
  - Sin cita: le basta con que vaya Raiha.
- **Cobra:** los siete platos. Raiha puede volver a casa con la comida del séptimo, sin nota.
- **No debe:** rogar, llorar, culparlo, explicar que contaba con él ni copiar la visita de la víspera.
- **Lo que no se jugó:** en la A falta la reacción de la cita 2, y en la B, la de la cita 3 y los reclamos. Con
  un gesto de la última visitada basta.

---

## 11. Capítulo 3 (no hace falta para la v1.2)

| Siembra | Sitio | Cuándo sale | Idea |
|---|---|---|---|
| El vale por una rueda | Cumple, 7916-7930 | Cita tibia | Lo saca él, para que no se lo tenga que recordar ella. En el Mov. 21 todavía lo lleva escrito en la muñeca. |
| El renglón de él, sin regalo, y los 345 días | Cumple, 8107-8113 | Siempre | El 15 de abril cae después de la graduación de marzo: sirve para un epílogo |
| Los 30 días que contarán sus hermanas | Cumple, 8147-8271 | Beat cálido | Caen en abril: también es epílogo |
| Su lista privada | Cumple, 4396-4414 | Cita cálida | La declaración |
| Nino iba a preguntar por la lista | Cumple, 8312 | Beat tibio | Que lo pregunte Nino |
| Él no señaló que faltaba su nombre | Cumple, 8336 | Beat frío | Que lo señale |
| Ichika también sabía lo de los pudines | Beat Y, 608-624; cumple, 8278 | Beat cálido | Que se lo cuenten entre ellas |
| «¡Yo quiero una!» (una tarde libre) | Beat I, 765 | Beat de Ichika cálido | Si no cupo en la interconexión 5 |
| El grupo ya lleva su nombre | G13, Mov. 21 | Siempre | El chat del Cap. 3 empieza con «¡Equipo Quintillizas + [nombre]!» |
| La página del 15 de abril, con el hueco vacío | G13, Mov. 21 | Siempre | La última foto del juego. Va con los 345 días del Mov. 10 y cae después de marzo |
| Las cinco ideas de regalo | G13, Mov. 21 | Siempre | Que se cumpla alguna; él no las ha visto |
| «Otro como el de hoy» | G13, Mov. 21 | `deseo` | Lo único que ha pedido |
| La cena del 5 de mayo siguiente, a las 7 | G13, Mov. 18 | Siempre | Ya sin contrato |
| Lo que le contestó a Maruo | G13, Mov. 18 | `maruo_respuesta_cap2` | Que Maruo lo recuerde en la graduación |
| Las dos fotos en el bolsillo de Maruo y los 11 almuerzos | G13, Mov. 19 | Siempre | Broma de los dos padres |
| «Si se te ocurre qué querías, dímelo» (Maruo a Yotsuba) | G13, Mov. 16 | Siempre | Que se lo diga |
| La libreta de la madre y el local cerrado | G13, Mov. 20 | Siempre | Qué hace con la deuda ahora que sabe lo que es |
| «De 3 a 11» en el contrato | G13, Mov. 21 | Siempre | Que Maruo o una de ellas lo encuentre al acabar el contrato |
| La cucharita o el papel firmado, en el cajón | G13, Mov. 21 | Según los beats | Un objeto para los finales |
| La caja de Itsuki, lavada y sin devolver | G13, Mov. 21 | Cita cálida | Viene ella a buscarla |
| Los mensajes de madrugada | G13, Mov. 21 | Cita cálida | Cada uno es la puerta a la declaración de esa hermana |

---

## 12. Estado

| Revisión | Hermana | Filas añadidas |
|---|---|---|
| RV1 | Yotsuba | 30/12/2026 |
| RV2 | Ichika | Pendiente |
| RV3 | Miku | Pendiente (llega después de G13-G15: solo comprueba y añade lo del Cap. 3) |
| RV4 | Nino | Pendiente (igual que RV3) |
| RV5 | Itsuki | Pendiente (igual que RV3) |
| RV6 | MC y secundarios | Pendiente (igual que RV3) |

# Capítulo 2 — definición

**Sesión de diseño del 30/11/2026.** Este documento recoge las decisiones tomadas
para el Capítulo 2. Es la referencia para escribirlo. **No es el guion** y no
contiene código. Si algo de aquí choca con el código ya escrito, manda el código.

Fuentes: instrucciones del proyecto, el análisis de la encuesta (citado como §; vive en el Proyecto de claude.ai como `claude/ANALISIS_ENCUESTA_CAP1.md`, no en el repo), el borrador de Adrian, `docs/CAPITULO_1/CAP1.md`, la sección 6 de las cinco revisiones de personaje (archivadas en el repo `The_Fifth_Choice_Cap1`) y el código.

**Índice** (citar siempre con este número; el código ya lo usa): §1 Premisa y tiempo ·
§2 Puntos · **§3 Estructura (hubs, citas, interconexiones)** · **§4 Los tres beats** ·
§5 Las cinco citas · §6 Ecos del Cap. 1 · §7 Celos · §8 Secundarios · §9 Cumpleaños ·
§10 Producción · §11 Assets [NUEVO] · §12 Variables · §13 Pendientes.

---

## 1. Premisa y tiempo

**Pregunta central:** «¿Qué es él para ellas cuando ningún contrato lo obliga a
estar ahí?»

Cada hermana la responde según su rama del capítulo:

| Rama | Qué es él para ella |
|---|---|
| Cálida | Alguien a quien eligió |
| Tibia | Un amigo; está bien que venga |
| Fría | El tutor, que vino porque tocaba |

**Cuándo pasa:** en primavera.
- Empieza el día siguiente al cierre del Cap. 1: el domingo del epílogo (`e6_domingo`).
- Cubre las vacaciones de primavera, el inicio del curso y la Golden Week.
- Termina el **5 de mayo**, el cumpleaños canónico de las quintillizas.
- Dura unas cinco semanas.

**Edades (27/12/2026), como en el canon:** en el Cap. 1 (febrero-marzo, segundo año) las
cinco tienen 17. El curso nuevo empieza en abril (tercero) y el **5 de mayo cumplen 18**.
La graduación es en marzo del año siguiente. El protagonista tiene la misma edad y cumplió
18 el 15 de abril. Se dice una sola vez, en el Mov. 7 del cumpleaños (G11): él los cumplió hace 20 días.

**Calendario:**

| Bloque | Momento |
|---|---|
| Apertura | Domingo siguiente a los exámenes |
| Hub 1 | Vacaciones de primavera |
| Beat de Yotsuba | Fin de las vacaciones |
| Hub 2 | Primeras semanas del curso |
| Beat de Ichika | Justo antes de la Golden Week |
| Hub 3 | Golden Week |
| Beat de Miku | 3 de mayo |
| Víspera | Noche del 4 de mayo |
| Cumpleaños | 5 de mayo |

- **La apertura (G01, 01/12/2026):** el acuario siempre lo elige Raiha (la excursión
  que no pagó) y las cinco llegan por el chat del grupo. Estructura en §8.
- **El reloj del capítulo** son los días que faltan para el 5 de mayo, la misma
  función que tenía «Quedan X» en el Cap. 1 (`tiempo_restante` ya existe). Lo cuenta
  Yotsuba en voz alta desde su beat; si ese beat fue cálido o tibio, en el de Ichika
  el número lo dice él (G08).
- **Las clases del contrato siguen de fondo** («El contrato… habla de una
  graduación»), pero en pantalla solo sale lo que pasa fuera de ellas.
- **La obra de primavera de Ichika** se está ensayando en el capítulo. El estreno
  queda fuera: a mediados de mayo, con una línea en el cierre; el Cap. 3 puede abrir
  con él.
- Esto deja el Cap. 1 en febrero-marzo. No choca con el código, que no fija estación.
  **Pendiente:** comprobarlo contra el viaje escolar del Cap. 3.

**Evento de cierre:** el cumpleaños de las cinco en el departamento, con Maruo,
Isanari (de fotógrafo) y Raiha.

---

## 2. Sistema de puntos y lo que se arriesga

- **Puntos igual que en el Cap. 1.** Cálida `sumar_punto(h, 3)`, tibia
  `sumar_punto(h, 1)`, fría 0 y `desaires_cap2 += 1`. Una cita por hermana y
  capítulo. Los beats no dan puntos. **No hay despido**, pero sí final malo (ver «Final malo
  del Cap. 2», más abajo en esta sección).
- **Consecuencia del sistema que conviene tener presente al escribir:**
  - Con umbral 10 y techo 9, el final romántico de una hermana exige **tres cálidas
    con ella, una por capítulo**.
  - Una tibia o una fría en el Cap. 2 cierra la ruta de esa hermana.
  - Las dos hermanas no visitadas en el Cap. 1 ya tienen la ruta cerrada: como mucho
    llegan a 7.
  - Esto no se dice en diálogo; la barra permite deducirlo.

### Clima del capítulo: la lista de invitados

El final malo se comprueba al terminar la cita 2 (variante A) y la cita 3 (variante B).
`clima_cap2` se calcula al llegar al cumpleaños (hecho en C07a), no en la víspera, con las mismas
reglas que el clima del Cap. 1:

| Clima | Cuándo | Qué es él en el cumpleaños |
|---|---|---|
| `invitado` | 0 frías y al menos 2 cálidas (la «buena» del Cap. 1) | Lo invitan ellas. Se sienta a la mesa, da sus regalos y sale en medio de la foto |
| `amigo` | Todo lo demás (la «mixta» del Cap. 1) | Lo invitó Yotsuba hace un mes, como en todas las rutas. Esa mañana ella avisa de la hora por el chat del grupo. Hay seis sillas y él elige el banquito: está, pero en un borde |
| Final malo | 2 o más frías (la «mala» del Cap. 1) | No llega al cumpleaños (ver abajo) |

- **El clima `tutor` desaparece (21/12/2026).** Con dos frías ya no se llega al
  cumpleaños, así que se quedaba sin ninguna combinación. Su foto (las cinco sin él)
  pasa al final malo.
- Las dos variantes del clima funcionan como final del capítulo. Para contener las
  palabras, solo cambian **la llegada, la mesa y la foto**.
- **La foto es el CG por estado**, como la escena de estudio del E6 en el Cap. 1
  (buena: las cinco estudiando; mixta: repasando; mala: la del prólogo):
  `invitado`, él en el centro; `amigo`, en un borde; final malo (solo variante B), las cinco con Raiha y
  sin él. Siguen siendo tres fotos.
- Además del clima, cada hermana reacciona en el cumpleaños según su rama del Cap. 2.
- **Eco de la fría:** una sola línea en el beat siguiente a la cita (por ejemplo,
  «Nino ya me lo contó»). No hay reproches recurrentes.

### Final malo del Cap. 2 (decidido el 21/12/2026)

- **Por qué.** Hasta ahora, con 2 o 3 frías se llegaba igual al cumpleaños: el Cap. 2
  no se podía perder. No es un despido (Maruo no lo echa): sin contrato, la respuesta
  de la fría a la pregunta del capítulo es «nada». Es un final agridulce: su vida de
  tutor sigue, pero nunca llega a acercarse a ninguna.
- **La misma tabla de 27 combinaciones (25 filas) que el Cap. 1:**

  | Variante | Combinaciones | Dónde salta |
  |---|---|---|
  | A · «La Golden Week» | FF (la tarde 3 no se juega) | Al terminar la cita 2, en lugar de la interc. 4 |
  | B · «La invitación» | CFF, FCF, FTF, TFF | Al terminar la cita 3, en lugar de la interc. 6 (no se juegan el beat de Miku ni la víspera) |

- **A (propuesta, se cierra al escribirla):** el horario de Golden Week de las cinco se
  cuadra sin él, porque él no pidió ninguna tarde. El resto de la primavera se resume
  en clases.
- **B:** llega la invitación formal de Maruo, «por el contrato», y él la rechaza: es
  cosa de familia y él solo es el tutor. La distancia la elige él: ni ellas lo excluyen
  ni él es cruel (la fría sigue siendo el MC del día 1).
- **Cierre común:** el 5 de mayo, Isanari va de fotógrafo (lo contrató Maruo) y Raiha
  va invitada por Yotsuba; él se queda en casa, solo en la sala (`cg_final_malo_sala`).
- **Cada variante remata distinto (Adrian, 30/12/2026).** Yotsuba lo invita en su beat en las dos. En
  la A lo deja pasar: no pide ninguna tarde. La B duele más: llega la invitación formal y dice que no.
  - **A, sin foto:** Raiha vuelve contenta, empieza a contarle, lo ve y cambia de tema. Él no llega a saber qué se
    perdió.
  - **B, con la foto:** Isanari se la da: las cinco con Raiha, y él no está. Es lo último que se ve antes del negro.
  - El narrador cierra las dos: siguió siendo su tutor, cerca de las cinco, sin llegar a ninguna. En la B, antes
    de la foto.
- **Tono:** un día normal. Él no es cruel ni busca dar lástima, y en la foto ellas salen contentas: ni caras
  tristes ni un hueco marcado.
- **CG: 2.** `cg_final_malo_sala` [NUEVO], en las dos: él de espaldas, solo en la mesa de la sala de los Uesugi, al
  atardecer, sin verle la cara y sin el reloj en cuadro (su hora cambia con el texto). El papel de la mesa va por
  código: en la A, el horario sin su nombre; en la B, la invitación de Maruo. `cg_cumple_foto_malo`, solo en la B.
- Sin barra ni «Continuará»: cierra igual que los finales malos del Cap. 1.
- **Variable:** `final_malo_cap2` (`None` / `"A"` / `"B"`).
- **Palabras:** ~1.800 (dos entradas cortas + el cierre común + un remate por variante).
- **Finales en Extras: pasan a ser 9** (5 románticos, 3 malos —uno por capítulo— y el
  secreto polígamo).
  - La tarjeta del Cap. 1 agrupa sus dos despidos (el temprano y el de la semana de
    exámenes).
  - La segunda tarjeta pasa a ser el final malo del Cap. 2 (variantes A y B).
  - La del Cap. 3 llegará con él. Idea a futuro, sin decidir: un 10.º final por
    desbloquearlo todo.
  - **Cuidado:** quien sacó el despido temprano en la v1.1 tiene que seguir viendo
    desbloqueada la tarjeta del Cap. 1. Los títulos de las tarjetas son texto nuevo
    para el inglés.

### La barra al cerrar el Cap. 2

- Muestra como máximo un 60 % por hermana.
- Hasta el 30 % se ve el sprite del Cap. 1; al 40 % entra `c2_sonriendo` y al 60 % `c2_radiante`
  (ver §10). Hecho en U06 (20/12).
- **Leyenda** (una línea): «Para llegar a su final, ella necesita el 90 %».

---

## 3. Estructura

```
APERTURA → interc. 1 → HUB 1 → cita → interc. 2 → BEAT Yotsuba
→ interc. 3 → HUB 2 → cita → interc. 4 → BEAT Ichika
→ interc. 5 → HUB 3 → cita → interc. 6 → BEAT Miku
→ VÍSPERA → CUMPLEAÑOS → barra con leyenda → créditos → «Continuará» → cap3_inicio
```

La cita 3 es el 29 o el 30 de abril, y el 15 de abril va en la interconexión 3 (RV1). Detalle en
`SIEMBRAS_CAP2.md`.

Final malo (§2): con 2 frías, la partida sale tras la cita 2 (variante A) o tras la
cita 3 (variante B) y no llega al cumpleaños.

| Pieza | Qué es |
|---|---|
| **Hub** | Solo la elección: cortinilla, mapa y animación de «tarde completada». Sin texto. **Hoy (C03a, 08/12):** `with pagina` + el mapa de bandas del Cap. 1 como provisional, sin «tarde completada»; el corcho y «Cita completada» llegan en U04. **U04a (16/12):** el corcho «Flor de rutas» (`hub_corcho.rpy`) sustituye al mapa provisional; las fotos del mapa quedan para A21. **U04b (19/12):** al volver de la cita, «Cita completada» (`cita_completada`) cierra el hub en negro. **U04c (23/12):** un chibi por plan libre que reacciona al foco y a la elección, y Raiha, que a veces se asoma y le habla a quien juega (GUIA_UI §4) |
| **Cita** | La escena con la hermana elegida. Lo único que da puntos |
| **Interconexión** | El tejido entre bloques: pasa el tiempo, la hermana visitada reacciona, las no visitadas se quejan, hay celos (§7) y se prepara lo siguiente |

- **Tres citas por partida.** Dos hermanas se quedan sin cita.
- **Cada cita funciona en cualquiera de los tres huecos.**
- **Los beats van en orden fijo: Yotsuba → Ichika → Miku.**
  - El beat empuja a elegir a esa hermana en el hub siguiente.
  - Yotsuba (16 % en la primera partida) e Ichika (3,84) lo necesitan; Miku (75 %)
    no, y por eso va al final.
- **No hay beat de la casa.** Su papel pasa a la víspera, una escena corta en casa de
  los Uesugi, con un collage por hermana.

### Los collages de la víspera (idea de Adrian, decidido el 22/12/2026)

A los jugadores les gustaron los del beat de casa del Cap. 1. Vuelven la noche del 4 de mayo:
al preparar el regalo de cada hermana, él la recuerda y se abre su página del álbum.

- **Quién sale:** existen los cinco, pero solo se abre el de una hermana con cita en el Cap. 2:
  3 de 5 por partida (Adrian, 24/12/2026). Las otras dos, solo sus líneas, sin collage.
- **Fotos:** 4, y la 5.ª en la cálida.
- **Se pueden saltar:** los de Itsuki, Miku y Yotsuba, con `vispera_rapida` (menú del Mov. 4).

  | Hermana | Acuario | Beat | Cita | 5.ª (cálida) |
  |---|---|---|---|---|
  | Yotsuba | `cg_yotsuba_acuario` | `_lista` | `_montana_rusa`, `_enviar` | `_rueda` |
  | Ichika | `cg_ichika_acuario` | `_cuadro` | `_escena`, `_esperando` | `_salon_vacio` |
  | Miku | `cg_miku_acuario` | `_tenedor` | `_armadura`, `_mirada` | `_banco` |
  | Nino | `cg_nino_acuario` | — | `_regateo`, `_mancha`, `_toldo` | `_cuello` |
  | Itsuki | `cg_itsuki_acuario` | — | `_puestos`, `_tachado`, `_taburete` | `_pincho` |

  Orden de las fotos (28/12): acuario → beat → cita (2) → cálida. Nino e Itsuki, sin beat, no cambian.

  Música: con cita, la pista de esa cita al abrir la página y cena al cerrarla; tras la de Yotsuba, hogar.

  El reparto (acuario, beat, cita y cálida) es de Adrian; qué CG de cada cita y de cada beat es
  propuesta, cambiable. De la cita: «la cita» y la Decisión, y en Nino e Itsuki también la Grieta.
  Del beat, la Grieta. Los dos CG de cada beat salen antes de su decisión, así que no dependen de
  la rama.
- **Aspecto (Adrian, 24/12):** cada una tiene su página, con sus colores y su composición: Ichika, un escenario con telón
  y foco; Nino, el mantel de su cocina; Miku, un biombo de olas con nubes de oro y su ecualizador; Yotsuba, el parque con
  la rueda; Itsuki, los puestos de noche. Encima, ella recortada como una pegatina (la imagen del mapa del corcho, A21; sin
  arte nuevo), una nota a mano y las fotos, pegadas una a una con washi de su color; de una hermana a otra, `with pagina`.
  El primer diseño, papel neutro sin sprite, se descartó: las cinco se veían iguales.
- **Texto:** en G10, unas líneas por hermana según la rama de la cita (~3.000 palabras sumando ramas).
- **Nota a mano, que es también su título en la Galería (Adrian, 24/12):** «Dormir hasta el mediodía», «Un cuchillo que
  corte», «Quién inventó la lupa», «Se cuentan solos» y «Todo menos una línea». Para Itsuki se descartó «Cuatro bocados»:
  esa frase ya sale demasiado en su cita y en la víspera.
- **Código:** U13, hecho el 24/12 en `07b_collage.rpy` (`collage_album_*`; GUIA_UI §4). Enganchado en la víspera en C06 (28/12). Los del Cap. 1 no cambian.
- **Galería:** ya están, en «Capítulo 2 · Escenas animadas» (U14, 29/12). Se desbloquean al verlos en la víspera; la 5.ª foto sale solo si ya se vio ese CG.

---

## 4. Los tres beats

Reglas comunes:
- No dan puntos.
- **Cada beat tiene una decisión con eco** (sin puntos), igual que `nino_rama_beat`.
- Cada beat lee el estado de su hermana: la rama del Cap. 2 si su cita ya ocurrió;
  si no, la rama del Cap. 1 o que no fue visitada.
- **El beat es la hermana con las demás; la cita es la hermana a solas con él.**

### Premio por los beats (decidido el 21/12/2026)

| Beats cálidos (`yotsuba_beat_cap2`, `ichika_beat_cap2`, `miku_beat_cap2`) | Premio |
|---|---|
| 0 o 1 | Nada extra (dificultad base difícil, regla A de §9) |
| 2 | Boost de los minijuegos (dificultad base media, regla A) + **CG 46** |
| 3 | Lo anterior + **la escena de la madre** y su CG (§9) |

- Los tres beats son fijos, así que el 3 de 3 se puede sacar con cualquier ruta que
  llegue al cumpleaños.
- **CG 46 [NUEVO]:** `cg_cumple_pudin`, al final de G12 (Mov. 13). Con 0 o 1 beats cálidos, ese
  movimiento tiene otro final: lo envuelven a él (§9).
- Eligiendo al azar, el CG 46 lo vería ~26 % y la madre ~4 %. Por eso su hueco en la
  Galería se ve bloqueado, para que se sepa que existe.
- Hecho (G09, 22/12/2026): `miku_beat_cap2` se guarda con `calida` / `tibia` / `fria`.

### Beat 1 · Yotsuba · «La cuenta atrás»
- Escrito (G07: borrador corregido 15/12/2026, pulido 16/12/2026): ver
  03_cap2_beat_Yotsuba.rpy. Sala del departamento, último día de vacaciones; faltan
  30 días. Yotsuba escribe «30» en el calendario y hace la lista de regalos de las
  cuatro. Se llega desde la interc. 2 y se sale a la interc. 3.
- Integrado (C05, 22/12/2026). Música: `cotidiano`; en la Grieta solo el reloj, a volumen 1.0 desde AU02; su tema
  desde la Decisión hasta el fundido a negro (GUIA_AUDIO, tabla del Cap. 2).
- Marca al llegar (`yotsuba_marca_beat`: rama de su cita si ya pasó; si no, la del
  Cap. 1): cálida, le mira primero la muñeca; tibia, se le arrima en la mesa durante
  la clase; fría, «¡Gracias por la clase, tutor!». Sin marca si no la visitó nunca.
- Grieta: «Yo no voy en la lista. Yo voy en el calendario.» El primer cumpleaños
  sin su madre (el año de la mudanza) se les pasó a las cinco; ella lo salvó a
  última hora con cinco pudines y las demás creen que lo planeó. Desde entonces
  cuenta desde 30. De la madre, solo ese recuerdo, sin objetos.
- **Decisión** (`yotsuba_beat_cap2` = calida/tibia/fria, sin puntos; en pantalla: fría,
  cálida, tibia):
  - Cálida, «este año la cuenta la llevo yo»: le quita el rotulador y escribe un
    quinto renglón con su nombre, vacío, para que lo llenen sus hermanas (sin
    contarles lo de los pudines). Al día siguiente él escribe el 29.
  - Tibia, la cuenta entre los dos: un día cada uno («29: él» en la muñeca de ella);
    la lista sigue con cuatro renglones, en su bolsillo.
  - Fría, ayudarla con el plan: hacen el presupuesto; las cuentas salen exactas porque
    son cuatro. Al día siguiente el 29 ya está con su letra y ella sigue contando sola.
- Cálida: Ichika, desde el sofá, sabe lo de los pudines (esa noche le dejó la puerta
  sin llave); él le deja la lista. Al día siguiente, en el refrigerador, Nino escribe
  «Esto es cosa nuestra» junto al renglón. Se cobra en el cumpleaños (§9).
- Sin eco de la fría de otra hermana en este beat.
- Cierra con `tiempo_restante = "29 días"`: desde aquí el reloj del capítulo tiene voz.
- CG: `cg_yotsuba_calendario` (Llegada) y `cg_yotsuba_lista` (Grieta), individuales.
- Ecos: cobra el 13 (§6; con `dedos`, ella lo pilla contando). Siembra la decisión
  (cumpleaños), el llavero de Raiha (cálida: sigue sin saber qué quiere), la lista de
  regalos (víspera y mesa del cumpleaños) y «la ropa la elijo yo» de Nino (Cap. 3).
- Celos de Yotsuba en la interc. 2 (§7).

### Beat 2 · Ichika · «El horario de las cinco»
- Escrito (G08: borrador corregido 16/12/2026, pulido 18/12/2026; 2.001 palabras): ver
  03_cap2_beat_Ichika.rpy. Restaurante familiar de la estación, el sábado antes de la
  Golden Week; faltan 11 días. Las cinco y él; Ichika llega tarde del ensayo. Se llega
  desde la interc. 4 y se sale a la interc. 5.
- Integrado (C05, 22/12/2026). Música: `cotidiano`; `extraneza` con el horario (AU02); `descubrimiento` suave en la Grieta;
  su tema desde la Decisión hasta «11 días» (GUIA_AUDIO, tabla del Cap. 2).
- Abre con el número del día: si el beat de Yotsuba fue frío lo dice ella («¡Faltan
  11!»); si no, lo dice él.
- Hay que cuadrar la Golden Week: seis días, el club y el torneo de Yotsuba, la cocina
  de Nino el 4, una mañana de cocina sola para Miku, dos tardes de compras para Itsuki,
  una clase por tarde y nadie presente cuando compran su regalo. Él no lo cuadra en
  tres servilletas.
- Marca al llegar (`ichika_marca_beat = marca_beat("ichika")`, misma regla que Yotsuba):
  dónde se sienta.
  Cálida, a su lado sin preguntar; tibia, enfrente, y le roba una papa frita
  («Impuesto de llegada»); fría, una silla en la punta, junto al pasillo, sin quitarse
  el bolso; sin visita, el sitio libre de la ventana.
- Ichika lo resuelve de corrido en el reverso del mantel, con su propio bolígrafo y
  mirando a sus hermanas, no al papel. Lo tapa con un chiste que lleva la cuenta dentro:
  «Me lo aprendí como un guion», «Veinte minutos de tren: tres lecturas de cinco, y cinco
  de siesta». Yotsuba corrige una fecha (el torneo es el 2, no el 1) y ella lo recalcula
  en dos segundos: un guion no se recalcula.
- Grieta: él revisa el mantel como un examen y recorre la fila de Ichika tarde por tarde.
  Las seis están llenas, sin ninguna clase con él, y el 3 (festivo) pone «Ensayo (sola)».
  Sin ese cuadro todo cuadra igual: era su única tarde libre y la llenó a propósito. «Si
  estás ocupada todas las tardes, nadie se fija en ti.» Y al preguntarle si está cansada:
  «Dormí siete. Siete y media», el único número que corrige. No confiesa nada del pasado:
  la pilla una cuenta.
- **Decisión** (`ichika_beat_cap2` = calida/tibia/fria, sin puntos; en pantalla: tibia,
  fría, cálida):
  - Cálida, tachar ese ensayo y dejarle la tarde libre: el hueco existe y se ve; si
    preguntan, contesta él. En el cierre Nino ve el tachón, empiezan las preguntas y
    él dice que esa tarde es de Ichika. Ella se ríe sin ensayarlo, se guarda el mantel
    y, en la puerta, le pide que no cuente que no fue memoria («una tarde libre por
    Golden Week. Me sale a una al año»).
  - Tibia, hacer él una de sus tareas (decorar el 4): «tutor decorador». No toca el 3;
    antes del postre ella ya escribió «Ensayo» en el hueco del 4 que él le dejó.
  - Fría, su horario funciona: lo pasa a limpio en cinco servilletas, con su «Ensayo
    (sola)» copiado cinco veces. Ella se va antes del postre.
- Cierra con `tiempo_restante = "11 días"`.
- Fija datos que leen otras escenas: la tarde del 4, la cocina para Nino (línea ya
  escrita en «La receta» si el beat pasó); la mañana del 3, la cocina para Miku sin
  preguntarle (beat de Miku); «lo repartiste entero y no te dejaste nada» («La escena»,
  Mov. 2, si el beat pasó).
- CG: `cg_ichika_mantel` (Llegada, el cálculo) y `cg_ichika_cuadro` (Grieta, el dedo
  sobre el cuadro), individuales. Fondo nuevo `bg_restaurante_familiar`.
- Ecos: siembra la decisión, que se cobra en el cumpleaños (§9).
- **Celos (interc. 4, §7):** se activan si la cita del hub 2 (`hub_visitadas_cap2[1]`)
  fue cálida con otra hermana y `marca_beat("ichika")` no es `"fria"` (sin visita, `None`,
  también se activan). En el beat se cobran en la Grieta: Ichika no se dejó ninguna clase y
  le dio la suya a esa hermana. El nombre lo dice el narrador (`nombre_celos`), nunca ella,
  por el doblaje: «A ella le va a servir más que a mí. Yo me lo sé todo, ¿no?». G15 tiene que
  usar la misma condición llamando a `marca_beat("ichika")`: `ichika_marca_beat` todavía no
  está puesta en la interc. 4.

### Beat 3 · Miku · «El pastel»
- Escrito y pulido (G09, 23/12/2026; 1.918 palabras): ver 03_cap2_beat_Miku.rpy. Cocina del departamento, la mañana del 3 de mayo (festivo); faltan 2 días. Están solos hasta las 12:30: Nino, de compras; Yotsuba, entrenando; Ichika se lleva a Itsuki a desayunar y la cubre. Se llega desde la interc. 6 y se sale a la víspera.
- Es su arco del Cap. 2, «lo ofrece»: siempre explica cosas que hizo otra gente; el pastel es lo primero que da hecho por ella.
- Marca al llegar (miku_marca_beat = marca_beat("miku")): por qué lo eligió a él. Cálida, «Quería que fueras tú»; tibia, «Necesito una opinión»; fría, «Tú corriges. Corrige esto»; sin visita, «Eras el único libre».
- El pastel es una castella (portugueses, época de Takeda). Le dijo a Yotsuba que se encargaba ella y todas creen que va a comprarlo. Sale quemado, crudo y hundido (horno a 230 en vez de 160) y salado: Nino tiene dos frascos blancos sin etiqueta y Miku usó el que no era.
- Grieta: hay dos tenedores y el suyo sigue limpio. «Mientras no lo pruebe, todavía puede estar bueno.» No se deja fuera de nada: esa Grieta ya es la de Yotsuba e Ichika.
- Decisión (miku_beat_cap2 = calida/tibia/fria, sin puntos; en pantalla: cálida, tibia, fría):
  - Cálida, «Cortar otro trozo y ponérselo delante.»: lo prueba, dice ella misma que está malísimo, descubre la sal y se ríe. Hace otro; esta vez, «Primero yo». Está bueno y el primer trozo que da es para él. Gesto: le quita una miga y le deja harina en la cara.
  - Tibia, «Comerme mi trozo entero, sin dejar nada.»: ella cree que le gustó y tapa lo negro con azúcar. Sigue sin probarlo.
  - Fría, «Decirle qué falló y cómo se arregla.»: el segundo sale perfecto, pero ella no lo prueba. «Quedó mejor que el mío.»
- Nino, una sola línea, al volver: «Faltan once huevos. No quiero saber nada.» En la tibia son seis (no hay segundo pastel): dos tomas para el fandub. En la cálida y la fría ve también el pastel quemado en la basura.
- Cierre: el pastel reposa en el cuarto de Miku, entre los libros. «No se lo digas a nadie»; en la cálida añade que quiere decirlo ella. tiempo_restante = "2 días". Para G12: al pastel de la cálida le faltan dos trozos (el de Miku y el del MC); el de la fría llega entero (él solo probó un borde).
- CG: cg_miku_quemado (Llegada) y cg_miku_tenedor (Grieta), individuales. Fondo: bg_cocina, sin arte nuevo.
- Celos (interc. 6): ver §7.

---

## 5. Las cinco citas

### Marco común
- **Cómo llegan:** cada hermana tiene un pretexto propio que sirve en cualquier
  estado del Cap. 1.
  - En el mapa aparecen los cinco planes; aceptar uno es decirles que no a las otras
    cuatro.
  - **Texto de cada plan en el mapa (U04a, 16/12/2026)**, el mismo en los tres hubs, en
    el pie de su polaroid:
    - Ichika: «Esta tarde tengo un papel libre. Es tuyo.» · Salón de actos
    - Nino: «Hoy cocino yo. Tú cargas las bolsas.» · Calle comercial
    - Miku: «Me sobra una entrada.» · Museo de historia
    - Yotsuba: «¡Tengo dos entradas! ¿Vienes?» · Parque de diversiones
    - Itsuki: «Cuatro bocados. Te los debo.» · Calle de puestos
  - Nadie lo llama «cita» en voz alta, salvo Isanari o Raiha en broma.
- **Las no visitadas en el Cap. 1:** la cita abre cumpliendo la promesa del E6
  (`e6_promesas`) y sigue como cualquier otra. Si el jugador ya cumplió esa promesa
  el domingo (`e6_domingo == "promesa"` y `e6_domingo_hermana`), la cita abre con
  «Volviste».
- **Actitud de las hermanas:**
  - **Base común para todas:** Nino ya no lo odia, pero lo niega; Miku habla más;
    Ichika duerme menos en público; Yotsuba deja de verse inferior; Itsuki y él
    quieren disculparse, pero el orgullo los frena.
  - **Encima, marcas según la rama del Cap. 1:** el «…» de Miku solo desaparece si
    fue cálida; Yotsuba solo lo llama «tutor» en la fría (en la Llegada, la del Cap. 1; después,
    la de su cita del Cap. 2). En su beat depende de `yotsuba_marca_beat`, no de la opción elegida (RV1); etc.
- **El MC no se hace el ciego.** En la cálida nombra en un pensamiento lo que acaba de ver; en la tibia se da cuenta y admite que no tiró del hilo; en la fría también se da cuenta, lo archiva y sigue siendo útil. La fría es el MC del día 1 porque elige no mirar, no porque no vea.
- **Anatomía: las cinco citas tienen 6 movimientos.**
  1. Llegada (CG 1).
  2. La cita: solo pasarlo bien antes de la Grieta (CG 2).
  3. Grieta (CG 3).
  4. Decisión (`decision_peso`, 3 ramas): el CG del momento de decidir va antes del
     sprite y las tarjetas (CG 4).
  5. Lo que queda de la tarde, según la rama.
  6. Despedida (CG 5 solo en la cálida, con **el momento romántico**).
  - Cada CG dura al menos 10 líneas.
- **Menú de gesto:** cada cita lleva además un menú pequeño sin puntos
  (`gesto_cap2`), con eco en el cumpleaños (G12).
- **Ramas:** la cálida entiende lo que ella no dijo; la tibia es amable pero se queda
  en la superficie; la fría es el protagonista del día 1, nunca crueldad.
- **Regla de las opciones: ninguna se delata.**
  - Las tres opciones son formas de ayudarla. Lo que cambia es a quién ponen en el
    centro: la cálida, lo que ella necesita; la tibia, lo que parece amable; la fría,
    lo eficaz.
  - La cálida nunca suena pasiva ni la fría, cruel.
  - La cálida no va siempre en la misma posición del menú.

### Romance: una escalera de tres capítulos

| Capítulo | Romance en la cálida |
|---|---|
| Cap. 1 | Solo una reacción ambigua |
| **Cap. 2** | **Un gesto físico de ella, y él sabe lo que siente**, en un pensamiento. Nadie lo dice en voz alta |
| Cap. 3 | La declaración |

En la tibia y la fría no hay romance. A lo sumo, en la tibia hay un «casi» que se
corta.

### CG de las citas
- **4 CG fijos por cita**, todos en el tronco común: Llegada, situación, Grieta y el
  momento de la decisión.
- **1 CG más, el 5.º, solo en la cálida.** Es de tono romántico.
- Con 2 CG por beat y el CG individual del acuario (G01), al cerrar el Cap. 2 las
  cinco hermanas suman **14 CG** cada una en la Galería (antes 13), 15 si entra el individual del
  cumpleaños (A31, se decide en el PC2):
  | | Cap. 1 | Cap. 2 (citas y beats) | Acuario | Total |
  |---|---|---|---|---|
  | Ichika, Miku, Yotsuba | 6 | 7 | 1 | 14 |
  | Nino, Itsuki | 8 | 5 | 1 | 14 |
- **La apertura tiene 8 CG nuevos.**
  - **5 individuales**, `cg_<hermana>_acuario`, en la sección de cada hermana de la
    Galería. Cada una pasa de 13 a 14 CG. Con el collage del beat de casa (U08) y el CG
    individual del cumpleaños (provisional, §11) son 16 cuadros por hermana. Los collages de la víspera
    (U13) van en «Escenas animadas».
  - **3 en la sección «Capítulo 2»:** `cg_raiha_tanque`, `cg_yotsuba_raiha` y
    `cg_foto_acuario` (el protagonista en el centro, cortado del cuello para arriba).
- **La sección «Capítulo 2» tiene 27 sitios** (§11): 10 fijos y 17 por elegir, primero para el cumpleaños. Uno por uno, con su
  movimiento, en `LISTA_CG.md`. Se reutiliza `cg_cinco_aprobadas`.
- **Nunca seis personajes en un solo prompt de PixAI.**
- **Duración en pantalla:** los CG individuales de hermana duran 11-25 líneas; los
  demás, al menos 10.
- **Los del cumpleaños (Adrian, 30/12/2026)** se eligen con todo su guion pulido. Mínimo, unas 17 líneas desde G13 (02/01; antes, 11-13); el máximo
  no es fijo: depende del peso de la escena y de qué diálogos le sirven. Cada CG tiene que ser significativo:
  ninguno de relleno, ni líneas añadidas para alargarlo.
- **Interconexiones: CG opcionales.** Solo si el cumpleaños ya tiene los que necesita y sobran sitios de los 27, o si se
  le aglomeran. Provisionales: aún no están escritas (G14, G15).
- **Los CG del cumpleaños son de grupo.** Si alguno fuera por hermana, que sea
  exactamente uno para cada una.

### Ichika · «La escena» · salón de actos del colegio
- Escrita (G03, pulida el 07/12/2026) e integrada en el hub (C03a, 08/12): ver `03_cap2_Ichika.rpy`.
- **La obra:** "El faro de abril", obra original del club, firmada por un chico de tercero. Ichika hace a la que se va; el papel que cubre el MC es el que se queda cuidando el faro. La escena que ensayan son seis líneas y la última, "Por eso me puedo ir", es la de la obra y la del capítulo a la vez: ella puede irse porque él se queda.
- **Pretexto:** su compañero de escena faltó y necesita a alguien que le dé la réplica.
- **Llegada según el Cap. 1:**
  - Cálida: «Me debes una tarde sin libros».
  - Tibia: el dragón.
  - Fría: le devuelve contestada la pregunta del Cap. 1 ("te pregunté si venías a verme actuar o a regañarme. Ya sé la respuesta").
  - No visitada: él llega sin avisar, como prometió.
- **Comedia:** él actúa fatal.
- **Grieta:** en la línea romántica, que escribió otra persona, se le cae la
  exclamación y se queda en blanco. No sabe si lo que sintió es suyo o del guion.
- **Cálida:** no le sigue el chiste. Dice su línea mal, pero de verdad, y espera.
- **Tibia:** convierte la escena en comedia. Sale, pero la pregunta queda sin responder.
- **Fría:** «Es un guion. Dilo como está escrito».
- **Momento cálido (CG 5):** en el salón de actos ya vacío, ella vuelve a decir la
  línea, sin exclamación y mirándolo a él. «¿Esa era del guion?» «Adivina.»

### Nino · «La receta» · calle comercial de barrio
- Pulida (G05, 11/12/2026): ver `03_cap2_Nino.rpy`. Integrada en C04 (13/12).
- **Pretexto:** quiere cocinar para el cumpleaños el plato de la tarjeta de receta y
  necesita a alguien que cargue la compra y lo pruebe.
- **El plato:** hamburguesas caseras. La tarjeta es de su madre; se confirma solo en
  esta cita. La última línea («una cucharada de...») la tapa una mancha vieja con la
  huella de un dedo de niña. Lo que falta es miel.
- **Llegada:** según `nino_rama_cap1` y `nino_rama_beat`. Promesa del domingo:
  «Volviste». No visitada: la tiendita de importados («Esto no es un pasillo. Es un
  estante»). Beat cálido: le devuelve el táper y ella le devuelve «¿Y quién junta los
  tuyos?». Beat tibio: la taza.
- **Comedia:** la prueba del tomate, el regateo con el verdulero (estreno de
  `c2_radiante`) y él como mula de carga.
- **Menú de gesto:** `gesto_cap2["nino"]` = `bolsas` / `lista` / `dulce`.
- **Grieta:** nadie recuerda el ingrediente; quiere que el cumpleaños sepa igual que
  cuando lo cocinaba su madre.
- **Cálida:** «Buscarlo en el sabor». Lo encuentra por lo que recuerda, «la que me
  salga», y reescribe la receta con su letra: el plato pasa a ser suyo.
- **Tibia:** «Buscarlo en el mercado». Un vendedor da con la miel y la medida exacta;
  ella empieza a contar algo de su madre y lo corta con «Olvídalo».
- **Fría:** «Buscarlo en el súper». Un sobre de condimento; la tarjeta acaba en una
  bolsa de la compra.
- **Momento cálido (CG 5):** en la puerta de su edificio lo agarra de la camisa con una mano
  y le arregla el cuello («No vas a venir así al cumpleaños»), siembra su lado de la moda («Un día de
  estos te arreglo entero») y se le escapa un «Así te ves guapo». Antes decía su
  nombre; se cambió por el doblaje.
- No sale ninguna cocina en pantalla: el plato aparece en la mesa del cumpleaños. La
  excepción es su minijuego (M01a): intro en la calle de la cita y juego en `bg_cocina`.

### Miku · «La guía» · museo de historia, sala del Sengoku
- Escrita (G04, 08-09/12/2026): ver `03_cap2_Miku.rpy`.
- **Pretexto:** una exposición sobre Takeda, y le sobra una entrada.
- **Llegada:**
  - Cálida: la soda de matcha.
  - Tibia: «Todavía estoy pensando qué querías decir».
  - Fría: «Hoy no».
  - No visitada: él se sienta en la silla de enfrente, como prometió.
- **Grieta:** Miku le explica una pieza y se acerca un grupo de desconocidos a
  escuchar. Al ver sus caras, se congela.
- **Pensamiento previo:** «Se le cerró la voz. Y todos la están mirando».
- **Cálida:** «Bajarle la mano de los audífonos y hacerle una pregunta.» Le
  devuelve la palabra: ella le responde a él, ve que las caras son de curiosidad y
  sigue hablando al grupo.
- **Tibia:** «Inventar que se nos hace tarde y llevármela a otra sala.» La protege, pero
  ella se queda sin terminar.
- **Fría:** «Terminar yo la explicación. Me sé la fecha.» Resuelve el momento, pero
  le quita la voz.
- **Momento cálido (CG 5):** en un banco a la salida del museo, al atardecer, se pone sus
  audífonos y apoya la cabeza en el hombro de él; el auricular de su lado queda apretado contra su
  hombro y la música le llega bajito: la de una serie de samuráis. **Cambió en A08 (20/12):** antes
  le pasaba un auricular, y el modelo no sabe dibujarlo (l. 887-893).
- **Regla:** en su cita no hay cocina. La cita va de lo que ama, no de lo que hace.

### Yotsuba · «Un día sin cuenta» · parque de diversiones
- Escrita (G02, 03/12/2026; menú de gesto G02b el 07/12) e integrada en el hub (C03a, 08/12): ver `03_cap2_Yotsuba.rpy`.
- **Pretexto:** tiene dos entradas.
- **Llegada:**
  - Promesa cumplida el domingo: «¡Volviste!»; las dos vueltas ya están pagadas.
  - Cálida: el número en la muñeca. Saca el rotulador y lo vuelve a tapar: «Hoy no cuento nada».
  - Tibia: «¡1:14!»: lo cronometró desde que bajó del bus.
  - Fría: lo llama «tutor».
  - No visitada: «Me debes dos vueltas. ¡Hoy te las cobro!».
- **Comedia:** cuenta sin darse cuenta (escalones, la fila, la subida de la montaña rusa)
  y él lleva la cuenta de cuántas veces la pilla.
- **Grieta:** le llega un mensaje del club: alguien se lesionó, y ella se ofrece a
  cubrirla antes de terminar de leerlo.
- **Cálida:** «¿Y tú qué quieres hacer hoy?». Por primera vez le dice que no al club,
  y guarda y saca el celular sin decidirse. La opción es «Pedirle un minuto antes de que lo envíe.» (RV1)
- **Tibia:** «Decirle que vaya tranquila. La espero aquí.» Ella se va al club y él se
  queda con el algodón de azúcar.
- **Fría:** «Buscarle el bus más rápido para que llegue a tiempo.» Ella se va, lo llama
  «tutor» y vuelve a contar.
- **Momento cálido (CG 5):** en la rueda de la fortuna, al atardecer, le toma la muñeca y le dibuja
  un corazón recto con el rotulador. Es lo único que pide para ella.

### Itsuki · «La deuda» · calle de puestos de comida
- Borrador corregido (G06, 10/12/2026): ver `03_cap2_Itsuki.rpy`. Pulida el sáb 12 (2.498 palabras); integrada en C04 (13/12).
- **La libreta de deudas (nuevo en G06):** desde el E6 («Esta vez sí lo anoto») Itsuki
  lleva una libreta de bolsillo con lo que debe y lo que le deben; lo que se paga, se
  tacha. Abre la cita (CG 1) y la recorre entera: al llegar a la Grieta todo está
  tachado menos la disculpa.
- **Pretexto:** los cuatro bocados que le debe del almuerzo de Raiha. Esa deuda
  existe en todas las rutas.
- **Llegada:** según su rama del Cap. 1. Si no la visitó, él cumple la promesa de la
  comida para dos.
- **Comedia:** «Solo cuatro bocados» acaba siendo una ruta por todos los puestos. Aquí
  sale su lado glotón, con su registro formal intacto.
- **Grieta:** la deuda de comida queda saldada y se tacha; en la página solo queda
  la disculpa (CG 3). Si `e6_disculpa_pendiente` está activa: «Lo anoté». **Cambió en
  G06: la disculpa es «el último hilo».** Si ella la tacha, ya no le debe nada y no
  queda ninguna razón para verlo; por eso la deja pendiente a propósito. Ella lo
  empieza a decir y se corta; él lo entiende en un pensamiento. En el CG 3 sale ella detrás de la
  libreta abierta, no solo su mano.
- **Cálida:** «Decir lo de aquel día, sin adornos». Él se disculpa primero y ella
  responde con la suya, formal.
- **Tibia:** «Romper el hielo con una broma y el último pincho». Quedan «a mano» con
  la comida y la disculpa sigue pendiente.
- **Fría:** «Pagar la cuenta entera. Así quedamos a mano».
  Él le devuelve lo de los seis puestos; ella le devuelve el precio exacto de sus cuatro
  pinchos y escribe «saldado» sobre la página entera. Es un gesto generoso, pero
  de transacción: gana el orgullo de los dos.
- **Momento cálido (CG 5):** **cambió en G06 y en A10.** De noche, con los farolillos encendidos a los
  dos lados. La mesa queda entre los dos y de él solo se ve el brazo, por el borde derecho (ya no van
  «hombro con hombro»; en el texto son las rodillas las que se tocan). Ella, sonrojada, le da el último
  pincho sin apuntarlo: lo sostiene en una mano y tiene la otra sobre la de él, encima de la libreta:
  «Esto no lo apuntes» (antes de G06: el último bocado «con las orejas rojas»). Es lo primero que le da
  gratis.
- **Semillas del Mov. 2 (pulido G06):** en la libreta hay una línea vieja tachada,
  «Compañera de laboratorio: un libro de química» (se lo devolvió el último día del colegio
  anterior y no han vuelto a hablar), que sostiene la Grieta; e «Ichika no presta. Regala.
  Eso no se puede apuntar», que sostiene el «Esto no lo apuntes» del CG 5.
- **Lo que queda de la disculpa** (`itsuki_disculpa_cap2`, para el Cap. 3): cálida
  `saldada` (se dicen las dos y él tacha la línea), tibia `pendiente` (la línea sigue
  abierta), fría `tachada` (escribe «saldado» sobre la página entera, disculpa
  incluida, sin decirla).
- Ecos: 9, 10 y 12 (§6).

---

## 6. Ecos del Cap. 1

### Cómo llega el estado del Cap. 1 al Cap. 2

Hoy `cap1_continuara` termina con `renpy.full_restart()` (`16_creditos.rpy`,
`label cap1_continuara`), que borra todo el estado de la partida. Decisión:
- **Al final del Cap. 1 se guarda una copia** de las variables que se leen (ver §11)
  en `persistent.cap1_estado`.
- **El menú ofrece «Empezar el Capítulo 2»** a partir de esa copia.
- **`cap1_continuara` salta a `cap2_inicio`** en lugar de reiniciar. Así, quien tenga
  una partida guardada antes del final la carga, termina el Cap. 1 y entra al Cap. 2
  con su estado real.
- Quien lo terminó en la v1.1 sigue desde la tarjeta «Seguir al Capítulo 2» del menú: el estado se
  saca de `persistent.foto_hub3` y solo se le pregunta el domingo (CAP1 §9). **Hecho (19/12).**
- Quien no tenga nada rejuega el Cap. 1. El texto ya leído se puede saltar.
- No hay pantalla para elegir el resultado del Cap. 1.
- **Hay que probar** que las partidas de la v1.1 cargan bien con el código nuevo.

### Reglas
- Un eco es una línea o un gesto distinto, nunca un reproche.
- Ninguna rama fría del Cap. 1 se menciona más de una vez en todo el Cap. 2.
- Cada elección menor del Cap. 2 también deja su eco más adelante, en el Cap. 2 o en
  el Cap. 3.

### Decisiones de la apertura (G01, 01/12/2026)

- **Cobra** los ecos 1, 2, 8 y 11 (§8 describe cómo).
- **Siembra:**
  - el llavero del tiburón ballena (beat de Yotsuba y cumpleaños);
  - la foto del acuario (foto de Isanari según `clima_cap2`);
  - la obra de Ichika;
  - la disculpa pendiente entre Itsuki y él.
- **Menús de atuendo:** uno por hermana, sin puntos, con 4 líneas por opción.
  - Variable nueva `atuendo_cap2` (dict, `default {}`; valores `detalle` / `bonito` /
    `practico`).
  - El eco llega en el cumpleaños (G12). El de Nino siembra su lado de la moda para el
    Cap. 3.

### Nivel 1 · variables que ya existen

| # | Elección del Cap. 1 | Variable | Dónde se cobra |
|---|---|---|---|
| 1 | El domingo libre | `e6_domingo`, `e6_domingo_hermana` | Cómo llega a la apertura. Si cumplió la promesa a una hermana, su cita abre con «Volviste» |
| 2 | Las promesas del E6 | `e6_promesas` | Llegada de las citas de las no visitadas |
| 3 | Rama de cada evento | `<h>_rama_cap1`, `<h>_visitada_cap1` | Llegadas de las citas y marcas de actitud |
| 4 | La cocina de Nino | `nino_rama_beat` | Llegada de «La receta» |
| 5 | El mensaje del chat | `chat_opcion` | Chat del cumpleaños. Con `chat_opcion == 2` («Para eso me pagan»), Nino le pregunta «¿También te pagan por venir?» |
| 6 | El motivo del prólogo | `mc_motivo` | Víspera (por qué gasta su sueldo en regalos) y la pregunta de Maruo en el cumpleaños |
| 7 | La disculpa con Itsuki | `e6_disculpa_pendiente` | Grieta de «La deuda» |
| 8 | Cómo terminó el capítulo | `clima_cap1`, `e6_estado_entrada` | Primera reacción del grupo en la apertura |

### Nivel 2 · menús del Cap. 1 que hoy no guardan nada

A cada opción se le añade una línea `$ eco_… = "…"` en el Cap. 1. **No cambia
ningún texto, así que no afecta a la traducción.** Cada variable tiene
`default None`: en las partidas viejas el eco simplemente no aparece.

| # | Menú (archivo, label y primera opción) | Variable propuesta y valores | Dónde se cobra |
|---|---|---|---|
| 9 | «¿Por qué no me rindo?» (`01_prologo.rpy`, `label prologo`, opción «Porque me pagan.») | `eco_rendirse`: `pagan` / `problemas` / `silencio` | En «La deuda», Itsuki le devuelve su respuesta |
| 10 | La azotea con Itsuki (`01_prologo.rpy`, `label prologo`, opción «Sacar los apuntes. No le debo conversación.») | `eco_azotea`: `apuntes` / `explicar` | Cálida de «La deuda», sobre quién empezó a pedir perdón |
| 11 | «¿Cuánto les cuento?» (`02_cap1_apertura.rpy`, `label cap1_apertura`, opción «La verdad: se pusieron de acuerdo para fallar.») | `eco_cena`: `verdad` / `va_bien` / `otra` | Apertura: con `verdad`, Raiha suelta «¡Ustedes son las que fallaron a propósito!» |
| 12 | El almuerzo de Raiha (`02_cap1_conexiones.rpy`, `label cap1_interconexion_2`, opción «Lo que sea, menos curry.») | `eco_almuerzo`: `curry` / `cafe` / `nada` | En «La deuda», qué había en los cuatro bocados |
| 13 | Las cinco fechas (`02_cap1_conexiones.rpy`, `label cap1_interconexion_5`, opción «Leerlo dos veces, por si por arte de magia cambió algo.») | `eco_fechas`: `dos_veces` / `dedos` / `fingir` | Beat de Yotsuba: con `dedos`, ella lo pilla contando los días como ella |

---

## 7. Celos entre hermanas

- **Cómo:** cada celo es un eco de las citas del jugador. Va en la interconexión que
  lleva al beat de quien lo siente.

  | Interconexión | Quién reacciona | Cómo se le nota |
  |---|---|---|
  | Interc. 2 | Yotsuba | Ve una foto o un mensaje en el chat, se alegra demasiado rápido e infla un número |
  | Interc. 4 | Ichika | Hace un chiste sobre la cita de su hermana que llega un segundo tarde |
  | Interc. 6 | Miku | Se mueve primero: es lo que la lleva a hacer el pastel |

- **Cuándo se activa:** solo si la cita que acaba de terminar fue **cálida con otra
  hermana**, y si la que reacciona **no tiene la fría como su última rama**.
- **Límites:**
  - Nunca contra la hermana: los celos se vuelven hacia una misma.
  - Nadie dice «celos» ni «me gustas», y no se mencionan puntos.
  - Como mucho uno por interconexión. Nunca durante una cita, y en el cumpleaños
    como mucho una mirada.
  - **Nino e Itsuki no sienten celos en el Cap. 2**, aunque sí pueden provocarlos.
    Los de Nino y los celos con decisión quedan para el Cap. 3.
  - Regla de Yotsuba: nunca gana a costa de una hermana. Lo nota primero y no se lo
    calla.
- Cada hueco lleva unas 200 palabras, con una línea propia según la hermana de la
  cita.
- **Nota para G14/G15 (C03b, 09/12/2026):** si la cita que acaba de terminar es la de
  Miku y fue cálida, la interconexión abre en `bg_cuarto_mc`: esa noche Miku sube al
  chat del grupo la foto que él le sacó («Hoy fui guía. Once personas.») y las
  hermanas reaccionan. Esta foto activa los celos solo si la cita fue en el hub 1 o
  el 2 (Yotsuba o Ichika); en el hub 3 no, porque los celos de la interc. 6 son de la
  propia Miku.
- **Nota para G15 (G09, 22/12/2026):** los celos de la interc. 6 se activan si la cita del
  hub 3 (`hub_visitadas_cap2[2]`) fue cálida con otra hermana y `marca_beat("miku")` no es
  `"fria"`. Hay que usar la misma condición porque `miku_celos_beat` aún no está puesta en
  la interc. 6. En el beat se ven en la hora del mensaje: con celos, Miku escribe a las 11
  de la noche del día de esa cita; sin ellos, había escrito el sábado del restaurante. El
  pastel ya lo tenía pensado (pidió la cocina en el beat de Ichika): los celos no la hacen
  cocinar, la hacen escribir esa noche. No decir «anoche»: el 2 de mayo es el torneo de
  Yotsuba y dura todo el día.

---

## 8. Secundarios

Son color, no tramas (§7.5).

### Raiha
- **Apertura:** todas las variantes de `e6_domingo` acaban en el acuario.
  - `raiha`: era la salida prometida.
  - `dormir`: abre con el chat, a oscuras: escriben las cinco, él duerme y Raiha contesta
    desde su celular. Después lo despierta a mediodía y lo arrastra (idea de Adrian, 27/12).
  - `grupo`: las cinco proponen ir.
  - `promesa`: él cumple primero lo prometido, con Raiha de acompañante y en el
    fondo del Cap. 1, y después llegan al acuario.
- **El acuario siempre lo elige Raiha** (la excursión que no pagó); las cinco llegan
  por el chat del grupo.
- **Variante `promesa` (G01):** el instituto abre el domingo para clubes y Raiha
  espera fuera. La promesa es un gesto rápido: no se repite el evento del Cap. 1. La
  hermana sale con el uniforme y el sprite del Cap. 1 (Nino, solo voz en el centro
  comercial).
- **Allí conoce a las quintillizas, y Yotsuba es la primera en hacerse su amiga**
  (siembra del Cap. 1 y gancho de Yotsuba antes del hub 1, §7.2). Eco 11.
- **Víspera:** envuelve con él los cinco regalos, en papel de boda. Son un antifaz (Ichika), una
  piedra de afilar (Nino), una lupa (Miku), una caja de almuerzo (Itsuki) y un llavero propio
  del tiburón ballena (Yotsuba).
- **Cumpleaños:** Yotsuba la invita en persona: en la víspera pasa por casa de los
  Uesugi a llevarle la invitación.

### Estructura de la apertura (G01)

| Bloque | Qué pasa |
|---|---|
| A1 · El domingo | Las variantes de `e6_domingo` y la llegada al acuario |
| A2 · Yotsuba en la entrada | La primera hermana en hacerse amiga de Raiha |
| A3 · Las otras cuatro, una a una | Ichika en los delfines, Nino en las medusas, Miku en el celacanto, Itsuki en la cafetería de los atunes |
| A4 · El gran tanque | Reacción según `e6_estado_entrada` y eco 11 |
| A5 · Yotsuba y Raiha | **Gancho:** Yotsuba le regala el último llavero del tiburón ballena; Raiha se lo presta «hasta que sepa qué quiere ella» |
| A6 · La foto, la despedida y el cierre | La pregunta del capítulo, una sola vez, en el tren. Cierra la tarjeta «La lista de invitados» (27/12) |

### Isanari
- **Víspera:** prepara la cámara y le toma el pelo por sus «salidas». Esconde que mañana
  trabaja en la fiesta.
- **Cumpleaños:** Maruo lo contrata como fotógrafo. Se reencuentran dos excompañeros
  que no se ven desde hace años: el bromista y el formal («Por fin me pagas algo»).
- **La foto que cierra el capítulo es suya.** Cómo sale el protagonista en ella depende
  de `clima_cap2`; en la variante B del final malo, la foto es de las cinco con Raiha y él no está (§2).
- **Premio de 3 de 3 (§9):** restaura e imprime la foto vieja de la madre que le dio
  Maruo, y es quien lleva el peso de contarla.

### Maruo
- **Cumpleaños:** vuelve a casa. Es el escalón intermedio entre el pasillo del E6 y
  la graduación.
- **La única decisión con un secundario:** «¿Por qué vino usted?». Las opciones se
  tiñen de `mc_motivo` y la respuesta se guarda para el Cap. 3.
- En la variante B del final malo, su invitación formal es la que el protagonista
  rechaza (el clima `tutor` ya no existe, §2).
- **Escena de la madre (§9):** frío, pero con sentimiento, y con más de una línea. Su
  punto más cálido sigue siendo la graduación.

---

## 9. El cumpleaños (cierre)

**Orden:**
1. Llegada (según el clima).
2. La merienda, el álbum de los cumpleaños, el pastel de Miku, los regalos y los 18 (G11). El plato
   de Nino llega en la cocina, con su minijuego (G12). Llegan a las 3; G11 acaba casi a las 4. El horario de Ichika va de 4:00 a 6:00, en medias horas; Nino sale a
   comprar a las 6:30 y cocina a las 7, y se come según van saliendo, cerca de las 8. Ninguna de
   estas horas de la noche se nombra en pantalla.
3. Los momentos de cada hermana, con los minijuegos.
4. Maruo e Isanari.
5. **Solo con 3 de 3 beats cálidos:** la escena de la madre (ver abajo).
6. La pregunta de Maruo.
7. La foto (según el clima).
8. El chat del grupo.
9. Barra con leyenda.
10. Créditos, «Continuará» y `cap3_inicio`.

**Los 18:** hecho en G11, Mov. 7. G12 y G13 no repiten la edad.

### El pelo de Nino (decidido el 27/12/2026)

- **Origen:** jugadores preguntaron por qué lo lleva corto desde el inicio.
- **Motivo:** de niñas, las cinco lo llevaban largo, como su madre (se ve en `cg_madre_foto`). Cada
  una se lo fue cambiando; Itsuki lo conserva largo. Nino fue la última: se lo cortó justo antes de
  empezar en este instituto, antes de conocer al protagonista. Creyó que así dolería menos acordarse
  de ella, y no fue así. Conserva los lazos de entonces. No se copia el motivo del anime.
- **Ya puesto (27/12):** en su cita, el verdulero nota el pelo corto (`cap2_nino_m2`, sobre
  `cg_nino_regateo`; lo ven las tres ramas).
- **G11, la mesa.** Lo ven todos, con humor. Texto aprobado:

  ```renpy
  yotsuba "¡El álbum de los cumpleaños! ¡Esta es del año pasado!"
  mc "¿Y esta quién es? La del pelo hasta la cintura."
  narrador "Cuatro cabezas giraron hacia la misma."
  nino "...Soy yo."
  mc "¿Te lo cortaste?"
  nino "No. Se me encogió."
  ichika "Salió así del baño y nadie se atrevió a decir nada en toda la cena."
  itsuki "Yo dije que te quedaba bien."
  nino "Mentira. Dijiste: «Por fin vas a tardar menos en el baño»."
  ```

  Hecho (G11, Mov. 3), con variante si se jugó su cita. El texto definitivo es el del .rpy. El álbum
  ya no es solo texto: es la animación U21, con cinco fotos (A32) y un hueco vacío que se llena en G13 (Mov. 19) con la foto de hoy.

- **Cuidado en G11:** si se jugó la cita de Nino, él ya oyó al verdulero. Las preguntas de él
  necesitan una variante en la que ya lo sabe.
- **G12, la cocina.** Solo en la cálida. Texto aprobado:

  ```renpy
  nino "De niñas, las cinco llevábamos el pelo largo, igual que mi madre."
  nino "Mis hermanas se lo fueron cambiando. Yo no quise. Sentía que era algo suyo."
  mc "¿Y por qué te lo cortaste?"
  nino "Porque me miraba al espejo y me acordaba de ella. Pensé que así dolería menos."
  mc "¿Y dolió menos?"
  nino "...No."
  narrador "Se tocó uno de los lazos."
  nino "Estos los usaba cuando lo tenía largo. No fui capaz de guardarlos."
  ```

  Hecho (G12, Mov. 11). El texto definitivo es el del .rpy.

### La madre (premio de 3 de 3, decidido el 21/12/2026)

- **Origen:** jugadores del Cap. 1 preguntaron por qué no se ve a la madre ni hay
  nada de su historia.
- **Qué cuenta:** su forma de celebrar el 5 de mayo, que explica por qué cada una hace
  lo que hace en el Cap. 2: Yotsuba cuenta, Nino cocina, Miku hornea, Ichika da su
  tiempo e Itsuki lleva las cuentas. Es una historia propia del juego, sin copiar el
  anime ni contradecirlo.
- **Quién la cuenta:** Isanari lleva el peso. Maruo es frío, pero con sentimiento, y
  dice más de una línea.
- **La foto:** es de Maruo, que se la dio a Isanari para restaurarla e imprimirla de
  regalo. El peso emocional cae también en las hermanas, al reconocerla y recordar
  ese día.
- **Cuándo:** tras el reencuentro de Maruo e Isanari y antes de la foto nueva, que
  cierra el círculo.
- **No repetir:** ni los pudines (beat de Yotsuba) ni la receta (cita de Nino). El
  pastel de Miku no es receta de la madre.
- **CG `cg_madre_foto`: hecho (A25, 24/12/2026).** Rena con las cinco de niñas, todavía idénticas. Prompts en
  FICHAS §2bis. Va en la sección «Capítulo 2» de la Galería, con el hueco visible y bloqueado (U14).
  - **Lo que se ve (G13 escribe mirando esto):**
    - **El sitio:** la sala de tatami de un departamento viejo y humilde, de día. Paneles correderos lisos al fondo,
      la pared desconchada bajo la ventana, unos libros viejos y una tabla apoyada a la derecha.
    - **La fecha:** una carpa de tela (koinobori) cuelga junto a la ventana, a la izquierda; fuera, hojas verdes de
      primavera. Es lo único que dice que es 5 de mayo: no hay ningún texto.
    - **Las cinco:** en fila, arrodilladas en el tatami, con las manos sobre el regazo. Mismo pelo rosa muy largo,
      con raya al medio y la frente descubierta; mismo vestido blanco con lazo lila en la cintura.
    - **Sus caras, de izquierda a derecha:** la primera ríe a carcajadas con los ojos cerrados; la segunda, igual; la
      del centro sonríe con la boca cerrada, muy recta; la cuarta sonríe con la cabeza ladeada; la quinta enseña
      los dientes y se inclina hacia las demás.
    - **Rena:** detrás, en el centro, más alta que ellas. Pelo rojo oscuro, largo y ondulado, con el flequillo de
      lado casi sobre un ojo; camisa blanca abotonada hasta el cuello y pendientes de perla. Mira a la cámara con
      una sonrisa mínima, con la boca cerrada: es la única que casi no sonríe.
  - **Lo que no se ve, y no se debe escribir como si se viera:** comida, pastel, regalos, mesa, las manos de Rena, un
    abrazo, ni quién toma la foto. Tampoco se distingue quién es quién entre las cinco.
  - **En la escena (G13, Mov. 17):** la sonrisa de Rena no se está apagando, está
    empezando. No sabía sonreír cuando se lo pedían, las cinco intentaban hacerla reír y la cámara disparó medio
    segundo antes. Isanari, que es fotógrafo y fue su alumno, es quien lo ve.
  - **Contexto de Adrian para G13:** la madre se llama Rena Nakano. Maruo fue su alumno, después su médico, y se
    casaron antes de que ella muriera para que él se quedara con las niñas. Por eso la foto la guarda él.
- **Palabras:** ~1.000 (entre 800 y 1.200).

**`cg_tres_foto` [NUEVO] (24/12/2026):** foto vieja de Maruo e Isanari de estudiantes, con su
profesora (la madre) en medio. Isanari la saca en el reencuentro en **todas** las rutas. El texto
dice «nuestra profesora», para que no parezca la esposa de Isanari, y no revela que es la madre:
eso lo descubre quien logra 3 de 3. La escena tiene que funcionar también sin el CG (A20; si no
sale en 3 tandas, v1.3).

**Siembras de la víspera que cobra el cumpleaños (G10):**

| Siembra | Valores | Qué se cobra |
|---|---|---|
| Los cinco regalos en papel de boda (`escondite_cap2`) | refrigerador / mesa / cojines / nada | Las cajas iguales y la de Yotsuba, dañada según el escondite |
| La comida para Itsuki | — | Raiha la lleva en su propia caja; Itsuki se la come ahí y repite en la suya |
| La campanita (trozo del papel) | marca cálida de Yotsuba | Se la guardó en el bolsillo |
| El llavero prestado de Raiha | — | Con el suyo propio, él ya puede devolverlo |
| El trabajo de Isanari | — | Aparece de fotógrafo en la fiesta |
| Lo que Isanari tapa con el trapo | 3 de 3 | La foto vieja de la madre, restaurada |
| El cumpleaños de él ya pasó (lo deja caer Raiha) | — | Las cinco se enteran |
| La camisa con el cuello mal doblado | cálida de Nino | Ella se lo vuelve a arreglar |

**Cobradas en G11:** los cinco regalos y el daño según `escondite_cap2`, la comida de Itsuki, la
campanita, el llavero de Raiha, el cumpleaños de él y el cuello de la camisa. En la tibia de su
beat, Miku ya confesó que el pastel lo hizo ella; nadie le dijo lo malo que estaba.

Del beat frío de Ichika, G11 ya enseña que no se sienta ni come.

**Cobrado en G12 (29/12):** el quinto renglón de la lista, los gestos de las citas, la ropa (`atuendo_cap2`), el
motivo del pelo de Nino, «la primera es tuya», el beat de Ichika y el «te la debo» de Yotsuba. Punto
de partida: cada hermana le debe a él un regalo «antes de que se acabe el día».

**Decidido el 29/12/2026.** Orden: Ichika, Miku, Yotsuba, Nino, Itsuki. Nino e Itsuki solo
salen a la calle con cita cálida. Regalos: Ichika, media hora sin hacer nada; Miku, una
castella para él; Yotsuba, un renglón con su nombre en la lista; Nino, la primera hamburguesa
o una con huevo frito; Itsuki, comida sin apuntarla. Cada una rompe la regla de «no ayudar» con
su excusa y Raiha hace de árbitro, con el silbato que le da Yotsuba en G11 (Mov. 7).
**G12, movimiento a movimiento (`03_cap2_cumpleanos.rpy`):**

| Mov. | Label | Qué pasa | Excusa para saltarse la regla |
|---|---|---|---|
| 8 | `cap2_cumple_g12` | Cinco horarios que chocan y media hora sin hacer nada (Ichika). El final cambia con su beat | «Esto no es ayudar. Es un ensayo.» |
| 9 | `cap2_cumple_m9` | «Las piezas no se tiran» y una castella para él (Miku). En la tibia de su beat se entera de lo de la sal | Las 57 leyes de Takeda no prohíben mirar castellas |
| 10 | `cap2_cumple_m10` | El juego de las cinco y el renglón (Yotsuba). En la cálida de su beat, sus hermanas contarán los 30 días el año que viene | No se le ocurre ninguna: Raiha le sopla «Es un juego» |
| 11 | `cap2_cumple_m11` | La primera hamburguesa, o una con huevo frito (Nino). En la cálida, el pelo | «Las bolsas se sostienen solas. Él solo pasa por debajo.» |
| 12 | `cap2_cumple_m12` | «Esto es una emergencia» (Itsuki). En la cálida, los puestos y su caja de almuerzo; en lo demás, la cocina a oscuras. En todas las ramas, asamblea de emergencia; en la cálida, vuelven despacio con la bolsa entre los dos | Se la aprueba la árbitra dormida; en lo demás, «Él comió. Yo miré.» |
| 13 | `cap2_cumple_m13` | El sexto regalo, de las cinco juntas. Con el beat frío de Ichika, sus hermanas la sientan lo que dura el pudín; en la foto de G13 vuelve a estar de pie | — |

**Mov. 13, según los beats cálidos (`mj_beats_calidos()`):**
- **2 o 3, CG 46 (`cg_cumple_pudin`):** las cinco corren a la tienda y le tienden un pudín con cucharita de
  plástico. Ichika suelta que aquel fue su mejor cumpleaños en esa casa. Sin velas y sin contar entera la
  historia de los pudines. Que Ichika también lo sabía sigue sin revelarse. Él se guarda la cucharita.
- **0 o 1:** lo envuelven con el papel de «¡Vivan los novios!» y le escriben encima. El letrero de Nino,
  «No se admiten devoluciones», lo firman las cinco. Él se guarda el papel.

**G13, movimiento a movimiento (borrador del 02/01/2027, sin pulir):**

| Mov. | Label | Qué pasa |
|---|---|---|
| 14 | `cap2_cumple_g13` | El fotógrafo: es Isanari. Las nombra sin que nadie se las presente, porque en su casa se habla de ellas en cada cena. Lo contrató Maruo |
| 15 | `cap2_cumple_m15` | Papá vuelve a casa: Maruo no fue a la guardia que pide cada 5 de mayo. El octavo plato es la hamburguesa que Nino le guarda todos los años. El reencuentro y la foto vieja con «nuestra profesora» |
| 16 | `cap2_cumple_m16` | La otra mitad: los cinco regalos de Maruo completan los cinco de él, sin haberse puesto de acuerdo. El abrazo de las cinco |
| 17 | `cap2_cumple_m17` | La foto de Rena. **Solo con los tres beats cálidos** |
| 18 | `cap2_cumple_m18` | La pregunta de Maruo: «¿Por qué viniste?». Cobra `mc_motivo` y guarda `maruo_respuesta_cap2` |
| 19 | `cap2_cumple_m19` | La foto de hoy, en dos climas, organizada según el beat de Yotsuba. Maruo sostiene la lámpara y pega la foto en el álbum |
| 20 | `cap2_cumple_m20` | El local cerrado: el recuerdo de los Uesugi. En todas las rutas |
| 21 | `cap2_cumple_m21` | El nombre del grupo: el cajón, el chat de medianoche, su respuesta (`chat_cumple_respuesta`) y la página del 15 de abril |

**Hechos que fija G13 y no se contradicen:**
- **La pregunta del capítulo** se contesta sin explicarla: el grupo pasa de «¡Equipo Quintillizas + Tutor!» a «¡Equipo Quintillizas + [nombre]!», igual en los dos climas.
- **Maruo:** pedía la guardia todos los 5 de mayo y solo escribía «Felicidades». Estuvo ocho minutos en el pasillo sin atreverse a entrar. Esa noche duerme en casa. Lleva en el bolsillo de dentro la foto vieja y la del abrazo. Invita a cenar el 5 de mayo siguiente, a las 7: el contrato acaba en marzo.
- **Maruo e Isanari** se tratan por el nombre después del saludo. Isanari le debía 12 almuerzos; quedan 11.
- **Rena:** la foto la tomó Maruo con la cámara de Isanari, medio segundo antes de que ella se riera. Ese mes nació Raiha.
- **Los Uesugi:** la madre tenía una risa que se oía desde la calle. Hacía cada noche un plato de más para quien no podía pagar; él, de niño, llevaba las cuentas y lo descubrió. Casi la mitad de la deuda son esos platos. La libreta está en un cajón de Isanari, que llevó el local solo un año y lo cerró al encontrar a su hijo dándole la cena a Raiha a las 12.
- **El contrato:** en el hueco del 5 de mayo él escribió «De 3 a 11», sin tarifa. Encima guarda la cucharita (2 o 3 beats cálidos) o el papel firmado (0 o 1).
- **Nadie lo llama «tutor»** después del nombre nuevo; Yotsuba ya lo había tachado en el Mov. 10. En G13 la palabra solo
  sale en la broma de las presentaciones con Isanari (Mov. 14) y en el chat, cuando él pide que lo dejen así (Mov. 21).

**Ecos de los beats que cobra el cumpleaños (G12).** Lo que dicen los .rpy de G07 y G08;
cobrado en G12 (29/12), salvo el plato de Ichika en la foto, que es de G13 (Mov. 19):

| Siembra | Valores | Dónde se cobra |
|---|---|---|
| `yotsuba_beat_cap2` | calida / tibia / fria | Cumpleaños, sin detallar en el .rpy. Cálida: el quinto renglón de la lista, con el «Esto es cosa nuestra» de Nino |
| La lista de regalos (beat de Yotsuba) | — | Víspera y la mesa del cumpleaños (los regalos) |
| El llavero de Raiha (cálida de Yotsuba: sigue sin saber qué quiere) | — | Cumpleaños (siembra de la apertura, §6) |
| `ichika_beat_cap2` | calida | Momento de Ichika: se duerme en el sofá a media fiesta y sus hermanas la tapan |
| | tibia | Tiene libre lo que él le cubrió y lo llena con otra cosa |
| | fria | Pasa la fiesta de pie, repartiendo, y sale en la foto con un plato |
| `miku_beat_cap2` | calida | El segundo pastel, torcido y bueno; ella dice que lo hizo |
| | tibia | El primero, quemado, crudo y salado bajo el azúcar; en G11 nadie se lo cuenta y en G12 se entera |
| | fria | Perfecto, parece comprado y ella no los corrige |

**Minijuegos: cinco, uno por hermana, con la misma fórmula que el E6.**
- Cada hermana tiene su momento en la fiesta. **Su minijuego solo se activa si su
  cita del Cap. 2 fue cálida**, así que cada partida tiene como mucho tres.
- No dan puntos. Se pueden saltar y se repiten en Extras.
- La dificultad viene de pensar, no de hacer cuentas.
- La mecánica de cada uno queda abierta. Esta es la propuesta de partida para la
  sesión de minijuegos:

  | Hermana | Minijuego (propuesta) | Verbo | Cap. 1, para no repetir |
  |---|---|---|---|
  | Ichika | El horario de la fiesta (actividades por media hora y lugar, sin que nadie esté en dos sitios) | Lógica | La máscara se cansa |
  | Nino | Los pasos de la receta (ordenar con varios fuegos a la vez) | Secuencia | Compras para seis |
  | Miku | ¿Qué le pasó al pastel? (deducir qué falló por las señales) | Deducción | El compás |
  | Yotsuba | El juego de las cinco (reconocer a cada hermana por un detalle) | Observación | Relevo de las cinco |
  | Itsuki | La ruta de los puestos (recordar la cita para armar el menú) | Memoria | Cadena de conversiones |

- **Yotsuba, mecánica de partida (M03a, 15/12/2026):** `y3` en `10_mj_yotsuba_cap2.rpy`.
  Fotos de cerca (detalles de la ropa de calle y objetos de las citas visitadas) y se
  toca de quién es, sin reloj; la última es el corazón de la rueda. Difícil: blanco y
  negro y Raiha de señuelo (el llavero lo lleva Yotsuba). Resultado en
  `cumple_mj["yotsuba"]`. Se pule en M03b con el diseño de M01a.
- **Diseño de M01a (17/12/2026):** fichas en `docs/MINIJUEGOS/MJ_YOTSUBA_CAP2.md` (Y3, tal
  como está construido), `MJ_NINO_CAP2.md` (N2 · «Los pasos de la receta»: la receta que
  reescribió en la cálida, por turnos con dos fuegos; intro en la calle y juego en `bg_cocina`) y `MJ_ITSUKI_CAP2.md`
  (It2 · «La ruta de los puestos»: repasa la ruta, cierra la libreta y se arma el encargo de
  memoria; terminado en M04b, 23/12/2026: `it2` en `10_mj_itsuki_cap2.rpy`). Los tres sin reloj. Nino e Itsuki acaban con una elección sin respuesta mala
  (`datos["ultima"]`, `datos["libreta"]`) que cobra G12.
- **Diseño de M01b (23/12/2026):** fichas `MJ_ICHIKA_CAP2.md` (I2 · «El horario de la fiesta»: rejilla
  de medias horas × sala y cocina; nadie en dos sitios a la vez; en difícil, una hermana cambia su hora; terminado en M06b, 30/12/2026: `i2` en `10_mj_ichika_cap2.rpy`) y
  `MJ_MIKU_CAP2.md` (M4 · «¿Qué le pasó al pastel?»: cada error deja sus señales y se buscan los
  culpables; en difícil, una castella sale tapada con azúcar; programado en M07a, 25/12/2026: `m4` en
  `10_mj_miku_cap2.rpy`). Sin reloj. Acaban con una elección sin
  respuesta mala (`datos["hueco"]`, `datos["cartel"]`) que cobra G12. Todos los niveles, comprobados:
  una sola solución.
- **Fondo de los minijuegos del cumpleaños (23/12/2026): el de la cita de cada una.** Yotsuba, el
  parque al atardecer; Ichika, el salón de actos con solo el foco; Miku, el museo; Itsuki, la calle de
  puestos de noche. Nino es la excepción: G12 empieza en la calle comercial y pasa al minijuego
  sin cortar antes: la intro va sobre la calle y al empezar funde a `bg_cocina` (25/12).
- El pastel de Miku llega a la mesa según la decisión de su beat. Su minijuego **no arregla ese
  pastel** (en la cálida y la fría está bien): son castellas nuevas, en moldes pequeños.
- El pastel de bodas del Cap. 3 sería de **construcción** (montar y decorar), un
  verbo distinto de la deducción del Cap. 2.
- **Regla de dificultad base del Cap. 2 (M01a, 17/12/2026: regla A «Cómo las cuidaste»).**
  En el Cap. 1 dependía del beat de Nino; en el Cap. 2 cuentan los tres beats.
  - **Base:** beats cálidos del Cap. 2 (`yotsuba_beat_cap2`, `ichika_beat_cap2`,
    `miku_beat_cap2`). 2 o 3 → media; 0 o 1 → difícil. Igual para los cinco minijuegos.
    Asistida nunca es base. Hecho (G09): `miku_beat_cap2` usa los mismos valores.
  - **Tras un fallo:** de la base hacia asistida (2 fallos, medio camino; 4, asistida; 6,
    «Que lo haga ella»). En el Cap. 1 iba un solo escalón y desde difícil no se llegaba a
    asistida; el Cap. 1 no cambia.
  - **Extras:** pestaña «Capítulo 2» en Minijuegos con el selector siempre visible (empieza en media).
  - Se aplica desde M03b (Yotsuba) y M04a (Itsuki) y M07a (Miku); M05a (Nino) y M06a (Ichika) nacen así.
- **Texto de minijuego de G12, escrito el 29/12** (detalle en la §12 de cada ficha): la entrada y
  la salida de cada uno según `cumple_mj[h]` (ganado, con errores, saltado); Yotsuba, el
  llavero si se tocó a Raiha; Nino, quién se come la última y «la primera hamburguesa es
  tuya»; Itsuki, la «segunda ronda» que la lleva a los puestos (propuesta), la línea de
  `libreta` y **tres líneas de fallo nuevas** (las de `MJ_FALLOS` son del examen;
  están en `MJ_FALLOS_CAP2["itsuki"]`); Ichika, la línea de `hueco`
  según su beat y **tres líneas de fallo nuevas** (`MJ_FALLOS_CAP2["ichika"]`); Miku, por qué hace otra
  castella según su beat, la línea de `cartel` y, en la tibia, que aquí se entera de lo de la sal.

---

## 10. Producción

### Vestuario
- **Un atuendo de calle por hermana para todo el capítulo.** Es la regla de «un solo
  atuendo», ahora aplicada por capítulo. GUIA_ARTE §2 tendrá que recoger el atuendo
  del Cap. 2.
- **Set de sprites de calle por hermana:** `neutral`, `sonriendo`, `sonrojada`, una
  expresión propia y `radiante`.
  - Siempre existe una cara en reposo (`neutral`, GUIA_ARTE §3). La `neutral` de
    Miku tiene que verse tranquila, no apagada.
  - `radiante` es también el sprite del 60 % de la barra.
- **Regla de estreno:** en el Cap. 2, cada hermana estrena la ropa de calle en su CG
  del acuario; su sprite de calle sale después. Vale también para la interfaz: por eso la
  tarjeta del capítulo y el menú del álbum esperan al final de la apertura (27/12).
- **`c2_radiante`** se estrena en la cita de cada hermana, en un momento que ven las tres
  ramas, y se repite una vez solo en la cálida. No sale en la apertura. Excepción: Yotsuba ya lo usa en su beat, que puede ir antes que su
  cita, y en el cumpleaños lo llevan varias en todas las rutas.
- **Atuendos decididos (A00, 02/12/2026):**

  | Hermana | Atuendo | Rasgo fijo | Expresión propia |
  |---|---|---|---|
  | Ichika | «El suéter, ahora puesto»: suéter amarillo pastel caído de un hombro, tirante rosa, vaquero blanco | Pelo corto sin lazos | `c2_guino` |
  | Nino | «Pichi y torera»: blusa con lazo lila, pichi lila, torera ciruela abierta | Pelo corto y lazos del Cap. 1 | `c2_arreglandose` |
  | Miku | «Cuello alto y rebeca»: jersey gris perla de cuello alto, rebeca celeste corta a la cintura, falda azul marino por encima de la rodilla, medias oscuras | Audífonos al cuello; los dos ojos a la vista | `c2_escondida` |
  | Yotsuba | «Overol verde»: overol corto verde, camiseta blanca remangada | Lazo verde | `c2_saludando` |
  | Itsuki | «Cerezas»: blusa crema de volante, falda roja hasta el tobillo con cerezas, fajín rojo oscuro | Horquillas de estrella y ahoge | `c2_orgullosa` |

  Descripción completa en GUIA_ARTE §2; prompts en `FICHAS_VESTUARIO_CAP2.md`. **Los 25 sprites de calle
  están cerrados (13/12/2026)**; revisión en fila del set completo hecha.
- **Sprites de calle: sin LoRA de serie**, solo el de personaje a 0.8 (GUIA_ARTE §1),
  igual que los sprites del Cap. 1, del menú y del hub.
- **Lo que el guion ya da por hecho** (no cambiar el atuendo sin revisar estas líneas):
  Yotsuba no lleva tacón y la ropa se la eligió Ichika; Ichika la eligió ella («Parece
  tuya»); Nino lleva algo que abriga; Miku tiene manga larga, cuello alto que se sube y
  una prenda que se cierra; Itsuki va «normal» y lleva sus horquillas.

### Música
- **Una pista nueva por cita y otra para el cumpleaños.**
- En cada cita: la pista nueva suena de la Llegada a la Grieta. En la Grieta se corta: de 2 a
  6 líneas de silencio y `tregua` a media voz, solo hasta el CG 4 (AU02, 30/12);
  el tema de la hermana entra con el CG 4. En la cálida sigue en el Mov. 5 y el momento
  cálido; en la tibia y la fría se corta al empezar el Mov. 5 (la tibia lo retoma cuando
  ella vuelve; la fría sigue con `derrota`).
  `descubrimiento` no suena en las citas del Cap. 2.
- En los tres beats, el tema de la hermana entra en la Decisión.
- Cada pista nueva va en `16_creditos.rpy` y en `CREDITOS.md`.
- **AU01 (19/12/2026):** la pista del acuario es la 7.ª (`audio.acuario`, Aqua Blue) y el
  cumpleaños tiene la suya (`audio.cumpleanos`). Desde AU02 (30/12), `acuario` suena dentro
  del acuario y cede el sitio al tema de cada hermana cuando aparece; fuera, solo en la víspera,
  como guiño al leer la entrada. Fuentes y bucles: GUIA_AUDIO §3.

### Interfaz y estilo: «Álbum de primavera»
- **Se mantiene la identidad transversal** (GUIA_UI §1): los cinco motivos, el color
  de cada hermana y la sakura de cinco pétalos.
- **Cambia el «vestido».** El Cap. 1 usaba un lenguaje duro y rápido, a lo
  Danganronpa (cintas en paralelogramo, bordes inclinados, cortes secos). El Cap. 2 se
  piensa como el álbum que se completa con la foto de Isanari en el cumpleaños.

| Elemento | Cap. 2 |
|---|---|
| Menú principal | «El álbum abierto»: **hecho (U05)**, propio del capítulo y sin nada del menú del Cap. 1 (GUIA_UI §4). Sustituye al del Cap. 1 **al terminar la apertura** (27/12), porque enseña la ropa de calle; hasta entonces, el del Cap. 1 lleva la cinta «Capítulo 2» si existe `persistent.cap1_estado` y `CAP2_DISPONIBLE` es True (`ui_estilo` no sirve aquí porque viaja dentro de cada partida y el menú no tiene partida). «Capítulo 1» rejuega desde el principio; terminarlo otra vez sustituye el estado con el que empieza el Cap. 2. Faltan los sprites y el fondo definitivos (A23) |
| Logo del menú | **Hecho (U05)**, solo en el menú del Cap. 2: misma composición con los sprites de calle `c2_`, cantoneras y washi (`generar_logo.py cap2`). El del Cap. 1 se queda en su menú |
| Tema del menú | **Hecho (AU01, 19/12):** cover de piano de «Day 1» (Red Velvet, canal Marco D. Piano Tutorial), con permiso de su autor. `menu_elegir_musica` (`config.start_callbacks`) lo elige antes de que suene el menú (GUIA_RENPY §3). El cover de «Hatsukoi» (canal ESUG) se reserva para el Cap. 3 |
| Tarjeta de capítulo | `cortinilla_cap2_inicio`: «La lista de invitados», cinta «Primavera». **Hecha (U05)**; sale al final de la apertura (27/12) (GUIA_UI §4) |
| Mapa del hub | Plano de la ciudad en un corcho, con la polaroid de cada plan. Ninguna hermana conserva el sprite del Cap. 1: **hecho (U04a)**, «Flor de rutas» (GUIA_UI §4), con las cinco fotos de PixAI (A21) |
| Cortinillas entre bloques | Obturador de cámara o paso de página: **hechas (U02)**, `with obturador` y `with pagina` (GUIA_UI §4) |
| Otras tarjetas (como las del Cap. 1) | Encuentro con cada hermana, «5 de mayo» (la del inicio, cuya cinta cambia: abre el cumpleaños), «Cinco deseos» (al sentarse a la mesa), fin del capítulo y final malo: **hechas (U15)** (GUIA_UI §4). Encuentro ya sale en `cap2_hub`, y «5 de mayo» y «Cinco deseos», en el cumpleaños (C07a); fin, en `cap2_barra` (C07); final malo se engancha en C10 |
| Caja «DECISIÓN» de las decisiones con peso | La misma caja con el «vestido» del álbum (papel teñido de su color, washi en dos esquinas), como las polaroids: **hecha (U03)**. Las cajas de diálogo se quedan como en el Cap. 1 |
| «Hora de decidir» | Un visor que enfoca: **hecho (U03)**, el visor se cierra y enfoca, «clic» y entran la pregunta y las tarjetas (GUIA_UI §4) |
| Tarjetas de decisión | Polaroids: **hechas (U03)**, marco blanco con pie ancho, inclinadas ±1–2°, cinta washi y la flor pequeña (GUIA_UI §4) |
| «Cita completada» | La foto se pega en el álbum con cinta washi del color de la hermana: **hecha (U04b)**, una página con un sitio por tarde y el sello «TARDE n» según la rama (GUIA_UI §4) |
| Marco de los minijuegos | Página del álbum: su polaroid y pegatinas a la izquierda, el área de juego a la derecha: **hecho (M02)**, con entrada y salida de paso de página (MARCO_COMUN §8 ter) |
| Cuenta atrás (Yotsuba) | Calendario de hojas que se arrancan: **hecho (U05)**, `call calendario_hoja(30, 29)` (GUIA_UI §4) |
| Barra de progreso | Las páginas del álbum: cinco polaroids con la barra de washi de cada una, flores a lápiz en 30/60/90/100 y la leyenda «Para llegar a su final, ella necesita el 90 %». Techo del 60 % en el Cap. 2 (U06 ✅, 20/12; GUIA_UI §4) |
| Chat y «Continuará» | El chat es una captura impresa pegada con washi (papel, tinta, globos de papel teñido); el «Continuará» es una página con la polaroid de cierre y los capítulos en washi, el 3 sin color (U06 ✅, 20/12). Los mensajes del 5 de mayo ya están (G11); el de G13, también (02/01), con cambio de nombre del grupo; falta la pantalla del chat individual (U20), que usan la llegada y los mensajes de las citas cálidas del Mov. 21 |
| Tarjetas de Finales (Extras) | La silueta se va aclarando con el progreso hasta el sprite de boda (U07 ✅, 20/12, ver abajo) |

#### Tarjetas de Finales que crecen con el progreso (U07)

Hecho el 20/12 (`final_sprite(h, pct)` en `08_extras.rpy`). Antes cada tarjeta de final
romántico tenía dos estados: silueta oscura o sprite `neutral`. La idea: que cuente lo lejos que ha llegado el
jugador con cada hermana, con la misma escala que la barra de fin de capítulo.

- **Qué número se enseña:** el mejor % alcanzado con esa hermana en cualquier partida
  (`puntos × 10`, como la barra), o 100 si su final está conseguido
  (`persistent.ruta_<h>_completa`). Con el techo de 9 puntos, por puntos no se pasa de
  90: el 100 es solo el final.
- **Imágenes:** las de la barra, sin copiarlas: `prog_imagen(h, pct)` y `PROG_IMAGEN`
  (0 `neutral`, 30 el más feliz del Cap. 1 de cada una, 40 `c2_sonriendo`, 60
  `c2_radiante`, 90 `boda`, 100 `boda_ramo`). Hasta el 30 se ve el sprite del Cap. 1 y
  del 40 al 60 el del Cap. 2 (decisión de Adrian, 20/12). Si falta un archivo usa el
  umbral anterior: hasta que existan los de boda, el 90 enseña `c2_radiante`.
- **Sombra:**

| % | Cómo se llega | Imagen | Tratamiento |
|---|---|---|---|
| 0 | Fría o no visitada en el Cap. 1 | `neutral` | Silueta negra (como hoy) |
| 10–20 | Tibias | `neutral` | Silueta con brillo teñido de su color (como la barra en 10–29) |
| 30 | Una cálida (o tibias sueltas) | Umbral 30 (Cap. 1) | Sprite visible bajo un velo oscuro del ~60 % |
| 40–50 | Más de 3 puntos | `c2_sonriendo` | Velo del ~51 % (40) al ~43 % (50) |
| 60–80 | Dos cálidas: el máximo del Cap. 2 | `c2_radiante` | Velo del ~34 % (60) al ~17 % (80) |
| 90 | Tres cálidas (Cap. 3) | `boda` | Velo al ~9 % |
| 100 | Final conseguido | `boda_ramo` | Sin sombra |

  Velo = 0,85 × (1 − pct / 100), así baja solo con cada punto sin tocar tablas.
- **Dónde se guarda:** `persistent.prog_mejor` (`{h: pct}`), el máximo por hermana, lo
  escribe `progreso_chicas` al cerrar cada capítulo (no en un Replay). Las elecciones
  quedan fijas (V01) y es un máximo, así que volver atrás no lo infla y rejugar peor no lo
  baja. Al leerlo (`prog_mejor_pct`) se toma el mayor de `prog_mejor`, los `puntos_*` de
  `persistent.cap1_estado` y `persistent.prog_ultimo`: nadie empieza en sombra por haber
  jugado la v1.1. Con `persistent.ruta_<h>_completa`, 100.
- **Sin texto nuevo** (no deja traducciones huérfanas): ni porcentaje escrito ni rótulos.
  Los finales malos y el secreto no cambian de tratamiento; sus tarjetas se reorganizan
  (§2, «Final malo del Cap. 2»).

- **El estilo depende del capítulo:** si se rejuega el Cap. 1 desde Extras, se sigue
  viendo con el estilo del Cap. 1.
- **Pensado para Android** (81 % del público): sin partículas a pantalla completa ni
  capas pesadas. Las reacciones siguen durando entre 0,15 y 0,4 s (MARCO_COMUN).
- GUIA_UI (§4) y MINIJUEGOS/MARCO_COMUN (§8 ter) recogen lo ya construido (U01–U03,
  M02); GUIA_UI recogerá el resto del estilo del Cap. 2 cuando se construya.

### Arte de Maruo (para sus sprites y CG)
- Base en PixAI y **una sola** edición en ChatGPT, siempre desde el original.
- De lo que devuelva ChatGPT, quedarse solo con la cara y lo que cambió, y pegarlo con
  máscara sobre el original.
- Sprites con fondo blanco liso o de croma, recorte propio y
  `normalizar_sprite.py`.

### Extensión: unas 60.000 (orientativo)

**28/12/2026 (Adrian):** 60.000 es una estimación, no un límite. No se recorta una escena para
cumplirla: primero la calidad.

Palabras de diálogo, todas las ramas:

| Parte | Palabras |
|---|---|
| Apertura (medida, aprox.) | 4.250 |
| 5 citas (medidas) | 12.495 |
| 3 beats (medidos) | 5.426 |
| 6 interconexiones | 7.000 |
| Víspera (medida) | 7.585 |
| Cumpleaños 1, G11 (tras RV1, 30/12) | 7.428 |
| Cumpleaños 2, G12 (medida) | 10.040 |
| Cumpleaños 3 y chat, G13 (borrador, con la escena de la madre) | 9.340 |
| Final malo | 1.800 |
| **Total** | **~65.400** |

- **Regla de las citas (Adrian, 19/12/2026): unas 2.500 palabras cada una.** Se cuentan las palabras
  de diálogo sumando ramas, sin las opciones de menú. Solo se amplía la de Miku y, quizá, la de Nino;
  las otras tres se quedan como están, aunque dos pasen un poco:

  | Cita | Palabras (19/12/2026) | Qué se hace |
  |---|---|---|
  | Yotsuba | 2.492 (RV1, 30/12) | Nada |
  | Ichika | 2.648 | Nada |
  | Miku | 2.385 | Ampliar ~115 en RV3 (9 ene) |
  | Nino | 2.472 (27/12, con las tres líneas del verdulero) | Quizá ~28: se decide en RV4 (10 ene) |
  | Itsuki | 2.498 | Nada |

  Se amplía antes de traducir cada cita (CRONOGRAMA §3 bis).

- **Actualizado el 05/12/2026 (G03):** la cita de Ichika cerró en 2.642 palabras sumando ramas. Las citas suben de 9.500 a 13.000 por el menú de gesto, las seis líneas de la obra en tres versiones y las cinco Llegadas. Ichika es el techo: es la única con cinco Llegadas y con texto de una obra dentro.

- **Actualizado el 01/12/2026 (G01):** la apertura tiene ~4.500 palabras sumando
  ramas (~3.000 por partida), no las 2.500 previstas. Las interconexiones no se recortan por adelantado.
- Como referencia, el Cap. 1 tiene unas 37.000 sin prólogo ni final malo. Las
  interconexiones son el primer sitio donde recortar.
- Ninguna línea supera los ~100 caracteres. Las líneas importantes funcionan sin
  decir el nombre del protagonista (doblaje).
- Vocabulario global y sencillo (rueda de la fortuna, overol, parque de diversiones, fila,
  celular, bus). Rotulador se mantiene: es el término publicado del Cap. 1. Números largos
  en cifras (104, 360, 1:14); las cuentas cortas del MC, en letras.
- **La cuenta atrás del 5 de mayo, siempre en cifras** («30», «Faltan 11», «29 días»),
  también en el texto: es el reloj del capítulo y la interfaz la escribe igual («Quedan
  11 días»). Se fijó con el pulido de G07 (16/12/2026).

---

## 11. Assets [NUEVO]

Lista de partida. Cada asset se confirma cuando su escena esté escrita.

### Sprites

| Asset | Cantidad |
|---|---|
| Set de calle por hermana (`c2_neutral`, `c2_sonriendo`, `c2_sonrojada`, propia, `c2_radiante`). Propias: `c2_guino`, `c2_arreglandose`, `c2_escondida`, `c2_saludando`, `c2_orgullosa` | 25 |
| Maruo, 2 sprites (con la v1.2, junto al nuevo `cg_maruo_reunion`) | 2 |
| Menú principal del Cap. 2 [NUEVO]: **cuerpo completo, hasta los zapatos, obligatorio**, con la ropa de calle y exclusivos del menú (A23, vie 15 de enero; hoy salen los `c2_neutral`, provisionales) | 5 |
| Raiha `emocionada`, la usa la apertura (A13a, hecha el 24/12) | 1 |

### CG

| Asset | Cantidad |
|---|---|
| Citas: 4 fijos + 1 cálido por hermana (hechos los 25, A06–A10) | 25 |
| Beats: 2 por beat | 6 |
| Apertura: 5 individuales (`cg_<hermana>_acuario`) | 5 |
| Apertura: `cg_raiha_tanque`, `cg_yotsuba_raiha` y `cg_foto_acuario` (sección «Capítulo 2») | 3 |
| Apertura: `cg_tren_acuario`, el tren de vuelta (sección «Capítulo 2», A19) [NUEVO] | 1 |
| Cumpleaños: la mesa (grupo) | 1 |
| Cumpleaños: la foto, en 3 variantes (`invitado`, `amigo` y final malo: las cinco con Raiha, sin él) | 3 |
| Víspera: `cg_vispera_regalos`, `_invitacion`, `_entrada` y `_camara` (A28, hechos el 30/12) | 4 |
| Reencuentro de Maruo e Isanari (A20) | 1 |
| `cg_tres_foto`, la foto vieja con su profesora (A20, compuesto) [NUEVO] | 1 |
| CG 46, `cg_cumple_pudin`, premio de 2 de 3 beats (G12, Mov. 13) | 1 |
| La madre, premio de 3 de 3 (`cg_madre_foto`, compuesto) | 1 |
| Cumpleaños, G11: `cg_cumple_puerta` (solo `invitado`), `cg_cumple_banquito` (solo `amigo`), `cg_cumple_velas` y `cg_cumple_llaveros` [NUEVO] | 4 |
| Cumpleaños, G11: `cg_regalos_abiertos` [NUEVO] | 1 |
| Cumpleaños, G13: `cg_maruo_pregunta` [NUEVO] | 1 |
| Cumpleaños, G12: 5 individuales, `cg_<h>_cumple`, antes de cada minijuego [NUEVO] | 5 |
| Final malo: `cg_final_malo_sala` (§2) [NUEVO] | 1 |
| Cumpleaños, G13: `cg_uesugi_restaurante`, los cuatro Uesugi en el restaurante, unos diez años antes (fijo) [NUEVO] | 1 |
| Cumpleaños, G13: `cg_maruo_abrazo`, las cinco abrazan a Maruo (candidato, A33) [NUEVO] | 1 |
| Cumpleaños: por elegir, hasta los 27 de la sección (A33) [NUEVO] | 2 |
| **Total del Cap. 2** | **hasta 68, provisional** |

Reparto (Adrian, 28/12/2026): 41 en las secciones de las hermanas y 27 en la sección «Capítulo 2»:
10 fijos (apertura, víspera y final malo) y 17 para el cumpleaños; los que le sobren pueden ir a las
interconexiones, sin obligación. Uno por uno, con su movimiento, en `LISTA_CG.md`.

**Los del cumpleaños son provisionales, también los que ya tienen nombre en esta tabla:** pueden caer. Su lista
se cierra el dom 3 de enero (A33), con G11, G12 y G13 pulidos. Hasta entonces no se genera ninguno. Los sitios que
sobren esperan a las interconexiones (vie 8).

CG de la cita de Yotsuba (G02): `cg_yotsuba_entradas` (Llegada), `cg_yotsuba_montana_rusa`
(la cita), `cg_yotsuba_celular` (Grieta), `cg_yotsuba_enviar` (Decisión) y
`cg_yotsuba_rueda` (cálida).

CG de la cita de Ichika (G03): `cg_ichika_guiones` (Llegada), `cg_ichika_escena` (la cita),
`cg_ichika_blanco` (Grieta), `cg_ichika_esperando` (Decisión) y `cg_ichika_salon_vacio` (cálida).

CG de la cita de Miku (G04): `cg_miku_vestibulo` (Llegada), `cg_miku_armadura` (la cita),
`cg_miku_estandarte` (Grieta), `cg_miku_mirada` (Decisión) y `cg_miku_banco` (cálida).
Hechos en A08 (20/12/2026): los cinco CG y el fondo, en `images/cg/cap2_citas/` y
`images/bg/cap2_citas/museo_sengoku.webp`. Prompts y keepers en FICHAS_VESTUARIO_CAP2 §2bis.

CG de la cita de Itsuki (G06): `cg_itsuki_libreta` (Llegada), `cg_itsuki_puestos` (la cita),
`cg_itsuki_tachado` (Grieta), `cg_itsuki_taburete` (Decisión) y `cg_itsuki_pincho` (cálida).
Hechos en A10 (27/12/2026), con el fondo y la capa de farolillos. Prompts y keepers en
FICHAS_VESTUARIO_CAP2 §2bis.

CG de la cita de Nino (G05): `cg_nino_bolsas` (Llegada), `cg_nino_regateo` (la cita),
`cg_nino_mancha` (Grieta), `cg_nino_toldo` (Decisión) y `cg_nino_cuello` (cálida).

CG de los beats: Yotsuba (G07) `cg_yotsuba_calendario` (Llegada) y `cg_yotsuba_lista` (Grieta);
Ichika (G08) `cg_ichika_mantel` (Llegada) y `cg_ichika_cuadro` (Grieta). Todos en
`images/cg/cap2_beats/` (A14a, A14b);
Miku (G09) `cg_miku_quemado` (Llegada) y `cg_miku_tenedor` (Grieta).

Todos los CG respetan la regla del protagonista: nunca se le ve la cara (de espaldas,
desenfocado o cortado).

### Fondos

| Fondo | Uso |
|---|---|
| Acuario | Apertura |
| Salón de actos (`bg_salon_actos` + versión de solo foco, `bg_salon_actos_una_luz`, por Transform) | Cita de Ichika |
| Calle comercial de barrio (`bg_calle_comercial` + versión de tarde, `bg_calle_comercial_tarde`, por Transform) | Cita de Nino |
| Entrada del edificio al atardecer (`bg_entrada_edificio_tarde`, por Transform sobre el fondo del Cap. 1) | Despedida cálida de Nino |
| Museo de historia, sala del Sengoku (`bg_museo_sengoku` + versión de cierre, `bg_museo_sengoku_cierre`, por Transform) | Cita de Miku |
| Parque de diversiones (`bg_parque_diversiones` + versión atardecer por Transform) | Cita de Yotsuba |
| Calle de puestos de comida (`bg_calle_puestos` + versión de noche, `bg_calle_puestos_noche`: Transform más la capa `calle_puestos_farolillos.webp`) | Cita de Itsuki y cumpleaños, G12 Mov. 12 |
| Restaurante familiar de la estación, mediodía (`bg_restaurante_familiar`, `images/bg/cap2_beats/restaurante_familiar.webp`) | Beat de Ichika (G08) |
| Sala de los Uesugi, de noche (`bg_sala`, `images/bg/sala.webp`; A28, hecha el 30/12) | Víspera y dos escenas del Cap. 1: el sobre del banco (interconexión 5) y la llegada a casa del despido temprano. El reloj cambia con la hora del texto (`sala_hora` y `bg_sala temprano`) |
| Departamento decorado (edición de `departamento.webp`) | Cumpleaños |
| Departamento decorado, de noche y con las lámparas prendidas (`bg_departamento_cumple_noche`; hoy, `departamento_anochecer.webp`) [NUEVO] (A15b) | Cumpleaños, desde G12 Mov. 12 |
| Cocina con la luz apagada (`bg_cocina_oscuras`, por Transform; sin arte nuevo) | Cumpleaños, G12 Mov. 12 sin cita cálida |
| El local cerrado de los Uesugi, de noche (`bg_local_cerrado`; hoy, la calle comercial recortada) [NUEVO] | Cumpleaños, G13 Mov. 20 |
| Calle comercial de noche (`bg_calle_comercial_noche`, por Transform; sin arte nuevo) | Cumpleaños, G13 Mov. 20 |
| (Opcional) Calle con cerezos | Interconexiones de las vacaciones |
| Fondo de primavera con cerezos para la foto del menú [NUEVO] (A23; hoy, el parque) | Menú principal del Cap. 2 |

Se reutilizan el departamento, la cocina (`bg_cocina`, `bg/cap1_beats`; también en el beat de Miku), la casa de los Uesugi
(`comedor`, `cuarto_mc` y, de día, `cuarto_mc_dia`, U12) y los fondos del Cap. 1 para la variante `promesa` de la
apertura y `bg_entrada_edificio_tarde` (`bg_entrada_edificio` con tono de atardecer, por Transform) para la despedida de la rama calida de Nino.

### Audio, minijuegos e interfaz

| Asset | Cantidad |
|---|---|
| Pistas nuevas: una por cita y otra para el cumpleaños (AU01: en el juego) | 6 |
| La 7.ª pista: el acuario de la apertura (AU01: en el juego) | 1 |
| Tema del menú principal del Cap. 2, aparte (AU01: en el juego) | 1 |
| Efectos de sonido nuevos (AU02, 30/12: en el juego; GUIA_AUDIO §4) | 14 |
| Ambiente de la montaña rusa, cita de Yotsuba (AU02: en el juego) | 1 |
| Minijuegos (más su entrada en Extras) | 5 |
| Chibis con la ropa de calle, 5 expresiones por hermana (zoom 1.0, MARCO_COMUN) | 25 |
| Chibi de Raiha `neutral` (hecho el 24/12; señuelo de «El juego de las cinco» y ficha de «La ruta de los puestos»; también se asoma en el mapa del hub, U04c; A13) | 1 |
| Iconos de objetos de «El juego de las cinco» (`images/mj_y3/`: guion, receta, entrada, libreta; A13a, hechos el 24/12). El corazón y el llavero salen de los CG de A06 (M03b) | 4 |
| Fotos de los puestos de «La ruta de los puestos» (`images/mj_it2/`; A27) | 6 |
| La castella de «¿Qué le pasó al pastel?» (`images/mj_m4/`: 3 por fuera y 6 por dentro; A26, hecha el 25/12) | 9 |
| Fotos de los fuegos de «Los pasos de la receta» (`images/mj_n2/`; 7 necesarias y 4 opcionales; M05b, hechas el 25/12) | 11 |
| Iconos de actividades de «El horario de la fiesta» (`images/mj_i2/`; A26, hechos el 30/12) | 10 |
| Menú principal del Cap. 2, mapa del hub del Cap. 2 y botón «Empezar el Capítulo 2» (en el menú del Cap. 1, cinta «Capítulo 2») | 3 |
| Fotos del mapa del hub (PixAI, transparentes, 720×~1.285 y cortadas por la cintura (solo cuenta el ancho; el mapa enseña las primeras ~1.067 filas), pose propia con la ropa de calle; `images/hubs/cap2/<h>_hub.png`, GUIA_ARTE §11) | 5 |
| Estilo «Álbum de primavera»: cortinillas, «Hora de decidir», tarjetas polaroid, caja «DECISIÓN», «Cita completada», marco de minijuegos, calendario de cuenta atrás, barra y «Continuará» | Set de UI |
| Texturas de papel y cinta washi en los cinco colores | Set de UI |

---

## 12. Variables

### Del Cap. 1 que lee el Cap. 2

| Variable | Para qué |
|---|---|
| `puntos_*`, `primera_conexion` | Siguen acumulando (`sumar_punto`) y alimentan la barra |
| `<h>_rama_cap1`, `<h>_visitada_cap1` (vía `rama_de`) | Llegadas de las citas, marcas de actitud, celos y beats |
| `nino_rama_beat` | Llegada de «La receta» |
| `clima_cap1`, `e6_estado_entrada` | Apertura |
| `e6_promesas` | Llegada de las citas de las no visitadas |
| `e6_disculpa_pendiente` | «La deuda» |
| `e6_domingo`, `e6_domingo_hermana` | Apertura y «Volviste» |
| `chat_opcion` | Chat del cumpleaños |
| `mc_motivo` | Víspera y pregunta de Maruo |
| `eco_rendirse`, `eco_azotea`, `eco_cena`, `eco_almuerzo`, `eco_fechas` | Ecos 9 a 13. Ya están en el Cap. 1 (commit 9a4da5e) |

### Nuevas del Cap. 2 (nombres propuestos)

| Variable | Qué guarda |
|---|---|
| `<h>_rama_cap2`, `<h>_visitada_cap2` | Cómo terminó cada cita |
| `hub_visitadas_cap2` | Orden de las citas, para los celos y los ecos |
| `desaires_cap2`, `clima_cap2` (`invitado` / `amigo`) | Clima del capítulo (`tutor` desaparece el 21/12/2026, §2) |
| `final_malo_cap2` (`None` / `"A"` / `"B"`) | Variante del final malo del Cap. 2 (§2) |
| `yotsuba_beat_cap2`, `ichika_beat_cap2`, `miku_beat_cap2` | Decisión de cada beat (`calida` / `tibia` / `fria`, como `nino_rama_beat`). Las tres tienen `default None` en `00_definiciones.rpy` |
| `yotsuba_marca_beat`, `ichika_marca_beat` | Rama que marca la llegada del beat: la de la cita del Cap. 2 si ya pasó, si no la del Cap. 1; `None` sin visita. `default` en el archivo de cada beat |
| `miku_marca_beat`, `miku_celos_beat` | Lo mismo en el beat de Miku: su marca de llegada y la hermana de la cita cálida del hub 3 si saltan los celos de la interc. 6. `default` en `03_cap2_beat_Miku.rpy` |
| `ichika_celos_beat` | Hermana de la cita cálida del hub 2 si saltan los celos de la interc. 4; `None` si no. `default` en `03_cap2_beat_Ichika.rpy` |
| `nombre_celos` | Nombre de esa hermana para la línea del narrador. `default ""` en `03_cap2_beat_Ichika.rpy`; el beat de Miku también la usa |
| `tiempo_restante` (ya existe) | El beat de Yotsuba lo deja en «29 días», el de Ichika en «11 días», el de Miku en «2 días» y la víspera en «1 día» |
| `escondite_cap2` (`refrigerador` / `mesa` / `cojines` / `nada`; `None` hasta la víspera) | Dónde escondió los regalos; `nada` si se agota la cuenta. `default` en `03_cap2_vispera.rpy` |
| `vispera_rapida` (`True` / `False`) | Salta los collages de Itsuki, Miku y Yotsuba. `default` en `03_cap2_vispera.rpy` |
| `sala_hora` (`8:54` / `9:35` / `9:55`) | Hora del reloj de `bg_sala` en la víspera; cambia en los Mov. 4 y 5. `default` en `03_cap2_vispera.rpy` |
| `maruo_respuesta_cap2` (`invitacion` / `ganas` / `espejo`) | Por qué fue al cumpleaños, según le dijo a Maruo. Para el Cap. 3 |
| `chat_cumple_respuesta` (`comida` / `manana` / `deseo`; `""` hasta ahí) | Lo que contestó al nombre nuevo del grupo. Con `deseo`, sale en la página del 15 de abril. Para el Cap. 3. `default` en `03_cap2_cumpleanos.rpy` |
| `cumple_mj` | Resultados de los minijuegos (equivalente a `e6_mj`) |
| `cumple_res`, `cumple_datos`, `cumple_ganado`, `cumple_limpio`, `cumple_hueco`, `cumple_cartel`, `cumple_ultima`, `cumple_libreta`, `cumple_eco` | Auxiliares de G12: el resultado de cada minijuego y el eco que toca. Solo se usan en sus escenas; no las lee nadie más. `default` en `03_cap2_cumpleanos.rpy` |
| `persistent.cap1_estado`, `persistent.cap2_completado`, `persistent.cap2_estado` | Continuidad entre capítulos. `cap2_estado` (C09): la copia del Cap. 2 que leerá el Cap. 3; tiene que salir ya en la v1.2 |
| `persistent.prog_mejor` (dict `{h: pct}`, `default {}`) | Mejor % por hermana para las tarjetas de Finales (U07). Lo escribe `progreso_chicas` (`14_progreso_chicas.rpy`) al cerrar cada capítulo; solo sube |
| `atuendo_cap2` (dict, `default {}`; `detalle` / `bonito` / `practico`) | Menús de atuendo de la apertura; eco en el cumpleaños (G12) |
| `gesto_cap2` (dict, `default {}`) | Menú de gesto de cada cita; eco en el cumpleaños (G12) |
| `itsuki_disculpa_cap2` (`saldada` / `pendiente` / `tachada`; `None` sin cita) | Cómo quedó la disculpa del día 1 en «La deuda», para el Cap. 3 (G06) |

### Avisos para el código
- `rama_de(h)` y `contar_ramas()` leen solo `_rama_cap1` (`00_definiciones.rpy`,
  §9 «Funciones de apoyo»). La versión por capítulo ya existe sin romper la actual:
  `rama_cap(h, cap)` y `contar_ramas_cap(tipo, cap)`, en `17_continuidad.rpy` (C01).
- Ningún cambio toca `sumar_punto` ni las reglas del final.
- **Código de la apertura (G01):**
  - Hablante nuevo `miku_c2` (añade «...» si `marca_beat("miku")` no es `"calida"`: la
    rama de su cita del Cap. 2 si ya pasó; si no, la del Cap. 1. Cambiado en G09).
  - Sprite nuevo `raiha emocionada`.
  - Sprites de calle con prefijo `c2_` (`yotsuba c2_neutral`…).
  - Escenas con las seis: Raiha en 0.10 y las cinco de 0.40 a 0.88.
- **C02 (03/12/2026):** `miku_c2` y `raiha emocionada` ya están definidos en
  `03_cap2_apertura.rpy`. La tarjeta `cortinilla_cap2_inicio`
  está desde U05; desde el 27/12 sale al final de la apertura, y `cap2_apertura` empieza
  con `stop music` y `bg_negro`.
- **06/12/2026:** `miku_c2`, `raiha emocionada` y los sprites `c2_` (incluidos los
  cinco `c2_radiante`) viven ya en `00_definiciones.rpy`.
- **C03a (08/12/2026):** `cap2_hub(n)` (`03_cap2_hubs.rpy`) muestra `mapa_hub(n, cap=2)`,
  llama a la cita con `call` y apunta el orden en `hub_visitadas_cap2`; cada cita marca su
  `<h>_visitada_cap2`. `CAP2_CITAS_LISTAS` tiene ya las cinco (Yotsuba e Ichika desde C03a,
  Miku desde C03b, Nino e Itsuki desde C04); lo que no esté en la lista va a `cap2_cita_pendiente`,
  que avisa y vuelve. Cortinillas: `pagina` al entrar al hub y al salir hacia
  la cita, `obturador` en los cambios de lugar de las citas y de la apertura (GUIA_UI §4).
- **G06 (10/12/2026):** `03_cap2_Itsuki.rpy` define hoy en el propio archivo el hablante
  `puestera` (`ui_personaje`, sin sprite, Mov. 2), el `default itsuki_disculpa_cap2` y la
  pista `audio.cita_itsuki`. En C04 (dom 13) se decide si pasan a `00_definiciones.rpy`;
  «itsuki» todavía no está en `CAP2_CITAS_LISTAS`.
- **G05 (11/12/2026):** `03_cap2_Nino.rpy` define hoy en el propio archivo los hablantes
  `verdulero` y `vendedor` (`ui_personaje`, sin sprite) y la pista `audio.cita_nino`.
  En C04 (dom 13) se decide si pasan a `00_definiciones.rpy` y se añade «nino» a
  `CAP2_CITAS_LISTAS`.
- **C04 (13/12/2026):** integradas «La receta» y «La deuda» (`03_cap2_hubs.rpy`);
  `cap2_cita_pendiente` queda solo para partidas guardadas dentro de él.
  - `verdulero`, `vendedor`, `puestera` y `default itsuki_disculpa_cap2` viven en
    `00_definiciones.rpy`. Las variables de la cita de Nino ya estaban allí.
  - `audio.cita_nino` y `audio.cita_itsuki` siguen en el archivo de cada cita, como `cita_miku`.
  - El arte de las citas ya está: Nino y `calle_comercial.webp` desde A09 (26/12); Itsuki,
    `calle_puestos.webp` y la capa de la noche desde A10 (27/12). La música de las cinco citas, AU01 (19/12).
  - Prueba: `jump cap2_citas_prueba` (GUIA_UI §4).
- **M03a (15/12/2026):** los minijuegos del cumpleaños se registran con
  `mj_registrar(..., cap=2)`: `mj_ejecutar` mira `rama_cap(h, 2)`, guarda en `cumple_mj[h]`
  y usa `persistent.mj_ganado_<juego>` (MARCO_COMUN §10). Sin eso pisaban `e6_mj` del Cap. 1.
  Extras tiene desde M03b una pestaña del Cap. 2 (hoy, Yotsuba e Itsuki).
- **U04a (16/12/2026):** con `ui_estilo` «album», `cap2_hub(n)` hace `scene mapa_corcho_fondo`
  + `with pagina` y `call screen mapa_corcho(n)` (`hub_corcho.rpy`), que devuelve la hermana igual
  que `mapa_hub`; sin el estilo, sigue el mapa de bandas. `mapa_hub` no cambia. Los textos de los
  planes viven en `CORCHO_PLANES` (§5). Las fotos de PixAI ya están (A21, 19/12). Los fondos de las cinco citas ya están (A06–A10); son también
  el fondo de cada polaroid.
- **U04b (19/12/2026):** `cap2_hub` hace `call cita_completada` justo después de apuntar la cita en
  `hub_visitadas_cap2`. No recibe nada, no guarda estado de partida ni toca puntos: lee la última
  de la lista y su rama (`hub_rama(h, 2)`). Sin el estilo álbum no hace nada.
- **U05 (19/12/2026):** `call calendario_hoja(antes, ahora)` va después de cambiar `tiempo_restante`
  (que ya queda guardado aunque la animación no salga). El calendario no está fijo en el mapa: en el
  hub 3 (Golden Week) enseñaría «11 días» cuando faltan 6 o menos. Si G14/G15 o C06 cambian
  `tiempo_restante`, basta con otra llamada; con un solo día dice «Queda 1 día» (24/12).
- **G08 (18/12/2026):** `marca_beat(hermana)` devuelve la rama que marca la llegada de un beat
  (la del Cap. 2 si su cita ya pasó; si no, la del Cap. 1; `None` sin visita). Desde C05
  (22/12/2026) vive en `17_continuidad.rpy`, junto a `rama_cap()`.

---

## 13. Pendientes que salieron en la sesión

- **`00_definiciones.rpy`, §8 (comentario):** dice que «el jugador no ve ningún
  número». La barra ya muestra los puntos. Solo es documentación.
- **Calendario:** comprobar la primavera del Cap. 2 contra el viaje escolar del Cap. 3.
- **Idea para el Cap. 3, sin decidir (22/12/2026): una rival para las cinco.** La sugirió
  un jugador en Discord. No entra en el Cap. 2. Se valora al definir el Cap. 3:
  - Secundaria, no una sexta ruta: una o dos escenas y una reacción corta de cada
    hermana, sin puntos ni final propio. Simpática, no la mala.
  - Encaja con los celos con decisión y los de Nino, ya reservados para el Cap. 3 (§7):
    al ser de fuera, los celos siguen sin ir contra una hermana.
  - Candidata: Takebayashi, la amiga de primaria de Fuutarou en el manga (repasar su
    parte antes de usarla).
  - Coste: un juego de sprites, una voz del fandub, uno o dos CG y la traducción.
- **Mapa del hub (08/12, C03a):** el texto de los cinco planes y el corcho quedaron
  hechos en U04a (16/12) y «Cita completada» en U04b (19/12). Las cinco fotos de
  PixAI del mapa, en A21 (19/12).
- **Retrato del protagonista en la esquina: decidido el 21/12/2026, va en la v1.3,
  versión completa** (CRONOGRAMA §11).
  - **Qué es:** una *side image* de Ren'Py que solo sale con `mc`; con `mc_pensamiento`
    y el narrador se oculta sola. Se monta con `LayeredImage`.
  - **Capas** (con IA no se pueden separar ojos, cejas ni boca):
    - 12 cabezas: 3 peinados × 4 expresiones, todas en la misma pose;
    - 24 máscaras de pelo e iris (dos por cabeza); el color se pone con `matrixcolor`,
      unos 6 de pelo × 5 de ojos;
    - 2 accesorios como capa;
    - la ropa como una capa del cuello por capítulo (2).
    - En total, 40 archivos y 270 combinaciones.
  - El LoRA de Futaro fuerza pelo negro y ojos amarillos: la base se genera con el pelo
    claro (bajando el peso del LoRA) para poder teñirla.
  - Se edita `cg_itsuki_azotea` para que no se le vea el pelo, y así el color queda
    libre. Desde A06 ningún CG nuevo le enseña el pelo.
  - El retrato familiar del Cap. 1 se edita una sola vez para que no se le lea la cara.
    No se le pone una capa de cabeza.
  - Es una excepción a «nunca mostrar su rostro»: solo el retrato que elige el jugador.
    Los CG siguen sin enseñarle la cara.
  - Lleva una pantalla de personalización, con texto nuevo en todos los idiomas, y un
    paso en la tarjeta «Seguir al Capítulo 2» para quien ya terminó el Cap. 1.
  - En el Cap. 2 el retrato va en una polaroid con washi, no en el triángulo negro del
    Cap. 1.
- **Cita de Ichika (G03), para RV2 (3 ene): decidido el 19/12, no se amplía.** El pulido de G08 señaló
  que podía recuperar ~350 palabras, pero con 2.648 ya pasa de las ~2.500 de la regla de §10.
- **Cita de Nino, para RV4 (10 ene): DECISIÓN PENDIENTE.** Si se le suman ~28 palabras para llegar a 2.500
  (tiene 2.472 desde el 27/12).
  El Cap. 2 no tiene aún nada traducido: se pueden cambiar líneas hasta que empiece el inglés de cada
  cita (TB-1, 12 ene, para Miku y Nino). Solo es intocable el texto publicado del Cap. 1.
- **`cg_foto_acuario`:** decidir la ropa del protagonista ese domingo antes de generarlo.
- **Transform `una_luz` del salón de actos (A07):** las paredes y el techo quedan algo claros para
  «solo el foco». Revisarlo en el juego; si hace falta, se baja el brillo en la matriz, sin regenerar.
- **Transform de atardecer del parque:** el cielo se vuelve verde azulado grisáceo. Revisarlo en el
  juego.
- **Probar las partidas de la v1.1** con el código del Cap. 2 (§6).
- **Seguridad:** `android.keystore` y `bundle.keystore` están versionados en el repo
  público del Cap. 1. Guardar una copia segura fuera del repo, hacer privado el repo
  viejo y dejar `*.keystore` en el `.gitignore` del nuevo. Sin esas llaves no se puede
  actualizar la app de Android.
- **Repo nuevo:** el Cap. 2 se desarrolla en un repo limpio. El del Cap. 1 queda
  archivado como `The_Fifth_Choice_Cap1`. Hay que cambiar a mano la fuente
  sincronizada del Proyecto en claude.ai.
- **Transform `_cierre` del museo (A08):** revisarlo en el juego (Mov. 5 tibio y frío, los tres
  Mov. 6). Si queda empastado, se ajusta la matriz, sin regenerar.
- **Cita de Miku, para RV3 (9 ene):** el fondo del Sengoku sigue saliendo cuando el texto dice
  «la sala de al lado era de cerámica» (l. 783, tibia) y «en la puerta» (l. 945 tibia y l. 975
  fría). Decidir en RV3 si se cambia el texto o se acepta.
- **Cartel del CG 1 de Miku (opcional):** la lámpara dora la melena del casco. Si molesta, se
  desatura a mano solo esa zona.

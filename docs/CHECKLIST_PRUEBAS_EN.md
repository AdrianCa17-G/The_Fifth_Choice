# Checklist de pruebas · inglés (v1.1 y v1.2)

Tareas E1/E2 del plan. Se juega todo en **English**; cada punto se marca al terminarlo.
El texto ya pasó por `tools/revisar_traduccion.py` (0 avisos) y por lint: aquí se busca lo que una máquina
no ve, como el tono, que el texto quepa, texto en español que se cuele o una rama que se rompa.

---

## 0. Preparación

- [✅] Abrir el juego **desde el launcher de Ren'Py** (la consola solo funciona así, no en las builds de itch).
- [✅] Opciones → **LANGUAGE** → English.
- [✅] Revisor y lint antes de empezar: `python tools/revisar_traduccion.py` (debe decir 0 avisos).

**Consola:** `Shift+O`. Acepta `jump <label>`, `save <slot>`, `load <slot>` y Python con `$` (varias órdenes en una
línea, separadas por `;`). `Esc` la cierra. Para los `jump`, lo más seguro es empezar una partida nueva y abrir la
consola en el primer diálogo. Una etiqueta que termina en `return` sin nada debajo vuelve al menú principal.

**Ojo al saltar texto (Ctrl / Skip):** Ren'Py marca como «visto» lo que ya leíste **en español**, así que el salto
también pasa por encima de eso. Úsalo solo en tramos que ya revisaste en inglés.

**En cada pantalla, mirar siempre:**
1. Texto en español que se cuela (diálogo, botón, rótulo, burbuja, notificación).
2. Texto que no cabe: más de 2 líneas en la caja, palabras cortadas en botones o tarjetas, texto encima de otro.
3. Etiquetas que se ven tal cual: `[mc]`, `{i}`, `{color=…}`, `\n`, `%s`.
4. Tono: la voz de cada personaje según el glosario (§6), y que la rama fría no suene cruel.

**Cómo reportar** (una línea por fallo): `ID · pantalla o escena · texto que sale · qué esperabas`.
Captura: tecla **S** (queda como `screenshot0001.png` en la carpeta del proyecto).

**Ranuras de guardado sugeridas** (página 1):

| Ranura | Momento |
|---|---|
| 1 | Mapa de la tarde 1 (después de la apertura) |
| 2 | Justo antes de «TIME TO DECIDE» del evento que estés jugando |
| 3 | Antes del menú del sábado (interconexión 6) |
| 4 | Antes de la decisión de la tarde 3 de la ruta B |
| 5 | Antes del menú del domingo (Evento 6) |

---

## 1. Prólogo y apertura (partida nueva)

- [✅] **P1 · Aviso inicial:** consola `$ persistent.aviso_visto = False` y `jump splashscreen`. Texto y botones.
- [✅] **P2 · Nombre:** pantalla del nombre («Keep "Futaro" if you'd rather…»). Primera pasada con **Futaro**.
- [✅] **P3 · Prólogo completo.** Guardar antes de cada menú y probar todas las opciones:
  - Motivo: «The money. No frills.» · «Raiha's face.» · «The habit of not giving up.»
  - Primera clase: «Notes out. I owe her no conversation.» · «Explain why I was so curt.»
  - Por qué das clases: «Because it pays.» · «Because I finish every problem.» · «Say nothing. Pick up the notebooks.»
- [✅] **P4 · Cortinillas:** «End of Prologue» y la de inicio del Capítulo 1.
- [✅] **P5 · Apertura:** el juego de adivinar con las pistas de color (rehearsal room, shopping mall, library, track,
  empty classroom), el chiste de pronunciación de Nino («Had to. Not "hah-doh too."») y sus menús
  («Wonder what changed overnight.» · «Welcome the silence.» · «Ask to change the subject.»).
- [✅] **P6 · Interconexión 1 → mapa de la tarde 1:** cortinilla («AFTERNOON 1 OF 3», «Free Afternoon», «Almost four weeks left»),
  HUD y nombres de los lugares en el mapa. **Guardar en la ranura 1.**

---

## 2. Los 5 eventos en sus 3 ramas

Las tarjetas de decisión salen **en orden aleatorio**: elige por el texto. En cada evento, guarda (ranura 2) justo
antes de «TIME TO DECIDE», juega una rama hasta la animación de tarde completada (sello WARM/LUKEWARM/COLD en el mapa),
carga y repite con las otras dos. Mira también la tarjeta (título, motivo, que el texto quepa en la tarjeta).

| Hermana · lugar | Cálida | Tibia | Fría |
|---|---|---|---|
| Ichika · Rehearsal Room | Don't play along. Wait for her to speak. | Play along. She's had enough for today. | If you have the energy to make jokes, you have the energy to study. |
| Nino · Shopping Mall | You're right not to trust me. Only time will prove it. | Carry her basket without a word. | I'm going to last. |
| Miku · Library | Ask her how long the salt took to arrive. | Tell her she's good at this. It's true. | The salt stuff isn't on the exam. |
| Yotsuba · Track | Don't take it yet. Go back to what she said. | Sure, hand it over. | If running is your thing, focus on that. |
| Itsuki · Empty Classroom | Just point out where to look. | Want to go over it from the beginning? | Take the notebook, solve it. Save her the afternoon. |

Se cubren las 15 en dos rutas que salen de la ranura 1:

**Ruta A: Ichika → Nino (acaba en el despido A)**
- [ ✅] **H-ICH-C** · [ ✅] **H-ICH-T** · [ ✅] **H-ICH-F**: tarde 1, Ichika. Seguir con **fría**.
- [✅ ] **I2 · Interconexiones 2 y 3:** menú del desayuno («Anything but curry.» · «Tupperware coffee. Done.» ·
  «Nothing. I'm running on eye bags.») y beat de Itsuki en la azotea (sus 3 opciones: «…hauling my books to the bathroom.» ·
  «…neither of us will admit we're tired.» · «Nothing. I just want this hour to end.»).
- [ ✅] **H-NIN-C** · [✅ ] **H-NIN-T** · [✅ ] **H-NIN-F**: tarde 2, Nino. Seguir con **fría**.
- [✅ ] **I4 · Interconexión 4:** menú del paseo («I've gotten used to sleeping four hours.» · «Whether all five have a group chat
  about me.» · «Nothing. I just walk.») y **CH1 · chat de estreno**: «Team Quintuplets + Tutor!», Nino fuera del grupo y el
  contador de miembros.
- [ ✅] **FA · Despido variante A:** beat de Nino en la cocina → Maruo despide → casa con Raiha e Isanari → tarjeta gris de final.

**Ruta B: Itsuki → Miku → Yotsuba (despido B y, desde la misma partida, el Evento 6 real)**
- [ ✅] **H-ITS-C** · [ ] **H-ITS-T** · [ ] **H-ITS-F**: tarde 1, Itsuki. Seguir con **fría** (ultimátum de Maruo).
- [ ✅] **H-MIK-C** · [ ] **H-MIK-T** · [ ] **H-MIK-F**: tarde 2, Miku. Seguir con **cálida**.
- [ ✅] **BN · Beat de Nino con ultimátum:** guardar antes de su menú y probar las 3 ramas
  («And who picks up yours?» · «Say nothing. Take her cup to the sink.» · «Then stop picking up everyone else's pieces…»).
- [ ✅] **I5 · Interconexión 5:** el sobre del banco («Read it twice, in case it magically changed.» · «Count the days left on
  my fingers.» · «Pretend I don't care.»).
- [ ✅] **H-YOT-C** · [ ] **H-YOT-T** · [ ] **H-YOT-F**: tarde 3, Yotsuba. **Guardar en la ranura 4** antes de decidir.
- [ ✅] **FB · Despido variante B:** cargar la ranura 4 y elegir Yotsuba **fría** → interconexión 6 (clima «mala») → beat de la casa
  con la duda de Futaro → despedida de las cuatro → tarjeta gris.
- [✅ ] Cargar la ranura 4 otra vez, elegir Yotsuba **cálida** y seguir:
  - [✅ ] **CH2 · Interconexión 6:** historial del chat de la semana y menú del sábado. Guardar en la ranura 3 y probar los 3
    mensajes («"Sleep well. It's not the end of the world."» · «"I trust you five. Whatever happens Monday."» ·
    «"If it goes wrong, blame me. That's what I'm paid for."»). Cada uno cambia las respuestas del chat. El clima «buena»
    no sale en estas rutas: se ve en **C1**.
  - [ ✅] **BC · Beat de la casa:** collage de pensamientos de las hermanas visitadas y «Shut the notebook.».
  - [ ✅] Evento 6 (sección 4, corrida **R**).

---

## 3. Final malo

- [ ✅] **FM1 · Tarjetas de final** de A y B (en gris, sin sonido).
- [✅ ] **FM2 · Extras → Endings:** «Early Dismissal», «The Slammed Door» (A) y «The Farewell» (B) desbloqueados, con sus
  pistas. Las pistas de las cinco hermanas y la de «Secret Ending» caben en 2 líneas.

**Cobertura extra (opcional, para E2).** Los dos finales malos cambian según la rama de cada hermana visitada. Las rutas A y B
cubren Ichika y Nino fría (A), e Itsuki fría, Miku cálida y Yotsuba fría (B). El resto se prepara desde la consola. Pega la línea
entera, cambia los valores y después `jump final_malo_temprano`:

```
$ ichika_rama_cap1 = None; nino_rama_cap1 = None; miku_rama_cap1 = "fria"; yotsuba_rama_cap1 = "fria"; itsuki_rama_cap1 = None; hub_visitadas = ["yotsuba", "miku"]; despido_en_beat = True
```

| ID | Variante | Ramas (en el orden de `hub_visitadas`) | `despido_en_beat` |
|---|---|---|---|
| [ ✅] FA2 | A | Yotsuba fría, Miku fría | True |
| [✅ ] FA3 | A | Itsuki fría, Nino fría | True |
| [✅ ] FB2 | B | Ichika fría, Yotsuba cálida, Miku fría | False |
| [ ✅] FB3 | B | Nino fría, Itsuki cálida, Yotsuba fría | False |
| [✅ ] FB4 | B | Ichika cálida, Nino fría, Miku fría | False |
| [ ✅] FB5 | B | Ichika tibia, Nino fría, Yotsuba fría | False |
| [ ✅] FB6 | B | Ichika fría, Miku tibia, Yotsuba fría | False |

Las hermanas que no aparecen en la fila van en `None`.

---

## 4. Evento 6 (semana de exámenes)

**Corrida R (real):** sale de la ruta B. Entrada «superado», con Itsuki fría, Miku cálida, Yotsuba cálida, Ichika y Nino sin
visitar. Es la única forma de ver la pieza de Itsuki «ayudada» (Itsuki en la tarde 1).

**Corridas D1–D5 (debug):** consola `jump e6_debug` → «Editar ramas a mano…» (toca cada hermana hasta su estado) →
«Listo (validar)» → «Ajustes…» para el beat de Nino → «>> Jugar Evento 6». El menú de debug está en español a propósito
(solo es para desarrollo). La entrada sale sola según el orden.

| Corrida | Ichika | Nino | Miku | Yotsuba | Itsuki | Beat de Nino | Entrada |
|---|---|---|---|---|---|---|---|
| [✅ ] R | — | — | cálida | cálida | fría | lo que elegiste | superado |
| [ ✅] D1 | cálida | cálida | tibia | — | — | tibia | bueno |
| [ ✅] D2 | — | tibia | — | fría | cálida | cálida | superado |
| [ ✅] D3 | tibia | cálida | fría | — | — | fría | mixto |
| [ ✅] D4 | fría | — | — | tibia | tibia | tibia | superado |
| [✅ ] D5 | — | fría | tibia | — | cálida | tibia | superado |

`—` = no visitada. Entre todas cubren los 4 estados de cada hermana, las 3 entradas, los 3 beats de Nino, los 5 minijuegos
(solo salen con la hermana cálida), el chat nocturno con Miku cálida y sin ella, e Itsuki «ayudada» y «sola».
En R se lee todo. En D1–D5, el núcleo común de cada día se puede pasar rápido: hay que leer con calma el monólogo, la
promesa (hermanas no visitadas, `[e6_p1]`/`[e6_p2]`), el gesto, la tarde, la puerta de Nino y los ecos.

En cada corrida, mirar:
- [✅ ] **E6-HUD:** «Exam Week», «Classroom · Japanese / Math / English / Science / Social Studies», «five exams left» … «one exam left»
  y «Classroom · Friday Afternoon» (el rótulo más largo: que quepa).
- [ ✅] **E6-VOCES:** voces interiores (Itsuki sin contracciones, Miku con «...»), el profesor («Nakano. Wake up.»).
- [ ✅] **E6-BOLETIN:** boletín animado «THE TALLY» con las cinco materias, en los resultados con Maruo.
- [ ✅] **E6-FOTO:** «Say "five"!» → «Five!!».
- [✅ ] **E6-DOMINGO:** guardar en la ranura 5 y probar las 4 opciones («Take Raiha somewhere.» · «Answer the group.» ·
  «Keep a promise.» · «Sleep in. Just this once.»). «Keep a promise.» abre un submenú con las dos promesas
  (`[e6_p1]` / `[e6_p2]`, las hermanas no visitadas).
- [ ✅] **E6-CHAT:** chat de la noche (cambia con Miku cálida o no).
- [ ✅] **E6-CIERRE:** libreta, retrato, tarjeta de fin del capítulo, barra de progreso, créditos y «To be continued...».

---

## 5. Los 5 minijuegos

Desde **Extras → minijuegos** (siempre abiertos), cada uno en **Hard / Medium / Assisted**, y una vez dentro del Evento 6.
Atajos de consola: `jump mj_probar_i1` (Ichika) · `mj_probar_n1` (Nino) · `mj_probar_m3` (Miku) · `mj_probar_y2` (Yotsuba) ·
`mj_probar_it1` (Itsuki) · `mj_transicion_prueba` (entradas y salidas de los cinco).

En cada uno: tarjeta de título, reglas, textos durante el juego, burbujas del chibi y salida al ganar. Además, **perder a propósito
una vez** para ver las opciones de fallo («Try again» · «Skip it» · «Let her do it»).

- [ ✅] **MJ-ICH · The Mask Grows Tired:** medidor («An honest line lowers it», «IT CAN ONLY BE HONEST»), porcentajes con espacio («100 %»).
- [✅ ] **MJ-NIN · Shopping for Six:** productos en inglés con nota en **romaji** («hachimitsu»…), lista de la compra y reglas.
- [ ✅] **MJ-MIK · The Beat:** «Perfect / Good / Early / Late / Miss», «COMBO», «PERFECTS».
- [✅ ] **MJ-YOT · Quintuplet Relay:** reglas del relevo («THE QUINTUPLET RELAY», el testigo = «baton») y textos de cada tramo.
- [ ✅] **MJ-ITS · Conversion Chain:** conversiones de unidades, números en formato inglés (**1,000** y **1.5**) y la nota de la calculadora.

---

## 6. Chat de grupo, boletín, barra de progreso, créditos y «Continuará»

- [✅ ] **C1 · Chat:** además de CH1, CH2 y E6-CHAT, `jump chat_grupo_prueba` recorre todos los chats seguidos. La narración de esa
  etiqueta de prueba está en español a propósito; solo se revisan las burbujas.
- [✅ ] **C2 · Boletín:** `jump boletin_cinco_prueba` (misma nota: la narración de prueba va en español).
- [ ✅] **C3 · Barra de progreso:** `jump progreso_chicas_prueba`. Nombres, porcentajes y los retratos (Yotsuba e Itsuki al mismo
  tamaño que sus hermanas desde el 26/11).
- [ ✅] **C4 · Créditos y «Continuará»:** `$ persistent.creditos_vistos = False` y `jump cap1_continuara` (el rol sin poder saltar, y luego
  «To be continued...» y su menú). El texto coincide con la sección inglesa de `CREDITOS.md`, sin Gemini ni ChatGPT.
- [ ✅] **C5 · Cortinillas y animaciones:** `jump cortinilla_prueba` (todas las tarjetas) y `jump hub_completado_prueba` (sellos de tarde completada).

---

## 7. Menús y extras

- [✅ ] **M1 · Menú principal** y su bloque de «Who will you choose?».
- [ ✅] **M2 · Opciones:** DISPLAY, SKIP, SOUND, MUSIC, SOUND EFFECTS, TEXT SPEED, AUTO-FORWARD, LANGUAGE, Reset («Defaults restored»).
- [ ✅] **M3 · Cambio de idioma en mitad de una escena**, en las dos direcciones: el diálogo actual y el HUD cambian.
- [ ✅] **M4 · Una partida guardada en español carga bien en inglés**, y al revés.
- [ ✅] **M5 · Guardar/Cargar:** páginas AUTOSAVES y QUICK SAVES (letras A y Q), «Empty», fechas en formato de EE. UU. (**11/26/2026 · 20:13**),
  nombre del capítulo en la ranura («Prologue», «Chapter 1»).
- [✅ ] **M6 · Confirmaciones:** sobrescribir, borrar, cargar, volver al menú y salir.
- [ ✅] **M7 · Menú rápido, historial y notificaciones** (guardado rápido, modo salto, auto).
- [ ] **M7b · Atrás (v1.2, probar en Android):** el icono y el botón atrás del sistema vuelven a leer; un menú ya contestado solo deja la opción elegida y sigue la misma rama; el icono se apaga en los minijuegos y tras los créditos.
- [ ✅] **M7c · Cuenta del escondite (v1.2, probar en Android; víspera, `jump cap2_vispera_m3`):** del 7 al 20, un número por segundo; tocar una opción la cierra; agotarla deja las cajas a la vista; abrir el menú o el aviso de salir la pausa; mandar la app al fondo y volver no la rompe; al cargar empieza en 7; el botón atrás no da más tiempo.
- [ ] **M7d · Cinta de lugar (v1.2, probar en Android; Cap. 2):** al llegar a cada sitio, citas incluidas, el nombre sale unos 7 s y se va; no tapa los CG, ni sale sobre collages, cortinillas o minijuegos; los nombres largos («Parque de diversiones · Atardecer») caben.
- [ ✅] **M7e · Historial del chat (v1.2, probado en Android el 24/12, salvo la partida de la v1.1 y «Chapter 2» en inglés; Cap. 1 y 2):** abre en lo último; se sube y se baja con el dedo, fluido y hasta «Capítulo 1»; arrastrar no continúa; un toque abajo continúa sin mover la lista; un toque arriba, o el que frena el deslizamiento, solo baja; un mensaje nuevo no mueve la lista si se lee arriba; atenuado no se desplaza; guardar y cargar con el historial abierto; una partida de la v1.1; los separadores «Chapter 1» y «Chapter 2» (este, tras T-UI).
- [ ✅] **M7f · Escribir en el chat (v1.2, probar en Android; sábado del Cap. 1):** al elegir, el mensaje sale solo en la barra y tocar lo acelera; el botón late al terminar; el toque siguiente lo envía; no sale el teclado del teléfono; guardar y cargar a medias; «Atrás» vuelve al menú con la opción fija.
- [ ] **M7g · Minijuego de Miku del Cap. 2 (v1.2, probar en Android; `jump mj_probar_miku_cap2`):** en difícil, las ocho filas se leen y se tocan sin fallar (señales y motivos, más grandes desde M07b); tras un fallo sale «Eso no fue. Cambia tu respuesta.»; la castella y su corte se distinguen en pequeño; «Cortar», «Que la pruebe Miku» y «Fue eso» responden al dedo; el aviso de fallo no tapa ningún botón; el icono y el botón atrás no hacen nada; guardar y cargar a mitad empieza el intento otra vez.
- [ ] **M7h · Minijuego de Nino del Cap. 2 (v1.2, probar en Android; `jump mj_probar_nino_cap2`):** las ocho tarjetas, los dos fuegos y sus frases se leen sin acercarse; las tarjetas, «Sacar», «Esperar» y «Servir» responden al dedo a la primera, y un toque gasta un solo turno; un paso apagado dice qué le falta sin gastar turno; el aviso no tapa ningún botón; al quemarse algo, «Seguir» vuelve atrás y devuelve los turnos; el icono y el botón atrás no hacen nada; guardar y cargar a mitad empieza el intento otra vez; las once fotos se ven y se distinguen; la intro se lee sobre la calle y el fundido a la cocina no come el primer toque.
- [ ] **M7i · Arte de la cita de Nino (v1.2, probar en Android; `jump cap2_citas_prueba`):** los cinco CG y la calle se ven bien en la pantalla del teléfono; en `cg_nino_mancha` la huella se ve por encima de la caja; la escalera de la despedida cálida sale dorada, sin velo gris; las tres líneas del verdulero sobre el pelo corto caben y se leen sobre `cg_nino_regateo`.
- [ ] **M7j · Tarjetas del Cap. 2 (v1.2, probar en Android; `jump cortinillas_cap2_prueba`, todas seguidas):** arrancan sin tirones ni espera larga y el sonido cae con la imagen; un toque las corta; en el mapa, el toque que elige a la hermana no se lleva la tarjeta de Encuentro; mandar la app al fondo y volver no las deja colgadas; con la Música silenciada en Opciones se siguen oyendo, y con el Sonido silenciado no; la del final malo no suena. En inglés, los títulos caben en su papel.
- [ ] **M7k · Apertura del Cap. 2 (v1.2, probar en Android; `jump cap2_apertura`):** con `$ e6_domingo = "dormir"`, empieza a oscuras con el chat y el celular vibrando, y después él despierta; la tarjeta «Capítulo 02» sale al final, tras la foto; al terminar el Cap. 1 sigue su menú, con la cinta «Capítulo 2» (las seis se tocan bien y no pisan el logo), y el del álbum sale al volver al menú después de la apertura; con la Música silenciada, los jingles del Cap. 1 se oyen y no suenan demasiado fuertes.
- [ ] **M7l · Minijuegos de Nino y Miku en inglés (v1.2, probar en Android; `jump mj_probar_nino_cap2` y `jump mj_probar_miku_cap2`):** las ocho tarjetas de la receta en media y asistida sin texto cortado; los dos fuegos con su aviso; la lista de ocho errores y sus motivos, dentro de su fila; los botones «Let Miku taste it», «Last castella» y los tres del cierre.
- [ ] **M7m · Arte de la cita de Itsuki (v1.2, probar en Android; `jump cap2_citas_prueba` y `jump mj_probar_itsuki_cap2`):** los cinco CG y la calle se ven bien en el teléfono; en `cg_itsuki_tachado` la palabra sin tachar y en `cg_itsuki_pincho` las dos manos quedan por encima de la caja; la calle de noche muestra los farolillos encendidos justo sobre los apagados, sin borde doble ni quedar demasiado oscura; el minijuego carga esa noche sin tirones y sus textos se leen.
- [ ] **M7n · Víspera con collages y acuario (v1.2, probar en Android; `jump cap2_vispera`, con dos o tres `<h>_visitada_cap2 = True`):** cada página abre, pega sus fotos en su sitio y vuelve a la sala sin tirones; la caja no tapa las fotos; la música cambia a la de la cita y vuelve; el papel de la cuenta no tapa las opciones; con «Rápido», no salen Itsuki, Miku ni Yotsuba. En `jump cap2_apertura`, el tema del acuario suena sin cortes hasta el tren.
- [ ] **M7o · Cumpleaños 1 (v1.2, probar en Android; `jump cap2_cumpleanos`, con dos `<h>_rama_cap2 = "calida"` para el clima «invitado» y sin ellas para «amigo»):** sale el aviso del punto de control y la tarjeta «5 de mayo»; tras «Cinco deseos» vuelve la música; la cinta dice «Departamento Nakano»; el álbum abre, pega sus cinco fotos, enseña el hueco y los siete nombres por encima de la caja y se cierra sin tirones; `jump regalo_prueba`: las cinco cajas y los cuatro daños de la de Yotsuba van fluidos y suenan a tiempo; «Atrás», guardar y cargar en mitad del álbum y de un regalo.
- [ ] **M7q · Pulido del cumpleaños 1 (v1.2, probar en Android; `jump cap2_cumpleanos`):** los saludos de dos personajes no se enciman ni se cortan en una pantalla estrecha; la música pasa sin cortes por `hogar` (foto de Nino), `caos` (solo pastel tibio), `yotsuba` (su caja) y vuelve a `cumpleanos`.
- [ ] **M7r · Cumpleaños 2 (v1.2, probar en Android; `jump cap2_cumple_g12`, una partida con tres `<h>_visitada_cap2 = True` y `<h>_rama_cap2 = "calida"`, y otra sin citas):** sale el aviso del punto de control; los minijuegos entran y salen sin cortes, y el de Nino empieza en la calle; la cocina a oscuras de Itsuki se distingue con el brillo bajo; con el fondo negro de Yotsuba se leen bien las voces; la cinta «Departamento Nakano · Noche» sale al anochecer y otra vez al volver a la sala desde la cocina o la calle; al encenderse la luz de la cocina, su cinta no se repite; «Atrás», guardar y cargar antes y después de un minijuego.
- [ ] **M7r · Minijuego de Ichika del Cap. 2 (v1.2, probar en Android; `jump mj_probar_ichika_cap2`):** las frases, las tarjetas y los nombres se leen sin acercarse; se distinguen las de la sala (papel crema) y las de la cocina (azul); la primera vez, las pistas de abajo dicen qué tocar; tras un fallo, sale en rojo lo que dice el aviso y se quita al mover algo; los diez iconos se reconocen y no tapan el nombre; tocar una tarjeta ilumina su fila y tocar la casilla la coloca, a la primera; una ocupada se intercambia; las que llevan cinta no se mueven; en difícil, la frase tachada y la nueva se distinguen; en asistida, los choques en rojo y el ✓ salen al momento; el aviso no tapa «Así queda» y un doble toque no gasta dos oportunidades; los tres botones del cierre se aciertan; el icono y el botón atrás no hacen nada; guardar y cargar a mitad empieza el intento otra vez.
- [ ] **M7s · Arte de la víspera (v1.2, probar en Android; `jump cap2_vispera`):** la sala y los cuatro CG se ven bien en el teléfono y entran sin tirones; las cinco cajas, la entrada azul y el sobre verde quedan por encima de la caja (el llavero de Yotsuba queda tapado a medias: se acepta); los cuatro salen en la Galería con su título; el reloj de la sala marca 8:54, 9:35 al irse Yotsuba y 9:55 al salir Isanari, sin que se note el recorte. En el Cap. 1, el sobre del banco (`jump cap1_interconexion_5`) y la llegada a casa del despido temprano (`jump final_malo_beat`) pasan en la sala y la cinta «Casa de los Uesugi» sale una vez; una partida de la v1.1 guardada en esas escenas carga.
- [ ] **M7t · Cumpleaños 3 y chat (v1.2, probar en Android; `jump cap2_cumple_g13`):** los dos climas; con los tres beats cálidos y sin ellos; los regalos de Maruo; la foto entra debajo de las cuatro esquinas; el chat cambia de nombre y el encabezado no se corta con un nombre de 16 letras; las tres respuestas se escriben y se envían; la página del 15 de abril se escribe renglón a renglón y la tapa se cierra; `main_theme_2` no se corta.
- [ ✅] **M8 · Ayuda:** teclas y ratón (las teclas Re Pág/Av Pág cruzadas son una errata del español anotada en ERRATAS_ES (en el repo The_Fifth_Choice_Cap1)).
- [ ✅] **M9 · Acerca de:** créditos con enlaces y «Version …».
- [ ✅] **M10 · Extras → Gallery:** títulos de los CG y «CGs UNLOCKED».
- [ ] **M10b · Collages en la Galería (v1.2, probar en Android):** en la pestaña de cada hermana, su collage del beat de casa entre el fracaso y el examen; un toque completa la animación y otro cierra; con Transiciones apagado sale ya compuesto; los cinco títulos, en inglés después de T-UI.
- [ ] **M10c · Collages de la víspera en la Galería (v1.2, probar en Android):** en «Capítulo 2 · Escenas animadas» (U14); bloqueado hasta verlo en la víspera; un toque completa la animación y otro cierra; la 5.ª foto, solo si se vio la cita cálida; la nota a mano, en inglés después de T-UI y sin salirse del papel.
- [ ] **M10d · Galería del Cap. 2 (v1.2, probar en Android):** «Capítulo 2» se despliega y se pliega con un toque; los dos botones de dentro se aciertan bien con el dedo en un celular pequeño; las páginas de los CG y la segunda de cada hermana; lo no visto y lo que no tiene dibujo, «???»; «El álbum de los cumpleaños», los regalos (los cinco de él y, tras verlos en la partida, los cinco de Maruo) y el cierre, «¿Qué le regalamos?»: un toque completa y otro pasa o cierra, sin tirones; al actualizar desde la v1.1 siguen sus CG
- [ ✅] **M11 · Extras → animaciones:** tarjetas de capítulo y tarde, encuentros, tardes Warm/Lukewarm/Cold, entradas y salidas de los
  minijuegos, «Time to Decide», cierre, «End of Prologue» (cabe en su tarjeta).
- [✅ ] **M12 · Extras → repetir secciones:** PROLOGUE, CHAPTER 01 y la semana («Replay a section. Your saves won't change.»).

---

## 8. Android (pantalla pequeña)

Simulación en el PC (PowerShell; la variable solo dura en esa ventana):

```powershell
$env:RENPY_VARIANT = "small touch mobile android"
& "C:\Users\PERSONAL\Desktop\renpy-8.5.3-sdk\renpy.exe" "C:\Users\PERSONAL\Desktop\The_Fifth_Choice\The Fifth Choice"
```

Con esa variante la letra del diálogo pasa de 34 a 42 px. La línea inglesa más larga tiene 100 caracteres y la española más
larga 126, así que el riesgo está en los nombres largos, no en el diálogo con «Futaro».

- [✅ ] **A1 · Nombre de 16 caracteres** (el máximo, p. ej. «Maximilian-Josef») y jugar el prólogo: las líneas con `[mc]` siguen en 2 líneas.
  La más larga sin nombre está al principio del prólogo: «On the couch, a third girl—same face, again—was reading…».
- [✅ ] **A2 · Botones de opción y tarjetas de decisión** (las tarjetas crecen hasta 5 líneas). Las opciones más largas son la fría
  del beat de Nino («Then stop picking up everyone else's pieces and take care of your own.») y la fría de Ichika.
- [✅ ] **A3 · HUD:** «Classroom · Friday Afternoon» y «[tiempo] left».
- [✅ ] **A4 · Mapa de tardes, chat, boletín y barra de progreso.**
- [ ✅] **A5 · Reglas de los 5 minijuegos** y sus botones táctiles.
- [✅ ] **A6 · Guardar/Cargar** (fechas) y **Opciones → LANGUAGE.**
- [✅ ] **A7 · Créditos y «To be continued...».**
- [ ✅] **A8 · En un teléfono real** con la APK de F1: prólogo hasta el primer menú, una tarjeta de decisión y un minijuego.

---

## 8 bis. Idiomas, Guía y ocultar (U17–U19), en Android real

- [ ] **A9 · Instalación limpia:** elegir English → el aviso y el menú salen en inglés → cerrar y abrir → no vuelve a preguntar.
- [ ] **A10 · Cambiar de idioma** desde la bandera del menú y desde Opciones.
- [ ] **A11 · Abrir la Guía** y leer sus tres pestañas (Buttons, Menus, Save).
- [ ] **A12 · Ocultar la interfaz** en un diálogo, en una decisión y con el chat abierto: un toque la devuelve.
- [ ] **A13 · Sonido del Capítulo 2 (AU02):** con el altavoz del teléfono se oyen los efectos nuevos (silbato, llavero, interruptor) y `tregua`, a media voz, en la Grieta de una cita. Al minimizar y volver, sigue la misma pista.

---

## 9. Cierre (E2)

- [✅] Todo lo reportado, corregido.
- [✅] `python tools/revisar_traduccion.py` → 0 avisos.
- [✅] Lint de Ren'Py sin errores y con los mismos bloques en el juego y en la traducción.
- [✅] Progreso actualizado en `docs/PLAN_TRADUCCION_Y_ENCUESTA.md`, commit y push.

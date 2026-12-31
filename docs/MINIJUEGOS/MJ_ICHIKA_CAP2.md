# I2 · El horario de la fiesta (Ichika, Cap. 2)

Diseño de M01b (23/12/2026). Programado en M06a (29/12/2026: `i2`, `game/10_mj_ichika_cap2.rpy`). Pulido en
M06b (30/12/2026), con los textos ya revisados. Marco: `MARCO_COMUN.md`. **Si este documento y el código no coinciden, manda el
código.**

## 1. En una línea

Todas quieren hacer algo a la vez y el jugador coloca las actividades por media hora y lugar sin que
nadie tenga que estar en dos sitios. **Verbo: lógica.** Sin reloj.

## 2. De dónde sale

- **De su beat:** en el restaurante, Ichika cuadró la Golden Week de cabeza. Aquí lo cuadra él
  y ella solo dice quién choca. El «dato cambiado» de difícil es el del torneo de Yotsuba («no es
  el 1, es el 2»): un guion no se recalcula, un horario sí.
- **De su cita:** ella dirige y él hace lo que puede. Por eso el fondo es el escenario de «La
  escena» con solo el foco, `bg_salon_actos_una_luz` (ya existe). Lo justifica una frase suya:
  «Imagínate un escenario.» La fiesta sigue siendo en el departamento: las filas son la sala y
  la cocina.
- Solo se juega si la cita del Cap. 2 fue cálida. Clave: `i2`.

## 3. Qué ve y qué hace el jugador

- **Arriba, las frases** de las hermanas (2, 3 o 4), en dos columnas y siempre a la vista. Cada
  una lleva delante el motivo y el nombre de quien la dice.
- **En el centro, el horario:** una columna por media hora y dos filas, SALA y COCINA.
- **Abajo, las tarjetas** por colocar, en dos filas como el tablero: SALA y COCINA. Cada una dice la
  actividad y quién va, con el motivo y el nombre entero en su color (hasta M06b eran dos letras, y
  «Yo» y «Mi» se leían como palabras). El lugar lo dice el papel: crema, sala; azul, cocina. Sin
  chibis en el tablero.
- **Botón «Así queda»:** apagado hasta que no quede ninguna tarjeta abajo.
- **En el primer intento,** la franja de avisos dice qué tocar («Toca una de las tarjetas de abajo.» y
  «Ahora toca una hora de la sala.» o «de la cocina.») hasta colocar la primera.

**Cómo se mueve:** toca una tarjeta y se iluminan las casillas de su lugar; toca una y se coloca.
Si estaba ocupada, se intercambian. Todo se puede mover las veces que se quiera, gratis. Las
tarjetas ya puestas (media) van sujetas con washi en una esquina y no se mueven.

**Las reglas, en una línea cada una** (intro):
1. «Cada cosa dura media hora y va en su lugar.»
2. «Nadie puede estar en dos sitios a la vez.»
3. «Y lo que ellas pidan, se cumple.»

**Las horas:** en las columnas, siempre 4:00 y 5:00; en las frases, los cambios y los avisos, la hora
en punto va corta («a las 4», «a las 5»). Por dentro son números de columna (0 a 3): el texto sale de
`I2_HORAS`, el único sitio que se toca si cambia la hora de la fiesta.

HUD: COLOCADAS n / N (tarjetas) y OPORTUNIDADES (destellos). Sin recurso.

## 4. Acierto y fallo

- **Acierto:** al pulsar «Así queda» no hay choques y se cumplen todas las frases.
- **Fallo:** se pierde una oportunidad e Ichika señala **una sola cosa**, en este orden:
  1. el primer choque de personas, por orden de hora: «Itsuki está en la sala y en la cocina. A las 5.»;
  2. si no hay, la primera frase sin cumplir, de arriba abajo: «Nino pidió los platos a las 4:30.»

  Avisa ella, así que de lo suyo habla en primera persona: «Yo estoy en la sala y en la cocina. A las
  4:30.», «Yo pedí el karaoke antes que el baile.» **Eso mismo, y nada más, se marca en rojo** (las dos
  tarjetas y el nombre, o la frase) hasta que se mueve algo. Vale en los tres niveles: repite lo que
  acaba de decir el aviso, no da más información (M06b, aprobado por Adrian; `marcar` no cambia).

  El tablero se queda como estaba. «Así queda» no responde hasta que se mueve algo: un doble clic no
  cuesta otra oportunidad.
- Sin oportunidades se pierde el intento; el siguiente trae otro horario del mismo nivel, nunca
  el que se acaba de perder. Sin puntos de control.
- **El cambio (difícil):** al acertar, una hermana cambia su hora. Su frase se tacha y sale la
  nueva, con borde rosa; el tablero no se toca y hay que recolocar. Se conservan las oportunidades que queden.

## 5. Niveles

| `MJ_PARAMS["i2"]` | Asistida | Media | Difícil |
|---|---|---|---|
| `horario` (número: 0, 1, 2) | 0 | 1 | 2 |
| Horas | 3 (4:00, 4:30 y 5:00) | 4 (de 4:00 a 5:30) | 4 (de 4:00 a 5:30) |
| Tarjetas por colocar | 5 | 5, más 2 ya puestas | 7 |
| Frases | 2 | 3 | 4 |
| `marcar`: todos los choques en rojo y frases cumplidas con ✓, al momento, sin confirmar | sí | no | no |
| El cambio | no | no | sí |
| `oportunidades` | 5 | 4 | 3 |

Con `horario` como número, `mj_mezclar` da el medio camino sin código nuevo: de difícil (2 fallos)
se pasa a un horario de media con choques marcados y 4 oportunidades; de media, a uno de asistida
con 4.

Nivel base y caída tras un fallo: regla A del Cap. 2 (`MJ_YOTSUBA_CAP2.md` §6, CAP2_DEFINICION §9).

### Las diez actividades

| Sala | Van | Cocina | Van |
|---|---|---|---|
| Karaoke | Ic, Yo | Limonada | Yo, It |
| Cartas | Mi, It | Palomitas | Ic, It |
| Mímica | Ic, Ni | Fregar los platos | Ni, Mi |
| Baile | Ni, Yo | Té | Mi |
| Trivia de samuráis | Mi, Yo | Bocadillos | Ni, It |

Fuera a propósito: el pastel, los regalos, la comida de Nino y la foto. Ya tienen su escena en el
cumpleaños.

### Los nueve horarios

📌 = ya puesta. El hueco es la casilla que sobra.

**Asistida (4:00, 4:30 y 5:00)**

| | Frases | Solución · Sala | Solución · Cocina | Hueco |
|---|---|---|---|---|
| A1 | Miku: «La trivia, antes que los platos.» · Yotsuba: «¡La limonada, a las 4:30!» | 4:00 trivia, 5:00 karaoke | 4:00 bocadillos, 4:30 limonada, 5:00 platos | Sala, 4:30 |
| A2 | Yotsuba: «¡El karaoke, justo después del baile!» · Itsuki: «A las 4:30 no cuenten conmigo.» | 4:30 baile, 5:00 karaoke | 4:00 limonada, 4:30 té, 5:00 bocadillos | Sala, 4:00 |
| A3 | Yotsuba: «¡La trivia, justo después de la limonada!» · Miku: «La trivia, antes que el baile.» | 4:30 trivia, 5:00 baile | 4:00 limonada, 4:30 bocadillos, 5:00 palomitas | Sala, 4:00 |

**Media (4:00, 4:30, 5:00 y 5:30)**

| | Frases | Solución · Sala | Solución · Cocina | Hueco |
|---|---|---|---|---|
| M1 | Nino: «Los platos, a las 4:30.» · Ichika: «El karaoke, antes que el baile.» · Yotsuba: «¡A las 4:30 no cuenten conmigo!» | 4:00 mímica 📌, 5:00 karaoke, 5:30 baile | 4:00 té 📌, 4:30 platos, 5:00 bocadillos, 5:30 palomitas | Sala, 4:30 |
| M2 | Ichika: «Las palomitas, justo después de los platos.» · Itsuki: «Los bocadillos, antes que la limonada.» · Miku: «A las 5 no cuenten conmigo.» | 4:00 karaoke 📌, 4:30 trivia, 5:30 mímica | 4:00 platos 📌, 4:30 palomitas, 5:00 bocadillos, 5:30 limonada | Sala, 5:00 |
| M3 | Miku: «Los platos, justo después de las palomitas.» · Nino: «El baile, a las 4:30.» · Yotsuba: «¡A las 5:30 no cuenten conmigo!» | 4:00 mímica 📌, 4:30 baile, 5:00 karaoke | 4:00 limonada 📌, 4:30 palomitas, 5:00 platos, 5:30 bocadillos | Sala, 5:30 |

**Difícil (4:00, 4:30, 5:00 y 5:30), con el cambio**

| | Frases | Solución | El cambio | Solución nueva (en negrita, lo que se mueve) | Hueco |
|---|---|---|---|---|---|
| D1 | Itsuki: «A las 5:30 no cuenten conmigo.» · Yotsuba: «¡El karaoke, a las 5 no!» · Nino: «La mímica, a las 4.» · Ichika: «El karaoke y los bocadillos, a la vez.» | Sala: 4:00 mímica, 4:30 karaoke, 5:00 trivia. Cocina: 4:00 limonada, 4:30 bocadillos, 5:00 palomitas, 5:30 té | Nino: «La mímica no es a las 4. Es a las 4:30.» | Sala: **4:00 karaoke, 4:30 mímica**, 5:00 trivia. Cocina: **4:00 bocadillos, 4:30 limonada**, 5:00 palomitas, 5:30 té | Sala, 5:30 (igual tras el cambio) |
| D2 | Nino: «A las 4:30 no cuenten conmigo.» · Ichika: «El karaoke y el té, a la vez.» · Itsuki: «Las cartas, antes que las palomitas.» · Miku: «El té, a las 5:30.» | Sala: 4:00 trivia, 4:30 cartas, 5:00 baile, 5:30 karaoke. Cocina: 4:00 bocadillos, 5:00 palomitas, 5:30 té | Miku: «El té no es a las 5:30. Es a las 5.» | Sala: 4:00 trivia, 4:30 cartas, **5:00 karaoke, 5:30 baile**. Cocina: 4:00 bocadillos, **5:00 té, 5:30 palomitas** | Cocina, 4:30 (igual tras el cambio) |
| D3 | Nino: «Los platos, a las 5:30.» · Ichika: «La mímica, antes que las palomitas.» · Yotsuba: «¡El baile, antes que la trivia!» · Itsuki: «El baile y las palomitas, a la vez.» | Sala: 4:00 mímica, 4:30 baile, 5:00 trivia, 5:30 karaoke. Cocina: 4:00 té, 4:30 palomitas, 5:30 platos | Nino: «Los platos no son a las 5:30. Son a las 5.» | Sala: 4:00 mímica, 4:30 baile, **5:00 karaoke, 5:30 trivia**. Cocina: 4:00 té, 4:30 palomitas, **5:00 platos** | Cocina, 5:00 → 5:30 |

### Solución y pistas, comprobadas (23/12/2026)

Con dos buscadores independientes que prueban todas las colocaciones posibles:
- **Los nueve horarios, y los tres de después del cambio, tienen exactamente una solución.**
- **No sobra ninguna frase:** si se quita una cualquiera, hay más de una solución.
- **El hueco siempre es de Ichika:** a la hora de la casilla vacía, ella no está en ninguna tarjeta.
- Colocaciones sin choques entre las que hay que elegir: 6 en asistida, 12 en media y de 48 a 96
  en difícil.

**Qué significa cada frase.** Solo hay seis formas, y las frases nuevas tienen que usar una de ellas:

| Forma | Significado exacto |
|---|---|
| «X, a las 4:30» | En esa casilla |
| «X, a las 5 no» | En cualquier otra |
| «X, antes que Y» | En una media hora anterior; a la misma hora no vale |
| «X, justo después de Y» | En la media hora siguiente |
| «X y Y, a la vez» | A la misma hora, una en cada lugar |
| «A las 4:30 no cuenten conmigo» | Ninguna tarjeta de quien lo dice va a esa hora |

No usar «temprano», «al final», «cerca de» ni «cuando acabe»: valen para varias horas. Ichika nunca
dice «no cuenten conmigo»: descubriría el hueco antes del cierre.

`i2_autocomprobar()` (como `y3_autocomprobar`) repite estas comprobaciones en el juego: si alguien
cambia una frase o una hora, avisa.

Horas confirmadas (G11, 28/12/2026): la fiesta empieza a las 3 y G11 acaba casi a las 4.
Si cambian, se suma lo
mismo a todas y las soluciones no varían.

## 6. Cierre (sin respuesta mala)

Todo cuadra y queda una casilla vacía. Ichika le pone el dedo encima, como en el mantel: «¿Y este
hueco?»
- «Tuyo.»
- «De los dos.»
- «Déjalo vacío.»

`datos["hueco"]` = `ichika` / `dos` / `vacio`. Saltado: **leerlo con `datos.get("hueco")`**, porque
sin jugar `datos` queda vacío.

**Sirve con los tres beats** (`ichika_beat_cap2`): en el cálido repite el ensayo tachado; en el
tibio y el frío es la primera vez que él le deja un hueco. El minijuego no cambia: la diferencia la
pone G12.

## 7. Qué lee

- `rama_cap("ichika", 2)`: cálida.
- Los tres `*_beat_cap2`: el nivel base (regla A).
- `gesto_cap2["ichika"]`, **solo si vale `apunte`:** en la intro, el papel tiene una esquina
  doblada y la nota de él, «Toma 5: la buena». Una línea y cero reglas.

## 8. Qué escribe

`cumple_mj["ichika"]`, con `datos = {errores, horario, hueco}`: confirmaciones falladas en el
último intento, qué horario salió (para no repetirlo en el reintento) y la respuesta del cierre.

## 9. Extras

Su tarjeta en la pestaña «Capítulo 2», con el selector (`MJ_YOTSUBA_CAP2.md` §9): basta con añadir
`"ichika": "i2"` a `CUMPLE_MJ_JUEGO`. El Replay pasa `ui_estilo = "album"` e
`ichika_rama_cap2 = "calida"`. El cierre se juega igual.

## 10. Lo que no repite

- **De La máscara se cansa (I1):** ni reloj, ni barras de máscara y energía, ni elegir entre dos
  tarjetas, ni mantener pulsado.
- **De los otros cuatro del Cap. 2:**
  - Yotsuba (observación): aquí no se reconoce a nadie ni se toca a una hermana; se mueven
    actividades. Por eso no hay chibis en el tablero.
  - Nino (secuencia): no hay turnos ni nada que se queme, y dos cosas pasan a la vez.
  - Itsuki (memoria): todo está siempre a la vista.
  - Miku (deducción): aquí toda la información se da desde el principio.

## 11. Assets [NUEVO]

- **Nada obligatorio:** papel, washi, los motivos `ui/hud_icono_<h>.png` y el fondo
  `bg_salon_actos_una_luz` (A07, ya está).
- **Arte (A26, hecho el 30/12/2026): un icono por actividad, 10,** en `images/mj_i2/<clave>.png`, 256×256,
  fondo transparente: `karaoke`, `cartas`, `mimica`, `baile`, `trivia`, `limonada`, `palomitas`,
  `platos`, `te` y `bocadillos`. Ayudan a leer la tarjeta de un vistazo en el celular. Si falta
  alguno, su tarjeta sale solo con el nombre (`renpy.loadable`).
  Render en Tsubaki.2 Lite, 1:1, LoRA de las quintillizas a 0.3, sobre verde liso; se recorta con
  `recortar_icono.py` y se reduce. **Nada verde en el objeto** (el recortador lo borra: ni lechuga, ni
  menta, ni té verde), sin vapor y todo en una sola pieza (lo suelto se pierde). Prompt, con `[OBJETO]`
  de la tabla:

  ```
  masterpiece, best quality, absurdres, no humans, single object, game item icon, [OBJETO],
  centered, whole object inside the frame, three-quarter view, simple bold silhouette,
  thick dark outline, saturated colors, clean lineart, flat soft shading,
  plain solid bright green background, go-toubun no hanayome style
  ```

  | Clave | `[OBJETO]` | Elegido (ID de PixAI) |
  |---|---|---|
  | `karaoke` | `one karaoke microphone, round silver mesh head, hot pink handle, tilted diagonally` | 2095176697074203284 (1) |
  | `cartas` | `four playing cards fanned out and overlapping, red heart and black spade, dark blue card edges` | 2095176769916782388 (3) |
  | `mimica` | `two overlapping theater masks, smiling pink mask in front of a sad purple mask` | 2095176831170566285 (3) |
  | `baile` | `one shiny disco ball, big square mirror tiles, silver and violet reflections` | 2095176913869854958 |
  | `trivia` | `one samurai kabuto helmet, large golden crescent horns, black and red armor, front view` | 2095176975709471224 (3) |
  | `limonada` | `one tall glass filled to the brim with opaque bright yellow lemonade, lemon slice on the rim, red striped straw` | 2095177094883430823 (3) |
  | `palomitas` | `one red and white striped popcorn box overflowing with golden buttery popcorn, popcorn piled together` | 2095177275983891254 |
  | `platos` | `stack of three blue plates with white soap foam and a yellow sponge on top` | 2095177418131787341 |
  | `te` | `one round reddish brown clay japanese teapot with side handle` | 2095177484130483631 (2) |
  | `bocadillos` | `one triangular sandwich, white bread, thick layers of pink ham, yellow egg and red tomato` | 2095177534278091829 (3) |

- Pendiente: chibi de calle de Ichika para la columna (A11–A12).
- **Medidas** (área de 1440×820, desde M06b): frases, y 112–258 (dos por fila, 714×46; la tercera fila es
  para el cambio); horas, y 274; sala, y 296–428; cocina, y 436–568; tarjetas por colocar, sala y 588–704 y
  cocina y 712–828; botón, y 846–926. Casillas de 316×132 y tarjetas de abajo de 316×116. En la tarjeta,
  la actividad va a 32 y los nombres a 26; con icono (64×64), la actividad baja a 26 y cabe en una
  línea (en otro idioma, en dos). Frases a 28: más grandes, las largas no caben con el nombre entero.
- **Texto nuevo** (para traducir, TB-4): 94 cadenas de `10_mj_ichika_cap2.rpy`, ya revisadas en M06b (la
  cuenta de 86 de M06a estaba mal: eran 89). Las frases con hora llevan `{}`; las de cambio, dos: la hora
  de antes y la nueva. Los cinco avisos de Ichika y su choque van en primera persona.

## 12. Ecos y texto que necesita G12

**Hecho el 29/12/2026 (G12, Mov. 8).** El texto definitivo es el del .rpy.

- **Antes:** todas hablan a la vez y nadie sabe qué toca. Ichika le pone un papel delante: «Hoy lo
  cuadras tú. Yo solo te digo quién choca.» Y para el fondo: «Imagínate un escenario.» **No decir
  que ella lo sacaría de cabeza:** en la cálida del beat le pidió que no lo contara.
- **Después, según `cumple_mj["ichika"]`:**
  - ganado sin errores: «Ni un choque. Te robo para el club.»;
  - ganado con errores: ella se ríe de quién estuvo en dos sitios a la vez;
  - saltado: lo cuadra ella en lo que él busca un bolígrafo.
- **`hueco`:** una línea en su momento, compatible con lo que ya siembra el beat (CAP2_DEFINICION §9):
  - beat cálido: se duerme en el sofá **en ese hueco**; con `dos`, a su lado; con `vacio`, nadie le
    pregunta nada;
  - beat tibio: alarga la mano hacia el bolígrafo para llenarlo, como siempre;
  - beat frío: es el único rato de la fiesta en que deja el plato.
- **Líneas de fallo:** las de `MJ_FALLOS["ichika"]` («Se quedó en blanco. Sonrió…») son de la máscara
  del Cap. 1. Las tres nuevas están en `MJ_FALLOS_CAP2["ichika"]` (C07b).

## 13. Cómo probar

`jump mj_probar_ichika_cap2` (consola, Shift+O), con la misma forma que el de Itsuki: primero
`i2_autocomprobar()` y después el minijuego con el álbum y la cita cálida; se elige el nivel, el
horario (uno de los tres de ese nivel, o al azar), el beat de Ichika y si él le apuntó la toma.

**Probado en M06a (29/12/2026, testcases en una copia, PC):** `i2_autocomprobar()` pasa, y se queja si se
cambia una hora, se quita una frase o se toca una solución; colocaciones sin choques: 6 en asistida, 12
en media y 96, 48 y 72 en difícil. Los nueve horarios ganados tocando tarjeta y casilla, los tres cambios
y los tres cierres; perder, reintentar con otro horario, 2 fallos (media con choques marcados y 4
oportunidades), 4 (asistida) y 6 («Que lo haga ella»); desde media, 2 fallos (asistida con 4). Soltar,
intercambiar, tarjetas fijas y doble clic; atrás y saltar bloqueados; guardar y cargar a mitad
(el intento empieza otra vez desde la intro, como en los demás, y el horario puede ser otro); con y sin
Transiciones; modos asistido y saltar; «Saltarlo»; Extras y volver; variante táctil; iconos de prueba en
cuatro de las diez actividades. `cumple_mj["ichika"]` bien escrito y `e6_mj` intacto. Lint sin avisos de
este archivo.
**Sin comprobar:** un teléfono real y el sonido de oído.

**Probado en M06b (30/12/2026, testcases en una copia, PC):** `i2_autocomprobar()`; los nueve horarios
ganados tocando tarjeta y casilla, con los tres cambios y las tres respuestas del hueco; el choque de otra y el
de Ichika, la frase sin cumplir y la marca roja, que se quita al mover; triple toque en «Así queda» (cuenta un
error); perder seis veces (medio camino, asistida y «Que lo haga ella», con las tres líneas de G12); «Saltarlo»
y los modos asistido y saltar; atrás bloqueado; guardar y cargar a mitad; Extras; dentro de la fiesta, con cita
cálida, ganado sin errores y con «De los dos.»; variante táctil; iconos de mentira. Lint sin avisos de este
archivo. **Con los iconos de A26** (el mismo día): siete de los nueve horarios, con los diez
iconos, y Extras; los nombres caben en una línea. **Sin comprobar:** un teléfono real y el sonido de oído.

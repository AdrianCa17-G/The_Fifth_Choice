# M4 · ¿Qué le pasó al pastel? (Miku, Cap. 2)

Diseño de M01b (23/12/2026). Programado en M07a (vie 25/12/2026, adelantada del 5 de enero;
`game/10_mj_miku_cap2.rpy`). Pulido en M07b (mismo día, adelantada del 6 de enero), con los textos ya revisados.
Marco: `MARCO_COMUN.md`. **Si este documento y el código no coinciden, manda el código.**

## 1. En una línea

A Miku le salen mal las castellas y el jugador averigua qué falló por las señales que dejó cada
error. **Verbo: deducción.** Sin reloj.

## 2. De dónde sale

- **De su beat:** la castella, los 230 grados, los huevos poco batidos, los dos frascos blancos de
  Nino y «¿Y si lo abro un poquito?».
- **De su Grieta:** «Mientras no lo pruebe, todavía puede estar bueno.» Aquí **prueba ella**, y lo
  que nota es una pista.
- **De su cita:** Miku examina las castellas fallidas como piezas de museo, en una vitrina y con su
  cartel. Por eso el fondo es `bg_museo_sengoku` (ya existe).
- **No es el pastel de la mesa.** Son castellas nuevas, en moldes pequeños para que salgan rápido.
  Así el juego es el mismo venga el pastel de un beat cálido, tibio o frío (§12).
- Solo se juega si la cita del Cap. 2 fue cálida. Clave: `m4`.

## 3. Qué ve y qué hace el jugador

- **A la izquierda del área, la vitrina** con la castella y su cartel, que se va llenando:
  1. **Por arriba:** se ve al salir (negra, hundida, pálida o «bien»).
  2. **Por dentro:** al tocar **«Cortar»** (cruda, seca, apretada o «bien»).
  3. **Sabor:** al tocar **«Que la pruebe Miku»**. Dice una de tres: «Está salada.», «No sabe a
     nada.» o «De sabor, bien.» El cartel lo apunta.
- **A la derecha, la lista de lo que pudo fallar**, siempre a la vista: cada fila con su error y sus
  señales. Se tocan los culpables; otro toque los quita.
- **Arriba de la lista, cuántos fueron:** «Fue 1 cosa.» / «Fueron 2 cosas.»
- **Botón «Fue eso»:** apagado hasta que se ha cortado, probado y elegido ese número. También se apaga
  con la respuesta que acaba de fallar (M07a): un doble clic costaría otra oportunidad.
- **Bajo el número, una línea que dice qué toca hacer** (M07a): cortarla y probarla, elegir, o quitar
  lo que sobra. Tras un fallo, mientras la respuesta marcada sea la que falló (M07b): «Eso no fue.
  Cambia tu respuesta.»
- «Cortar» y «Que la pruebe Miku» van en el orden que se quiera.

**La regla, en una línea** (intro): «Cada error deja siempre todas sus señales. Si falta una, no fue
ese.»

**Al acertar,** lo que falló queda **arreglado**: se tacha de la lista, no vuelve a fallar y Miku
dice por qué pasó (§5): los motivos salen en su globo, uno detrás de otro, y se quedan escritos en la
fila tachada. El jugador pasa a la siguiente con «Siguiente castella», y a la dorada con «Sacar la
última» (M07a: con dos motivos, pasar solo no daba tiempo a leer).

La intro sale solo en el primer intento.

HUD: CASTELLAS n / 3 y OPORTUNIDADES (ecualizadores). Sin recurso.

## 4. Acierto y fallo

- **Acierto:** señalar exactamente los culpables de esa castella.
- **Fallo:** se pierde una oportunidad y Miku da **una sola razón**, en este orden:
  1. si alguno de los elegidos habría dejado una señal que no está: «Si fuera la harina, estaría
     seca. Y no lo está.»;
  2. si no, una señal que queda sin explicar: «Eso no explica lo negro.»

  La castella no cambia y la elección se queda como estaba. El aviso sigue en pantalla hasta que se
  cambia la elección (sin reloj). Está comprobado que toda respuesta
  equivocada tiene una de las dos razones.
- Miku nunca dice «una de las dos está bien»: invitaría a probar parejas.
- Con la castella tapada, no nombra señales de arriba.
- Sin oportunidades se pierde el intento; el siguiente trae otra partida del mismo nivel, nunca la
  que se acaba de perder. Las oportunidades son por intento. Sin puntos de control. Al perder se ve la
  última razón y «Seguir»; la solución no se enseña.

## 5. Niveles

| `MJ_PARAMS["m4"]` | Asistida | Media | Difícil |
|---|---|---|---|
| `partida` (número: 0, 1, 2) | 0 | 1 | 2 |
| Culpables por castella | 1 · 1 · 1 | 1 · 2 · 2 | 2 · 2 · 2 |
| Sospechosos en la lista | 5 | 8 | 8 |
| `senales`: al tocar un sospechoso se iluminan en el cartel las señales que dejaría | sí | no | no |
| La segunda, tapada con azúcar | no | no | sí |
| `oportunidades` | 5 | 4 | 3 |

**Tapada con azúcar:** el cartel dice «Por arriba: tapada con azúcar. No se ve.» Hay que deducirlo
con lo de dentro y el sabor. Es lo que ella hace en el beat tibio («Lo negro lo tapo con azúcar y no
se nota»).

Con `partida` como número, `mj_mezclar` da el medio camino sin código nuevo: de difícil (2 fallos)
se pasa a una partida de media con `senales` y 4 oportunidades; de media, a una de asistida con 4.

Nivel base y caída tras un fallo: regla A del Cap. 2 (`MJ_YOTSUBA_CAP2.md` §6, CAP2_DEFINICION §9).

### Los ocho errores

| Clave | Error | Señales | Al acertar, Miku: |
|---|---|---|---|
| `horno` | Horno a 230 | negra · cruda | «Nino lo dejó así para su comida. Esta va a 160. Sin prisa.» |
| `abrir` | Abrir el horno para mirar | hundida · cruda | «Solo quería ver cómo iba.» |
| `antes` | Sacarla antes de tiempo | pálida · cruda | «Quise que saliera rápido.» |
| `demas` | Dejarla demasiado tiempo | negra · seca | «Te estaba contando lo de Kawanakajima.» |
| `huevos` | Huevos poco batidos | hundida · apretada | «Se me cansó el brazo.» |
| `harina` | Demasiada harina | seca · apretada | «Se me fue la mano.» |
| `azucar` | Poco azúcar | pálida · no sabe a nada | «No quise pasarme.» |
| `frasco` | Sal en vez de azúcar | salada | «Nino cambió los frascos de sitio.» |

Los motivos importan: en el beat cálido y en el frío, Miku ya sabe lo de los 230 grados y cuál es el
frasco. Que el horno lo dejara Nino y que los frascos hayan cambiado de sitio evita que parezca que
no aprendió.

Las palabras de las señales son siempre las mismas en el cartel, en la lista y en los avisos. No usar
sinónimos («quemada», «blanca», «densa»): el jugador tiene que poder compararlas.

El aviso de `frasco` es «Si fuera la sal, estaría salada. Y no lo está.»

### Las nueve partidas

**Asistida** (entre paréntesis, los dos sospechosos que nunca son)

| | 1.ª | 2.ª | 3.ª |
|---|---|---|---|
| A1 (`abrir`, `antes`) | `horno`: negra · cruda · bien | `frasco`: bien · bien · salada | `huevos`: hundida · apretada · bien |
| A2 (`horno`, `demas`) | `abrir`: hundida · cruda · bien | `harina`: bien · seca y apretada · bien | `azucar`: pálida · bien · no sabe a nada |
| A3 (`harina`, `horno`) | `demas`: negra · seca · bien | `antes`: pálida · cruda · bien | `frasco`: bien · bien · salada |

**Media**

| | 1.ª | 2.ª | 3.ª |
|---|---|---|---|
| M1 | `frasco`: bien · bien · salada | `horno` + `huevos`: negra y hundida · cruda y apretada · bien | `abrir` + `azucar`: hundida y pálida · cruda · no sabe a nada |
| M2 | `horno`: negra · cruda · bien | `abrir` + `azucar`: hundida y pálida · cruda · no sabe a nada | `demas` + `huevos`: negra y hundida · seca y apretada · bien |
| M3 | `harina`: bien · seca y apretada · bien | `abrir` + `azucar`: hundida y pálida · cruda · no sabe a nada | `antes` + `huevos`: hundida y pálida · cruda y apretada · bien |

**Difícil** (la 2.ª, tapada)

| | 1.ª | 2.ª, tapada | 3.ª |
|---|---|---|---|
| D1 | `horno` + `huevos`: negra y hundida · cruda y apretada · bien | `harina` + `frasco`: no se ve · seca y apretada · salada | `abrir` + `azucar`: hundida y pálida · cruda · no sabe a nada |
| D2 | `antes` + `huevos`: hundida y pálida · cruda y apretada · bien | `demas` + `harina`: no se ve · seca y apretada · bien | `abrir` + `azucar`: hundida y pálida · cruda · no sabe a nada |
| D3 | `antes` + `azucar`: pálida · cruda · no sabe a nada | `demas` + `frasco`: no se ve · seca · salada | `horno` + `huevos`: negra y hundida · cruda y apretada · bien |

Orden de cada celda: por arriba · por dentro · sabor.

### Solución y pistas, comprobadas (23/12/2026)

Con un programa que prueba todas las respuestas posibles en cada castella, con la lista tal como
queda después de tachar lo arreglado:
- **Las 27 castellas tienen exactamente una respuesta** con el número de culpables que se dice,
  también las tres tapadas.
- **El número tiene que verse siempre.** Sin él, algunas tendrían dos respuestas: negra, hundida,
  cruda y apretada también encaja con `horno`, `abrir` y `huevos` juntos.
- **Se piensa, no se tacha sin más:** en media y difícil, diez de las quince castellas con dos
  culpables dejan tres sospechosos posibles, y solo una pareja lo explica todo.
- Ninguna castella sale con señales que se contradigan (negra y pálida, cruda y seca, salada y sin
  sabor).
- D1 empieza con el pastel del beat, sin la sal.

`m4_autocomprobar()` (como `y3_autocomprobar`) repite estas comprobaciones en el juego: si alguien
cambia una señal o una partida, avisa.

## 6. Cierre (sin respuesta mala)

La última sale dorada. Miku la pone en la vitrina con el cartel en blanco y le da el lápiz: «Falta
el cartel.»
- «Hecha por Miku.»
- «Hecha por los dos.»
- «Se ruega tocar.»

`datos["cartel"]` = `miku` / `dos` / `tocar`. Saltado: **leerlo con `datos.get("cartel")`**, porque
sin jugar `datos` queda vacío.

Cierra su arco: siempre explica cosas que hizo otra gente, y esta la hizo ella.

## 7. Qué lee

- `rama_cap("miku", 2)`: cálida.
- Los tres `*_beat_cap2`: el nivel base (regla A).
- `gesto_cap2["miku"]`, **solo si vale `mapa`:** en la intro, las tres castellas van numeradas a lápiz,
  como él numeró las piezas en su mapa. Una línea y cero reglas.

El minijuego no lee `miku_beat_cap2` más que para el nivel: la diferencia entre los tres beats está en
la entrada que escribe G12.

## 8. Qué escribe

`cumple_mj["miku"]`, con `datos = {errores, partida, cartel}`: respuestas falladas en el último
intento, qué partida salió (para no repetirla en el reintento) y la respuesta del cierre.

## 9. Extras

Su tarjeta en la pestaña «Capítulo 2», con el selector (`MJ_YOTSUBA_CAP2.md` §9): basta con añadir
`"miku": "m4"` a `CUMPLE_MJ_JUEGO`. El Replay pasa `ui_estilo = "album"` y
`miku_rama_cap2 = "calida"`. El cierre se juega igual.

## 10. Lo que no repite

- **De El compás (M3):** ni música que seguir, ni notas, ni reflejos, ni concentración, ni combos.
- **De los otros cuatro del Cap. 2:**
  - Nino (secuencia): también hay cocina, pero aquí no se cocina: no hay pasos, fuegos ni turnos. Se
    investiga algo que ya salió mal, y en un museo.
  - Yotsuba (observación): no hay que reconocer nada; las señales están escritas. Lo difícil es
    saber qué las causó.
  - Itsuki (memoria): la lista y el cartel están siempre a la vista.
  - Ichika (lógica): allí se construye un horario que cumpla todo; aquí se busca la causa de algo
    que ya pasó.

## 11. Assets [NUEVO]

- **Arte de la castella (A26, hecho el vie 25/12/2026):** 13 archivos en `images/mj_m4/`, `.webp`,
  512×512, fondo transparente:
  - **Por fuera, 7:** `fuera_lisa`, `fuera_hundida`, las dos con `_negra` y `_palida`, y `fuera_azucar`.
  - **Por dentro, 6** (el corte de cerca, sin corteza): `dentro_bien`, `dentro_cruda`, `dentro_seca`,
    `dentro_apretada`, `dentro_cruda_apretada` y `dentro_seca_apretada`.
  - `fuera_lisa` y `dentro_bien` son de PixAI; las otras siete, ediciones de ChatGPT sobre ellas. Las
    negras y las pálidas se hicieron tiñendo **solo la tapa**, no con `matrixcolor`: con la castella
    entera negra, los lados dorados de la tapada delatarían que no lo es (D2 y D3 llevan `demas`).
  - A los cortes se les quitó la corteza dorada, que chocaba con la negra y la pálida.
- Las formas de color provisionales ya no están en el código. `m4_autocomprobar()` avisa si falta una
  imagen.
- **Tamaños de la lista (M07b):** nombre 28, señales 26, motivo de un error arreglado 24; las dos
  líneas de la fila, en 72 px (la segunda en y = 34). El motivo más largo (horno) mide 643 de 704 px.
- La vitrina y el cartel son de interfaz (`Solid`, papel y washi). El fondo de la vitrina es claro: en
  oscuro, la castella negra no se veía.
- Chibi de calle de Miku para la columna (A12).
- **Título:** «¿QUÉ LE PASÓ AL PASTEL?» tiene 23 caracteres y el más largo comprobado en la cinta,
  22 («CADENA DE CONVERSIONES»). **Cabe** (M07a, 25/12): en la cinta, en la entrada y en la tarjeta
  de Extras. Se queda. En inglés (27/12), «What Happened to the Cake?» cabe en los tres sitios.
- **Cambios de M07b** (ya en inglés desde el 27/12): «Abrir el horno para mirar», «Dejarla demasiado tiempo», «Sal en vez
  de azúcar», «Si fuera la sal, estaría salada. Y no lo está.», «Nino lo dejó así para su comida. Esta
  va a 160. Sin prisa.», «Nino cambió los frascos de sitio.» y «Eso no fue. Cambia tu respuesta.»
- **Texto del minijuego** (en inglés desde el 27/12): 8 errores, 8 señales, 3 frases de sabor, 8 motivos, los avisos de
  fallo, la regla y el cierre. Los avisos no se montan pegando trozos («Si fuera» + error): una
  frase entera por caso, para que se puedan traducir.

## 12. Ecos y texto que necesita G12

**Hecho el 29/12/2026 (G12, Mov. 9).** El texto definitivo es el del .rpy.

- **Antes, según `miku_beat_cap2`** (el pastel de la mesa ya se sirvió):
  - `calida`: se acabó y quiere repetirlo. «Otra. Pero esta vez no me ayudes con el horno.»;
  - `tibia`: todas beben mucha agua. Ella lo ve y por fin pregunta a qué sabía. Es la primera vez que
    prueba algo suyo. En G11 confesó que el pastel lo hizo ella y nadie le dijo lo malo que estaba. Aquí se
    entera;
  - `fria`: todas preguntan dónde lo compró. «Quedó mejor que el mío.» Quiere uno suyo, y esta vez no
    le pide a él la receta.
- **En los tres:** por qué el museo, en una línea: «Las piezas no se tiran. Se examinan.»
- **Después, según `cumple_mj["miku"]`:**
  - ganado sin errores: «Debiste venir con cartel.»;
  - ganado con errores: ella guarda la peor, «para la colección»;
  - saltado: la examina ella sola, en voz baja y hasta el final.
- **`cartel`:** una línea cuando la castella llega a la mesa: con `miku`, alguien lee su nombre en voz
  alta; con `dos`, Ichika pregunta quién es el otro; con `tocar`, Yotsuba ya la tocó.
- **Los huevos:** si Nino vuelve a quejarse de que faltan, sin cifra: esta ficha no fija cuántos usan.
- **Líneas de fallo:** las de `MJ_FALLOS["miku"]` («...Perdón.», «...Perd—», «...Otra vez.») sirven
  tal cual.
- Los textos de esta ficha son propuesta: los revisa Adrian al pulir M07b.

## 13. Cómo probar

`jump mj_probar_miku_cap2` (consola, Shift+O), con la misma forma que el de Itsuki: primero
`m4_autocomprobar()` y después el minijuego con el álbum y la cita cálida; se elige el nivel, la
partida (al azar o una de las tres de ese nivel) y si él le marcó el mapa.

**Probado en M07a (25/12/2026, testcases en una copia, PC):** las nueve partidas ganadas y los tres
finales del cartel; perder, reintentar con otra partida, 2 fallos (media con señales y 4
oportunidades), 4 (asistida) y 6 («Que lo haga ella»); la castella tapada, cuyos avisos no nombran lo
de arriba; atrás, rueda y saltar bloqueados; guardar y cargar a mitad y tras perder un intento;
Transiciones apagado; modos asistido y saltar; «Saltarlo» si ya se superó; Extras y volver; variante
táctil. `cumple_mj["miku"]` bien escrito y `e6_mj` intacto. `m4_autocomprobar()` pasa, y se queja si se
cambia una señal o una partida. Lint sin errores nuevos.
Repetido el mismo día con el arte de A26.
**Sin comprobar:** un teléfono real y el sonido de oído.
**Probado en M07b (25/12/2026, testcases en una copia, PC, normal y con la variante táctil):**
`m4_autocomprobar()`, las tres dificultades completas con su cierre, un fallo por nivel con la pista
nueva (y su vuelta atrás al cambiar la respuesta), la castella tapada y los ocho motivos en la lista
y en el globo, sin cortes. Lint sin errores de este archivo.
Al cargar a mitad, el intento empieza de nuevo (como en los demás) y la partida puede ser otra.

**Inglés (27/12/2026, adelanto de TB-4):** `tl/english/10_mj_miku_cap2.rpy`, con capturas en PC y el
revisor sin avisos; las temperaturas, con «°C» (`GLOSARIO_EN.md`). Las frases de Miku se repasan
después de RV3. Sin comprobar: un teléfono real.

# AU02 · Música y SFX del Cap. 2 (primera parte)

**Estado: aprobada, aplicada y escuchada por Adrian el 30/12/2026.** Queda la segunda parte (jue 14).

Lo que cambió al aprobarla:
- **Grieta:** opción B, sin que `tregua` le quite sitio a la pista de la cita.
- **Acuario:** Yotsuba también trae su tema al aparecer (apertura 747). `acuario` se queda en la víspera como guiño.
- **SFX nuevos:** los catorce del §7. Se rehicieron silbato, llavero, globo, crujido, soplido, aplausos (sin voces),
  interruptor, lata, monedas y cinta.
- **Montaña rusa:** la bajada lleva su propio ambiente, `amb_montana_rusa`, desde «Y bajamos.» hasta la banca (idea de Adrian). `caos` baja a 0.5 en ese tramo para que no la tape.
- **Corrección:** el pitido de «Pité» es la línea 8590, no la 8592.

- **Dentro:** inicio, apertura, hubs, las cinco citas, los tres beats, víspera y cumpleaños (G11 y G12).
- **Fuera, para la segunda parte:** conexiones, G13 y su chat, final malo, Prólogo y Cap. 1.
- **Después de esta tabla (02/01/2027):** el pudín del Mov. 13 pasa de `main_theme` a `main_theme_2` (el mismo archivo que `menu_cap2`), y G13 ya trae su música y sus efectos, sin escuchar: se revisan en la segunda parte.
- **Números de línea:** los de antes de aplicar los cambios. «Antes de 943» = la orden va justo encima de esa línea.
- **Vueltas:** a 4 s por línea; en las pistas con `<loop>` solo cuenta el trozo que se repite.

## 1. Lo que se decidió

1. **La Grieta:** opción B (§4).
2. **El acuario:** cada hermana trae su tema cuando le toca (§5). Deshace el «sin cortes» de C06, que daba casi 17 vueltas.
3. **Las ramas frías:** `derrota` en las cinco (§5).
4. **Volumen de `cotidiano`, `hogar` y `main_theme`:** más bajo en el Cap. 2, porque suenan más fuerte que el resto (§2).
5. **SFX:** los que ya existían (§6) y los catorce nuevos (§7).

| | Hoy | Con la propuesta (Grieta B) |
|---|---|---|
| Pista más repetida | `acuario`, 16,8 vueltas | `cotidiano` en el beat de Yotsuba, 3,3 |
| Entradas de música que pasan de 3 vueltas | 19 | 3 (de 3,2 a 3,3) |
| Tramos mudos de más de 5 líneas | 12 | 1 (Ichika, 6 líneas, a propósito) |
| Misma pista en tramos seguidos | `cumpleanos`, antes y después de «Cinco deseos» | Ninguna |

Medido con 1.500 partidas simuladas de hoy y otras 1.500 sobre una copia con los cambios.

## 2. Fase 1 · Lo que se oye

Los ánimos son de Earshot, que acierta más con los instrumentos que con el ánimo. Las medidas sí son exactas.

### Pistas

| Pista | Dura | Cómo suena | Entrada | Bucle |
|---|---|---|---|---|
| `hogar` | 234,7 s | Piano solo, melancólico y soñador | Tras 0,8 s | **13,7 s casi en silencio** al final; casi nunca llega |
| `cena` | 59,6 s | Guitarra acústica, romántica, grave | Directa | Se nota: hueco de 4,6 s por vuelta |
| `cotidiano` | 60,0 s | Piano alegre y juguetón | Tras 0,5 s | Se nota: hueco de 2,2 s por vuelta |
| `caos` | 172,5 s | Alegre, con metales y aire de jazz | Tras 0,4 s | Hueco de 4,9 s |
| `incomodo` | 145,6 s | Juguetona, ukelele, muy brillante | Sube en 1,5 s | Hueco de 2,1 s |
| `extraneza` | 105,6 s | Marimba y pizzicato, curiosa, sin prisa | Directa | Casi no se nota (0,7 s) |
| `descubrimiento` | 114,0 s | Caja de música y piano, tranquila y algo triste | Directa | Hueco de 3,2 s |
| `tregua` | 128,4 s | Cálida y melancólica, la más oscura | Directa y suave | Hueco de 5,7 s |
| `derrota` | 77,6 s | Piano triste con un fondo de esperanza | Tras 0,8 s | Hueco de 6,6 s |
| `guardia` | 109,6 s | Melancólica, con pizzicato | Directa | Hueco de 4,3 s |
| `contrato` | 137,2 s | Base de hip hop, grave | Directa | Limpio |
| `hub` | 72,1 s | Optimista, piano ligero | Directa | Casi limpio |
| `main_theme` | 218,0 s | Piano, emotivo | Directa | Casi limpio |
| `menu_cap2` | 191,5 s | Piano, emotivo | Directa | Limpio |
| `ichika_tema` | 72,5 s | Piano infantil y caja de música, juguetona | **Tarda 10 s en llegar a su nivel** | Limpio, pero baja 6 dB de golpe |
| `nino_tema` | 158,2 s | Lo-fi hip hop, mucho grave | Directa | **13,5 s casi en silencio** al final |
| `miku_tema` | 180,1 s | Piano melancólico | Directa | Casi limpio (1 s) |
| `yotsuba_tema` | 92,2 s | Pop optimista | Tarda 7 s en llegar a su nivel | Hueco de 3,9 s |
| `itsuki_tema` | 223,0 s | Piano solo, melancólico | Directa | Casi limpio (0,6 s) |
| `acuario` | 132,1 s | Sintetizador soñador, con pulso | Directa | Limpio; vuelve a 60 s |
| `cita_yotsuba` | 93,8 s | Aire de jazz, pizzicato, alegre | Sube en 3 s | Limpio; vuelve a 28 s |
| `cita_nino` | 161,4 s | Ukelele y marimba | Directa | Limpio |
| `cita_ichika` | 124,8 s | Caja de música y ukelele | Directa | Limpio |
| `cita_miku` | 142,0 s | Piano solo, melancólico y soñador | Directa | Limpio |
| `cita_itsuki` | 118,7 s | Lo-fi cálido con caja de música | Directa | Limpio; vuelve a 28 s |
| `cumpleanos` | 187,2 s | Optimista y cálida | Directa | Limpio; vuelve a 34 s |

### Avisos

- **Demasiado fuertes.** Casi todas están a −15 LUFS, el objetivo de GUIA_AUDIO §5. `cotidiano` y `hogar`
  están a −10,3 y `main_theme` a −12,7: saltan cada vez que entran. Se arregla con `volume 0.6` en las dos
  primeras y `0.75` en la tercera, solo en el Cap. 2. Normalizar los archivos cambiaría también el Cap. 1.
- **Más floja.** `derrota`, a −17,7 LUFS.
- **Peor calidad: `cita_miku`.** Casi no tiene nada por encima de 9 kHz; las otras cuatro citas llegan a
  15 kHz o más. Suena apagada, pero no rota. Conviene cambiarla por la versión buena.
- **Se parecen mucho:**
  - `main_theme` y `menu_cap2` (0,92), las dos de piano.
  - `derrota` con `menu_cap2` y con `cita_miku` (0,82).
  - `incomodo` con `cumpleanos` y con `caos` (0,72 y 0,71). Por eso no las pongo seguidas.
- **Cortadas:** ninguna. `estomago` pasa de 0 dB (+1,2) y puede distorsionar.

### Ambientes y efectos

- **`amb_reloj`:** bucle de 4 s, a −24 LUFS. En el beat de Yotsuba va a 0.4 y casi no se oye.
- **`amb_silencio_exterior`:** viento suave a −28 LUFS, muy flojo. **`amb_viento`:** 64 s, a −14 LUFS y con
  mucha subida y bajada; no se usa en el Cap. 2.
- **SFX:** se reconocen bien `camara`, `obturador`, `toque_puerta`, `portazo`, `puerta_cierra`, `mochila_suelo`
  y `lapiz_mesa`. Los más flojos son `correr` (−33), `pisadas_pista` (−32), `hoja` (−27,5) y `lapiz_mesa`
  (−27). El más fuerte es `taza_mesa` (−14).
- **`cort_*` (por encima):** picos entre −2 y −12 dB, ninguno cortado. `cort_completado_fria` es la más floja
  (−31 LUFS).

## 3. Fase 2 · Lo que pasa hoy

### Pistas con más de 3 vueltas

| Dónde | Pista | Líneas | Vueltas |
|---|---|---|---|
| Apertura 729 | `acuario` | 304-318 | 16,0-16,8 |
| Víspera 90 | `cena` | 59 con collages, 127 sin ellos | 4,0-8,5 |
| Víspera 1332 | `cena` | 23-99 | 1,5-6,6 |
| Cita de Yotsuba 83 | `cita_yotsuba` | 92-104 | 5,2-5,9 |
| Víspera 2613, 2327 y 2750 | `cena`, tras un collage | 76, 56 y 48 como mucho | 5,1, 3,8 y 3,2 |
| Beat de Ichika 96 | `cotidiano` | 71-75 | 4,7-5,0 |
| Cumpleaños 2730 y 3401 | `cumpleanos` | Hasta 201 y 135 | 5,0 y 3,3 |
| Cita de Itsuki 118 | `cita_itsuki` | 98-105 | 4,0-4,3 |
| Cumpleaños 5412 | `cotidiano` | 39-63 | 2,6-4,2 |
| Cumpleaños 715 y 891 | `cumpleanos` | 146-164 y 111-141 | 4,1 y 3,5 |
| Cita de Ichika 566, cálida | `ichika` | 70 | 3,9 |
| Víspera 1823 | `cotidiano` | 44-54 | 2,9-3,6 |
| Cumpleaños 9049 | `cena` | 48-50 | 3,2-3,4 |
| Beat de Yotsuba 71 | `cotidiano` | 43-49 | 2,9-3,3 |
| Cita de Yotsuba 619, cálida | `yotsuba` | 74 | 3,2 |

### Tramos sin música ni ambiente de más de 5 líneas

| Cita | La Grieta | Rama tibia | Rama fría |
|---|---|---|---|
| Yotsuba | 14 | — | 12 (parada del bus) |
| Ichika | 21 | — | 26 (hasta el final) |
| Nino | 9 | 8 (buscan la receta) | 16 (hasta el final) |
| Miku | 16 | — | 17 (hasta el final) |
| Itsuki | 15-17 | 15 (hasta el final) | 10 (hasta el final) |

Además, la Grieta del beat de Yotsuba son 32 líneas solo con un reloj que casi no se oye.

### Tu punto de partida, comprobado

- **`cena` en la víspera:** 127 líneas en el peor caso, no 121; con los collages de Nino e Ichika, 59.
- **`cotidiano` en los beats:** 43-49 (Yotsuba), 71-75 (Ichika) y 30-31 (Miku).
- **`acuario`:** confirmado, sin cortes.
- **`cumpleanos`:** entra de 6 a 8 veces por partida entre G11 y G12. Con la propuesta, de 7 a 9, pero en
  tramos más cortos y con otra pista en medio.
- **Las Grietas:** de 9 a 21 líneas, no 23.
- **Pistas que no llegan a entrar:** ninguna grave. Las más cortas son `hogar` en la fría de Yotsuba (5 líneas),
  `hogar` tras el tren (7) y `cotidiano` al día siguiente del beat de Yotsuba (7).

## 4. La Grieta: dos opciones para las cinco citas

| | A · Su pista, casi apagada | B · `tregua` a media voz (**recomendada**) |
|---|---|---|
| Qué se oye | `cita_<hermana>` se funde y vuelve a empezar a 0.25 | Silencio de 2 a 6 líneas y entra `tregua` a 0.5 |
| Cambio | El `stop music` pasa a `play music cita_<h> fadeout 2.0 fadein 2.0 volume 0.25` | El `stop` se queda y se añade `play music tregua fadein 2.0 volume 0.5` |
| A favor | No hay ni un momento mudo | Conserva el golpe. Las cinco Grietas comparten sonido y el beat de Miku ya usa `tregua` en la suya |
| En contra | Pierde el golpe, repite pista y la de Ichika sube a unas 3,5 vueltas | `tregua` suena una vez más por cita |

Dónde entraría `tregua` en la B:

| Cita | Silencio | Entra antes de | Justo cuando |
|---|---|---|---|
| Yotsuba | 2 líneas (570-575) | 583 | Lee el mensaje y se le apaga la sonrisa |
| Ichika | 6 líneas (500-510) | 515 | «La frase seguía. Faltaba la mitad.» |
| Nino | 3 líneas (567-571) | 573 | «La letra es suya.» |
| Miku | 4 líneas (480-492) | 494 | Se da la vuelta y ve las caras |
| Itsuki | 3 líneas (607-611) | 613 | «Todo menos una línea.» |

Después entra el tema de la hermana en el CG 4, como ahora.

## 5. Fase 3 · Música, escena por escena

Lo que no aparece se queda como está. Los cambios de pista llevan fundidos de 1 a 2 s.

### Inicio y apertura

| Línea | Qué pasa | Hoy | Propuesta | Por qué |
|---|---|---|---|---|
| inicio 31; apertura 229, 299, 354, 435, 483 | Cuarto de Futaro | `hogar` a 1.0 | `hogar` a 0.6 | Volumen |
| apertura 182 | Variante `dormir`: chat a oscuras | Silencio | **Igual** | Golpe a propósito: solo el chat |
| apertura 718 | Una línea en negro | Silencio | **Igual** | Golpe a propósito: 1 línea |
| apertura 729 | Llegan al vestíbulo | `acuario` | `acuario` (3 líneas) | Presenta el sitio |
| apertura 747 | «¡¡Aquíííí!!»: Yotsuba | `acuario` | `yotsuba` (41, 1,8) | Como las demás hermanas |
| apertura 969 | Ichika | `acuario` | `ichika` (39, 2,2) | Su primer encuentro del capítulo |
| apertura 1149 | Nino | `acuario` | `nino` (38, 1,0) | Igual |
| apertura 1336 | Miku | `acuario` | `miku` (39, 0,9) | Igual |
| apertura 1516 | Itsuki | `acuario` | `itsuki` (39, 0,7) | Igual |
| apertura 1705 | Raiha ante el gran tanque | `acuario` | `acuario` (39, 1,3) | Vuelve con el tiburón ballena |
| antes de apertura 2002 | Yotsuba y Raiha, el llavero | `acuario` | `yotsuba` (26, 1,1) | Es su escena |
| apertura 2092 | La foto | `acuario` | `acuario` (43, 1,6) | Cierra la visita |
| antes de apertura 2263 | El tren: «¿qué era yo para ellas?» | `acuario` | `hogar` a 0.6 | Es el tema de Futaro |
| apertura 2292 y 2297 | Llega a su cuarto | `stop` y `hogar` | Quitar el `stop`; `hogar if_changed` a 0.6 | Sigue la del tren |

### Hubs

Sin cambios: `hub` entra y sale bien.

### Cita de Yotsuba

| Línea | Qué pasa | Hoy | Propuesta | Por qué |
|---|---|---|---|---|
| antes de 304 | Montaña rusa (CG) | `cita_yotsuba` | `caos` (13 líneas) | Parte en dos las 5,9 vueltas |
| antes de 333 | Despierta en la banca | `cita_yotsuba` | Vuelve `cita_yotsuba` | Quedan 2,6 y 2,2 vueltas |
| 567 | La Grieta | Silencio | §4 | |
| 872-891 | Tibia: la espera solo | Viento a 1.0 | Viento a 2.0 | Casi no se oye |
| antes de 943 | Fría: parada del bus | Silencio | `derrota` (11 líneas) | 12 líneas mudas |
| 1113 | Fría: su cuarto | `hogar` a 0.8 | `hogar` a 0.6 | Volumen |
| 1068 y 1102 | Final cálido y tibio | Silencio | **Igual** | Golpe a propósito: 2 líneas |

### Cita de Ichika

| Línea | Qué pasa | Hoy | Propuesta | Por qué |
|---|---|---|---|---|
| 498 | La Grieta | Silencio | §4 | |
| antes de 863 | Fría: la frase le sale perfecta | Silencio | `derrota` (21) | 26 líneas mudas. Quedan 2 de golpe |
| antes de 914 | Cálida: el salón vacío (CG) | `ichika` | `cita_ichika` (22) | Su tema baja de 3,9 a 2,7 vueltas |
| antes de 1068 | Fría: últimas 2 líneas | Silencio | `stop` | Cierra como las otras ramas |
| 982 y 1030 | Final cálido y tibio | Silencio | **Igual** | Golpe a propósito: 3 y 2 líneas |

### Cita de Nino

| Línea | Qué pasa | Hoy | Propuesta | Por qué |
|---|---|---|---|---|
| 565 | La Grieta | Silencio | §4 | |
| antes de 876 y de 895 | Tibia: preguntan por la calle | Silencio | Viento a 2.0; se corta al volver `nino` | 8 líneas mudas, igual que en la tibia de Yotsuba |
| antes de 941 | Fría: el sobre del supermercado | Silencio | `derrota` (13) | 16 líneas mudas |
| antes de 1107 | Fría: última línea | Silencio | `stop` | Cierre |
| 1054 y 1080 | Final cálido y tibio | Silencio | **Igual** | Golpe a propósito: 2 líneas |

### Cita de Miku

| Línea | Qué pasa | Hoy | Propuesta | Por qué |
|---|---|---|---|---|
| 478 | La Grieta | Silencio | §4 | |
| 778 | Tibia: ella, de cara a la vitrina | Silencio | **Igual** | Golpe a propósito: 3 líneas |
| antes de 832 | Fría: «¿No me vas a contar esta?» | Silencio | `derrota` (12) | 17 líneas mudas |
| antes de 992 | Fría: últimas 2 líneas | Silencio | `stop` | Cierre |
| 964 | Final tibio | Silencio | **Igual** | Golpe a propósito: 2 líneas |

### Cita de Itsuki

| Línea | Qué pasa | Hoy | Propuesta | Por qué |
|---|---|---|---|---|
| antes de 356 | Las bolitas de pulpo (CG) | `cita_itsuki` | `cena` (13 líneas, no llega a repetirse) | Parte en dos las 4,3 vueltas; es la pista de comer con Raiha |
| antes de 385 | El siguiente puesto | `cita_itsuki` | Vuelve `cita_itsuki` | Quedan 1,6 y 1,9 vueltas |
| 602 | La Grieta | Silencio | §4 | |
| antes de 973 | Tibia: suelta el papel de golpe | Silencio | `itsuki` (9) | 15 líneas mudas; la regla dice que la tibia retoma su tema |
| antes de 999 | Fría: «Correcta.» | Silencio | `derrota` (8) | 10 líneas mudas |
| antes de 1123 | Tibia: últimas 2 líneas | Silencio | `stop` | Cierre |

### Beats

| Línea | Qué pasa | Hoy | Propuesta | Por qué |
|---|---|---|---|---|
| Yotsuba 71 y 687 | El calendario; el día siguiente | `cotidiano` | A 0.6 | Volumen. Las 3,3 vueltas se quedan |
| Yotsuba 300 | La Grieta, 32 líneas | Reloj a 0.4 | Reloj a 1.0 | Es la cuenta atrás, pero casi no se oye |
| Ichika 96 | El restaurante | `cotidiano` | A 0.6 | Volumen |
| Ichika, antes de 294 | Calcula el horario en el mantel (CG) | `cotidiano` | `extraneza` (36, 1,4) | De 5,0 vueltas a 2,6. Algo no les cuadra |
| Miku 87 y 808 | La cocina; llega Nino | `cotidiano` | A 0.6 | Volumen |

### Víspera

| Línea | Qué pasa | Hoy | Propuesta | Por qué |
|---|---|---|---|---|
| 90 | Los cinco paquetes | `cena` | `cena` (47, 3,2) | Ya no se alarga |
| antes de 247 | Adivina el primer regalo | `cena` | `descubrimiento` a 0.6 (hasta 63, 2,2) | Repasa lo que sabe de cada una: su uso del Cap. 1 |
| antes de 412 | Esconden las cajas | `cena` | `extraneza` (17) | Tensión de broma; `caos` pega más al entrar Yotsuba |
| 1094 | El trozo de papel | `cotidiano` | A 0.6 | Volumen |
| antes de 1446 | Adivina la tercera caja | `cena` | `descubrimiento` a 0.6 (hasta 65, 2,3) | De 6,6 vueltas a 0,7 y 2,3 |
| antes de 1593 | La entrada del acuario (CG) | `cena` | `acuario` (25-37) | El recuerdo del acuario |
| 1654 | Por qué gasta su sueldo | `hogar` | A 0.6 | Volumen |
| 1823 | Llega Isanari | `cotidiano` | A 0.6 | Volumen |
| antes de 2021 | Raiha se ha dormido | `cotidiano` | `hogar` a 0.6, y se quita el de 2064 | De 3,6 vueltas a 2,7, y baja el tono antes de la foto |

Los collages no se tocan: `cita_<hermana>` al abrir la página y `cena` al cerrarla.

### Cumpleaños 1 (G11)

| Línea | Qué pasa | Hoy | Propuesta | Por qué |
|---|---|---|---|---|
| 562 | La mañana en casa | `cotidiano` | A 0.6 | Volumen |
| 715 y 891 | Se abre la puerta | `cumpleanos` | Igual (hasta 124, 3,0) | |
| antes de 1934 | «¡A sentarse!» | `cumpleanos` | `cena` (32-41, 2,8) | Así `cumpleanos` vuelve nueva tras «Cinco deseos» |
| 2591 | La foto de Nino | `hogar` | A 0.6 | Volumen |
| antes de 3454 | «¡Vivan los novios!» | `cumpleanos` | `extraneza` (19) | El apuro de las cinco cajas; parte las 5 vueltas |
| antes de 3552 | «La mayor primero» | `cumpleanos` | Vuelve `cumpleanos` (99-107, 2,6) | Los regalos |

### Cumpleaños 2 (G12)

| Línea | Qué pasa | Hoy | Propuesta | Por qué |
|---|---|---|---|---|
| 5412 | La media hora libre, sin cálida | `cotidiano` | `extraneza` (39-63, 2,4) | De 4,2 vueltas a 2,4. Va con una tarde sin hacer nada |
| 8795 | Nino cuenta lo del pelo | `hogar` | A 0.6 | Volumen |
| 9049, a 9074 | Las hamburguesas, sin cálida | `cena` | Entra 6 líneas después | De 3,4 vueltas a 3,0 |
| 10762 | El pudín | `main_theme` | A 0.75 | Volumen |

## 6. SFX que ya existen

Van en `play sound`, antes de la línea. El volumen es de partida: hay que ajustarlo de oído.

| Archivo y línea | Texto | SFX |
|---|---|---|
| Cita Ichika 114 | «Hice ruido con la puerta» | `manija` 1.0 |
| Cita Ichika 738 | «Abrió el guion» | `hoja` 1.5 |
| Cita Ichika 917 (cálida) | «Recogimos las dos sillas» | `silla` 1.0 |
| Cita Ichika 1041 (fría) | «El conserje asomó la cabeza» | `puerta_abre` 0.8 |
| Cita Nino 375 | «Salí con una bolsa más» | `bolsa` 1.0 |
| Cita Nino 1068 (tibia) y 1094 (fría) | Le devuelve las bolsas | `bolsa` 1.0 |
| Cita Itsuki 144 | «Pasaba las hojas con el lápiz» | `hoja` 1.5 |
| Cita Itsuki 715 | «Daba golpecitos con el lápiz» | `lapiz_mesa` 1.0 |
| Cita Yotsuba 1125 (fría) | «Dejé el boleto en el escritorio» | `papel_mesa` 0.8 |
| Beat Yotsuba 128 (RV1) | «Arrastró una silla» | `silla` 1.5 |
| Beat Yotsuba 175 (RV1) | «Arrancó una hoja» | `hoja` 2.0 |
| Víspera 703 | «Sonó un golpe seco» | `mochila_suelo` 1.0 |
| Víspera 1446 | «Unos golpecitos con los nudillos» | `toque_puerta` 0.6 |
| Víspera 2003 | «Cerró la puerta con el pie» | `puerta_cierra` 1.0 |
| Cumpleaños 2433 | «Subió la escalera de dos en dos» | `correr` 1.5 |
| Cumpleaños 3664 | «La mesa hizo un ruido feo» | `mochila_suelo` 1.0 |

## 7. SFX nuevos

**Todos los puedo hacer yo con Earshot.** Lo que genera es de quien lo genera, sin crédito obligatorio, así que
no habría que tocar los créditos. Hice una muestra de cada uno y Earshot las volvió a escuchar.

| SFX | Dónde iría | Escenas | Muestra |
|---|---|---|---|
| **`sfx_silbato`** | Cumpleaños 4913, 4970, 5100, 5499, 5753, 5877, 8590, 9831, 10760, 11081 | G11 y G12 | Aguda y corta; hay que oírla |
| **`sfx_llavero`** (RV1) | Víspera 797 y 1583; cumpleaños 1736 y 3417 | 2 | **Dudosa:** no se reconocen llaves |
| **`sfx_rotulador`** (RV1) | Cita Yotsuba 1013; beat Yotsuba 135 y 693; cumpleaños 4867, 7861 y 7992 | 3 | Chirría; hay que recortarla |
| **`sfx_globo`** (RV1) | Cumpleaños 1485 | 1 | Golpe seco, creíble |
| **`sfx_clac`** (RV1) | Cita Yotsuba 309 | 1 | Muy clara: trinquete |
| **`sfx_refrigerador`** (RV1) | Víspera 689 | 1 | Clara: zumbido |
| **`sfx_crujido`** | Víspera 463 y 817; beat Miku 245 y 467; cumpleaños 3175 | 3 | **Dudosa:** suena a madera |
| **`sfx_interruptor`** | Cita Ichika 378, 485, 995 y 1061; cumpleaños 10480 | 2 | Clic creíble |
| **`sfx_lapiz_raya`** | Cita Itsuki 607 y 807; beat Ichika 391 y 602; cumpleaños 3922 | 3 | Dudosa; hay que recortarla |
| **`sfx_aplausos`** | Cita Miku 628; cumpleaños 4303 | 2 | Muy clara |
| `sfx_lata` | Cita Miku 164 (solo con el Cap. 1 cálido) | 1 | Muy clara |
| `sfx_monedas` | Cita Itsuki 884 | 1 | Muy clara |
| `sfx_soplido` | Cumpleaños 2949 y 2971 | 1 | Suena a aire |
| `sfx_cinta` | Víspera 1088 | 1 | Dudosa |

- **Mi selección:** los diez en negrita. Los otros cuatro valen para un solo momento y se pueden dejar.
- **El silbato, con medida:** suena en más de diez sitios. Lo pondría donde el narrador lo cuenta y no en cada
  «¡Falta!» de Raiha.
- **Si una muestra dudosa no convence al oírla,** se busca ese sonido en Freesound con licencia CC0.

## 8. Pistas que faltarían

Ninguna es imprescindible; sigo con las que hay.

- **Un ambiente de calle o de local con gente.** Serviría para la cita de Itsuki, la tibia de Nino y el restaurante
  del beat de Ichika. El viento cumple, pero es muy flojo.
- **`cita_miku` en buena calidad.** Es la misma pista, no una nueva.

## 9. Contradicciones entre documentos y código

- **Rama cálida de las citas:** GUIA_AUDIO §9 dice que sigue la pista de la cita. El código y CAP2_DEFINICION §10
  dejan el tema de la hermana.
- **Rama tibia:** la regla dice que la música se corta y su tema vuelve con ella. En Itsuki no vuelve nunca y en
  Ichika no se corta.
- **Volumen:** GUIA_AUDIO §5 pide −15 LUFS; `cotidiano`, `hogar` y `main_theme` están por encima.
- **El cuarto de Futaro:** la guía dice «`hogar` siempre», pero la mañana del cumpleaños (559-562) lleva
  `cotidiano`. Lo dejaría así, porque la víspera acaba con `hogar`, y lo apuntaría como excepción.
- **Líneas de RV1:** las de la víspera se han movido (682→689, 790→797, 1574→1583).

## 10. Lo que no se ha comprobado

- El sonido en un Android real (CHECKLIST_PRUEBAS_EN, A13).
- La simulación no incluye el tiempo de los minijuegos, los chats ni las animaciones.
- Las conexiones son provisionales. Al escribirlas habrá que revisar con qué pista empalma cada cita.

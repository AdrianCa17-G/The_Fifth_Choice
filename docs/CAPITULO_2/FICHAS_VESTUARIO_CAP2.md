# Capítulo 2 — fichas de vestuario de calle (A00)

**Sesión del 02/12/2026.** Atuendos decididos para el Capítulo 2: uno por hermana para
todo el capítulo (acuario, citas, beats, víspera y el cumpleaños del 5 de mayo dentro del
departamento). Encajan con lo que dicen las líneas de `03_cap2_apertura.rpy` (G01).

**Revisión del 04/12/2026 (A01, sprites de Yotsuba):** los sprites se **generan de cuerpo
entero** y el script los corta bajo la rodilla. El calzado entra en los prompts. Se quita
`leaning` de todos los prompts. El overol de Yotsuba va holgado y con el peto plano, y sus
cinco prompts son los que salieron bien. Detalle en §0 y §2.

**Revisión del 07/12/2026 (A18b, CG de Nino e Itsuki):** prompts de los CG en §2bis; torera de Nino abierta y ciruela; fajín de Itsuki, falda hasta el tobillo y cerezas confirmadas (sin plan B). Detalle en §0, §1, §2 y §2bis.

**Revisión del 10/12/2026 (A03, sprites de Miku):** por decisión de Adrian la rebeca de Miku pasa a ser corta, a la cintura, y el jersey va metido en la falda. Prompts nuevos y desviaciones aceptadas en §1 y §2. `cg_miku_acuario` se rehízo el 13/12 (A18c).

**Revisión del 12/12/2026 (A04, sprites de Nino):** set cerrado con los cinco prompts sin cambios. Desviaciones aceptadas (pichi más pálido, torera ciruela abierta, pelo coral) en §1; normalizado, halo con antenas protegidas y lo que vigilar en §2. GUIA_ARTE §2 y §4 actualizadas.

**Revisión del 13/12/2026 (A05, sprites de Itsuki):** set cerrado. Se añade `legs straight` a los cinco prompts. Desviaciones aceptadas, normalizado con `--extra-arriba 30` y cuerpo alineado por el fajín en §1 y §2.

**Revisión del 13/12/2026 (A18c, retoque de `cg_miku_acuario`):** el CG de Miku se rehace en plano americano, con la rebeca a la cintura, el jersey metido y el protagonista fuera de cuadro. Prompts con pesos en §2bis.

**Revisión del 17/12/2026 (A06, CG de la cita de Yotsuba y fondo del parque):** ropa del protagonista en el Cap. 2 al final de §1; prompts, keepers y lecciones de los 5 CG y del fondo al final de §2bis.

**Revisión del 19/12/2026 (A07, CG de la cita de Ichika y fondo del salón de actos):** prompts, keepers y lecciones de los 5 CG y del fondo al final de §2bis. Regla nueva: como mucho 3 tandas por CG; si en las 12 imágenes no hay keeper, se adapta el texto a la mejor.

**Revisión del 20/12/2026 (A08, CG de la cita de Miku y fondo del museo):** prompts, keepers y lecciones de los 5 CG y del fondo al final de §2bis. El CG 5 cambió el texto (l. 887-893): el modelo no dibuja un auricular compartido.

**Revisión del 24/12/2026 (A25, `cg_madre_foto`):** prompts, keepers, composición y lecciones del CG de Rena con las cinco de niñas, al final de §2bis.

**Revisión del 30/12/2026 (A28, arte de la víspera):** prompts, keepers, composición y lecciones de `bg_sala` y de los 4 CG de la víspera, al final de §2bis.

**Repaso del 31/12/2026 (Adrian, a mano):** los 25 sprites de calle y Raiha `emocionada`, sin restos blancos en el contorno (GUIA_ARTE §4), y `cg_miku_vestibulo`, sin la mancha café de la cara.

Fuentes: CAP2_DEFINICION §10 y §11, CRONOGRAMA_CAP2 §3, GUIA_ARTE §1, §2, §3, §6, §7,
§8 y §9, la apertura y las referencias canónicas que pasó Adrian.

---

## 0. Decisiones de la sesión

| Tema | Decisión |
|---|---|
| Ichika | A · «El suéter, ahora puesto» |
| Nino | B · «Pichi y torera» |
| Miku | A · «Cuello alto y rebeca» (rebeca corta, a la cintura, desde el 10/12) |
| Yotsuba | A · «Overol verde» |
| Itsuki | A · «Cerezas» |
| LoRA de los sprites | Lo que dice GUIA_ARTE §1: **sin LoRA de serie**, solo el de personaje a **0.8**, en Tsubaki.2 |
| 4.ª expresión (propia) | Gestos de la apertura: Ichika `c2_guino`, Nino `c2_arreglandose`, Miku `c2_escondida`, Yotsuba `c2_saludando`, Itsuki `c2_orgullosa` |
| Frase repetida | Se quita «Aquí dentro hace frío» de la opción práctica de Nino (l. 1289). Miku la conserva |
| Encuadre de generación (04/12) | **Cuerpo entero, de la cabeza a los pies.** Pedir el corte bajo la rodilla hacía que la LoRA doblara las rodillas para encajar |
| CG del acuario (A18a, 06/12) | **Tsubaki.2 nivel Pro (7.800) · LoRA de serie 0.3 + personaje 0.8** (GUIA §1, fila «CG individual»), 1280×720. Yotsuba en el vestíbulo y Ichika en el anfiteatro con luz de día cálida; Miku con clave ámbar de expositor y el tanque como relleno frío. Protagonista: fuera de cuadro en Yotsuba, mano cortada por el borde inferior en Ichika y Miku. Prompts y lecciones en §2bis |
| CG del acuario (A18b, 07/12) | Nino en la sala de las medusas, con medusas iluminadas en ámbar y oro rosado (la luz cálida viene del propio tanque) y focos de techo; Itsuki en un taburete alto de la barra de la cafetería, frente al cristal de los atunes. **Protagonista fuera de cuadro en los dos.** Itsuki: fajín en lugar de cinturón, falda hasta el tobillo y cerezas confirmadas (se descarta el plan B de lunares). Prompts en §2bis |

**Reglas que han dado forma a los atuendos:**
- **Un atuendo para todo el capítulo, también dentro de casa.** Nada de abrigos ni
  plumíferos. Lo que abriga es siempre de punto: la torera de Nino y la rebeca corta de
  Miku.
- **En fila tienen que distinguirse sin verles la cara:**
  - Torso: amarillo, lila, celeste corto sobre gris, overol verde y falda roja.
  - Piernas: pantalón blanco, rodillas al aire, medias oscuras, muslos al aire y falda
    hasta el tobillo.
- **El sprite final se corta por debajo de la rodilla** (GUIA §8), pero **se genera de
  cuerpo entero**. `normalizar_sprite.py` escala por la distancia entre los ojos, pone los
  ojos en y = 199 y corta lo que cae por debajo del lienzo, así que el corte sale con
  pierna real y sin estirar. Los zapatos de la ficha van en el prompt para que PixAI no
  invente otros (tacones, sobre todo), aunque en el juego solo se ven en los CG, los
  chibis, el menú y las polaroids.

---

## 1. Fichas por hermana

### Ichika · «El suéter, ahora puesto»

**Idea:** el suéter amarillo que en el Cap. 1 llevaba atado a la cintura era lo único
del uniforme que era suyo. Ahora lo lleva puesto. Así la línea «No parece de ningún
personaje. Parece tuya» se entiende sola.

| Prenda | Descripción |
|---|---|
| Suéter | De punto, amarillo pastel suave (no mostaza), muy holgado. Se le cae del hombro izquierdo. Las mangas largas le tapan media mano |
| Tirante | Fino, rosa #FFB7C5 (camiseta de tirantes), y se ve en el hombro al aire. Es el único rosa de la ropa |
| Pantalón | Vaquero blanco de pierna recta, con un cinturón negro fino. El bajo del suéter cae a la altura de la cintura |
| Calzado *(en el prompt; visible solo en CG, chibi y menú)* | Zapatillas blancas de lona |
| Rasgo fijo | Pelo corto rosa pálido, sin lazos |

**Por qué no las otras referencias:** las gafas y la chaqueta militar de la ④ son su
disfraz de incógnito («de personaje»); la ① es de invierno y la ③, de verano.

### Nino · «Pichi y torera»

**Idea:** está todo combinado: el lazo de la blusa es del mismo lila que el pichi y los
botones de la torera también. Es lo que el MC nota en «Lo combinaste todo con cuidado».
La torera es lo que «abriga». La silueta sale de su ⑦ con el pelo corto de ⑥ y ⑦.

| Prenda | Descripción |
|---|---|
| Blusa | Blanca, de cuello bebé redondo y manga larga, con un lazo pequeño lila al cuello |
| Pichi | Vestido sin mangas lila #C39BD3, con vuelo y hasta la rodilla |
| Torera | Chaqueta de punto corta y **abierta**, por encima de la cintura, color ciruela, con botones pequeños lila |
| Calzado *(en el prompt; visible solo en CG, chibi y menú)* | Calcetines blancos con volante y merceditas color ciruela con tira |
| Rasgo fijo | Pelo corto, rosa más oscuro y apagado, y los lazos a ambos lados de la cabeza **tal como están en su sprite del Cap. 1** |

**Lo que salió en los sprites (12/12):** el pichi sale lila más pálido que #C39BD3 (mide
#C9B7D3-#CBB9D5 en las capturas) y el lazo del cuello, lila pálido; se acepta porque es el
mismo en las cinco. La torera sale ciruela entre #733450 y #814661 (mediana por sprite) y
abierta en las cinco; en `sonriendo`, `arreglandose` y `radiante` el bajo queda por encima
de la cinturilla, en `sonrojada` justo en ella y en la `neutral` algo por debajo (la tapa,
con los brazos cruzados). El cuerpo del pichi va ceñido (decisión del 07/12). Las
merceditas salen planas: no hace falta `flat`. El pelo sale coral salmón, como lo da la
LoRA. No se exigió la misma postura de piernas: el normalizado corta a media falda.

### Miku · «Cuello alto y rebeca»

**Idea:** la ropa va con los audífonos. Los azules están elegidos para ellos, y los
audífonos descansan sobre el cuello alto, que los enmarca: es la línea «Como si la
hubieras elegido pensando en ellos». Las medias oscuras siguen las del Cap. 1. Cubre los
tres gestos de la apertura:
- se toca la manga (rebeca);
- se sube el cuello hasta la nariz (jersey);
- se cierra la ropa (rebeca).

| Prenda | Descripción |
|---|---|
| Jersey | Fino, de canalé gris perla y cuello alto, de corte normal y **metido en la falda** |
| Rebeca | Corta, **a la cintura**, y estrecha, sin vuelo ni hombro caído. De punto celeste #5DADE2 y abierta. Mangas hasta la muñeca, con las manos a la vista |
| Falda | Plisada, azul marino, por encima de la rodilla |
| Piernas | Medias oscuras (como en el Cap. 1) |
| Calzado *(en el prompt; visible solo en CG, chibi y menú)* | Mocasines azul marino |
| Rasgo fijo | Audífonos azules **al cuello, siempre**, apoyados sobre el cuello alto. Pelo castaño, media melena, flequillo largo y recto con **los dos ojos a la vista**, como en su sprite del Cap. 1 |

**Por qué no la sudadera:** en el Cap. 1 era la única que no iba de uniforme (GUIA §2).
Con las cinco de calle, otra sudadera no dejaría notar el cambio de capítulo.

**Lo que salió en los sprites (10/12):** por decisión de Adrian la rebeca pasa de
llegar a la rodilla a terminar en la cintura, estrecha, con las mangas hasta la muñeca y
las manos a la vista; el jersey va metido en la falda y es de corte
normal, no holgado. El celeste mide entre #5CAAD0 y #79BFD9 en las
capturas (objetivo #5DADE2). Las medias salen oscuras con tono café y algo translúcidas,
como en el Cap. 1. `sonrojada` cambia a las manos detrás de la espalda, para no
ensancharla ni confundirla con `escondida`; `escondida` va con la cabeza ladeada y una
sola mano subiendo el cuello. No se exigió la misma postura de piernas en las cinco: en la
prueba de normalizado el sprite se corta por encima de la rodilla. `cg_miku_acuario`
se rehízo el 13/12 (A18c) con esta silueta.

### Yotsuba · «Overol verde»

**Idea:** la ropa se la eligió Ichika y es cómoda para caminar todo el día, sin tacón
(Ichika quería que se pusiera tacón). El toque de Ichika son las mangas remangadas. Va a
juego con el overol vaquero de Raiha: de la mano parecen del mismo equipo.

| Prenda | Descripción |
|---|---|
| Overol | Corto (de pantalón corto), **holgado**, verde fresco #58D68D, con tirantes abotonados y el peto plano con un bolsillo |
| Camiseta | Blanca, holgada, de manga larga remangada (antebrazos al aire) |
| Piernas | Al aire |
| Calzado *(en el prompt; visible solo en CG, chibi y menú)* | Calcetines blancos cortos y zapatillas altas verdes y blancas |
| Rasgo fijo | Pelo naranja corto y el lazo verde de orejas de conejo |

**Lo que salió en los sprites (04/12):** el verde sale lima, no #58D68D (el token `mint`
no hace efecto); se acepta porque las cinco salen del mismo tono. Las mangas quedan
subidas hasta medio antebrazo y no por encima del codo; se lee como remangado y se acepta.

### Itsuki · «Cerezas»

**Idea:** ella cree que va «normal», y lo dice («Esa era la idea»), pero lleva comida
estampada en la falda. Es ordenada y formal, y se alisa la blusa o la falda aunque no
tengan ni una arruga.

| Prenda | Descripción |
|---|---|
| Blusa | Crema, de manga larga abullonada y cuello alto de volante |
| Falda | Larga, roja #EC7063 (rojo coral), de vuelo y talle alto, con estampado de cerezas pequeñas |
| Fajín | Ancho, rojo oscuro, anudado con lazo delante |
| Calzado *(en el prompt; visible solo en CG, chibi y menú)* | Calcetines blancos cortos y mocasines marrones |
| Rasgo fijo | Pelo rojo muy largo (más abajo de la cintura), horquillas de estrella doradas y un ahoge |

**Lo que salió en los sprites (13/12):** la falda sale coral algo más claro que #EC7063 (mediana #EB7973-#F5867F en las capturas), nunca rosa ni magenta. El bajo llega al tobillo solo en algunos renders; en el resto queda a media pantorrilla aunque lleve los tres tokens de largo. Se acepta porque el lienzo corta a media falda y en el juego el bajo no se ve; para chibis y menú, la referencia es la `neutral`, que sí llega al tobillo. Las cerezas aguantan (plan A); en cada tanda sale alguna hoja suelta o media cereza, y se elige el render que las tiene por debajo del corte. El fajín sale ancho, rojo oscuro y con lazo delante en todos los renders. La blusa cambia de textura según el render (alforzas, fruncido, canalé), con el mismo color y el mismo cuello de volante, y se acepta. Las horquillas salen amarillo dorado, una a cada lado; el ahoge sale uno solo y no se pide en el prompt. La LoRA varía la proporción cabeza/cuerpo entre renders: en `sonrojada` y `orgullosa` el fajín caía unos 20 px más abajo y se encogió el cuerpo en vertical.

### Protagonista · «Manga corta azul marino» (decisión del 17/12/2026)

**Idea:** un atuendo para todo el capítulo, como las hermanas. Encaja con que cuente el
dinero («Siempre había algo más barato que hacer»).

| Prenda | Descripción |
|---|---|
| Camisa | Azul marino, de manga corta, abotonada y llevada **abierta** |
| Camiseta | Blanca y lisa, por debajo |
| Pantalón | Chino beige |
| Calzado | Zapatillas grises |
| Reloj | Negro y sencillo, **en la muñeca izquierda**. Lo pide el texto: «Me quité el reloj» (l. 492) y «Me miró la muñeca para saberlo» (l. 501) |

**Reglas para los CG:**
- **Nunca la cara, el pelo, la oreja ni la mejilla.** Lo que sale de él es el brazo: el borde de
  la manga azul marino y el antebrazo al aire, con una mano más grande que la de ella.
  El pelo se queda fuera por si algún día se puede personalizar (CAP2_DEFINICION §13).
- Tokens que funcionaron: `short sleeved navy blue shirt sleeve on his upper arm, bare
  forearm, a large male hand, the rest of him cut off by the ... frame edge, out of focus`.
  En el negativo, a 1.3: `male face, boy's face, second face, male eyes, ear, cheek at the
  frame edge, male hair, dark hair at the frame edge, male head`.
- **El reloj en los CG que van después del menú de gesto:** en la rama `reloj` ya no lo lleva.
  Si se le ve una muñeca, que sea la **derecha** (sin reloj en ninguna rama). Así se hizo
  `cg_yotsuba_rueda`.
- `cg_ichika_acuario` y `cg_nino_acuario` ya tienen su mano en cuadro. Si llevan manga larga, no
  se rehacen: el acuario es otro día, en marzo. El atuendo cuenta desde las citas.
  `cg_foto_acuario` (pendiente) lo enseña del cuello para abajo y es el primero que tiene que
  llevarlo, o decidir antes qué lleva ese domingo.

---

## 2. Prompts de PixAI

**Configuración (GUIA §1 y §8):**
- **Modelo base: Tsubaki.2, nivel Standard (4.200).** A ese nivel no hay campo
  negativo: todo va en positivo. El negativo llega con el nivel Pro (7.800), que se
  reserva para los CG y para un set que se atasque (GUIA §1).
- **LoRA de personaje a 0.8 y ninguno de serie.**
- Vertical **720×1280**, fondo blanco liso, **cuerpo entero de la cabeza a los pies**.
- **Las cinco expresiones de una hermana van en la misma sesión y con la misma semilla.**
  Apúntala.

**Lecciones de A01 (Yotsuba, 04/12), valen para todas:**
- **Nada de `leaning`.** Para inclinarse, la LoRA dobla las rodillas, echa la cadera
  atrás y adelanta la cabeza respecto al eje. La figura sale más baja que el resto del
  set. Si hace falta energía, se ladea la cabeza.
- **Las piernas rectas y en la misma postura en las cinco** (`standing straight, legs
  straight, feet slightly apart`). Se descartan las rodillas metidas hacia dentro y las
  piernas muy abiertas o cruzadas: al pasar de una expresión a otra, solo cambia el gesto.
- **Ropa holgada.** Con prendas ceñidas, la LoRA marca el pecho y la entrepierna. En
  Yotsuba, el peto salía con «copas». Si un render las saca, se repite el render sin
  tocar el prompt.
- **El lazo, el ahoge o las manos en alto** quedan muy pegados al borde de arriba con el
  cuerpo entero. Si hay contenido en la fila 0 del PNG original, se regenera. Si pasa en
  varios, en los cinco prompts se cambia `empty space above the head` por `head placed
  lower in the frame, wide empty margin above the ribbon tips`.

**Después de generar:**
- `normalizar_sprite.py` y luego `limpiar_halo.py` (Yotsuba, con `--solo-halo`).
- **Yotsuba**, siempre con `--extra-arriba 50` (GUIA §9).
- Ojos cerrados (`yotsuba_c2_radiante`, `itsuki_c2_orgullosa`): `--ojos` con las
  coordenadas de la `neutral` de la misma semilla, y se compara la altura de la cara con
  las otras cuatro.
- **El eje:** `normalizar_sprite.py` lo calcula con la falda verde del uniforme del
  Cap. 1 (busca verde en la mitad de abajo). En el Cap. 2 solo Yotsuba lleva verde abajo.
  Ichika, Nino, Miku e Itsuki necesitan `--eje X` a mano, con el centro de la cadera en
  el render original; Itsuki, además, con `--extra-arriba 30` (lienzo 760×960). Si no,
  el script se para con «no se pudo detectar la falda verde».
- **El tamaño de cabeza se comprueba contra la `neutral`** (ancho de cara, lazos, coronilla–barbilla):
  la IPD engaña con la cabeza girada o ladeada. Si una difiere más de un 3 %, se repite con
  `--ipd` ajustado (A04: `sonrojada` 79,7 y `arreglandose` 79,5).
- **El cuerpo a la misma altura en las cinco** (decisión de Adrian, A03): se estira o encoge
  **solo en vertical** lo que queda por debajo de la barbilla o de los hombros, nunca la
  cabeza, hasta que la referencia coincide con la `neutral` (Miku: bajo de la falda; Nino:
  cinturilla del pichi). Mejor en un único remuestreo desde el original que estirando el
  PNG ya normalizado: si se encoge, el contenido sigue llegando al borde de abajo. Si en la
  `neutral` la referencia queda tapada (brazos cruzados de Nino), se estima con la
  distancia cuello–referencia de las otras.
- **Renders con el fondo ya quitado por IA** (Miku, Nino): el filo blanco del contorno puede
  medir alfa 140-210 y `--tenir-borde` no lo quita. Método de A04 en GUIA_ARTE §4.
- Se guardan en `game/images/sprites/<h>_sprites/cap2/<h>_c2_<expresión>.png`.

Cada prompt está completo: se copia tal cual.

### Ichika

LoRA: 中野一花 サンプル(アニメ)Tsubaki.2バージョン · 0.8

**Revisión del 05/12/2026 (A02):** los cinco prompts de abajo ya llevan el refuerzo de
hombro y el ajuste de pantalón que salieron de la revisión de los renders. Set cerrado:
`neutral` 2, `sonriendo` 3, `sonrojada` 4, `guino` 1 y `radiante` 3 de sus tandas.

**ichika_c2_neutral**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, empty space above the head, nakano ichika, short light pink hair, pastel pink hair, soft baby pink hair, plain hair with no ribbons, blue eyes, calm relaxed expression, closed mouth, soft half lidded eyes, subdued gentle look, arms hanging loosely at her sides, relaxed shoulders, loose oversized knitted sweater, soft pastel yellow sweater, sweater slipping off only her left shoulder, left shoulder bare, right shoulder fully covered by the sweater, right sleeve pulled up over the right shoulder, thin pink camisole strap visible on the bare left shoulder, long sleeves covering half of her hands, sweater hem resting at the waist, thin black belt, white jeans, white denim straight leg pants, wide straight cut trouser leg, relaxed loose fit through the leg, white canvas sneakers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**ichika_c2_sonriendo**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, empty space above the head, nakano ichika, short light pink hair, pastel pink hair, soft baby pink hair, plain hair with no ribbons, blue eyes, warm smile, small open mouth smile, relaxed eyes, one hand resting on her hip, elbow pointing outward, other arm relaxed at her side, loose oversized knitted sweater, soft pastel yellow sweater, sweater slipping off only her left shoulder, left shoulder bare, right shoulder fully covered by the sweater, right sleeve pulled up over the right shoulder, thin pink camisole strap visible on the bare left shoulder, long sleeves covering half of her hands, sweater hem resting at the waist, thin black belt, white jeans, white denim straight leg pants, wide straight cut trouser leg, relaxed loose fit through the leg, white canvas sneakers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**ichika_c2_sonrojada**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, empty space above the head, nakano ichika, short light pink hair, pastel pink hair, soft baby pink hair, plain hair with no ribbons, blue eyes, light blush on her cheeks, shy small smile, eyes looking to the side, both hands held together in front of her chest, fingers hidden in the long sleeves, loose oversized knitted sweater, soft pastel yellow sweater, sweater slipping off only her left shoulder, left shoulder bare, right shoulder fully covered by the sweater, right sleeve pulled up over the right shoulder, thin pink camisole strap visible on the bare left shoulder, long sleeves covering half of her hands, sweater hem resting at the waist, thin black belt, white jeans, white denim straight leg pants, wide straight cut trouser leg, relaxed loose fit through the leg, white canvas sneakers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**ichika_c2_guino** (expresión propia)
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, empty space above the head, nakano ichika, short light pink hair, pastel pink hair, soft baby pink hair, plain hair with no ribbons, blue eyes, playful wink, one eye closed, teasing smile, one hand raised beside her face making a peace sign near her closed eye, other arm relaxed at her side, loose oversized knitted sweater, soft pastel yellow sweater, sweater slipping off only her left shoulder, left shoulder bare, right shoulder fully covered by the sweater, right sleeve pulled up over the right shoulder, thin pink camisole strap visible on the bare left shoulder, long sleeves covering half of her hands, sweater hem resting at the waist, thin black belt, white jeans, white denim straight leg pants, wide straight cut trouser leg, relaxed loose fit through the leg, white canvas sneakers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**ichika_c2_radiante**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, standing upright, straight back, legs straight, feet slightly apart, centered figure, empty space above the head, nakano ichika, short light pink hair, pastel pink hair, soft baby pink hair, plain hair with no ribbons, blue eyes, bright beaming smile, open mouth, eyes closed happily, head tilted slightly to the side, both hands clasped behind her back, loose oversized knitted sweater, soft pastel yellow sweater, sweater slipping off only her left shoulder, left shoulder bare, right shoulder fully covered by the sweater, right sleeve pulled up over the right shoulder, thin pink camisole strap visible on the bare left shoulder, long sleeves, sweater hem resting at the waist, thin black belt, white jeans, white denim straight leg pants, wide straight cut trouser leg, relaxed loose fit through the leg, white canvas sneakers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading
```

**Qué vigilar:**
- **El hombro:** resuelto — con `left shoulder bare, right shoulder fully covered by
  the sweater, right sleeve pulled up over the right shoulder` se sostiene del lado
  izquierdo en las cinco expresiones. No hace falta repetir el ajuste si se regenera
  con estos prompts.
- **El amarillo** se va a mostaza o a naranja. Tiene que ser pastel y no parecerse al
  chaleco amarillo de la Yotsuba del Cap. 1.
- **El pantalón:** la LoRA tira a vaquero azul, a la falda verde del uniforme o a un
  corte skinny. Si aparece azul o verde, la tanda se descarta; el skinny se corrige con
  `wide straight cut trouser leg, relaxed loose fit through the leg` (el resultado se
  lee como pantalón ancho de tela, no como vaquero de pierna recta con textura de
  denim, pero se acepta porque el sprite se corta bajo la rodilla y no se nota en el
  juego).
- **El tirante** sale blanco o desaparece. Es tolerable, porque es el único rosa y es
  pequeño.
- **`radiante` y `guino` llevan un ojo o los dos cerrados:** en los dos, `--ojos` a
  mano con las coordenadas de la `neutral` (candidato 2). En `guino` el script puede
  encontrar un solo iris y fallar; mismo remedio.
- **Piernas cruzadas:** en varias tandas salió algún candidato con los pies cruzados o
  muy juntos en un paso lateral (pasó en `neutral`, `guino` y `radiante`). Se descarta
  igual que pide GUIA §2 para piernas abiertas o cruzadas; de cada tanda de 4 suele
  salir al menos uno recto.

### Nino

LoRA: 中野二乃 アニメ(サンプル)Tsubaki.2バージョン · 0.8

**Set cerrado el 12/12/2026 (A04).** Los cinco prompts de abajo, sin cambios, con la misma
semilla (la apunta Adrian). Renders elegidos, todos de la primera tanda: `neutral` 2,
`sonriendo` 1, `sonrojada` 1, `arreglandose` 2 y `radiante` 4. Los dedos mal formados se
arreglan con la herramienta de manos de PixAI, no regenerando.

**Normalizado:** `--eje` a mano (no lleva verde abajo): es el centro del pichi a la altura
de la cadera, porque el lienzo corta a media falda y no se ven los muslos. `--ojos` a mano
también. Las antenas quedan protegidas con máscara durante la limpieza del halo. Los
originales miden **720×1280** y llegan con el fondo ya quitado (RGBA), así que
`normalizar_sprite.py` conserva su alfa y no borra huecos. No hizo falta `--extra-arriba`:
las antenas caben en 760×930. La cabeza se comparó con la de la `neutral` (registro de pelo
y cara): `sonrojada` y `arreglandose` salían un 3 % pequeñas y llevan `--ipd` mayor;
`sonriendo` ya coincidía pese a su IPD cruda baja. Para que la cinturilla caiga en y = 552 en
las cinco, lo que queda por debajo de y = 285 (justo bajo la barbilla) se estiró o encogió
**solo en vertical**, en un único remuestreo desde el original. En la `neutral` la
cinturilla no se ve (brazos cruzados): se estimó por la distancia cuello–cinturilla de las
otras (≈ 200 px). En `sonrojada` (×0,875) el bajo de la falda entra en el lienzo (y ≈ 900).
Halo: `limpiar_halo.py` sin opciones (no borró ningún hueco: el cuello queda entero y los
huecos entre brazo y cuerpo ya venían transparentes) y después un pelado propio (ver «Qué
vigilar»). La torera de `arreglandose` (#70314D) se igualó a la de la `neutral` (#733D57)
tocando solo sus píxeles; la de `sonriendo` (#7F425E, algo más clara) no se tocó.

| Sprite | `--ojos` | `--eje` | `--ipd` | Estirado vertical |
|---|---|---|---|---|
| `nino_c2_neutral` | 324,163,391,156 | 369 | 77,2 | — |
| `nino_c2_sonriendo` | 328,166,391,160 | 353 | 77,2 | — |
| `nino_c2_sonrojada` | 322,168,387,159 | 361 | 79,7 | ×0,875 |
| `nino_c2_arreglandose` | 328,159,396,149 | 346 | 79,5 | ×0,978 |
| `nino_c2_radiante` | 331,159,400,149 | 360 | 77,2 | ×1,023 |

**nino_c2_neutral**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, empty space above the head, nakano nino, short reddish pink hair, darker rose pink hair, shoulder length hair, large black and green ribbons tied on both sides of her head, twin ribbons, prominent hair ribbons, blue eyes, calm neutral expression, closed mouth, composed look, arms crossed under her chest, white blouse with a rounded peter pan collar, long sleeves, small lilac ribbon bow at the collar matching the dress, sleeveless lilac pinafore dress, light purple jumper dress, flared knee length skirt, short cropped knitted cardigan in deep plum purple, aubergine purple knit, purple toned dark cardigan, open cardigan worn unbuttoned, cropped cardigan ending above the waist, small lilac buttons, bare knees, white frilled socks, plum mary jane shoes with a strap, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**nino_c2_sonriendo**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, empty space above the head, nakano nino, short reddish pink hair, darker rose pink hair, shoulder length hair, large black and green ribbons tied on both sides of her head, twin ribbons, prominent hair ribbons, blue eyes, confident smile, closed mouth smile, chin slightly raised, both hands on her hips, elbows pointing outward, white blouse with a rounded peter pan collar, long sleeves, small lilac ribbon bow at the collar matching the dress, sleeveless lilac pinafore dress, light purple jumper dress, flared knee length skirt, short cropped knitted cardigan in deep plum purple, aubergine purple knit, purple toned dark cardigan, open cardigan worn unbuttoned, cropped cardigan ending above the waist, small lilac buttons, bare knees, white frilled socks, plum mary jane shoes with a strap, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**nino_c2_sonrojada**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, empty space above the head, nakano nino, short reddish pink hair, darker rose pink hair, shoulder length hair, large black and green ribbons tied on both sides of her head, twin ribbons, prominent hair ribbons, blue eyes, blushing cheeks, pouting, looking away to the side, one hand gripping her other elbow, one arm across her body, white blouse with a rounded peter pan collar, long sleeves, small lilac ribbon bow at the collar matching the dress, sleeveless lilac pinafore dress, light purple jumper dress, flared knee length skirt, short cropped knitted cardigan in deep plum purple, aubergine purple knit, purple toned dark cardigan, open cardigan worn unbuttoned, cropped cardigan ending above the waist, small lilac buttons, bare knees, white frilled socks, plum mary jane shoes with a strap, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**nino_c2_arreglandose** (expresión propia)
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, empty space above the head, nakano nino, short reddish pink hair, darker rose pink hair, shoulder length hair, large black and green ribbons tied on both sides of her head, twin ribbons, prominent hair ribbons, blue eyes, glancing to the side, focused expression, closed mouth, one hand raised to her head fixing her hair, fingers touching the hair near the ribbon, other hand resting on her hip, white blouse with a rounded peter pan collar, long sleeves, small lilac ribbon bow at the collar matching the dress, sleeveless lilac pinafore dress, light purple jumper dress, flared knee length skirt, short cropped knitted cardigan in deep plum purple, aubergine purple knit, purple toned dark cardigan, open cardigan worn unbuttoned, cropped cardigan ending above the waist, small lilac buttons, bare knees, white frilled socks, plum mary jane shoes with a strap, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**nino_c2_radiante**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, empty space above the head, nakano nino, short reddish pink hair, darker rose pink hair, shoulder length hair, large black and green ribbons tied on both sides of her head, twin ribbons, prominent hair ribbons, blue eyes, bright happy smile, open mouth, sparkling eyes, both hands clasped together under her chin, white blouse with a rounded peter pan collar, long sleeves, small lilac ribbon bow at the collar matching the dress, sleeveless lilac pinafore dress, light purple jumper dress, flared knee length skirt, short cropped knitted cardigan in deep plum purple, aubergine purple knit, purple toned dark cardigan, open cardigan worn unbuttoned, cropped cardigan ending above the waist, small lilac buttons, bare knees, white frilled socks, plum mary jane shoes with a strap, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**Qué vigilar:**
- **El pelo:** casi todas sus referencias de calle llevan pelo largo, así que la LoRA
  puede alargarlo. Por encima del hombro, siempre.
- **Los lazos** tienen que ser los de su sprite del Cap. 1. Antes de la primera tanda,
  compara: los tokens `black and green ribbons` son los de GUIA §7. Si en el sprite son
  solo negros, quita `and green` de los cinco prompts.
- **El pichi** se va al burdeos de su ⑦, que pisa el rojo de Itsuki, o la LoRA le pone
  encima el blazer azul marino del Cap. 1. Tiene que ser lila claro.
- **La torera** se alarga hasta parecer una rebeca y se confunde con la de Miku. Tiene
  que terminar por encima de la cintura y ser ciruela, no celeste.
- **La silueta:** `neutral` y `sonrojada` llevan los brazos cruzados de forma distinta.
  Si salen iguales, en la `sonrojada` sube la mano al codo contrario (GUIA §9).
- **Las merceditas** pueden salir con tacón. No se ve en el sprite, pero si pasa, apunta
  `flat` delante de `plum mary jane shoes` para los chibis y los CG.
- **La torera abotonada** tapa el cuerpo del pichi y se lee como chaqueta y falda: tiene que ir abierta. Sin `deep plum purple, aubergine purple knit` sale granate. El cuerpo ceñido del pichi es decisión de Adrian (07/12): no se afloja.
- **La falda que vuela.** En cada tanda salió un candidato con la falda abierta hacia un
  lado (casi siempre a la derecha): se descarta, porque desplaza el eje y no casa con la
  falda quieta del resto.
- **Las antenas** quedan pegadas al borde de arriba (y = 0-7 en varios candidatos): se
  elige el que deja margen y se descarta el que toca la fila 0. Al limpiar el halo se
  protegen con máscara: miden 1-3 px y el pelado las borra.
- **La torera malva o granate** sale en uno de cada cuatro (#805576, #814256): se descarta.
- **Efectos de cómic:** las rayitas «> <» en los ojos y los destellos amarillos de fondo
  en `radiante` se descartan.
- **El cuello blanco** queda encerrado entre el pelo y la torera, que miden cálido: si
  `limpiar_halo.py` le abre un agujero, ese sprite va con `--sin-huecos` y `--solo-halo`.
- **El halo del pelo** es más fuerte que en las otras hermanas: `--tenir-borde` no basta,
  porque el filo blanco mide alfa 140-210 y lo toma por sólido. Lo resolvió un pelado
  propio sobre la salida de `limpiar_halo.py`: se borra el filo blanquecino (alfa < 240)
  conectado al fondo y el anillo semitransparente que queda se tiñe con el color del
  lineart más cercano. Las antenas, las puntas de las cintas y las puntas finas del pelo
  (todo lo que mide menos de 7 px y tiene núcleo oscuro, más 2 px alrededor) van con
  máscara: ahí no se borra nada, solo se desmattea el filo contra blanco con el color del
  núcleo, así que sobre blanco se ven igual y sobre oscuro pierden el filo. Las puntas
  quedaron en la misma fila (±1 px). También se quitó la neblina de fondo que el recorte
  por IA dejaba entre las antenas (`radiante`, `arreglandose`).

### Miku

LoRA: 中野三玖 アニメ(サンプル)Tsubaki.2バージョン · 0.8 · Tsubaki.2 Standard · 768×1280

**Set cerrado el 10/12/2026 (A03).** Rebeca corta a la cintura y jersey metido en la
falda (decisión de Adrian; ya no se sigue el CG en la silueta). Se quitan
`headphones resting on collarbone` (probable causa de un collar de perlas), los tokens
de rebeca hasta la rodilla y `hands half hidden in the sleeves`. Renders elegidos:
`neutral` 3 (3.ª tanda, rebeca corta), `sonriendo` 1 y `radiante` 2 con la semilla de
la neutral; `sonrojada` 1 (4.ª tanda, manos a la espalda) y `escondida` 4 (3.ª tanda,
cabeza ladeada) con semilla propia.

**Normalizado:** `--ojos` y `--eje` a mano sobre cada original (la detección automática
toma los audífonos por iris); el eje es el punto medio de los muslos bajo la falda.
`limpiar_halo.py --tenir-borde` (sin `--solo-halo`): el fondo quitado por IA dejaba filo
plateado. La rebeca de `escondida` (más pálida) y `radiante` (más oscura) se igualó a la
de la `neutral` tocando solo sus píxeles. Para que las cinco tengan el cuerpo a la misma
altura, todo lo que queda por debajo de y = 345 se estiró **solo en vertical** hasta que el bajo de la
falda cae en y = 864, como en la `neutral`: `sonriendo` ×1,072, `sonrojada` ×1,161,
`escondida` ×1,064, `radiante` ×1,086.

| Sprite | `--ojos` | `--eje` |
|---|---|---|
| `miku_c2_neutral` | 324,138,393,138 | 370 |
| `miku_c2_sonriendo` | 326,141,395,139 | 364 |
| `miku_c2_sonrojada` | 305,173,378,161 | 368 |
| `miku_c2_escondida` | 306,158,377,147 | 327 |
| `miku_c2_radiante` | 327,137,398,131 | 333 |

**Nunca `separate layer`.** Ese token es el que hizo que el modelo inventara una
segunda prenda encima del jersey, primero como banda horizontal y después como un
corazón malva. Para separar las dos capas basta con `plain` y `one uniform colour`.

**Si el corazón vuelve** (en A03 no hizo falta; `skirt below the knee` y `oversized baggy cardigan` siguen valiendo), el set sube a Pro (7.800) y lleva este negativo, que es la
parte del negativo del CG que vale para un sprite (en el CG el corazón bajó del 17-31 %
del pecho al 1-6 %; el negativo ayuda pero no gana solo, así que con él también se
repite el render antes de tocar el prompt):
`heart, heart shape, heart pattern, heart shaped panel on the chest, printed motif, graphic print, logo on the sweater, two tone sweater, colour blocked top, patterned knit, bandeau, tube top, strapless top, corset, purple top, lavender top, mauve knit, violet fabric, second garment over the sweater, single merged blue garment, oversized baggy cardigan, dropped shoulders, long skirt, skirt below the knee, brown tights, olive tights, grey tights, knee high socks, thigh high socks, bare thighs, hoodie, hood, zipper, drawstring, headphones on her ears, headphones on top of her head, long bangs covering one eye, one eye hidden behind hair`.

**miku_c2_neutral**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, symmetrical upright stance, both legs parallel, weight evenly on both feet, centered figure, zoomed out, wide white margin above her hair, white space below her shoes, nakano miku, medium length brown hair, chestnut brown hair, long straight bangs, both eyes clearly visible, blue eyes, blue headphones around neck, headphones resting on the turtleneck collar, calm neutral expression, quiet soft eyes, small closed mouth, peaceful look, arms relaxed at her sides, both hands fully visible, plain light grey ribbed turtleneck sweater, solid light grey knit, one uniform colour across the whole sweater, simple vertical ribbed texture, neat regular fit, ribbed sweater hem resting at her waist, short open knitted cardigan in medium sky blue, azure blue knit, waist length cardigan, cardigan hem ending at her waist, slim fitted cardigan, smooth thin knit, natural shoulder seams, close fitting narrow sleeves, sleeves ending at her wrists, navy blue pleated skirt, short pleated skirt, skirt fully visible below the cardigan, skirt hem ending above her knees, opaque black pantyhose, solid black tights, dark tights covering her legs all the way from the skirt down to her shoes, navy blue loafers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**miku_c2_sonriendo**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, symmetrical upright stance, both legs parallel, weight evenly on both feet, centered figure, zoomed out, wide white margin above her hair, white space below her shoes, nakano miku, medium length brown hair, chestnut brown hair, long straight bangs, both eyes clearly visible, blue eyes, blue headphones around neck, headphones resting on the turtleneck collar, soft gentle smile, eyes slightly narrowed, hands lightly clasped in front of her waist, plain light grey ribbed turtleneck sweater, solid light grey knit, one uniform colour across the whole sweater, simple vertical ribbed texture, neat regular fit, ribbed sweater tucked into the skirt waistband, short open knitted cardigan in medium sky blue, azure blue knit, waist length cardigan, cardigan hem ending at her waist, slim fitted cardigan, smooth thin knit, natural shoulder seams, close fitting narrow sleeves, sleeves ending at her wrists, navy blue pleated skirt, short pleated skirt, skirt fully visible below the cardigan, skirt hem ending above her knees, opaque black pantyhose, solid black tights, dark tights covering her legs all the way from the skirt down to her shoes, navy blue loafers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**miku_c2_sonrojada**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, both hands clasped behind her back, arms tucked behind her body, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, zoomed out, wide white margin above her hair, white space below her shoes, nakano miku, slender build, medium length brown hair, chestnut brown hair, long straight bangs, both eyes clearly visible, blue eyes, blue headphones around neck, headphones resting on the turtleneck collar, deep blush on her cheeks, looking down shyly, eyes lowered to one side, small closed mouth, narrow relaxed shoulders, plain light grey ribbed turtleneck sweater, solid light grey knit, one uniform colour across the whole sweater, simple vertical ribbed texture, neat regular fit, ribbed sweater tucked into the skirt waistband, short open knitted cardigan in medium sky blue, azure blue knit, waist length cardigan, cardigan hem ending at her waist, slim fitted cardigan, cardigan lying close against her sides, smooth thin knit, natural shoulder seams, close fitting narrow sleeves, navy blue pleated skirt, short pleated skirt, skirt fully visible below the cardigan, skirt hem ending above her knees, opaque black pantyhose, solid black tights, dark tights covering her legs all the way from the skirt down to her shoes, navy blue loafers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading
```

**miku_c2_escondida** (expresión propia)
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, body facing the viewer, head turned to one side, face in three quarter view, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, zoomed out, wide white margin above her hair, white space below her shoes, nakano miku, slender build, medium length brown hair, chestnut brown hair, long straight bangs, both eyes clearly visible, blue eyes, shyly turning her face away, eyes glancing sideways at the viewer, blushing, one hand holding the turtleneck collar up over her mouth and nose, fingers gripping the collar fabric in front of her mouth, mouth and nose hidden behind the collar, other arm hanging straight down at her side, blue headphones around neck, headphones sitting low on her shoulders, headphones far below her chin, narrow relaxed shoulders, plain light grey ribbed turtleneck sweater, solid light grey knit, one uniform colour across the whole sweater, simple vertical ribbed texture, neat regular fit, ribbed sweater tucked into the skirt waistband, short open knitted cardigan in medium sky blue, azure blue knit, waist length cardigan, cardigan hem ending at her waist, slim fitted cardigan, cardigan lying close against her sides, smooth thin knit, natural shoulder seams, close fitting narrow sleeves, sleeves ending at her wrists, navy blue pleated skirt, short pleated skirt, skirt fully visible below the cardigan, skirt hem ending above her knees, opaque black pantyhose, solid black tights, dark tights covering her legs all the way from the skirt down to her shoes, navy blue loafers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**miku_c2_radiante**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, symmetrical upright stance, both legs parallel, weight evenly on both feet, centered figure, zoomed out, wide white margin above her hair, white space below her shoes, nakano miku, slender build, medium length brown hair, chestnut brown hair, long straight bangs, both eyes clearly visible, blue eyes, blue headphones around neck, headphones resting on the turtleneck collar, bright open smile, happy shining eyes, head tilted slightly, both hands holding the headphones around her neck, elbows close to her body, narrow relaxed shoulders, plain light grey ribbed turtleneck sweater, solid light grey knit, one uniform colour across the whole sweater, simple vertical ribbed texture, neat regular fit, ribbed sweater tucked into the skirt waistband, short open knitted cardigan in medium sky blue, azure blue knit, waist length cardigan, cardigan hem ending at her waist, slim fitted cardigan, cardigan lying close against her sides, smooth thin knit, natural shoulder seams, close fitting narrow sleeves, sleeves ending at her wrists, navy blue pleated skirt, short pleated skirt, skirt fully visible below the cardigan, skirt hem ending above her knees, opaque black pantyhose, solid black tights, dark tights covering her legs all the way from the skirt down to her shoes, navy blue loafers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**Qué vigilar:**
- **Los audífonos van al cuello en las cinco.** Si un render se los pone en las orejas,
  se descarta (GUIA §2: hay líneas que dejan de tener sentido). Lo más probable es que
  pase en `radiante`, porque las manos están en ellos.
- **La sudadera del Cap. 1:** la LoRA conoce a Miku con sudadera de capucha y puede
  añadirle capucha o cremallera. Si aparece, la tanda se descarta.
- **La rebeca y el jersey** pueden fundirse en una sola prenda azul. Tienen que verse dos
  capas: el gris perla dentro y el celeste fuera.
- **En `escondida`,** el cuello subido puede tapar los audífonos o subirlos con él. Vale
  que se vean por debajo del cuello levantado; no vale que acaben en la cabeza.
- **La `neutral` tiene que verse tranquila, no apagada** (CAP2 §10). Si sale triste,
  añade lo que la sostuvo en el CG: `faint calm smile, softly curved mouth, relaxed
  level eyebrows`.
- **La silueta ya no la manda el CG** (10/12): rebeca corta que termina en la cintura,
  estrecha y con las mangas hasta la muñeca; jersey metido en la falda; falda corta
  plisada por encima de la rodilla; medias oscuras; los dos ojos a la vista. Si la
  rebeca se alarga o las mangas tapan las manos, se repite el render.
- **El color, no contra el CG:** en el CG la rebeca mide `#B0D8E8` porque la aclara la
  clave ámbar. En el sprite, con luz plana de estudio, tiene que medir cerca de
  `#5DADE2`. No se elige un candidato por parecerse al CG en color.
- **La franja clara sobre el flequillo** es el brillo canónico de la LoRA de personaje
  (§2bis), no un defecto: no se descarta por eso.
- **El pelo:** castaño. No se corrige.

### Yotsuba

LoRA: 中野四葉 サンプル(アニメ)Tsubaki.2バージョン · 0.8

**Set cerrado el 04/12/2026** con estos cinco prompts (misma semilla). Renders elegidos:
`neutral` 2, `sonriendo` 2, `sonrojada` 1, `saludando` 2 y `radiante` 2 de sus tandas.

**yotsuba_c2_neutral**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, large empty space above the head, hair ribbon fully inside the frame, nakano yotsuba, short orange hair, bob cut, large green rabbit ear hair ribbon on top of her head, green hair bow, blue eyes, calm neutral expression, closed mouth, bright attentive eyes, arms relaxed at her sides, loose fit overall shorts, baggy short dungarees in fresh mint green, green shoulder straps with buttons, flat bib with one rectangular front pocket, loose white long sleeve t-shirt, sleeves rolled up above the elbows, cuffed sleeves, bare forearms, bare legs, short white socks, green and white high top sneakers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**yotsuba_c2_sonriendo**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, large empty space above the head, hair ribbon fully inside the frame, nakano yotsuba, short orange hair, bob cut, large green rabbit ear hair ribbon on top of her head, green hair bow, blue eyes, big open mouth smile, cheerful, one fist raised to shoulder height, other arm relaxed at her side, loose fit overall shorts, baggy short dungarees in fresh mint green, green shoulder straps with buttons, flat bib with one rectangular front pocket, loose white long sleeve t-shirt, sleeves rolled up above the elbows, cuffed sleeves, bare forearms, bare legs, short white socks, green and white high top sneakers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**yotsuba_c2_sonrojada**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, large empty space above the head, hair ribbon fully inside the frame, nakano yotsuba, short orange hair, bob cut, large green rabbit ear hair ribbon on top of her head, green hair bow, blue eyes, blushing cheeks, nervous smile, scratching her cheek with one finger, other hand behind her back, loose fit overall shorts, baggy short dungarees in fresh mint green, green shoulder straps with buttons, flat bib with one rectangular front pocket, loose white long sleeve t-shirt, sleeves rolled up above the elbows, cuffed sleeves, bare forearms, bare legs, short white socks, green and white high top sneakers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**yotsuba_c2_saludando** (expresión propia)
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, large empty space above the head, hair ribbon fully inside the frame, nakano yotsuba, short orange hair, bob cut, large green rabbit ear hair ribbon on top of her head, green hair bow, blue eyes, wide open mouth grin, energetic, both arms raised to head height, both open hands waving beside her head, both hands fully inside the frame, loose fit overall shorts, baggy short dungarees in fresh mint green, green shoulder straps with buttons, flat bib with one rectangular front pocket, loose white long sleeve t-shirt, sleeves rolled up above the elbows, cuffed sleeves, bare forearms, bare legs, short white socks, green and white high top sneakers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**yotsuba_c2_radiante**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, standing upright, straight back, legs straight, feet slightly apart, centered figure, large empty space above the head, hair ribbon fully inside the frame, nakano yotsuba, short orange hair, bob cut, large green rabbit ear hair ribbon on top of her head, green hair bow, blue eyes, beaming smile, eyes closed happily, head tilted slightly to the side, both hands clasped together at her chest, elbows close to her body, loose fit overall shorts, baggy short dungarees in fresh mint green, green shoulder straps with buttons, flat bib with one rectangular front pocket, loose white long sleeve t-shirt, sleeves rolled up above the elbows, cuffed sleeves, bare forearms, bare legs, short white socks, green and white high top sneakers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**Qué vigilar:**
- **El lazo cortado arriba** (GUIA §9): si en el render original hay verde en la fila 0,
  se regenera. Al normalizar, siempre con `--extra-arriba 50`.
- **`saludando` con las manos a la altura de la cabeza, no por encima.** Si quedan por
  debajo de las puntas del lazo, caben igual que él.
- **El peto con «copas»** y el pliegue en la entrepierna: salen en una de cada dos
  tandas. Se repite el render; el prompt ya da el peto plano.
- **El overol** puede salir vaquero azul, como el de Raiha, o verde oscuro oliva, como su
  referencia ①. El lima se acepta; el verde oscuro, dentro de un set lima, no.
- **La LoRA vuelve al uniforme** (chaleco amarillo y lazo al cuello). Si sale amarillo,
  se descarta: además, el amarillo es de Ichika en este capítulo.
- **El recorte:** la camiseta blanca pegada al verde y al naranja mide «cálida». Desde un
  PNG ya recortado, `limpiar_halo.py --solo-halo` (GUIA §4).

### Itsuki

LoRA: 中野五月 サンプル(アニメ)Tsubaki.2バージョン · 0.8

**Set cerrado el 13/12/2026 (A05).** Los cinco prompts de abajo con la misma semilla (la apunta Adrian). Renders elegidos: `neutral` 4, `sonriendo` 1, `sonrojada` 4, `orgullosa` 4 y `radiante` 1, cada uno de su tanda. En `orgullosa` se probó `head placed lower in the frame, wide empty margin above the hair` en lugar de `empty space above the head` y no cambió nada (márgenes de 0-4 px igual que sin él): no se usa. No se escribe `above the ribbon tips` en Itsuki (puede inventar un lazo) ni `ahoge` (genera dos). Los destellos de cómic de `radiante` se quitaron junto con el fondo, antes de normalizar.

**Normalizado:** lienzo de **760×960** (`--extra-arriba 30`, ojos en y = 229): el ahoge no cabe en 930. `--eje` a mano, en el centro de la falda a la altura de la cadera. La IPD cruda de la `neutral` engaña (cara un 5-6 % más ancha que en las demás a 77,2): va con `--ipd 74,0`. `orgullosa` lleva `--ojos` calibrado con la distancia entre horquillas y el ancho de cara: el centroide de las pestañas cerradas sobreestima la IPD un 10 %. El cuerpo se alinea por el borde superior de la banda del fajín (y = 512). `sonrojada` y `orgullosa` se encogieron **solo en vertical** desde y = 315 con `normalizar_estirado.py`, en un único remuestreo desde el original. Los originales llegaron con el fondo ya quitado (RGBA, interior a alfa 254), así que `normalizar_sprite.py` conserva su alfa. Halo: `limpiar_halo.py` sin opciones (no borró ningún hueco) y después el pelado de A04 (GUIA_ARTE §4), con el ahoge y las puntas finas del pelo protegidos por la máscara. Los mechones sueltos rosa pálido junto al pelo son del dibujo, no halo: se quedan.

| Sprite | `--ojos` | `--eje` | `--ipd` | Estirado vertical |
|---|---|---|---|---|
| `itsuki_c2_neutral` | 317,172,379,157 | 352 | 74,0 | — |
| `itsuki_c2_sonriendo` | 326,210,393,199 | 359 | 77,2 | — |
| `itsuki_c2_sonrojada` | 328,182,397,180 | 360 | 77,2 | ×0,908 |
| `itsuki_c2_orgullosa` | 325,182,394,182 | 363 | 77,2 | ×0,912 |
| `itsuki_c2_radiante` | 323,215,393,204 | 359 | 77,2 | — |

**itsuki_c2_neutral**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, empty space above the head, nakano itsuki, very long bright red hair, deep crimson red hair, vivid red hair reaching past her waist, long flowing hair, golden star hair clips on both sides of her bangs, blue eyes, calm composed expression, closed mouth, serious polite look, hands folded neatly in front of her waist, cream blouse with long puffed sleeves, high ruffled collar, long red flared skirt, coral red maxi skirt with a small cherry print, high waisted skirt, ankle length maxi skirt, skirt hem reaching her ankles, long skirt covering her legs down to her ankles, wide dark red sash belt tied in a bow at the front of her waist, short white socks, brown loafers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**itsuki_c2_sonriendo**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, empty space above the head, nakano itsuki, very long bright red hair, deep crimson red hair, vivid red hair reaching past her waist, long flowing hair, golden star hair clips on both sides of her bangs, blue eyes, gentle polite smile, soft eyes, one hand raised touching a star hair clip, other hand resting on her skirt, cream blouse with long puffed sleeves, high ruffled collar, long red flared skirt, coral red maxi skirt with a small cherry print, high waisted skirt, ankle length maxi skirt, skirt hem reaching her ankles, long skirt covering her legs down to her ankles, wide dark red sash belt tied in a bow at the front of her waist, short white socks, brown loafers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**itsuki_c2_sonrojada**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, empty space above the head, nakano itsuki, very long bright red hair, deep crimson red hair, vivid red hair reaching past her waist, long flowing hair, golden star hair clips on both sides of her bangs, blue eyes, blushing, flustered, eyes looking away, one hand covering her mouth, other arm close to her body, cream blouse with long puffed sleeves, high ruffled collar, long red flared skirt, coral red maxi skirt with a small cherry print, high waisted skirt, ankle length maxi skirt, skirt hem reaching her ankles, long skirt covering her legs down to her ankles, wide dark red sash belt tied in a bow at the front of her waist, short white socks, brown loafers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**itsuki_c2_orgullosa** (expresión propia)
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, empty space above the head, nakano itsuki, very long bright red hair, deep crimson red hair, vivid red hair reaching past her waist, long flowing hair, golden star hair clips on both sides of her bangs, proud dignified expression, eyes closed, chin raised, closed mouth, one hand placed flat on her chest, other arm straight at her side, cream blouse with long puffed sleeves, high ruffled collar, long red flared skirt, coral red maxi skirt with a small cherry print, high waisted skirt, ankle length maxi skirt, skirt hem reaching her ankles, long skirt covering her legs down to her ankles, wide dark red sash belt tied in a bow at the front of her waist, short white socks, brown loafers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**itsuki_c2_radiante**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, empty space above the head, nakano itsuki, very long bright red hair, deep crimson red hair, vivid red hair reaching past her waist, long flowing hair, golden star hair clips on both sides of her bangs, blue eyes, bright happy smile, open mouth, sparkling eyes, both fists held up near her chest in excitement, cream blouse with long puffed sleeves, high ruffled collar, long red flared skirt, coral red maxi skirt with a small cherry print, high waisted skirt, ankle length maxi skirt, skirt hem reaching her ankles, long skirt covering her legs down to her ankles, wide dark red sash belt tied in a bow at the front of her waist, short white socks, brown loafers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**Qué vigilar:**
- **Las cerezas** aguantan (borrador del sprite y CG del 07/12): se quedan, sin plan B. **La falda** sale midi si faltan los tres tokens de largo.
- **La falda** tira a rosa o a magenta, como en su referencia ③, y entonces choca con
  Nino. Tiene que ser rojo coral.
- **El ahoge:** no va en el prompt, porque el token genera dos (GUIA §7). La LoRA suele
  ponerlo; si falta en alguna, se acepta antes que tener dos.
- **Las horquillas** salen amarillo plano o plateadas. Tienen que ser doradas, una a
  cada lado del flequillo.
- **`orgullosa` lleva los ojos cerrados:** `normalizar_sprite.py` no detecta el iris, así
  que hace falta `--ojos x1,y1,x2,y2` a mano (GUIA §5).
- **El pelo** tiene que pasar de la cintura. Si sale por el pecho, añade `very long hair`.
- **El ahoge toca la fila 0** en uno o dos de cada cuatro renders: se descartan esos. Ningún cambio de prompt lo arregló.
- **La falda que vuela hacia un lado** sale en casi todas las tandas: se elige el render con la falda quieta.
- **Efectos de cómic** (garabatos de sudor en `sonrojada`, destellos en `radiante`): los garabatos se descartan; los destellos sueltos en el fondo se borran sobre una copia del original.
- **Siluetas:** `sonrojada` va con el brazo cruzado por delante, porque la mano en la boca con el otro brazo al costado se parecía a `orgullosa`.

---

## 2bis. Prompts de los CG del acuario (A18a y A18b, 06-07/12/2026)

**Configuración (GUIA §1, tabla «CG individual», y §8):**
- **Modelo base: Tsubaki.2, nivel Pro (7.800 créditos).** El nivel Pro es el que añade
  el **campo negativo**; Lite (3.200) y Standard (4.200) no lo tienen. El negativo no
  depende del modelo base, como decía la versión vieja de §1.
- **LoRA de serie go-toubun a 0.3 + LoRA de personaje a 0.8.** Al contrario que los
  sprites, que van sin el de serie.
- **1280×720 horizontal.** Lanczos a 1920×1080 y WebP 95 (GUIA §8).
- **Si el campo negativo viene relleno, en un CG hay que borrar `cropped`,
  `simple background` y `transparent background`.** En un sprite esos tres estorban;
  en un CG son peor, porque aquí sí queremos fondo descrito y primer plano cortado.
- **Semilla: apuntarla.** Los cinco CG del acuario no comparten semilla (son sitios
  distintos), pero sin ella no se puede sacar una variante del mismo plano.

**Lecciones de A18a, valen para A18b y para los CG de las citas:**
- **Nada de `low angle from slightly below` ni `slight dutch angle`.** El modelo los
  desboca: pedir «ligero» produce un picado de 30-40° y la figura se lee tumbada. Se
  fuerza en positivo: `camera at eye level`, `her body upright and vertical in the
  frame`, `horizon line roughly horizontal`.
- **Matar el ángulo la centra y la aplana**, que es lo que §7 prohíbe. Hay que
  compensar con `off center toward the right half of the frame` y un giro leve del
  cuerpo.
- **La escala hay que forzarla con tres tokens**: `figure filling the full height of
  the frame`, `her head near the top edge`, `her shoes near the bottom edge`.
- **Nada de `entrance hall` ni sustantivos de puerta donde no hay puerta**: el modelo
  construye unas puertas de ascensor con jambas doradas. Si hace falta una puerta de
  verdad (Miku), se nombra como `open doorway with a warm lit corridor beyond`.
- **El negativo ayuda pero no gana solo** contra la LoRA (el peto de Yotsuba bajó de
  4/4 a 1/4, no a 0/4). El colorete no se gana nunca: no gastes tokens en él.
- **La banda de rayas crema sobre el fleco no es el artefacto de §1.** Está igual en
  los sprites generados sin LoRA de serie: es el brillo canónico del LoRA de personaje
  y la firma visual de §7. No bajar la serie a 0.2 por eso, y no ponerla en el negativo.
- **La luz dorada saturada gana al azul del acuario sin discusión.** En el CG de
  Yotsuba hay un tanque azul en cuadro y el lima de su overol manda igual. La regla de
  «ningún tanque en cuadro» que se propuso al principio era innecesaria.
- **Comprobar el color contra el sprite cuando el sprite existe.** El keeper de Yotsuba
  se eligió por eso: su verde medía `#B0D868`/`#A8D868` contra `#B0C868`/`#A8C868` del
  sprite (mismo R y mismo B), mientras los otros tres candidatos se iban al amarillo.

---

### cg_yotsuba_acuario · vestíbulo

LoRA: `中野四葉 サンプル(アニメ)Tsubaki.2バージョン` · 0.8 + serie 0.3 · Pro

Sostiene 19-20 líneas (l. 757-814). **El protagonista no sale en cuadro**: ella saluda
de lejos, a la cámara, y un antebrazo en primer plano taparía el overol, que se estrena
aquí. Luz de día cálida desde el cristal de la entrada, que queda detrás de la cámara.

```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style, wide horizontal composition, cinematic close framing, camera at eye level, slight high angle looking down at her, camera positioned slightly to her left, her body upright and vertical in the frame, horizon line roughly horizontal, she stands off center toward the right third of the frame, her body turned very slightly to one side, her bib fully facing the viewer, her face turned to the viewer, figure filling the full height of the frame, her head near the top edge, her shoes near the bottom edge, ribbon tips fully inside the frame with a small margin above, floor occupying only the lower third of the frame, 1girl, solo, only one person in the entire image, only one face in the image, nakano yotsuba, short orange hair, bob cut, large green rabbit ear hair ribbon on top of her head, green hair bow, blue eyes, big open mouth smile, beaming cheerful grin, bright happy eyes, looking straight at the viewer, standing upright, straight back, both arms raised and waving with both hands, hands at head height, elbows bent outward, palms facing the viewer, waving at the viewer, loose fit overall shorts, baggy short dungarees in fresh mint green, green shoulder straps with buttons, completely flat bib panel, wide stiff boxy bib, flat rectangular chest panel, loose fabric hanging straight down from the straps, one rectangular front pocket, loose white long sleeve t-shirt worn under the green bib, sleeves pushed up to mid forearm, cuffed rolled sleeves bunched at the elbow, bare forearms, bare wrists, bare legs, short white socks, green and white high top sneakers, indoors, wide open aquarium lobby, tall wall banner behind her with a large whale shark photograph printed on it, blurred families with children walking in the background, polished pale stone floor, background softly out of focus, bright warm late morning daylight pouring in from the glass wall behind the viewer, saturated golden sunlight on her face and clothes, warm golden key light from the front, warm bounce light from the pale stone floor, strong horizontal highlight bands in her hair, warm saturated colors, vivid fresh green clothing, soft shading, deep focus, entire scene in sharp detail, clean lineart, natural hands with five fingers, anime background art
```

Negativo:

```
elevator, elevator doors, sliding doors, doorway, door frame, brass door panels, metal door jambs, threshold strip on the floor, narrow corridor, symmetrical architecture, vertical panels framing the figure, centered symmetrical composition, small figure in a large empty room, distant full shot, dutch angle, tilted camera, rotated composition, diagonal horizon, lying down, reclining, bird's eye view, top down view, breasts, large breasts, cleavage, bust line, chest curve under the bib, rounded bib, curved fitted bib, fitted bodice, tight clothing, long sleeves covering the wrists, cuffs at the wrists, cropped legs, figure cut off at the thigh, frame, border, decorative frame, multiple views, split panel, watermark, text, signature, speech bubble, letterboxing, 2girls, 3girls, multiple girls, duplicate character, twins, male face, boy's face, second face, handcuffs, chains, jewelry, dark skin, white band across the bangs, white streak on the fringe, school uniform, blazer, sailor collar, yellow vest, neck ribbon, blue denim overalls, dark olive green overalls, bare midriff, high heels, blue color cast over the whole image, monochrome blue tint, desaturated washed out colors, extra fingers, deformed hands, fused fingers
```

**Qué vigilar:**
- **El verde tiene que salir lima**, el mismo que el set de sprites. El token es
  `fresh mint green` a propósito; no corregir hacia #58D68D o el CG y el sprite dejan
  de ser la misma ropa.
- **El peto plano.** Con el negativo bajó a 1 de cada 4; sin él salía en los cuatro.
  Si sale con copas, se repite el render, no se toca el prompt.
- **Las mangas remangadas** hasta medio antebrazo. Necesitaron tres tokens
  redundantes; con uno solo salen hasta la muñeca en los cuatro.
- **El lazo entero**, con margen arriba. Con los brazos levantados el modelo sube la
  figura.
- **El cartel del tiburón como banner de pared**, no como tanque: ella vuelve a
  mirarlo al final de la escena.
- **Nada de jambas verticales a los lados.** Si aparecen, es el ascensor.

---

### cg_ichika_acuario · anfiteatro de los delfines

LoRA: `中野一花 サンプル(アニメ)Tsubaki.2バージョン` · 0.8 + serie 0.3 · Pro

Sostiene 20-21 líneas (l. 1004-1071). **Cámara a su izquierda**, que es el lado del
hombro desnudo y del tirante rosa, el único rosa del atuendo. **Protagonista: antebrazo
y mano cortados por la esquina inferior izquierda**, desenfocados; «Me senté a su lado»
ocurre dentro del CG. La piscina queda como franja estrecha al borde de abajo: si su
cian llega a la cara o al suéter, el amarillo pastel se hunde.

```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style, wide horizontal composition, cinematic close framing, camera at seat level beside her, camera positioned to her left, three quarter view of her from her left side, her body upright, horizon line roughly horizontal, she sits off center toward the right half of the frame, seated figure filling the full height of the frame, her head near the top edge, her sneakers near the bottom edge, both feet inside the frame, 1girl, solo, only one person in the entire image, only one face in the image, nakano ichika, short light pink hair, pastel pink hair, soft baby pink hair, plain hair with no ribbons, blue eyes, alert attentive eyes, clear focused gaze, eyes open and awake, calm concentrated expression, neutral focused face, closed mouth, absorbed in what she is watching, her head turned down toward the water but her face clearly visible in three quarter view to the viewer, sitting on the top concrete bleacher step, both feet flat on the step below her, lower legs vertical, knees bent at a right angle, thighs horizontal, wide open sitting posture, upper body leaning forward over her knees, elbows propped on top of her knees, forearms angled down in front of her shins, hands loosely clasped in the air between her knees, back curved forward, shoulders forward, loose oversized knitted sweater, soft pastel yellow sweater, pale pastel lemon knit, sweater slipping off only her left shoulder, left shoulder bare and facing the viewer, right shoulder fully covered by the sweater, right sleeve pulled up over the right shoulder, thin pink spaghetti strap lying on her bare left shoulder, pale pink camisole strap over bare skin, a single thin pink strap crossing the bare shoulder, long sleeves covering half of her hands, sweater hem resting at the waist, thin black belt at her waist, white jeans, white denim straight leg pants, wide straight cut trouser leg, relaxed loose fit through the leg, white canvas sneakers, indoors, dolphin show amphitheatre, rows of empty pale concrete bleacher steps descending in front of her, a thin strip of sunlit water far below at the left edge, the distant water sunlit and pale warm white, one small distant dolphin in the water, open roof above the stands, background softly out of focus, only two or three recognizable background elements, a blurred male forearm and hand resting on his knee in the lower left corner, cut off by the frame edge, out of focus foreground object, sharp focus on the girl, soft blurred foreground, warm saturated late morning sunlight coming through the open roof above the stands, strong golden side light from the upper left raking across her face and her sweater, warm golden key light, warm bounce light from the pale concrete steps, warm saturated colors, pastel yellow knit glowing warm, strong horizontal highlight bands in her hair, soft shading, clean lineart, natural hands with five fingers, anime background art
```

Negativo:

```
hugging own legs, hugging knees, knees drawn up to her chest, knees against her chest, curled up, fetal position, arms wrapped around her legs, arms around her shins, knees together and tucked in, compact crouched pose, chin resting on her knees, sad, melancholy, downcast, gloomy, lonely, depressed, frowning, pouting, tearful, sulking, tired, blue water, blue pool, cyan water, swimming pool, public bath, onsen, bathtub, poolside, swimsuit, bikini, wet clothes, dutch angle, tilted camera, rotated composition, diagonal horizon, bird's eye view, top down view, centered symmetrical composition, frontal symmetrical pose, small figure in a large empty space, distant full shot, cropped legs, figure cut off at the thigh, feet outside the frame, standing, elevator, doorway, door frame, corridor, 2girls, 3girls, multiple girls, duplicate character, twins, crowd of people, trainers, spectators in the stands, male face, boy's face, second face, full male figure, smiling, grin, open mouth smile, laughing, teasing expression, winking, one eye closed, sleepy, drowsy, yawning, closed eyes, half asleep, hair ribbons, hair bow, twin ribbons, long hair, reddish pink hair, dark rose pink hair, red hair, orange hair, blue jeans, denim blue trousers, blue pants, green skirt, pleated skirt, school uniform, blazer, sailor collar, yellow vest, skinny tight pants, leggings, mustard yellow, orange sweater, sweater tied around the waist, both shoulders bare, off shoulder dress, bare midriff, high heels, boots, frame, border, decorative frame, multiple views, split panel, watermark, text, signature, speech bubble, letterboxing, handcuffs, chains, jewelry, dark skin, extra fingers, deformed hands, fused fingers
```

**Qué vigilar:**
- **`leaning forward` va a propósito.** La prohibición de A01 es para sprites, donde la
  LoRA dobla las rodillas y baja la figura respecto al set. Aquí está sentada y no hay
  eje que romper.
- **La postura abierta.** Sin los tokens de `feet flat on the step below` + `lower legs
  vertical` + `thighs horizontal`, el modelo la pone abrazándose las rodillas, que es
  la pose canónica y además se lee triste.
- **Que no esté triste.** Importa de guion: el remate de la escena es «Ese guiño sí
  era de actriz. Lo de antes, no», y necesita que el jugador no le haya visto la
  tristeza antes.
- **La cara seria y despierta.** La LoRA tira a la sonrisa cómplice. Si sonríe o sale
  adormilada, se repite el render.
- **El hombro izquierdo** con su bloque de tres tokens, y **el tirante rosa**, que en
  los sprites se toleraba ausente pero aquí va sobre el hombro que mira a cámara.
- **El amarillo.** Si se va a mostaza, bajar `warm saturated colors` a `warm colors`
  antes de tocar el token de la prenda: el problema es la clave, no el suéter.

---

### cg_miku_acuario · sala del celacanto

LoRA: `中野三玖 アニメ(サンプル)Tsubaki.2バージョン` · 0.8 + serie 0.3 · Pro

Sostiene 20-21 líneas (l. 1330-1388 de `03_cap2_apertura.rpy`; el `scene` está en la 1327), de «Miku estaba parada frente al tanque» a «Porque siguen ahí, aunque ya nadie pelee por ellos». **Rehecho el 13/12/2026 (A18c).** El de A18a tenía la rebeca larga y el jersey por fuera, y era tan lejano que la cara medía unos 140 px a 1080 (las otras cuatro, 215-300).

**Encuadre:** plano americano (`cowboy shot`), de la cabeza a la parte alta del muslo, cortado justo bajo el bajo de la falda. Ella va en la mitad derecha, con el cuerpo hacia el tanque de la izquierda y la cara en tres cuartos. La cara mide unos 290 px a 1080. **Protagonista fuera de cuadro**: la cámara es él en la entrada («No me oyó llegar»). La luz cálida la justifican el foco del expositor y el pasillo ámbar del fondo.

**Expresión:** absorta, leyendo el cartel. Boca cerrada con una sonrisa mínima y ojos bajados de lado, no a cámara («O hizo como que no»). La risa abierta viene después del CG, con Raiha.

**Keeper:** render 2 de la segunda tanda (semilla: la apunta Adrian). Retoque: la mano derecha (dedos en garra), con la herramienta de manos de PixAI. Escalado sin bajar la saturación (126).

**Pesos:** sintaxis `(token:1.2)` de A1111 (Tsubaki.2 es SD 1.5). Entre 1.15 y 1.3 para lo que la LoRA pierde, 0.8 para la sonrisa leve y nada por encima de 1.3.

Positivo:
```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style, wide horizontal composition, (cowboy shot:1.3), medium shot from her head down to her upper thighs, frame cut just below her skirt hem, her figure filling the full height of the frame, small margin above her hair, camera at eye level, slight high angle looking down at her, her body upright and vertical in the frame, horizon line roughly horizontal, she stands off center toward the right half of the frame, her body turned toward the tank on the left, her head turned slightly down, (her face in three quarter view toward the viewer, her face clearly visible:1.15), 1girl, solo, only one person in the entire image, only one face in the image, nakano miku, medium length brown hair, chestnut brown hair, (long straight bangs, both eyes clearly visible:1.25), blue eyes, (quietly absorbed expression, calm and content, closed mouth:1.2), (light smile:0.8), relaxed level eyebrows, soft attentive eyes, (eyes looking sideways and down toward the placard:1.15), reading the small exhibit placard beside the tank, standing still, (arms relaxed at her sides, both hands fully visible, sleeves ending at her wrists:1.2), (blue headphones around her neck, headphones resting on the turtleneck collar:1.25), plain light grey ribbed turtleneck sweater, solid light grey knit, one uniform colour across the whole sweater, simple vertical ribbed texture, neat regular fit, (sweater tucked into the skirt waistband, skirt waistband clearly visible:1.3), (short open knitted cardigan, waist length cardigan, cardigan hem ending at her waist:1.3), (skirt fully visible below the cardigan, cardigan hem resting on the skirt waistband:1.25), cardigan in medium sky blue, azure blue knit, slim fitted cardigan, cardigan lying close against her sides, smooth thin knit, natural shoulder seams, close fitting narrow sleeves, navy blue pleated skirt, short pleated skirt, skirt hem ending above her knees, opaque black pantyhose, dark tights visible below the skirt hem, indoors, small quiet aquarium exhibit room, large water tank on the left side of the frame, one large ancient coelacanth further back inside the tank, prehistoric lobe finned fish, dark steel blue grey fish, deep blue grey scales with pale speckles, thick fleshy stalked fins, blunt heavy head, dull matte body, the whole fish inside the tank, small illuminated exhibit placard on the tank frame beside her, placard text too small to read, open doorway behind her on the right with a warm lit corridor beyond, dark wall panels, background softly out of focus, sharp focus on the girl, only two or three recognizable background elements, (warm amber exhibit spotlight from the ceiling falling on her face:1.15), saturated golden warm key light, warm orange glow spilling from the corridor doorway behind her, warm rim light along her hair and shoulders separating her from the dark background, pale cyan tank glow only as a cool fill on her left side, warm light on her cheek, warm saturated colors, the sky blue cardigan clearly lighter than the dark background, strong horizontal highlight bands in her hair, soft shading, clean lineart, natural hands with five fingers, anime background art
```

Negativo:
```
(full body:1.2), (feet, shoes, loafers:1.1), (distant shot, wide shot, small figure in a large room, tiny figure:1.2), (close-up, portrait, face focus, bust shot:1.1), (long cardigan, knee length cardigan, cardigan below the waist, cardigan covering the skirt:1.3), (untucked sweater, sweater hem hanging over the skirt, sweater covering the waistband:1.3), oversized baggy cardigan, dropped shoulders, (sleeves past wrists, sleeves past fingers, hands hidden in sleeves:1.25), arms crossed, hands behind back, (hair over one eye, bangs covering her eyes, one eye hidden behind hair:1.3), (headphones on her ears, headphones on top of her head, headphones over her mouth:1.25), pearl necklace, (broad smile, grin, open mouth smile, laughing, teeth:1.2), (looking at viewer:1.1), sad, melancholy, downcast, gloomy, lonely, tearful, frowning, pouting, sleepy, drowsy, blank expression, vacant stare, drooping eyebrows, furrowed brow, closed eyes, strict side profile view of the face, heart, heart shape, heart pattern, heart shaped panel on the chest, printed motif, graphic print, logo on the sweater, two tone sweater, colour blocked top, patterned knit, bandeau, tube top, strapless top, corset, purple top, lavender top, mauve knit, violet fabric, second garment over the sweater, single merged blue garment, hoodie, hood, zipper, drawstring, brown tights, olive tights, grey tights, knee high socks, thigh high socks, bare thighs, long skirt, skirt below the knee, goldfish, koi, carp, golden fish, orange fish, shiny golden scales, glossy fish, small fish, school of fish, fish cut off by the frame edge, pamphlet, brochure, paper in her hands, holding a book, large legible text, latin alphabet lettering, blue color cast over the whole image, monochrome blue tint, (cool blue lighting on her face, blue light on her skin:1.15), dark underlit scene, night scene, desaturated washed out colors, water tank filling the background, aquarium tunnel, elevator, elevator doors, sliding doors, swimming pool, dutch angle, tilted camera, rotated composition, diagonal horizon, bird's eye view, top down view, centered symmetrical composition, (2girls, multiple girls, duplicate character, twins:1.2), reflection of a girl in the glass, crowd of people, (male hand, hand in the foreground, extra hands, extra arms:1.2), male face, boy's face, second face, full male figure, frame, border, decorative frame, multiple views, split panel, watermark, text, signature, speech bubble, letterboxing, handcuffs, chains, jewelry, dark skin, high heels, boots, extra fingers, deformed hands, fused fingers
```

**Qué vigilar:**
- **El largo de la rebeca es lo que más cuesta.** Sin `skirt fully visible below the cardigan` (el token que llevaban los sprites), las cuatro de la primera tanda salieron con la rebeca hasta la cadera aunque el bloque de la rebeca estaba a 1.3. Con él, una de cuatro quedó a la cintura. Si se regenera, se repite con la semilla del keeper; no se sube el peso.
- **En plano medio se quitan del negativo `cropped legs` y `feet outside the frame`**: ahora queremos las piernas cortadas.
- **Las manos:** 3 de 8 renders escondieron una mano o las dos, aunque `hands behind back` está en el negativo. Se elige el render con las dos manos a la vista; los dedos se arreglan con la herramienta de manos de PixAI, no regenerando.
- **El mechón entre los ojos** es el del sprite: vale mientras se vean los dos iris.
- **No mira a cámara** en ninguno de los ocho: `(looking at viewer:1.1)` en el negativo basta.
- **El pez** puede quedar cortado por el borde izquierdo: se acepta si se ven la cabeza y las aletas lobuladas.
- **Sin protagonista en cuadro.** Su mano en primer plano era la fuente de las manos deformes del CG anterior.

---

### cg_nino_acuario · sala de las medusas

LoRA: `中野二乃 アニメ(サンプル)Tsubaki.2バージョン` · 0.8 + serie 0.3 · Pro

Sostiene ~19-20 líneas: de «La luz de las medusas le daba en la cara» a «Lo dijo
orgullosa». Muestra el segundo después del reflejo: se gira hacia él, pillada, con una
mano en el pelo y la otra en la cadera («...No me estaba mirando»).

**Keeper:** B3 (semilla: la apunta Adrian). Retoque: **una edición en ChatGPT** con
`nino_molesta` de referencia solo para los ojos; de ella se pegaron con máscara de borde
suave los ojos, las dos manos y el tramo derecho de la barandilla sobre el render de
PixAI. Después, Adrian corrigió a mano la mancha del ojo.

Positivo:
```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style, wide horizontal composition, cinematic close framing, camera at eye level, slight high angle looking down at her, her body upright and vertical in the frame, horizon line roughly horizontal, she stands off center toward the left half of the frame, her body facing the viewer, her head turned slightly away, her eyes glancing sideways at the viewer, her face clearly visible, figure filling the full height of the frame, her head near the top edge, her shoes near the bottom edge, both feet inside the frame, hair ribbons fully inside the frame with a small margin above, 1girl, solo, only one person in the entire image, only one face in the image, nakano nino, short reddish pink hair, darker rose pink hair, shoulder length hair, large black and green ribbons tied on both sides of her head, twin ribbons, prominent hair ribbons, blue eyes, caught off guard, slightly flustered, defensive pout, closed mouth, standing upright, feet slightly apart, one hand still raised to the side of her head touching her hair below the ribbon, other hand resting on her hip, elbow pointing outward, white blouse with a rounded peter pan collar, long sleeves, small lilac ribbon bow at the collar matching the dress, sleeveless lilac pinafore dress, light purple jumper dress, soft lavender colour, flared knee length skirt, short cropped knitted cardigan in deep plum purple, aubergine purple knit, purple toned dark cardigan, cropped cardigan ending above the waist, small lilac buttons, bare knees, white frilled ankle socks, flat plum mary jane shoes with a strap, indoors, dim jellyfish exhibit room, large glass jellyfish tank behind her, several translucent moon jellyfish floating in the tank, one larger jellyfish among them, jellyfish glowing in warm amber and soft rose gold light, low metal handrail in front of the tank, dark walls, background softly out of focus, only two or three recognizable background elements, a blurred male hand resting on the metal handrail in the lower right corner, cut off by the frame edge, out of focus foreground object, sharp focus on the girl, soft blurred foreground, warm amber exhibit spotlight from above falling on her face, saturated golden warm key light from the front, warm amber and rose gold backlight from the tank behind her, warm rim light along her hair and shoulders separating her from the tank, warm light on her cheek, warm saturated colors, the lilac dress clearly lighter than the dark background, strong horizontal highlight bands in her hair, soft shading, clean lineart, natural hands with five fingers, anime background art
```

Negativo:
```
broad smile, grin, open mouth smile, laughing, crying, sad, melancholy, gloomy, angry shouting, closed eyes, looking at the glass, back to the viewer, strict side profile view of the face, blue jellyfish, neon blue glow, cyan light on her face, blue light on her skin, blue color cast over the whole image, monochrome blue tint, cool blue lighting, dark underlit scene, night scene, desaturated washed out colors, silhouette against the tank, face in shadow, brown cardigan, maroon cardigan, burgundy cardigan, red cardigan, long cardigan, cardigan below the waist, sky blue cardigan, blazer, navy blazer, school uniform, sailor collar, green skirt, pleated skirt, pink dress, magenta dress, burgundy dress, red dress, dark purple dress, cleavage, long hair, very long hair, twintails, hair past the shoulders, knee high socks, thigh high socks, over the knee socks, black tights, high heels, boots, dutch angle, tilted camera, rotated composition, diagonal horizon, bird's eye view, top down view, centered symmetrical composition, small figure in a large empty room, distant full shot, feet outside the frame, cropped legs, figure cut off at the thigh, ribbons cut off by the top edge, elevator, elevator doors, sliding doors, doorway, aquarium tunnel, swimming pool, reflection of a girl, 2girls, 3girls, multiple girls, duplicate character, twins, crowd of people, children, male face, boy's face, second face, full male figure, frame, border, decorative frame, multiple views, split panel, watermark, text, signature, speech bubble, letterboxing, handcuffs, chains, jewelry, dark skin, extra fingers, deformed hands, fused fingers, extra arms, hand merged with hair
```

**Qué vigilar:**
- **Nada de reflejos en el cristal.** La variante A pedía «su reflejo en el cristal» y en
  4 de 4 salió una segunda Nino opaca, mirando a cámara y sin invertir. En un juego de
  quintillizas se lee como otra hermana. El reflejo lo cuenta el narrador.
- **La torera abierta.** En la B2 salió abotonada y tapaba el cuerpo del pichi: se leía
  como chaqueta y falda. Se eligió la B3, con la torera abierta, aunque la composición
  de la B2 era mejor.
- **`dark plum purple` sale granate o marrón** (borrador del sprite). Con `deep plum
  purple, aubergine purple knit, purple toned dark cardigan` y el granate en el negativo
  sale ciruela oscura.
- **El cuerpo del pichi ceñido** es decisión de Adrian (07/12): no se afloja. Solo
  `cleavage` en el negativo.
- **La luz de las medusas** en ámbar y oro rosado resuelve §7 sin quitar el tanque: el
  lila aguanta como lavanda.
- **Los ojos y las manos** salieron con manchas y dedos fundidos en los dos finalistas:
  se arreglan con la edición de ChatGPT con un sprite del Cap. 1 como referencia, no
  regenerando.

### cg_itsuki_acuario · cafetería de los atunes

LoRA: `中野五月 サンプル(アニメ)Tsubaki.2バージョン` · 0.8 + serie 0.3 · Pro

Sostiene ~19-20 líneas: de «Itsuki estaba junto al cristal, con una bandeja delante» a
«Nosotros, por orgullo». Sentada en un taburete alto **de lado a la barra**, para que la
barra no tape la falda que estrena. El taburete vacío a su lado es el sitio de él.

**Keeper:** render 1 de la primera tanda (semilla: la apunta Adrian). Sin retoque: los
ojos están limpios, las manos se leen y la bandeja con los dos platos se ve. Se aceptan
los mocasines cortados en parte por el borde inferior. El render 3 era más grande y
tenía los pies enteros, pero las manos salieron fundidas y apoyaba los pies en el
asiento de otro taburete.

Positivo:
```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style, wide horizontal composition, cinematic close framing, camera at eye level, her body upright and vertical in the frame, horizon line roughly horizontal, she sits off center toward the right half of the frame, her body turned three quarters toward the viewer, her head turned toward the glass wall on the left, her face in three quarter view, her face clearly visible, her eyes fixed on the fish behind the glass, seated figure filling the full height of the frame, her head near the top edge, her loafers near the bottom edge, both feet inside the frame, 1girl, solo, only one person in the entire image, only one face in the image, nakano itsuki, very long bright red hair, deep crimson red hair, vivid red hair reaching past her waist, long flowing hair falling behind her back, golden star hair clips on both sides of her bangs, blue eyes, very serious focused expression, studious concentrated gaze, closed mouth, level eyebrows, formal composed posture, sitting upright on a tall wooden stool at a window counter, straight back, knees together, both feet resting on the footrest of the stool, both hands resting neatly on her lap, cream blouse with long puffed sleeves, high ruffled collar, long red flared skirt, coral red maxi skirt with a small cherry print, small red cherries printed across the skirt, high waisted skirt, wide dark red sash belt tied in a bow at the front of her waist, ankle length maxi skirt, skirt hem reaching her ankles, long skirt covering her legs down to her ankles, her skirt fully visible and unobstructed, short white socks, brown loafers, indoors, aquarium cafe, long wooden counter running along a huge glass wall on the left side of the frame, behind the glass a deep tank with a school of large silver bluefin tuna swimming in a circle, a cafeteria tray on the counter beside her with one empty plate and one half eaten plate, an empty tall stool beside her in the foreground, warm pendant lamps hanging above the counter, background softly out of focus, only two or three recognizable background elements, saturated golden warm key light from the pendant lamps above falling on her face and clothes, warm rim light along her hair and shoulders, pale blue light from the tank only as a cool fill on her left side, warm light on her cheek, warm saturated colors, strong horizontal highlight bands in her hair, soft shading, clean lineart, natural hands with five fingers, anime background art
```

Negativo:
```
smiling, grin, open mouth, laughing, eating, food in her mouth, chopsticks in her hand, sad, gloomy, tearful, sleepy, closed eyes, strict side profile view of the face, back to the viewer, pink skirt, magenta skirt, purple skirt, green skirt, pleated skirt, short skirt, miniskirt, skirt above the knees, knee length skirt, midi skirt, bare shins, school uniform, red vest, sweater vest, blazer, sailor collar, short sleeves, strawberry print, apple print, floral print, polka dots, large print, short hair, hair above the shoulders, twintails, ponytail, hair ribbons, silver hair clips, black tights, high heels, boots, blue color cast over the whole image, monochrome blue tint, cool blue lighting on her face, blue light on her skin, dark underlit scene, night scene, desaturated washed out colors, water tank filling the whole background, aquarium tunnel, sharks, dolphins, koi, goldfish, orange fish, small tropical fish, table hiding her legs, figure cut off at the waist, cropped legs, feet outside the frame, dutch angle, tilted camera, rotated composition, diagonal horizon, bird's eye view, top down view, centered symmetrical composition, frontal symmetrical pose, small figure in a large empty room, distant full shot, elevator, elevator doors, sliding doors, 2girls, 3girls, multiple girls, duplicate character, twins, reflection of a girl in the glass, crowd of people, other customers, waiter, male face, boy's face, second face, full male figure, frame, border, decorative frame, multiple views, split panel, watermark, text, signature, speech bubble, letterboxing, menu text, large legible text, handcuffs, chains, jewelry, dark skin, extra fingers, deformed hands, fused fingers, extra arms
```

**Qué vigilar:**
- **Mira a cámara, no a los atunes**, en los cuatro renders. Se acepta: el CG sostiene
  una conversación, igual que el de Nino.
- **El tanque es el más azul de los cinco.** Se acepta porque ella y la barra llevan la
  luz cálida de las lámparas: el azul es el sitio, no la luz de la cara.
- **La falda hasta el tobillo** necesita los tres tokens de largo y `knee length skirt,
  midi skirt, bare shins` en el negativo; el borrador del sprite la sacaba midi.
- **Las cerezas aguantan** en el borrador del sprite y en el CG: plan A confirmado.

---

### CG de la cita de Yotsuba y fondo del parque (A06, 17/12/2026)

Los números de línea (l.) de esta sección son los de `03_cap2_Yotsuba.rpy` en el commit 8b29b9f.

**Configuración:** la de los CG del acuario.
- Tsubaki.2 Pro (7.800), con campo negativo.
- LoRA de personaje `中野四葉 サンプル(アニメ)Tsubaki.2バージョン` a 0.8 + LoRA de serie a 0.3.
- 1280×720, y después `escalar_cgs.py`.
- Pesos `(token:1.2)` entre 1.15 y 1.3.

**Fondo:** sin LoRA de personaje, con la de serie a 0.3.

**Lecciones nuevas de A06 (valen para los CG de las otras cuatro citas):**
- **El lazo de Yotsuba toca la fila 0 en todos los renders horizontales de A06** (24 de 24),
  con el peso que sea. **En los CG se aceptan las puntas cortadas si el nudo y las «orejas» se
  leen enteros.** En los sprites la regla no cambia (GUIA §9).
- **Los brazos en alto en plano medio se salen por arriba** (8 de 8 en la primera tanda del CG 2).
  Con `elbows slightly bent`, `her head placed lower in the frame` y `wide empty sky above her
  raised hands` el keeper quedó solo con las yemas en el borde. Mejor el brazo estirado **de
  lado** (CG 4) que hacia arriba.
- **El plano torcido vuelve en el plano americano con las manos en alto** (2 de 4 en el CG 1 y 1 de 4
  en el CG 2), aunque esté vetado en el negativo. Si sale en más de la mitad de la tanda, se repite con
  la semilla del mejor; no se suben pesos.
- **`looking at viewer` va en el negativo siempre que el texto diga que no lo mira.** En el CG 5,
  sin él, 2 de 4 miraban a cámara; con `(looking at viewer, eye contact, ...:1.25)`, 0 de 4.
- **La sonrisa «a medio borrar» no la da la LoRA**: lo más que da es una sonrisa suave con la boca
  cerrada (4 de 4). Se acepta como la versión apagada de la sonrisa grande de los CG anteriores.
- **Si hay celular en cuadro, el llavero se cuelga del celular** (8 de 8 en los CG 3 y 4). Se fija
  así desde el CG 3; ver «Continuidad del llavero».
- **El sitio del corazón** necesita `on the inside of his wrist, just below the palm` en el
  positivo y `heart drawn on the palm, heart on the back of the hand` en el negativo. Aun así
  salió en la muñeca en 1 de 4. Se elige el render por el sitio, no se corrige después.
- **Con el celular en alto y de espaldas, se lee como que ella le saca una foto.** Pedirlo de
  canto. En el keeper salió con la pantalla a cámara, en blanco y sin texto: se acepta.

**Continuidad del llavero:** es un tiburón ballena de peluche azul marino con la panza blanca, de
una correa corta.
- En el CG 1 cuelga de la hebilla del tirante.
- **Desde el CG 3 cuelga del celular**, que vive en el bolsillo del peto («Se tocó el llavero
  del bolsillo», l. 862).
- En el CG 4 cuelga del celular en alto, igual que el cronómetro de `cg_yotsuba_cronometro`.
- El salto entre el CG 1 y el CG 3 se acepta.
- **Referencia para el icono `llavero` de A13: el del keeper del CG 3.**

**Bloque de continuidad del parque** (sale del fondo y se copia literal en los CG con el parque
detrás): `white ferris wheel frame with pastel pink and lilac gondolas, trees with fresh green
spring leaves, strings of small colorful pennant flags, small food stalls with colorful striped
awnings, pale cream square paving stones`.

---

### bg_parque_diversiones · el paseo del parque

**Semilla:** ____ · **Keeper:** render 2 de la primera tanda.

**Configuración:** sin LoRA de personaje y con la de serie a 0.3.

**Contenido:** el .rpy (l. 26-27) lo pide *dentro* del parque, con puestos, la montaña rusa y la
rueda de la fortuna. La entrada solo sale en el CG 1, así que **el arco no va en el fondo**.

**Composición:**
- El centro queda despejado para el sprite en `0.5`.
- La rueda entera va a la derecha: el sprite tapa los radios de la izquierda y deja a la vista el
  eje y la mitad derecha. La necesitan las l. 85, 558, 851 y 1100.
- La montaña rusa va a la izquierda.

Se comprobó de cerca que no hay ninguna figura en el punto de fuga ni texto en los puestos.

**Lo que se acepta:** el cielo de día mide `#A9D2D5`, contra el rosa dorado del CG 1 (`#EEB49E`),
así que en la l. 118 hay un salto de temperatura. Es el precio de que el atardecer se distinga.

**Transform de atardecer** (l. 59-62): se simuló sobre el keeper. Se lee como tarde, pero el
cielo azul con `TintMatrix("#f2d2b8")` se vuelve verde azulado grisáceo. Si molesta en el juego,
se arregla en la matriz, sin regenerar.

Positivo:
```
masterpiece, best quality, absurdres, scenery, outdoors, (no humans, empty amusement park, unoccupied, scenery only:1.2), camera at eye level, horizon line roughly horizontal, horizon in the lower half of the frame, wide paved promenade leading straight into the distance through the middle of the frame, open empty space in the center of the frame, pale cream square paving stones, (a giant ferris wheel standing on the right side of the frame, the whole ferris wheel visible:1.2), white ferris wheel frame with pastel pink and lilac gondolas, (a roller coaster track with a tall curving lift hill on the left side in the distance:1.15), a row of small food stalls with colorful striped awnings along both sides of the promenade, strings of small colorful pennant flags stretched across the promenade, trees with fresh green spring leaves behind the stalls, pale warm spring sky, soft light blue sky fading to warm cream near the horizon, soft white clouds, bright warm late morning sunlight, warm golden light on the paving stones, soft warm shadows, bright colors, pastel colors, warm saturated colors, soft shading, detailed background, go-toubun no hanayome style, anime background art, wide shot
```

Negativo:
```
(1girl, 1boy, people, person, crowd, visitors, character, human figure, silhouette:1.3), girl, boy, child, face, mascot, costumed character, animal, archway, entrance arch, gate, turnstile, ticket booth, elevator, elevator doors, sliding doors, doorway, door frame, indoors, night, sunset, dusk, orange evening sky, red sky, pink sky, illuminated rides, neon lights, fireworks, rain, overcast sky, dark clouds, snow, autumn leaves, orange trees, dutch angle, tilted camera, rotated composition, diagonal horizon, fisheye, bird's eye view, top down view, aerial view, low angle, worm's eye view, ferris wheel in the center of the frame, ferris wheel cut in half, roller coaster in the center of the frame, water park, swimming pool, beach, large legible text, signboard text, latin alphabet lettering, logo, watermark, text, signature, frame, border, decorative frame, multiple views, split panel, letterboxing, blue color cast over the whole image, monochrome blue tint, desaturated washed out colors, blurry
```

---

### cg_yotsuba_entradas · Llegada

**Semilla:** ____ · **Keeper:** render 1 de la primera tanda. **Retoque:** ninguno.

**Líneas:** sostiene 13, de la l. 92 a la 116. Es tronco común, porque las ramas empiezan en la l. 124.

**Protagonista:** fuera de cuadro. Es la cámara: ella le enseña los boletos.

**Encuadre:**
- Plano americano a la altura de los ojos, con un picado leve. Los boletos y el llavero son
  pequeños, y de cuerpo entero no se leerían.
- El arco del parque a la izquierda y la rueda a la derecha. La rueda la necesita la l. 112.

**Del keeper:**
- El llavero cuelga de la hebilla del tirante, con su anilla.
- Hay un boleto en cada mano, sin texto legible.
- El verde mide `#C9E578` (el sprite, `#B0C868`): es el mismo tono con más luz.

**Lo que se acepta:**
- Sale centrada y de frente: se pidió en el tercio izquierdo.
- El arco queda detrás de ella, no encima.
- El suelo sale quemado: al escalar, no bajar la saturación.
- Las puntas del lazo están cortadas (regla nueva).
- No lleva cronómetro, aunque en la tibia (l. 174) ya lo llevaba colgado: el sprite `c2_sonriendo`
  de la l. 121 tampoco lo lleva.

Positivo:
```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style, wide horizontal composition, cinematic close framing, (cowboy shot:1.3), medium shot from her head down to her upper thighs, frame cut just below the hem of her shorts, her figure filling the full height of the frame, her head near the top edge, (ribbon tips fully inside the frame with a small margin above:1.2), camera at eye level, slight high angle looking down at her, her body upright and vertical in the frame, horizon line roughly horizontal, she stands off center toward the left third of the frame, her body turned very slightly to one side, her bib facing the viewer, her face turned to the viewer, 1girl, solo, only one person in the entire image, only one face in the image, nakano yotsuba, short orange hair, bob cut, large green rabbit ear hair ribbon on top of her head, green hair bow, blue eyes, (huge open mouth smile, beaming excited grin:1.15), bright sparkling eyes, looking straight at the viewer, standing upright, straight back, (holding one paper ticket in each hand:1.25), (both hands raised to shoulder height on either side of her face, showing the two tickets to the viewer:1.2), elbows bent, small rectangular pastel colored admission tickets, ticket printing too small to read, (small plush whale shark keychain dangling from her bib pocket:1.2), dark blue grey whale shark with white spots, loose fit overall shorts, baggy short dungarees in fresh mint green, green shoulder straps with buttons, (completely flat bib panel, wide stiff boxy bib, flat rectangular chest panel:1.2), loose fabric hanging straight down from the straps, one rectangular front pocket on the bib, loose white long sleeve t-shirt worn under the green bib, (sleeves pushed up to mid forearm, cuffed rolled sleeves bunched at the elbow, bare forearms:1.25), bare wrists, bare thighs below the shorts, outdoors, amusement park, sunny plaza in front of a large colorful decorative archway, one painted arch pillar behind her shoulder, the curve of the arch crossing the top of the frame behind her head, a giant ferris wheel standing still in the background on the right side of the frame, the ferris wheel partly cut off by the frame edge, strings of small colorful pennant flags, a few small blurred visitors far in the background, background softly out of focus, sharp focus on the girl, only two or three recognizable background elements, pale warm spring sky with soft clouds, bright warm mid morning sunlight coming from behind the viewer, (saturated golden sunlight on her face and clothes:1.15), warm golden key light from the front, warm rim light along her hair and shoulders, warm bounce light from the pale paving stones, strong horizontal highlight bands in her hair, warm saturated colors, vivid fresh green clothing, soft shading, clean lineart, natural hands with five fingers, anime background art
```

Negativo:
```
(full body:1.2), (feet, shoes, sneakers, socks:1.15), (distant shot, wide shot, small figure, tiny figure:1.2), (close-up, portrait, face focus, bust shot:1.15), dutch angle, tilted camera, rotated composition, diagonal horizon, low angle, worm's eye view, from below, bird's eye view, top down view, centered symmetrical composition, lying down, reclining, leaning forward, (ribbon cut off by the top edge:1.15), (both tickets in one hand, fan of tickets, stack of tickets, many tickets:1.2), large legible text, latin alphabet lettering, signboard text, logo, park name, (stopwatch, stopwatch around her neck, whistle, lanyard:1.2), (writing on her wrist, number on her wrist, ink on her skin, marker pen:1.2), smartphone, phone in her hand, cotton candy, balloon, park map, (large stuffed toy, plush doll in her arms:1.15), breasts, large breasts, cleavage, bust line, chest curve under the bib, rounded bib, curved fitted bib, fitted bodice, tight clothing, (long sleeves covering the wrists, cuffs at the wrists, sleeves past the wrists:1.2), school uniform, blazer, sailor collar, yellow vest, neck ribbon, blue denim overalls, dark olive green overalls, bare midriff, jacket, coat, elevator, elevator doors, sliding doors, doorway, door frame, turnstile, ticket barrier, ticket booth window, (2girls, multiple girls, duplicate character, twins:1.2), crowd close to the camera, people standing beside her, (male hand, hand in the foreground, extra hands, extra arms:1.2), male face, boy's face, second face, full male figure, night, sunset, orange evening sky, illuminated rides, blue color cast over the whole image, monochrome blue tint, cool blue lighting on her face, overcast sky, desaturated washed out colors, frame, border, decorative frame, multiple views, split panel, watermark, text, signature, speech bubble, letterboxing, handcuffs, bracelet, necklace, dark skin, extra fingers, deformed hands, fused fingers
```

Respecto al negativo del acuario, se quitan `chains` y `jewelry` (podían borrar la anilla del
llavero) y la banda blanca del fleco (es la firma de la LoRA, §2bis).

---

### cg_yotsuba_montana_rusa · la cita

**Semilla:** ____ · **Keeper:** render 2 de la segunda tanda (ojos abiertos y asientos amarillos).
**Retoque:** ninguno.

**Líneas:** sostiene 13, de la l. 305 a la 329.

**El momento:** el comentario pide la bajada, pero 7 de esas 13 líneas son la subida. Por eso se
dibujó **el instante en que el carrito pasa la cima**. El `scene` no se puede mover a «Y bajamos.»,
porque se quedaría en 6 líneas.

**Protagonista:** en el borde izquierdo, solo el brazo con la manga corta azul marino. Sin cara ni
pelo.

**Encuadre:** la cámara de la atracción, montada delante del carrito y mirando a los asientos. Es el
único ángulo en el que ella sale de frente y a él lo corta el borde lateral.

**Lo que se acepta:**
- Él no se agarra a ninguna barra (no hay barra en el keeper).
- Las yemas de ella y las puntas del lazo tocan el borde de arriba.

**La primera tanda se rehízo entera** por dos motivos: en los cuatro el lazo y la mano derecha se
salían por arriba, y en uno se le veían la oreja y la mejilla a él.

Positivo:
```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style, wide horizontal composition, cinematic close framing, (medium shot of the front seat of a roller coaster car, seen from the front of the car:1.25), on ride camera view, the car tipping over the top of the lift hill, camera at eye level with the seated riders, her body upright and vertical in the frame, horizon line roughly horizontal, she sits off center toward the right half of the frame, medium shot from above her raised hands down to her waist, seated, (her head placed lower in the frame, her face near the middle of the frame height:1.2), (wide empty sky above her raised hands:1.25), (both hands and the ribbon tips fully inside the frame with a clear margin above:1.3), 1girl, solo, only one girl in the image, only one face in the image, nakano yotsuba, short orange hair, bob cut, hair blown back by the wind, large green rabbit ear hair ribbon on top of her head, green hair bow, blue eyes, (laughing out loud with joy, wide open mouth laugh, eyes crinkled with happiness:1.2), looking ahead past the viewer, (both arms raised above her head, elbows slightly bent, open hands in the air:1.2), loose fit overall shorts, baggy short dungarees in fresh mint green, green shoulder straps with buttons, (completely flat bib panel, wide stiff boxy bib, flat rectangular chest panel, loose fabric hanging straight down from the straps:1.25), one rectangular front pocket on the bib, loose white long sleeve t-shirt worn under the green bib, (sleeves pushed up to mid forearm, cuffed rolled sleeves bunched at the elbow, bare forearms:1.2), glossy red roller coaster car, padded yellow lap bar across both seats, (on the far left edge of the frame a blurred male arm gripping the yellow lap bar, short sleeved navy blue shirt sleeve on his upper arm, bare forearm, a large male hand, the rest of him cut off by the left frame edge, out of focus:1.25), sharp focus on the girl, outdoors, roller coaster track curving behind the car against the sky, amusement park far below in the background, white ferris wheel frame with pastel pink and lilac gondolas in the distance, trees with fresh green spring leaves, strings of small colorful pennant flags, small food stalls with colorful striped awnings far below, background slightly motion blurred, only two or three recognizable background elements, pale warm spring sky with soft clouds, bright warm late morning sunlight from the front, (saturated golden sunlight on her face and clothes:1.15), warm golden key light, warm rim light along her windblown hair, strong horizontal highlight bands in her hair, warm saturated colors, vivid fresh green clothing, soft shading, clean lineart, natural hands with five fingers, anime background art
```

Negativo:
```
(full body:1.2), (legs, knees, shoes, feet:1.15), standing, (distant shot, wide shot, small figures:1.2), (close-up, face focus, portrait:1.15), (hands cut off by the top edge, ribbon cut off by the top edge, fingers touching the top edge:1.3), dutch angle, tilted camera, rotated composition, diagonal horizon, upside down, low angle, worm's eye view, bird's eye view, top down view, from behind, back view, (2girls, multiple girls, duplicate character, twins, second girl in the car:1.3), (male face, boy's face, second face, male eyes, ear, cheek at the frame edge, male hair, dark hair at the frame edge, male head:1.3), full male figure, male torso, (dark long sleeved jacket, black sleeve, long sleeved male arm:1.15), other passengers, crowd, (third arm on the girl, extra arms on the girl, extra hands:1.2), scared, terrified, screaming in fear, crying, tears, sweat drops, speed lines, comic effects, motion lines across her face, (long sleeves covering her wrists, sleeves past her wrists:1.2), stopwatch, lanyard, smartphone, writing on her wrist, marker pen, cotton candy, (breasts, large breasts, cleavage, chest curve under the bib, rounded bib, curved fitted bib:1.2), tight clothing, school uniform, blazer, sailor collar, yellow vest, neck ribbon, blue denim overalls, dark olive green overalls, bare midriff, night, sunset, orange evening sky, illuminated rides, water splash, log flume, blue color cast over the whole image, monochrome blue tint, cool blue lighting on her face, overcast sky, desaturated washed out colors, large legible text, logo, frame, border, decorative frame, multiple views, split panel, watermark, text, signature, speech bubble, letterboxing, handcuffs, dark skin, extra fingers, deformed hands, fused fingers
```

---

### cg_yotsuba_celular · Grieta

**Semilla:** ____ · **Keeper:** render 4 de la primera tanda. **Retoque:** ninguno.

**Líneas:** sostiene 14, de la l. 583 a la 609.

**Protagonista:** fuera de cuadro.

**Encuadre:**
- De la cabeza a la cadera y a la altura de los ojos. Un picado le esconde los ojos bajo el flequillo.
- Ella en la mitad derecha, girada hacia las tazas y la rueda.

**Del keeper:**
- Sujeta el celular con las dos manos, con el pulgar sobre la pantalla.
- El peto es el más plano de la tanda.
- Saturación media de 89 sobre 255.

**Lo que se acepta:**
- La sonrisa suave con la boca cerrada en vez de «a medio borrar». Sostiene también el «lo dijo
  contenta» de la l. 607.
- El llavero cuelga del celular.
- Las puntas del lazo están cortadas.

Positivo:
```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style, wide horizontal composition, cinematic close framing, (medium shot from above her ribbon down to her hips:1.25), (clear margin above the ribbon, her head placed slightly lower in the frame:1.2), camera at eye level, her body upright and vertical in the frame, horizon line roughly horizontal, she stands off center toward the right third of the frame, her body turned three quarters to the left, (her head tilted down toward the phone, her face clearly visible in three quarter view:1.2), 1girl, solo, only one person in the entire image, only one face in the image, nakano yotsuba, short orange hair, bob cut, large green rabbit ear hair ribbon on top of her head, green hair bow, blue eyes, (fading smile, the smile slowly leaving her face, the corners of her mouth relaxing, quiet uncertain look:1.2), (eyes lowered to the phone screen, reading:1.15), (holding a white smartphone with both hands at chest height, both thumbs resting on the screen:1.25), the back of the phone facing the viewer, screen hidden from the viewer, standing still, small plush whale shark keychain dangling from the strap buckle of her overalls, dark blue grey whale shark, loose fit overall shorts, baggy short dungarees in fresh mint green, green shoulder straps with buttons, (completely flat bib panel, wide stiff boxy bib, flat rectangular chest panel:1.2), one rectangular front pocket on the bib, loose white long sleeve t-shirt worn under the green bib, (sleeves pushed up to mid forearm, cuffed rolled sleeves bunched at the elbow, bare forearms:1.2), outdoors, amusement park, waist high metal queue railing beside her, teacup ride behind her on the left side of the frame, large pastel teacups spinning, the spinning teacups motion blurred, white ferris wheel frame with pastel pink and lilac gondolas in the distance above the teacups, trees with fresh green spring leaves, strings of small colorful pennant flags, background softly out of focus, sharp focus on the girl, only two or three recognizable background elements, pale warm spring sky, bright warm early afternoon sunlight from the left, (saturated golden sunlight on her face and clothes:1.15), warm golden key light, warm rim light along her hair and shoulders, strong horizontal highlight bands in her hair, warm saturated colors, vivid fresh green clothing, soft shading, clean lineart, natural hands with five fingers, anime background art
```

Negativo:
```
(full body:1.2), (legs, knees, shoes, feet:1.15), (distant shot, wide shot, small figure:1.2), (close-up, face focus, portrait:1.15), (ribbon cut off by the top edge:1.2), dutch angle, tilted camera, rotated composition, diagonal horizon, low angle, worm's eye view, bird's eye view, top down view, back view, face hidden by her bangs, (big smile, grin, open mouth smile, laughing:1.2), crying, tears, sad, gloomy, frowning, angry, shocked, sweat drops, comic effects, (phone screen facing the viewer, visible screen text, chat bubbles, legible text, latin alphabet lettering:1.2), glowing blue screen light on her face, (2girls, multiple girls, duplicate character, twins:1.2), people in the queue, crowd, other visitors, (male hand, male arm, hand in the foreground, extra hands, extra arms:1.2), male face, boy's face, second face, full male figure, stopwatch, lanyard, writing on her wrist, marker pen, cotton candy, (long sleeves covering her wrists, sleeves past her wrists:1.2), (breasts, large breasts, cleavage, chest curve under the bib, rounded bib, curved fitted bib:1.2), tight clothing, school uniform, blazer, sailor collar, yellow vest, neck ribbon, blue denim overalls, dark olive green overalls, bare midriff, night, sunset, orange evening sky, illuminated rides, blue color cast over the whole image, monochrome blue tint, cool blue lighting on her face, overcast sky, desaturated washed out colors, logo, frame, border, decorative frame, multiple views, split panel, watermark, text, signature, speech bubble, letterboxing, handcuffs, dark skin, extra fingers, deformed hands, fused fingers
```

---

### cg_yotsuba_enviar · Decisión

**Semilla:** ____ · **Keeper:** render 4 de la primera tanda. **Retoque:** ninguno.

**Líneas:** sostiene 12, de la l. 628 a la 650. Después vienen el fondo, el sprite y las tarjetas.

**Protagonista:** fuera de cuadro.

**Encuadre:**
- Plano americano, el mismo que el CG 1: la cita abre y se decide con el mismo plano.
- El brazo estirado de lado y el llavero colgando del celular, como el cronómetro de
  `cg_yotsuba_cronometro` en el Cap. 1. Por eso el cronómetro va en el negativo.

**Del keeper:**
- El llavero tiene el tamaño del CG 3. En otros dos candidatos salió como un peluche más grande que el celular.
- El fondo es el paseo, con la rueda y una taza.
- Saturación media de 78,8.

**Lo que se acepta:**
- Le habla de frente en vez de «medio girada hacia la salida» (4 de 4). 10 de las 12 líneas son
  ella hablándole a él.
- La pantalla mira a la cámara, en blanco. Él ve el pulgar sobre «Enviar» (l. 648).
- La esquina del celular y las puntas del lazo rozan el borde de arriba.

Positivo:
```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style, wide horizontal composition, cinematic close framing, (cowboy shot:1.3), medium shot from her head down to her upper thighs, frame cut just below the hem of her shorts, her figure filling most of the frame height, (clear margin above the ribbon, her head placed slightly lower in the frame:1.2), camera at eye level, her body upright and vertical in the frame, horizon line roughly horizontal, she stands off center toward the right third of the frame, (her body turned three quarters toward the left side of the frame, half turned away toward the exit:1.2), (looking back at the viewer over her shoulder, her face clearly visible:1.2), 1girl, solo, only one person in the entire image, only one face in the image, nakano yotsuba, short orange hair, bob cut, large green rabbit ear hair ribbon on top of her head, green hair bow, blue eyes, (bright full smile, cheerful open mouth grin, sparkling eyes:1.2), (one arm stretched out to the side at head height, holding a white smartphone up high in her hand:1.25), (the phone seen from its side edge, screen facing away from the viewer toward the left:1.15), her thumb resting near the bottom of the screen, (small plush whale shark keychain hanging from the phone on a short strap, dangling below her raised hand:1.2), dark navy blue whale shark plush with a white belly, other arm relaxed at her side, standing, loose fit overall shorts, baggy short dungarees in fresh mint green, green shoulder straps with buttons, (completely flat bib panel, wide stiff boxy bib, flat rectangular chest panel:1.2), one rectangular front pocket on the bib, loose white long sleeve t-shirt worn under the green bib, (sleeves pushed up to mid forearm, cuffed rolled sleeves bunched at the elbow, bare forearms:1.2), outdoors, amusement park, wide paved promenade leading away into the distance on the left side of the frame, pale cream square paving stones, small food stalls with colorful striped awnings, strings of small colorful pennant flags, white ferris wheel frame with pastel pink and lilac gondolas in the distance, trees with fresh green spring leaves, a pastel teacup ride softly blurred behind her on the right, background softly out of focus, sharp focus on the girl, only two or three recognizable background elements, pale warm spring sky, bright warm early afternoon sunlight from the left, (saturated golden sunlight on her face and clothes:1.15), warm golden key light, warm rim light along her hair and shoulders, strong horizontal highlight bands in her hair, warm saturated colors, vivid fresh green clothing, soft shading, clean lineart, natural hands with five fingers, anime background art
```

Negativo:
```
(full body:1.2), (feet, shoes, sneakers, socks:1.15), (distant shot, wide shot, small figure, tiny figure:1.2), (close-up, face focus, portrait, bust shot:1.15), (ribbon cut off by the top edge, phone cut off by the frame edge, hand cut off by the frame edge:1.2), dutch angle, tilted camera, rotated composition, diagonal horizon, low angle, worm's eye view, bird's eye view, top down view, (back view, face turned away, face hidden:1.2), (selfie, taking a photo of the viewer, phone camera pointed at the viewer, phone screen facing the viewer, visible screen text, chat bubbles, legible text, latin alphabet lettering:1.2), (holding the phone with both hands:1.15), (stopwatch, stopwatch on a cord, lanyard, whistle:1.25), writing on her wrist, marker pen, cotton candy, running, jumping, both feet off the ground, motion blur on her body, sad, crying, tears, worried, frowning, sweat drops, comic effects, (2girls, multiple girls, duplicate character, twins:1.2), crowd, other visitors, people on the promenade, (male hand, male arm, hand in the foreground, extra hands, extra arms:1.2), male face, boy's face, second face, full male figure, (long sleeves covering her wrists, sleeves past her wrists:1.2), (breasts, large breasts, cleavage, chest curve under the bib, rounded bib, curved fitted bib:1.2), tight clothing, school uniform, blazer, sailor collar, yellow vest, neck ribbon, blue denim overalls, dark olive green overalls, bare midriff, night, sunset, orange evening sky, illuminated rides, blue color cast over the whole image, monochrome blue tint, cool blue lighting on her face, overcast sky, desaturated washed out colors, logo, frame, border, decorative frame, multiple views, split panel, watermark, text, signature, speech bubble, letterboxing, handcuffs, dark skin, extra fingers, deformed hands, fused fingers
```

---

### cg_yotsuba_rueda · momento cálido

**Semilla:** ____ · **Keeper:** render 4 de la segunda tanda. **Retoque:** ninguno.

**Líneas:** sostiene 15, de la l. 1011 a la 1047, contando una sola pareja del `if` de la l. 1027.
Solo sale en la cálida del Cap. 2; según la rama del Cap. 1 cambia el diálogo, no la imagen.

**El momento:** el comentario pedía que le sostuviera la muñeca con las dos manos **y** dibujara a
la vez. El texto lo separa en dos momentos (l. 1021 y 1023), así que se dibujó una mano sujetando
y la otra con el rotulador.

**Protagonista:** su antebrazo y su mano entran por la esquina inferior derecha. La muñeca va
enfocada (el corazón tiene que leerse) y el antebrazo se desenfoca hacia el borde. Es la
**muñeca derecha**, la que no lleva reloj en ninguna rama del gesto.

**Encuadre:**
- POV desde el banco de enfrente de la cabina.
- La ventana con la ciudad naranja (l. 1013).
- La luz más saturada de toda la cita.

**Del keeper:**
- El corazón está en la muñeca, recto y limpio.
- Mira hacia abajo, sonríe con la boca cerrada y está roja hasta las orejas.
- Hay tres manos, y se sabe de quién es cada una.

**La primera tanda se descartó** porque faltaba `looking at viewer` en el negativo: 2 de 4
miraban a cámara, y el texto dice «No me miró» (l. 1017). El resto se descartó por el sitio del
corazón (en la palma o en el dorso) o porque faltaba el lazo.

**Lo que se acepta:** sale centrada, y las puntas del lazo tocan el borde.

Positivo:
```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style, wide horizontal composition, cinematic close framing, (medium close shot of her seated inside a small ferris wheel gondola, from her head down to her lap:1.25), (clear margin above the ribbon, her head placed slightly lower in the frame:1.2), camera at eye level, viewer seated on the bench opposite her, her body upright and vertical in the frame, horizon line roughly horizontal, she sits off center toward the right half of the frame, (her head bowed toward his wrist, her face clearly visible in three quarter view:1.2), 1girl, solo, only one girl in the image, only one face in the image, nakano yotsuba, short orange hair, bob cut, large green rabbit ear hair ribbon on top of her head, green hair bow, blue eyes, (deep blush across her cheeks, red ears, blushing up to her ears:1.25), (gentle shy concentrated expression, small soft closed mouth smile:1.2), (eyes looking down at his wrist, downcast eyes, her gaze fixed on the heart she is drawing:1.25), (one of her hands gently holding a male wrist from below, her other hand drawing on the inside of his wrist with a black felt tip marker:1.25), (a small neat symmetrical heart drawn in black ink on the inside of his wrist, just below the palm:1.25), (a male forearm and hand entering from the lower right corner of the frame, bare forearm, a large male hand, palm up, the rest of him outside the frame:1.25), the edge of a short navy blue sleeve barely visible at the frame corner, his wrist in sharp focus, his forearm softly out of focus toward the frame edge, loose fit overall shorts, baggy short dungarees in fresh mint green, green shoulder straps with buttons, (completely flat bib panel, wide stiff boxy bib, flat rectangular chest panel:1.2), loose white long sleeve t-shirt worn under the green bib, (sleeves pushed up to mid forearm, cuffed rolled sleeves bunched at the elbow, bare forearms:1.2), indoors, inside a small pastel pink ferris wheel gondola, padded bench seat, large window behind her, view through the window of the amusement park far below and a city glowing orange at sunset, (warm orange sunset light pouring in through the window:1.2), saturated golden orange key light on her face and hands, warm rim light along her hair, strong horizontal highlight bands in her hair, warm saturated colors, romantic atmosphere, soft shading, clean lineart, natural hands with five fingers, anime background art
```

Negativo:
```
(looking at viewer, eye contact, looking up at the viewer, eyes looking at the camera:1.25), (full body:1.2), (legs, knees, shoes, feet:1.15), (distant shot, wide shot, small figures:1.2), (extreme close-up, face only:1.15), (ribbon cut off by the top edge:1.2), dutch angle, tilted camera, rotated composition, diagonal horizon, low angle, bird's eye view, top down view, back view, face hidden by her bangs, (2girls, multiple girls, duplicate character, twins, reflection of a girl in the window:1.3), (male face, boy's face, second face, male head, male hair, male torso, full male figure:1.3), (wristwatch, watch on his wrist, bracelet:1.25), (heart drawn on the palm, heart on the back of the hand, crooked heart, lopsided heart, large heart:1.2), (numbers written on the skin, letters written on the wrist, text on the skin:1.2), floating hearts, heart symbols in the air, sparkles, comic effects, sweat drops, (third hand, extra hands, extra arms:1.2), kiss, hugging, open mouth smile, laughing, grin, crying, tears, sad, frowning, (long sleeves covering her wrists:1.2), (breasts, large breasts, cleavage, chest curve under the bib, rounded bib:1.2), tight clothing, stopwatch, lanyard, smartphone, whale shark keychain, cotton candy, school uniform, blazer, yellow vest, neck ribbon, blue denim overalls, daytime blue sky, midday light, night, dark scene, blue color cast over the whole image, monochrome blue tint, cool lighting, desaturated washed out colors, large legible text, logo, frame, border, decorative frame, multiple views, split panel, watermark, text, signature, speech bubble, letterboxing, handcuffs, dark skin, extra fingers, deformed hands, fused fingers
```

---

### CG de la cita de Ichika y fondo del salón de actos (A07, 19/12/2026)

Los números de línea (l.) de esta sección son los de `03_cap2_Ichika.rpy` con los cambios de A07
(l. 104 y 110, y los comentarios de los assets, sin mover ninguna línea).

**Configuración:** la de los CG de A06.
- Tsubaki.2 Pro (7.800), con campo negativo.
- LoRA de personaje `中野一花 サンプル(アニメ)Tsubaki.2バージョン` a 0.8 + LoRA de serie a 0.3.
- 1280×720, tandas de 4, y después `escalar_cgs.py`.
- Pesos `(token:1.2)` entre 1.15 y 1.3.

**Fondo:** sin LoRA de personaje, con la de serie a 0.3. Se hace **antes** que los CG: de su keeper
sale la perspectiva y el bloque de continuidad.

**Regla nueva (Adrian, 19/12/2026): como mucho 3 tandas por CG.** Si en las 12 imágenes no hay
keeper, se adapta el texto o la escena a la mejor imagen, en vez de seguir generando. El CG 1
gastó 6 tandas antes de esta regla.

**Lecciones nuevas de A07 (valen para los CG de las otras tres citas):**
- **Ningún token de cámara con «back» ni «behind».** `view from the back of the auditorium`
  sacó a Ichika de espaldas en 8 de 8, con `back view` a 1.25 en el negativo. Al cambiarlo por
  `seen from the audience seats` salió de frente en 4 de 4.
- **Respaldos de asientos en primer plano con la figura detrás = público mirando el escenario.**
  El modelo la pone abajo, delante del escenario y de espaldas, gane lo que gane la orientación.
- **Nombrar «her left hand / her right hand» también la gira de espaldas** (4 de 4 en dos tandas
  seguidas con la misma semilla de un render de frente). Para objetos en las dos manos, `in each
  hand`.
- **Los brazos abiertos con un objeto en cada mano tiran a la vista de espaldas.** Si el texto lo
  permite, mejor ajustar el texto a la imagen (así se cerró el CG 1).
- **La receta del hombro en el borde lateral funciona a la primera** para que salga el protagonista
  tocado por ella (CG 2): manga corta azul marino y brazo cortados por el borde izquierdo y
  desenfocados, ella en tres cuartos hacia él. La nuca queda vetada: desde A06 ningún CG enseña su pelo.
- **Un CG de Grieta y uno de Decisión pueden salir de la misma tanda.** El CG 4 es el render 1 de
  la tanda del CG 3: mismo foco, telón y encuadre, y un solo cambio (de mirar a la nada a mirarlo
  a él). Es la pareja «misma semilla, un solo cambio» de GUIA_ARTE §7 sin generar nada más.
- **El pantalón blanco se vuelve beige o amarillo con la luz ámbar.** En un plano cercano se
  resuelve cortando el encuadre por encima de la cintura (CG 5), no enfriando la luz.
- **En plano cercano y de frente, el tirante de Ichika se cae** en más de la mitad de los renders.
  Es aleatorio: se elige por render. Pedir un escote alto para taparlo cambia la prenda (se probó
  en una 4.ª tanda del CG 5 y se descartó).
- **Una edición en ChatGPT para añadir un segundo objeto en las manos salió peor** que el original
  (CG 1). No se usó.
- **El fondo se pide de frente, pero sale en diagonal en la mitad de la tanda** (2 de 4). Se elige
  el frontal: es la base de la perspectiva de los CG.
- **En el momento cálido, sin protagonista en cuadro** (decisión de Adrian): la cámara es él y ella
  lo mira a los ojos. Queda más limpio en la Galería.

**Bloque de continuidad del salón** (sale del fondo y se copia literal en los CG con el salón
detrás; en los CG de noche, solo el suelo, el telón, el foco y las filas en penumbra):
`low wooden stage platform with a straight front edge, polished honey colored wooden stage floor,
heavy deep crimson velvet stage curtains drawn back and tied at both sides, matching red pleated
valance across the top of the stage, plain dark brown wooden back wall, a metal folding chair with
a wooden seat on the left side of the stage, a small wooden table and a second metal folding chair
on the right side of the stage, oval warm golden spotlight circle on the center of the stage floor,
rows of dark burgundy upholstered audience seats with wooden armrests, a central aisle with a
wooden floor between the seats, cream walls with dark wooden wainscoting`.

---

### bg_salon_actos · el salón desde los asientos

**Semilla:** ____ · **Keeper:** render 4 de la primera tanda. **Retoque:** ninguno.

**Configuración:** sin LoRA de personaje y con la de serie a 0.3.

**Contenido:** el .rpy (l. 33-34) lo pide desde los asientos, con escenario bajo, dos sillas y una
mesa, el telón recogido a los lados y las luces de sala encendidas. La versión de solo foco,
`bg_salon_actos_una_luz` (l. 39-42), sale por Transform: una sola imagen.

**Composición:**
- De frente, con el borde del escenario recto y horizontal: es la base de la perspectiva de los CG.
- El centro queda libre para el sprite en `0.5`, con el óvalo del foco marcado en el suelo.
- La silla de la izquierda (la de él, l. 232) a la izquierda; la mesa y la otra silla, a la derecha.
- Los asientos solo en las esquinas de abajo, con un pasillo central.

**Lo que se acepta:**
- Sillas plegables de metal con asiento de madera.
- La composición simétrica (es un fondo de sprite, no un CG).
- **Transform `una_luz`** (simulado sobre el keeper): se lee más oscuro y el foco manda, pero las
  paredes crema y el techo quedan algo claros. Si molesta en el juego, se baja el brillo en la
  matriz, sin regenerar.

**Descartados:** el 2 y el 3, en diagonal; el 1, con el foco casi invisible.

Positivo:
```
masterpiece, best quality, absurdres, scenery, indoors, (no humans, empty school auditorium, unoccupied, scenery only:1.2), camera at eye level, horizon line roughly horizontal, (view from the middle rows of the audience seats straight toward the stage:1.2), medium distance view, the stage filling most of the width of the frame, the front edge of the stage running horizontally across the frame, low wooden stage platform about knee height, polished wooden stage floor, (open empty space in the center of the stage:1.25), (a soft warm golden spotlight circle on the empty stage floor in the center:1.15), a single simple wooden chair on the left side of the stage, a small wooden table and a second simple wooden chair on the right side of the stage, (heavy deep crimson velvet stage curtains drawn back and gathered at both sides of the frame:1.2), plain dark wooden back wall of the stage, (backs of two rows of empty audience seats only in the lower corners of the frame:1.15), dark red upholstered folding seats with wooden armrests, the hall ceiling barely visible at the top edge, warm ceiling lights of the hall all turned on, bright warm evenly lit hall, warm golden light on the wooden stage floor, soft warm shadows, warm saturated colors, soft shading, detailed background, go-toubun no hanayome style, anime background art
```

Negativo:
```
(1girl, 1boy, people, person, crowd, audience, character, human figure, silhouette, mannequin:1.3), girl, boy, face, performer, actor, (chair in the center of the stage, table in the center of the stage:1.2), many chairs on the stage, stage props, painted scenery backdrop, (podium, lectern, microphone stand, grand piano:1.15), flags, banner, (large legible text, signboard text, latin alphabet lettering, japanese text on the wall, logo:1.2), closed curtains, curtains covering the stage, door, doorway, door frame, exit door, elevator, elevator doors, sliding doors, window, glass window, reflections on glass, cinema screen, projection screen, movie theater, concert hall, opera house, ornate balconies, chandelier, outdoors, (cool blue lighting, blue color cast over the whole image, monochrome blue tint, purple stage lights, colored stage lights, laser lights, stage smoke:1.15), dark underlit scene, night, desaturated washed out colors, dutch angle, tilted camera, rotated composition, diagonal horizon, fisheye, bird's eye view, top down view, aerial view, low angle, worm's eye view, distant view of the whole hall, tiny stage far away, ceiling filling the frame, frame, border, decorative frame, multiple views, split panel, letterboxing, watermark, text, signature, blurry
```

---

### cg_ichika_guiones · Llegada

**Semilla:** ____ · **Keeper:** render 1 de la cuarta tanda. **Retoque:** dedos con la herramienta
de manos de PixAI, si hace falta.

**Líneas:** sostiene 12, de la l. 104 a la 126. Es tronco común, porque las Llegadas por rama
empiezan en la l. 134.

**Protagonista:** fuera de cuadro. La cámara es él, que entra por detrás.

**El texto se adaptó a la imagen.** En 6 tandas el modelo la sacó de espaldas en 22 de 24
renders (lecciones de arriba). Se eligió el keeper de espaldas y se cambiaron dos líneas:
- l. 104: «en la orilla del escenario» → «**al pie del escenario**». Además arregla una
  incoherencia: en la l. 232 ella «se subió al escenario de un salto».
- l. 110: «se quedó mirando los asientos vacíos» → «**se quedó mirando la silla de la izquierda**»,
  la del compañero que se fue, la que le da a él (l. 232) y hacia la que dice la última frase en
  la cálida (l. 795).

**Del keeper:**
- De espaldas, al pie del escenario, con la cara de perfil mirando a la izquierda, hacia la silla.
- Un guion abierto en cada mano y los brazos separados.
- El hombro izquierdo desnudo con el tirante, el amarillo pastel y el telón a la derecha.

**Lo que se acepta:** la pose de espaldas marca el pantalón blanco por detrás; el colorete.

**Este prompt no se reutiliza tal cual:** saca a Ichika de espaldas. Queda aquí para poder
regenerar el keeper con su semilla.

Positivo (el de la cuarta tanda):
```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style, wide horizontal composition, cinematic close framing, (seen from the audience seats, long lens view, compressed perspective:1.15), (cowboy shot:1.3), medium shot from her head down to her thighs, her figure filling most of the frame height, small margin above her hair, camera at eye level, her body upright and vertical in the frame, horizon line roughly horizontal, (she stands at the front edge of the stage, off center toward the right half of the frame:1.2), (three quarter view of her from her left side, her chest and face turned toward the empty audience seats:1.2), (her face in three quarter view, her face clearly visible:1.15), 1girl, solo, only one person in the entire image, only one face in the image, nakano ichika, short light pink hair, pastel pink hair, soft baby pink hair, plain hair with no ribbons, blue eyes, (quiet unguarded expression, calm pensive face, closed mouth:1.2), soft tired eyes, (eyes gazing out over the empty audience seats, absent faraway look:1.15), (holding two separate open scripts, one open script in her left hand and another open script in her right hand, both arms spread apart to her sides at waist height:1.3), white paper pages, script text too small to read, standing still, loose oversized knitted sweater, soft pastel yellow sweater, pale pastel lemon knit, sweater slipping off only her left shoulder, (left shoulder bare and facing the viewer:1.2), right shoulder fully covered by the sweater, right sleeve pulled up over the right shoulder, thin pink spaghetti strap lying on her bare left shoulder, a single thin pink strap crossing the bare shoulder, long sleeves covering half of her hands, sweater hem resting at the waist, thin black belt at her waist, white jeans, white denim straight leg pants, wide straight cut trouser leg, relaxed loose fit through the leg, (blurred tops of empty audience seat backs along the bottom edge of the frame:1.15), out of focus foreground, sharp focus on the girl, indoors, school auditorium, polished honey colored wooden stage floor, plain dark brown wooden back wall, heavy deep crimson velvet stage curtain drawn back and tied at the right side behind her, a metal folding chair with a wooden seat on the left side of the stage, background softly out of focus, only two or three recognizable background elements, warm ceiling lights of the hall all turned on, (saturated golden warm light on her face and sweater:1.15), warm golden key light from the hall ceiling, warm rim light along her hair and shoulders separating her from the dark back wall, warm saturated colors, pastel yellow knit glowing warm, strong horizontal highlight bands in her hair, soft shading, clean lineart, natural hands with five fingers, anime background art
```

Negativo:
```
(from behind, back view, back to the viewer, looking back over her shoulder, buttocks focus:1.25), (full body:1.2), (feet, shoes, sneakers:1.15), (distant shot, wide shot, small figure, tiny figure on a big stage:1.2), (close-up, portrait, face focus, bust shot:1.15), (looking at viewer, eye contact:1.2), (smile, grin, open mouth smile, laughing, teasing smile, winking, one eye closed:1.2), open mouth, sad, crying, tears, gloomy, frowning, sleepy, closed eyes, yawning, (both scripts in one hand, closed script, single book, stack of papers:1.15), (holding one book with both hands, reading a single book held in front of her chest:1.2), (large legible text, latin alphabet lettering, text on the pages:1.15), smartphone, energy drink can, (audience, people in the seats, crowd, other students:1.2), (male hand, hand in the foreground, extra hands, extra arms:1.2), arms raised above her head, hands cut off by the frame edge, door, doorway, door frame, elevator, window, reflections on glass, low angle, worm's eye view, from below, cool blue lighting, blue color cast over the whole image, monochrome blue tint, colored stage lights, dark underlit scene, desaturated washed out colors, hair ribbons, hair bow, twin ribbons, long hair, reddish pink hair, dark rose pink hair, red hair, orange hair, blue jeans, denim blue trousers, blue pants, green skirt, pleated skirt, school uniform, blazer, sailor collar, yellow vest, skinny tight pants, leggings, mustard yellow, orange sweater, sweater tied around the waist, both shoulders bare, off shoulder dress, bare midriff, high heels, boots, dutch angle, tilted camera, rotated composition, diagonal horizon, bird's eye view, top down view, centered symmetrical composition, 2girls, 3girls, multiple girls, duplicate character, twins, male face, boy's face, second face, full male figure, frame, border, decorative frame, multiple views, split panel, watermark, text, signature, speech bubble, letterboxing, dark skin, extra fingers, deformed hands, fused fingers
```

---

### cg_ichika_escena · la cita

**Semilla:** ____ · **Keeper:** render 2 de la primera tanda. **Retoque (28/12/2026):** el tirante
rosa caía por el brazo junto al borde del suéter; ahora sube y se apoya en el hombro.

**Líneas:** sostiene 13, de la l. 312 a la 336. Tronco común (antes del menú de gesto).

**Protagonista:** el hombro y la manga corta azul marino por el borde izquierdo, cortados y
desenfocados. Sin cara, pelo ni oreja, y sin muñeca: el reloj no importa. El comentario del .rpy
pedía su espalda y su nuca; se cambió porque le enseñaba el pelo.

**Encuadre:** plano americano con la cámara a un lado. Ella en tres cuartos hacia la izquierda, con
el hombro desnudo a cámara, y las dos manos sobre él: lo está colocando.

**Del keeper:** es el único con las manos apoyadas de verdad sobre él y con ella derecha; ríe con
los ojos cerrados y sin guiño («la risa que no ensaya», l. 326).

**Lo que se acepta:**
- Ella apoya las dos manos en el hombro que se ve (con la cámara de lado, el otro no puede salir).
- La camisa de él se lee lisa: de lado no se ve que va abierta sobre la camiseta blanca.
- El colorete.

**Descartados:** el 4, por algo oscuro en la esquina que se lee como pelo de él; el 1 y el 3, con
las manos en el aire y la cadera echada atrás.

Positivo:
```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style, wide horizontal composition, cinematic close framing, (cowboy shot:1.3), medium shot from her head down to her thighs, her figure filling most of the frame height, small margin above her hair, camera at eye level, her body upright and vertical in the frame, horizon line roughly horizontal, she stands off center toward the right half of the frame, (three quarter view of her from her left side, her body and face turned toward the left edge of the frame:1.2), (her face clearly visible:1.15), 1girl, solo, only one girl in the image, only one face in the image, nakano ichika, short light pink hair, pastel pink hair, soft baby pink hair, plain hair with no ribbons, blue eyes, (laughing happily, genuine open laugh, eyes crinkled with joy, natural unposed laugh:1.2), (both her arms reaching toward the left edge of the frame, her hands resting on the shoulders of someone standing at the left edge:1.25), long sleeves covering half of her hands, (on the far left edge of the frame a blurred male shoulder and upper arm, short sleeved navy blue shirt sleeve on his upper arm, the rest of him cut off by the left frame edge and the top frame edge, out of focus:1.25), sharp focus on the girl, loose oversized knitted sweater, soft pastel yellow sweater, pale pastel lemon knit, sweater slipping off only her left shoulder, (left shoulder bare and facing the viewer:1.15), right shoulder fully covered by the sweater, thin pink spaghetti strap lying on her bare left shoulder, a single thin pink strap crossing the bare shoulder, sweater hem resting at the waist, thin black belt at her waist, white jeans, white denim straight leg pants, wide straight cut trouser leg, relaxed loose fit through the leg, indoors, school auditorium stage, polished honey colored wooden stage floor, plain dark brown wooden back wall, heavy deep crimson velvet stage curtain drawn back and tied at the right side, background softly out of focus, only two or three recognizable background elements, (warm golden stage spotlight from above falling on her:1.15), warm ceiling lights of the hall turned on, saturated golden warm key light on her face and sweater, warm rim light along her hair and shoulders separating her from the dark back wall, warm saturated colors, pastel yellow knit glowing warm, strong horizontal highlight bands in her hair, soft shading, clean lineart, natural hands with five fingers, anime background art
```

Negativo:
```
(from behind, back view, back to the viewer, looking back over her shoulder, buttocks focus:1.25), (male face, boy's face, second face, male eyes, ear, cheek at the frame edge, male hair, dark hair at the frame edge, male head:1.3), (full male figure, male torso, male back, man standing in the foreground:1.2), (male hand, male wrist, wristwatch:1.15), (full body:1.2), (feet, shoes, sneakers:1.15), (distant shot, wide shot, small figure:1.2), (close-up, portrait, face focus, bust shot:1.15), (looking at viewer, eye contact:1.15), (winking, one eye closed, teasing smile, smirk, sly grin:1.2), sad, crying, tears, sleepy, holding a book, papers in her hands, (extra arms, third hand, extra hands:1.2), hug, kiss, audience, people in the seats, crowd, door, doorway, elevator, window, reflections on glass, low angle, worm's eye view, from below, cool blue lighting, blue color cast over the whole image, monochrome blue tint, colored stage lights, dark underlit scene, desaturated washed out colors, hair ribbons, hair bow, twin ribbons, long hair, reddish pink hair, dark rose pink hair, red hair, orange hair, blue jeans, denim blue trousers, blue pants, green skirt, pleated skirt, school uniform, blazer, sailor collar, yellow vest, skinny tight pants, leggings, mustard yellow, orange sweater, sweater tied around the waist, both shoulders bare, off shoulder dress, bare midriff, high heels, boots, dutch angle, tilted camera, rotated composition, diagonal horizon, bird's eye view, top down view, centered symmetrical composition, 2girls, 3girls, multiple girls, duplicate character, twins, frame, border, decorative frame, multiple views, split panel, watermark, text, signature, speech bubble, letterboxing, dark skin, extra fingers, deformed hands, fused fingers
```

---

### cg_ichika_blanco · Grieta y cg_ichika_esperando · Decisión

**Los dos salen de la misma tanda y del mismo prompt.**

**Semillas:** CG 3 ____ · CG 4 ____.
**Keepers:** CG 3, render 3 de la primera tanda; CG 4, render 1 de la misma tanda.
**Retoque:** dedos con la herramienta de manos de PixAI, si hace falta.

**Líneas:**
- CG 3: sostiene 13, de la l. 515 a la 539.
- CG 4: sostiene 16, de la l. 571 a la 601. Después vienen el fondo, el sprite y las tarjetas.
- Los dos son tronco común.

**Protagonista:** fuera de cuadro en los dos. La cámara es él, en el lateral del escenario.
El comentario del .rpy ponía la cámara del CG 4 «desde los asientos»; se cambió porque el texto
dice «Se giró media vuelta hacia mí» y él está en el escenario con el guion abierto (l. 549).

**Del CG 3:** labios entreabiertos y mirada perdida fuera de cuadro; en tres cuartos; el guion
cerrado colgando de la mano, sin ninguna esquina doblada (eso sería de la rama `apunte`); un solo
foco dorado y el resto a oscuras.

**Del CG 4:** girada hacia la cámara, lo mira y espera, con el guion cerrado contra la pierna
(l. 583). Mismo foco, telón y encuadre que el CG 3.

**Lo que se acepta:** la LoRA marca el pecho más que el sprite; en el CG 3 asoma también el otro
tirante; el colorete.

**Descartados:** el 2, con el cuerpo girado al otro lado (el hombro desnudo queda en el lado
equivocado) y mirando a cámara; el 4, sin guion.

Positivo:
```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style, wide horizontal composition, cinematic close framing, (cowboy shot:1.3), medium shot from her head down to her thighs, her figure filling most of the frame height, small margin above her hair, camera at eye level, her body upright and vertical in the frame, horizon line roughly horizontal, she stands off center toward the right half of the frame, (three quarter view of her from her left side, her body and face turned toward the left edge of the frame:1.2), (her face clearly visible:1.15), 1girl, solo, only one person in the entire image, only one face in the image, nakano ichika, short light pink hair, pastel pink hair, soft baby pink hair, plain hair with no ribbons, blue eyes, (lips slightly parted, frozen in the middle of a sentence:1.2), (blank unfocused eyes staring into nothing, lost faraway gaze:1.2), absent unguarded expression, (a closed script hanging from one hand at her side, other arm relaxed:1.2), closed booklet with neat edges, standing still in the center of the stage, loose oversized knitted sweater, soft pastel yellow sweater, pale pastel lemon knit, sweater slipping off only her left shoulder, (left shoulder bare and facing the viewer:1.15), right shoulder fully covered by the sweater, thin pink spaghetti strap lying on her bare left shoulder, a single thin pink strap crossing the bare shoulder, long sleeves covering half of her hands, sweater hem resting at the waist, thin black belt at her waist, white jeans, white denim straight leg pants, wide straight cut trouser leg, relaxed loose fit through the leg, indoors, dark school auditorium stage during a rehearsal, polished honey colored wooden stage floor glowing under the light, (a single warm golden spotlight from directly above, a cone of warm light falling only on her:1.25), (the rest of the auditorium in deep darkness behind her, faint dark rows of empty seats barely visible:1.15), heavy deep crimson velvet stage curtain tied at the right side, half in shadow, only two or three recognizable background elements, saturated golden warm key light on her face and sweater, strong warm rim light along her hair and shoulders, deep warm shadows, high contrast, warm saturated colors, pastel yellow knit glowing warm, strong horizontal highlight bands in her hair, soft shading, clean lineart, natural hands with five fingers, anime background art
```

Negativo:
```
(from behind, back view, back to the viewer, looking back over her shoulder, buttocks focus:1.25), (looking at viewer, eye contact:1.2), (smile, grin, laughing, teasing smile, winking, one eye closed:1.2), crying, tears, frowning, angry, closed eyes, sleepy, (open script, reading a book, open pages, two scripts:1.2), dog-eared page, folded page corner, (hall lights on, brightly lit auditorium, lit audience seats:1.15), (cool blue lighting, blue spotlight, blue color cast over the whole image, monochrome blue tint, colored stage lights, purple light:1.15), desaturated washed out colors, (full body:1.2), (feet, shoes, sneakers:1.15), (distant shot, wide shot, small figure:1.2), (close-up, portrait, face focus, bust shot:1.15), (audience, people in the seats, crowd:1.2), (male face, male hand, hand in the foreground, extra hands, extra arms:1.2), microphone, smartphone, energy drink can, door, doorway, elevator, window, reflections on glass, low angle, worm's eye view, from below, hair ribbons, hair bow, twin ribbons, long hair, reddish pink hair, dark rose pink hair, red hair, orange hair, blue jeans, denim blue trousers, blue pants, green skirt, pleated skirt, school uniform, blazer, sailor collar, yellow vest, skinny tight pants, leggings, mustard yellow, orange sweater, sweater tied around the waist, both shoulders bare, off shoulder dress, bare midriff, high heels, boots, dutch angle, tilted camera, rotated composition, diagonal horizon, bird's eye view, top down view, centered symmetrical composition, 2girls, 3girls, multiple girls, duplicate character, twins, boy's face, second face, full male figure, frame, border, decorative frame, multiple views, split panel, watermark, text, signature, speech bubble, letterboxing, dark skin, extra fingers, deformed hands, fused fingers
```

---

### cg_ichika_salon_vacio · momento cálido

**Semilla:** ____ · **Keeper:** render 2 de la tercera tanda. **Retoque:** a mano, de Adrian
(22/12/2026): el trozo de camiseta que asomaba junto al guion; ahí ya solo baja el tirante.

**Líneas:** sostiene 16, de la l. 930 a la 960. Solo sale en la cálida del Cap. 2; el gesto `luz`
y los demás acaban con la misma luz, así que es una sola imagen.

**El momento:** ella ya abajo, al pie del escenario, y él arriba (l. 930-932: «quedaba un poco más
abajo que yo»). Aprieta el guion cerrado contra el pecho con las dos manos encima y lo mira a los
ojos. El comentario del .rpy la ponía de pie en la orilla; se siguió el texto.

**Protagonista:** fuera de cuadro (decisión de Adrian). La cámara es él: picado leve.

**Del keeper:**
- El tirante sube y se apoya en el hombro izquierdo; en los otros tres se cae o el suéter cae de
  los dos hombros.
- Las dos manos sobre el guion; mira directo a cámara, con sonrisa suave y la boca cerrada.
- Descentrado a la derecha, con los asientos vacíos detrás y el borde del escenario delante.
- Encuadre cortado por encima de la cintura: sin el pantalón beige de las tandas anteriores.

**Lo que se acepta:**
- La sonrisa suave en vez de «sin sonrisa de actriz»: la LoRA no da nada más serio, y no es la
  cómplice ni el guiño.
- Asoma el borde de la camiseta de tirantes en el escote. Adrian lo vio algo revelador, pero la
  4.ª tanda, con escote alto, cambió la prenda y se descartó. Es lo que tapa el retoque del 22/12.
- La sala, algo más iluminada que «el foco casi en nada» del texto.
- El colorete.

**Tandas:** en la 1.ª salía su hombro en la esquina y el pantalón beige; en la 2.ª, sin él, el
pantalón seguía amarillento y el tirante se caía.

Positivo (el de la tercera tanda):
```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style, wide horizontal composition, cinematic close framing, (medium close shot from her head down to her chest, frame cut above her waist:1.25), small margin above her hair, (slight high angle looking down at her:1.15), camera at the viewer's eye level from the stage above her, her body upright and vertical in the frame, she stands off center toward the right half of the frame, (her face tilted up toward the viewer, her face clearly visible:1.2), her upper body tilted slightly toward the viewer, 1girl, solo, only one girl in the image, only one face in the image, nakano ichika, short light pink hair, pastel pink hair, soft baby pink hair, plain hair with no ribbons, blue eyes, (looking up at the viewer, direct eye contact:1.25), (soft sincere expression, earnest tender gaze, lips gently closed:1.2), quiet intimate moment, (holding a closed script against her chest with both hands, both hands resting flat on top of the script:1.25), long sleeves covering half of her hands, loose oversized knitted sweater, soft pastel yellow sweater, pale pastel lemon knit, sweater slipping off only her left shoulder, left shoulder bare, right shoulder fully covered by the sweater, thin pink spaghetti strap lying on her bare left shoulder, a single thin pink strap crossing the bare shoulder, sharp focus on the girl, indoors, empty school auditorium after rehearsal, she stands on the hall floor just below the front edge of the wooden stage, (rows of empty dark burgundy upholstered audience seats behind her fading into warm darkness:1.15), a central aisle with a wooden floor between the seats, cream walls with dark wooden wainscoting barely visible in the dim light, background softly out of focus, only two or three recognizable background elements, (dim warm amber glow of a fading stage spotlight from above behind the viewer falling on her upturned face:1.2), her face and sweater clearly lit, warm golden key light on her face, soft warm rim light along her hair and shoulders, deep warm shadows in the empty hall, romantic atmosphere, warm saturated colors, pastel yellow knit glowing warm, strong horizontal highlight bands in her hair, soft shading, clean lineart, natural hands with five fingers, anime background art
```

Negativo:
```
(waist, belt, hips, pants, jeans:1.15), (male shoulder, navy blue sleeve at the frame edge, person in the foreground, blurred foreground object:1.2), (from behind, back view, back to the viewer, looking back over her shoulder, buttocks focus:1.25), (smile, grin, laughing, teasing smile, smirk, sly grin, winking, one eye closed:1.2), (looking away, looking to the side, eyes looking down, closed eyes:1.15), crying, tears, sad, frowning, sleepy, (open script, reading a book, open pages, two scripts:1.2), dog-eared page, folded page corner, (male face, boy's face, second face, male eyes, ear, cheek at the frame edge, male hair, dark hair at the frame edge, male head:1.3), (full male figure, male torso, male hand, male wrist, wristwatch:1.2), (extra arms, third hand, extra hands:1.2), kiss, hug, (hall lights on, brightly lit auditorium:1.15), (cool blue lighting, blue spotlight, blue color cast over the whole image, monochrome blue tint, colored stage lights, purple light:1.15), dark underlit face, face in shadow, desaturated washed out colors, (full body:1.2), (feet, shoes, sneakers, legs:1.15), (distant shot, wide shot, small figure:1.2), (extreme close-up, face only:1.15), (audience, people in the seats, crowd:1.2), smartphone, energy drink can, door, doorway, elevator, window, reflections on glass, low angle, worm's eye view, from below, hair ribbons, hair bow, twin ribbons, long hair, reddish pink hair, dark rose pink hair, red hair, orange hair, blue jeans, denim blue trousers, blue pants, green skirt, pleated skirt, school uniform, blazer, sailor collar, yellow vest, skinny tight pants, leggings, mustard yellow, orange sweater, sweater tied around the waist, both shoulders bare, off shoulder dress, bare midriff, high heels, boots, dutch angle, tilted camera, rotated composition, diagonal horizon, bird's eye view, top down view, centered symmetrical composition, 2girls, 3girls, multiple girls, duplicate character, twins, frame, border, decorative frame, multiple views, split panel, watermark, text, signature, speech bubble, letterboxing, dark skin, extra fingers, deformed hands, fused fingers
```

### CG de la cita de Miku y fondo del museo (A08, 20/12/2026)

Los números de línea (l.) de esta sección son los de `03_cap2_Miku.rpy` con los cambios de A08
(l. 887-893 y los comentarios de los assets, sin mover ninguna línea de diálogo).

**Configuración:** la de los CG de A06 y A07.
- Tsubaki.2 Pro (7.800), con campo negativo.
- LoRA de personaje `中野三玖 アニメ(サンプル)Tsubaki.2バージョン` a 0.8 + LoRA de serie a 0.3.
- 1280×720, tandas de 4, y después `escalar_cgs.py`.
- Pesos `(token:1.2)` entre 1.15 y 1.3.

**Fondo:** sin LoRA de personaje, con la de serie a 0.3. Se hizo antes que los CG.

**Tandas:** fondo 1, CG 1 1, CG 2 3, CG 3 1, CG 4 1 (semilla del CG 3), CG 5 2 (keeper de la
primera; la segunda no dio nada y se adaptó el texto en vez de gastar la tercera).

**Lecciones nuevas de A08 (valen para los CG de las otras dos citas):**
- **`second garment over the sweater` en el negativo borra la rebeca** cuando no hay corazón que
  vigilar (CG 2, tanda 2: 4 de 4 sin rebeca). Fuera del negativo de Miku salvo si vuelve el corazón.
- **Si el jersey sale celeste, rebeca y jersey se funden en una prenda.** La rebeca vuelve con
  `(two layered outfit, sky blue cardigan worn open over a pale grey sweater:1.3)` en el positivo y
  `(light blue sweater, pale blue turtleneck, blue sweater, sweater alone without a cardigan:1.2)`
  en el negativo. Desde el CG 3 van en todos los prompts de Miku.
- **De pie y en plano americano, la rebeca sale hasta la cadera** en casi todos los renders (CG 2,
  3 y 4), aunque lleve los tokens de largo a 1.3. Se acepta si el jersey va metido y se ve la
  cinturilla: eso es lo que se elige primero. Sentada a la mesa (CG 1) sale a la cintura.
- **`raised eyebrows` con la boca abierta y el colorete se lee como susto**, no como entusiasmo.
  Para «hablar con ganas»: `(excited happy expression, talking with a bright open mouth smile:1.2)`
  + `(relaxed level eyebrows:1.15)`, y `worried eyebrows, flustered, surprised, alarmed` al negativo.
- **Comprobar que la semilla queda fija** antes de lanzar una tanda «con la semilla del keeper»: en
  el CG 2 se escapó y la tanda salió con otra composición.
- **El modelo no dibuja un auricular compartido** (0 de 8): lo convierte en ella con los dos
  puestos, sujetándose el auricular en su propia mejilla o estirando el brazo como quien se
  despereza. Con el brazo «saliendo de cuadro por arriba» sale el estiramiento en 4 de 4. Se adaptó
  el texto a la mejor imagen (ver `cg_miku_banco`).
- **Desconocidos en cuadro sin que salga otra hermana:** dos señores mayores canosos, con traje
  gris, desenfocados y cortados por los bordes de abajo (8 de 8 sin segunda chica en los CG 3 y 4).
  Hombres para que la LoRA no los feminice; canosos para no confundirlos con el protagonista.
- **En plano medio corto de pareja en un banco, el pelo de él asoma** por la esquina de arriba en
  1 de 4 con el bloque de protagonista a 1.3. Se descarta por render.
- **Pareja Grieta/Decisión con la semilla del CG 3:** la composición se mueve (armadura y vitrina
  cambian de sitio), pero se mantiene lo que sostiene la lectura: los dos señores, ella en el centro
  y el estandarte a su lado. Se acepta.
- **Telas y estandartes escritos:** en 1 de cada 4 salen caracteres casi legibles (pseudohiragana,
  un «?», tres kanji grandes). `hiragana text` y `question mark` al negativo; si se cuela en el
  keeper, desenfoque gaussiano solo sobre la tela, en el original y antes de escalar.
- **La lámpara ámbar tiñe de dorado** lo blanco de un cartel (la melena del CG 1). Se acepta si es
  fondo; si fuera la pieza principal, iluminarla con un foco aparte.

**Bloque de continuidad del museo** (sale del fondo y se copia literal en los CG con la sala detrás;
el CG 1 es la cafetería de la entrada y el CG 5 el exterior, así que no lo llevan):
`charcoal grey museum walls, polished warm brown wooden floorboards, a tall glass display case with
a samurai armor on a stepped wooden plinth, dark lacquered armor laced with red silk cords, kabuto
helmet with a long flowing white yak hair mane and tall golden horns, a long cream colored war
banner with a frayed lower edge hanging from a dark wooden pole, columns of faded black brush
calligraphy, a low black lacquered bench with curved legs, a long low glass case with a katana on
black stands, warm amber spotlights inside the glass cases`.

---

### bg_museo_sengoku · la sala del Sengoku

**Semilla:** ____ · **Keeper:** render 2 de la primera tanda. **Retoque:** ninguno.

**Configuración:** sin LoRA de personaje y con la de serie a 0.3.

**Contenido:** sostiene casi toda la cita fuera de los CG (Mov. 1 desde la l. 201, Mov. 2, arranque
del Mov. 3, tarjetas y ramas del Mov. 4, Mov. 5 cálido). `bg_museo_sengoku_cierre` sale de él por
Transform (−8 % de brillo, saturación 0,9, tinte `#f0dcc4`): Mov. 5 tibio y frío y los tres Mov. 6.
También es el fondo de la polaroid de Miku en el corcho (U04a).

**Composición:**
- La armadura de melena blanca, en su vitrina, a la izquierda (≈8-28 %). El comentario del .rpy la
  ponía «al centro»; «la armadura del centro» (l. 256) se lee como la pieza central de la sala.
- El estandarte, con asta, en la pared del fondo a la derecha (≈65-77 %), con columnas de
  caligrafía y el borde deshilachado: el único de la tanda que parece un estandarte de batalla.
- La vitrina de espadas a la derecha y una banca baja en medio, que tapa el sprite.

**Lo que se acepta:** una vitrina pequeña con media armadura roza la franja central (≈31-45 %) y
queda en parte tras el brazo de Miku; la caligrafía es falsa, sin letras latinas.

**Descartados:** el 1, con un rollo en el centro y el estandarte en la pared lateral; el 3, con el
estandarte en la franja central; el 4, con la armadura cortada y un banderín con emblema.

Positivo:
```
masterpiece, best quality, absurdres, scenery, indoors, (no humans, empty museum gallery, unoccupied, scenery only:1.2), camera at eye level, horizon line roughly horizontal, (frontal view straight down the middle of the gallery toward the back wall:1.2), medium distance view, (open empty space in the center of the frame:1.25), japanese history museum, warring states period exhibition room, charcoal grey walls, polished dark wooden floor, a low black lacquered wooden bench in the middle of the floor, (a complete suit of samurai armor on a low plinth inside a tall glass display case on the left side of the frame:1.2), empty armor on a wooden display stand, dark lacquered plates laced with deep red silk cords, (kabuto helmet with a long flowing white yak hair mane and golden horns:1.2), (a long faded cloth war banner hanging on the back wall on the right side of the frame:1.2), tall narrow pale beige banner with worn frayed edges, four vertical columns of faded black brush calligraphy, calligraphy too faded and small to read, (a long low glass case with katana swords resting on black stands along the right wall:1.15), small blank exhibit placards, display cases lit from below, warm amber light glowing inside the glass cases, warm ceiling spotlights on each piece, soft pools of golden light on the dark floor, dim warm ambient light, floor and walls clearly readable, matte non reflective museum glass, warm saturated colors, soft shading, detailed background, go-toubun no hanayome style, anime background art
```

Negativo:
```
(1girl, 1boy, people, person, crowd, visitors, character, human figure, silhouette:1.3), girl, boy, child, face, museum guard, (samurai warrior, man wearing armor, person inside the armor, eyes inside the helmet:1.25), statue of a person, painted figures, folding screen painting, battle painting, horse, (armor in the center of the frame, banner in the center of the frame, display case in the center of the frame:1.2), (reflections on glass, reflection of a person in the glass, glossy glass glare:1.2), (large legible text, latin alphabet lettering, signboard text, caption text on the placards, exhibition poster text, logo:1.2), english text, door, doorway, door frame, exit sign, elevator, elevator doors, sliding doors, window, daylight through windows, outdoors, white walls, bright white modern gallery, shrine, temple, torii, (cool blue lighting, blue color cast over the whole image, monochrome blue tint, neon lights, purple light:1.15), pitch black room, dark underlit scene, desaturated washed out colors, dutch angle, tilted camera, rotated composition, diagonal horizon, fisheye, bird's eye view, top down view, aerial view, low angle, worm's eye view, distant view of a huge hall, long corridor, ceiling filling the frame, frame, border, decorative frame, multiple views, split panel, letterboxing, watermark, signature, blurry
```

Sin `text` suelto ni `kanji text` en el negativo: borrarían la caligrafía del estandarte («cuatro
líneas escritas», l. 465).

---

### cg_miku_vestibulo · Llegada

**Semilla:** ____ · **Keeper:** render 4 de la primera tanda. **Retoque:** mancha café de la cara, bajo el ojo
que tapa el flequillo, borrada a mano por Adrian (31/12/2026).

**Líneas:** 15 de tronco común (l. 98-126) y, sobre el mismo CG, las 5 o 6 de la Llegada de cada
rama (l. 128-199): 20-21 por partida. Por eso no sale nada de una sola rama (ni las latas de la
cálida, l. 160, ni él ya sentado).

**Protagonista:** fuera de cuadro; la cámara es él, de pie junto a la mesa.

**Encuadre:** plano medio sentada, de la cabeza a la mesa, con un picado leve. Ella en la mitad
derecha, girada hacia la silla vacía, con la cara levantada hacia la cámara. La silla vacía a la
izquierda, vista de lado (con el respaldo en primer plano la gira de espaldas, A07).

**Del keeper:** el único de la tanda con la rebeca a la cintura y el jersey metido; las dos entradas
juntas sobre el borde del mapa; las dos manos sobre el mapa; sin bebidas; sonrisa leve mirando a
cámara («No te lo voy a decir», l. 120).

**Lo que se acepta:**
- El cartel: el casco tiene cuernos y visera, sin cara, pero la lámpara dora la melena y se lee más
  como un penacho. La melena blanca sale en el CG 2; el texto (l. 108) no cambia.
- Saturación media 168, la más alta de la cita: es la cafetería con lámpara ámbar. No se baja.
- El colorete.

**Descartados:** el 1, con la rebeca hasta el regazo; el 2, con las entradas fuera del mapa; el 3,
con una sola entrada y el cartel desvaído.

Positivo:
```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style, wide horizontal composition, cinematic close framing, (medium shot of her seated at a small cafe table, from her head down to the table top:1.25), small margin above her hair, camera at standing eye level, (slight high angle looking down at her:1.15), her body upright and vertical in the frame, horizon line roughly horizontal, she sits off center toward the right half of the frame, her body turned three quarters toward the left side of the table, (her face turned up toward the viewer, her face clearly visible:1.2), 1girl, solo, only one person in the entire image, only one face in the image, nakano miku, medium length brown hair, chestnut brown hair, (long straight bangs, both eyes clearly visible:1.25), blue eyes, (blue headphones around her neck, headphones resting on the turtleneck collar:1.25), (calm composed expression, faint dry smile, closed mouth:1.2), relaxed level eyebrows, quiet attentive eyes, (looking up at the viewer:1.15), seated on a simple wooden cafe chair, (both hands resting flat on an open folded museum floor map spread on the table:1.2), (two small paper admission tickets placed neatly side by side on top of the map:1.25), map and ticket printing too small to read, plain light grey ribbed turtleneck sweater, solid light grey knit, one uniform colour across the whole sweater, simple vertical ribbed texture, neat regular fit, sweater tucked into the skirt waistband, (short open knitted cardigan, waist length cardigan, cardigan hem ending at her waist:1.3), cardigan in medium sky blue, azure blue knit, slim fitted cardigan, cardigan lying close against her sides, smooth thin knit, natural shoulder seams, close fitting narrow sleeves, (sleeves ending at her wrists, both hands fully visible:1.2), navy blue pleated skirt, (an empty wooden chair on the far side of the table at the left of the frame, seen from the side, its seat empty:1.2), small round wooden cafe table, indoors, small quiet museum cafe, warm wooden wall panels, (a large exhibition poster on the wall behind her showing only a samurai helmet with a long flowing white yak hair mane and golden horns, the empty helmet alone on a dark background:1.2), poster lettering too small to read, warm pendant lamps above the table, background softly out of focus, sharp focus on the girl, only two or three recognizable background elements, (saturated golden warm key light from the pendant lamp on her face and clothes:1.15), warm rim light along her hair and shoulders, warm saturated colors, the sky blue cardigan clearly lighter than the background, strong horizontal highlight bands in her hair, soft shading, clean lineart, natural hands with five fingers, anime background art
```

Negativo:
```
(drink can, soda can, green can, cup, mug, coffee, glass of water, bottle, straw, food, plate, cake:1.25), (chair backrest in the foreground, chair back in front of her, empty chair in the foreground:1.2), (samurai warrior on the poster, portrait of a man, face on the poster, person on the poster:1.25), (large legible text, latin alphabet lettering, kanji text, signboard text, poster title text:1.2), smartphone, audio guide device, earpiece, pen, pencil, open book, (hands under the table, hands in her lap, hands hidden:1.15), (full body:1.2), (legs, knees, shoes, feet:1.15), standing, (distant shot, wide shot, small figure:1.2), (close-up, portrait, face focus, bust shot:1.15), (from behind, back view, back to the viewer:1.25), (broad smile, grin, open mouth smile, laughing, teeth:1.2), sad, melancholy, gloomy, tearful, sleepy, blank expression, closed eyes, (long cardigan, knee length cardigan, cardigan below the waist, cardigan covering the skirt:1.3), (untucked sweater, sweater hem hanging over the skirt, sweater covering the waistband:1.3), oversized baggy cardigan, dropped shoulders, (sleeves past wrists, sleeves past fingers, hands hidden in sleeves:1.25), (hair over one eye, bangs covering her eyes, one eye hidden behind hair:1.3), (headphones on her ears, headphones on top of her head, headphones over her mouth:1.25), pearl necklace, heart, heart shape, heart pattern, heart shaped panel on the chest, printed motif, graphic print, logo on the sweater, two tone sweater, colour blocked top, patterned knit, bandeau, tube top, corset, purple top, lavender top, mauve knit, second garment over the sweater, single merged blue garment, hoodie, hood, zipper, drawstring, hair ribbons, window, glass wall, reflections on glass, door, doorway, elevator, crowd, other customers, waiter, (2girls, multiple girls, duplicate character, twins:1.2), (male hand, hand in the foreground, extra hands, extra arms:1.2), male face, boy's face, second face, full male figure, (cool blue lighting on her face, blue color cast over the whole image, monochrome blue tint:1.15), dark underlit scene, desaturated washed out colors, dutch angle, tilted camera, rotated composition, diagonal horizon, bird's eye view, top down view, low angle, worm's eye view, centered symmetrical composition, frame, border, multiple views, split panel, watermark, signature, speech bubble, letterboxing, handcuffs, dark skin, extra fingers, deformed hands, fused fingers
```

---

### cg_miku_armadura · la cita

**Semilla:** ____ · **Keeper:** render 2 de la tercera tanda. **Retoque:** desenfoque gaussiano
fuerte solo sobre la tela del estandarte de la izquierda (≈x 0-115, y 30-590 en 1280×720), en el
original y antes de escalar: el texto se leía casi como hiragana inventado y acababa en «?».

**Líneas:** 12 de tronco común, de «Frente a la armadura, Miku se olvidó de bajar la voz» (l. 283)
a «Y siguió. Una vitrina, y otra, y otra más» (l. 305), antes del menú de gesto.

**Protagonista:** fuera de cuadro (la cámara es él, un paso detrás). El comentario del .rpy lo ponía
de espaldas con la audioguía al cuello; se cambió porque enseñaba su nuca y su pelo (vetados desde A06).

**Encuadre:** plano americano a la altura de los ojos; la vitrina a la izquierda y ella en tres
cuartos, señalando el casco con el brazo de lado (nunca hacia arriba).

**Del keeper:** el único de la tercera tanda con el jersey metido y la cinturilla a la vista; la
rebeca celeste abierta, en dos capas; sonríe hablando, con las cejas tranquilas; armadura vacía con
la melena blanca; sin reflejos en la vitrina.

**Lo que se acepta:** la rebeca hasta la cadera, con bolsillo; la mano que no señala, abierta.

**Tandas:** en la 1.ª solo el render 4 tenía la ropa (rebeca hasta casi el bajo) y la cara se leía
como susto (`raised eyebrows`); en la 2.ª la cara salió bien y la rebeca desapareció en las cuatro
(`second garment over the sweater` + jersey celeste, y la semilla no quedó fija). El prompt de abajo
es el de la 3.ª.

Positivo (el de la tercera tanda):
```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style, wide horizontal composition, cinematic close framing, (cowboy shot:1.3), medium shot from her head down to her upper thighs, frame cut just below her skirt hem, her figure filling the full height of the frame, small margin above her hair, camera at eye level, her body upright and vertical in the frame, horizon line roughly horizontal, she stands off center toward the right half of the frame, her body turned three quarters toward the armor display case on the left, (her face in three quarter view toward the viewer, her face clearly visible:1.2), 1girl, solo, only one person in the entire image, only one face in the image, nakano miku, medium length brown hair, chestnut brown hair, (long straight bangs, both eyes clearly visible:1.25), blue eyes, (blue headphones around her neck, headphones resting on the turtleneck collar:1.25), (excited happy expression, talking with a bright open mouth smile:1.2), sparkling lively eyes, (relaxed level eyebrows:1.15), (eyes looking at the helmet in the display case:1.15), (one arm extended to the side at shoulder height toward the display case, index finger pointing at the helmet:1.2), other arm relaxed at her side, (both hands fully visible, sleeves ending at her wrists:1.2), standing, (two layered outfit, sky blue cardigan worn open over a pale grey sweater:1.3), plain light grey ribbed turtleneck sweater, solid pale grey knit, one uniform colour across the whole sweater, simple vertical ribbed texture, neat regular fit, (sweater tucked into the skirt waistband, skirt waistband clearly visible:1.3), (short open knitted cardigan, waist length cardigan, cardigan hem ending at her waist:1.3), (skirt fully visible below the cardigan, cardigan hem resting on the skirt waistband:1.25), cardigan in medium sky blue, azure blue knit, slim fitted cardigan, cardigan lying close against her sides, smooth thin knit, natural shoulder seams, close fitting narrow sleeves, navy blue pleated skirt, short pleated skirt, skirt hem ending above her knees, opaque black pantyhose, dark tights visible below the skirt hem, indoors, (a tall glass display case on the left side of the frame with an empty samurai armor on a stepped wooden plinth:1.2), (kabuto helmet with a long flowing pure snow white yak hair mane and tall golden horns at her eye level:1.2), dark lacquered armor laced with red silk cords, matte non reflective museum glass, charcoal grey museum walls, polished warm brown wooden floorboards, a tall glass display case with a samurai armor on a stepped wooden plinth, dark lacquered armor laced with red silk cords, kabuto helmet with a long flowing white yak hair mane and tall golden horns, a long cream colored war banner with a frayed lower edge hanging from a dark wooden pole, columns of faded black brush calligraphy, a low black lacquered bench with curved legs, a long low glass case with a katana on black stands, warm amber spotlights inside the glass cases, background softly out of focus, sharp focus on the girl, only two or three recognizable background elements, (warm amber spotlight from the display case falling on her face:1.15), saturated golden warm key light, warm rim light along her hair and shoulders separating her from the dark wall, warm light on her cheek, warm saturated colors, the sky blue cardigan clearly lighter than the dark background, strong horizontal highlight bands in her hair, soft shading, clean lineart, natural hands with five fingers, anime background art
```

Negativo (el de la tercera tanda):
```
(light blue sweater, pale blue turtleneck, blue sweater, sweater alone without a cardigan:1.2), (reflection of a girl in the glass, reflection on the display case, mirrored figure, glossy glass glare:1.3), (samurai warrior, man wearing armor, person inside the armor, eyes inside the helmet, face inside the helmet:1.25), (golden mane, yellow mane, orange plume:1.15), (looking at viewer, eye contact:1.15), (arm raised above her head, hand cut off by the top edge:1.2), (worried expression, worried eyebrows, flustered, surprised, shocked, alarmed:1.2), (laughing, teeth:1.1), sad, gloomy, tearful, sleepy, closed eyes, blank expression, strict side profile view of the face, (from behind, back view, back to the viewer:1.25), map in her hands, paper in her hands, brochure, smartphone, audio guide device, earpiece, (full body:1.2), (feet, shoes, loafers:1.1), (distant shot, wide shot, small figure in a large room, tiny figure:1.2), (close-up, portrait, face focus, bust shot:1.1), (long cardigan, knee length cardigan, cardigan below the waist, cardigan covering the skirt:1.3), (untucked sweater, sweater hem hanging over the skirt, sweater covering the waistband:1.3), oversized baggy cardigan, dropped shoulders, (sleeves past wrists, sleeves past fingers, hands hidden in sleeves:1.25), arms crossed, hands behind back, (hair over one eye, bangs covering her eyes, one eye hidden behind hair:1.3), (headphones on her ears, headphones on top of her head, headphones over her mouth:1.25), pearl necklace, heart, heart shape, heart pattern, heart shaped panel on the chest, printed motif, graphic print, logo on the sweater, two tone sweater, colour blocked top, patterned knit, bandeau, tube top, corset, purple top, lavender top, mauve knit, single merged blue garment, hoodie, hood, zipper, drawstring, brown tights, olive tights, grey tights, knee high socks, bare thighs, long skirt, skirt below the knee, hair ribbons, (large legible text, latin alphabet lettering, kanji text, signboard text, caption text on the placards:1.2), (2girls, multiple girls, duplicate character, twins:1.2), crowd, visitors, museum guard, (male hand, hand in the foreground, extra hands, extra arms:1.2), male face, boy's face, second face, full male figure, door, doorway, elevator, window, (cool blue lighting on her face, blue color cast over the whole image, monochrome blue tint:1.15), dark underlit scene, desaturated washed out colors, dutch angle, tilted camera, rotated composition, diagonal horizon, bird's eye view, top down view, low angle, worm's eye view, centered symmetrical composition, frame, border, multiple views, split panel, watermark, signature, speech bubble, letterboxing, handcuffs, dark skin, extra fingers, deformed hands, fused fingers
```

---

### cg_miku_estandarte · Grieta y cg_miku_mirada · Decisión

**El CG 4 sale de la semilla del keeper del CG 3**, con el mismo prompt y un solo cambio: cara,
mirada y agarre.

**Semillas:** CG 3 ____ · CG 4 ____ (la misma).
**Keepers:** CG 3, render 2 de la primera tanda; CG 4, render 2 de su primera tanda.
**Retoque:** el CG 3 lleva el mismo desenfoque gaussiano que el CG 2, solo sobre la tela del estandarte (≈x 915-1140, y 0-330 en 1280×720): de cerca se leían un «あ» y un «く». El CG 4 no lleva (su estandarte es pequeño y los trazos no forman letras).

**Líneas:**
- CG 3: 13, de «Perdona, ¿tú eres la guía?» (l. 492) a «Nadie dijo nada. Ella tampoco» (l. 516),
  sin música.
- CG 4: 13, de «Miku no miraba el estandarte ni al grupo. Me buscaba a mí» (l. 542) a «Faltaban
  una palabra y una fecha. Y yo me sabía las dos» (l. 566); entra el tema de Miku.
- Los dos son tronco común.

**Protagonista:** fuera de cuadro en los dos; la cámara está entre el grupo, detrás de los dos señores.

**Desconocidos:** dos señores mayores canosos con traje gris, desenfocados y cortados por los bordes
de abajo. Sin niña (en cuadro sería otra hermana) y sin la libreta en mano (una mano más en primer
plano son dedos rotos). La niña, la pareja y la libreta las cuenta el narrador (l. 504 y 512).

**Del CG 3:** el único de la tanda con el jersey a la cintura; labios entreabiertos, ojos muy
abiertos y una mano agarrando un auricular, con los audífonos al cuello (l. 500). Mira a cámara: la
cámara está entre el grupo, así que se lee como que mira las caras (l. 494).

**Del CG 4:** el único con el jersey a la cintura y la rebeca abierta (en el 1 sale abotonada);
labios apretados, mirada directa a cámara y dedos apretando el auricular, aún al cuello (l. 564).

**Lo que se acepta:** sale centrada en los dos; la rebeca hasta la cadera; la armadura del fondo,
pequeña y sin melena a la vista; la composición del CG 4 no es idéntica a la del CG 3.

Positivo del CG 3:
```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style, wide horizontal composition, cinematic close framing, (cowboy shot:1.3), medium shot from her head down to her upper thighs, frame cut just below her skirt hem, her figure filling the full height of the frame, small margin above her hair, camera at eye level, her body upright and vertical in the frame, horizon line roughly horizontal, she stands off center toward the right half of the frame, (she faces the viewer, her front fully visible, her face clearly visible:1.2), her face turned slightly toward the left side of the frame, 1girl, solo, only one girl in the image, only one face in the image, nakano miku, medium length brown hair, chestnut brown hair, (long straight bangs, both eyes clearly visible:1.25), blue eyes, (blue headphones around her neck, headphones resting on the turtleneck collar:1.25), (frozen expression, wide startled eyes, lips slightly parted, voice caught in her throat, stage fright:1.2), pale face, stiff shoulders, (eyes fixed on the visitors at the lower left of the frame:1.15), (one hand frozen halfway up toward the headphones around her neck, fingers at chest height almost touching the headphones:1.2), other arm stiff at her side, (both hands fully visible, sleeves ending at her wrists:1.2), standing still, (two layered outfit, sky blue cardigan worn open over a pale grey sweater:1.3), plain light grey ribbed turtleneck sweater, solid pale grey knit, one uniform colour across the whole sweater, simple vertical ribbed texture, neat regular fit, (sweater tucked into the skirt waistband, skirt waistband clearly visible:1.3), (short open knitted cardigan, waist length cardigan, cardigan hem ending at her waist:1.3), (skirt fully visible below the cardigan, cardigan hem resting on the skirt waistband:1.25), cardigan in medium sky blue, azure blue knit, slim fitted cardigan, cardigan lying close against her sides, smooth thin knit, natural shoulder seams, close fitting narrow sleeves, navy blue pleated skirt, short pleated skirt, skirt hem ending above her knees, opaque black pantyhose, dark tights visible below the skirt hem, (a long cream colored war banner with a frayed lower edge hanging from a dark wooden pole on the wall right behind her:1.2), banner calligraphy too faded and small to read, (out of focus in the lower left corner, the grey haired head and coat shoulder of an elderly man, cut off by the frame edge:1.2), (out of focus at the lower right edge, the shoulder of a grey coat, cut off by the frame edge:1.15), soft blurred foreground, sharp focus on the girl, indoors, charcoal grey museum walls, polished warm brown wooden floorboards, a tall glass display case with a samurai armor on a stepped wooden plinth, dark lacquered armor laced with red silk cords, kabuto helmet with a long flowing white yak hair mane and tall golden horns, a long cream colored war banner with a frayed lower edge hanging from a dark wooden pole, columns of faded black brush calligraphy, a low black lacquered bench with curved legs, a long low glass case with a katana on black stands, warm amber spotlights inside the glass cases, background softly out of focus, only two or three recognizable background elements, (warm amber spotlight from above falling on her face:1.15), the rest of the room slightly dimmer, warm rim light along her hair and shoulders separating her from the dark wall, warm saturated colors, the sky blue cardigan clearly lighter than the dark background, strong horizontal highlight bands in her hair, soft shading, clean lineart, natural hands with five fingers, anime background art
```

Negativo del CG 3:
```
(light blue sweater, pale blue turtleneck, blue sweater, sweater alone without a cardigan:1.2), (child, little girl, young woman, teenage girl, brown haired woman, girl with headphones:1.25), (2girls, multiple girls, duplicate character, twins:1.25), (faces of the visitors, visitor looking at the viewer, male face, second face:1.2), (dark haired young man, navy blue shirt, short sleeved shirt:1.2), (male hand, hand in the foreground, extra hands, extra arms, notebook in the foreground:1.2), crowd filling the frame, (from behind, back view, back to the viewer, looking back over her shoulder:1.25), (looking at viewer, eye contact:1.15), (smile, grin, open mouth smile, laughing:1.2), crying, tears, sweat drops, comic effects, shock lines, screaming, wide open mouth, closed eyes, (headphones on her ears, headphones on top of her head, headphones over her mouth:1.25), (hand over her mouth, hand covering her face:1.15), (reflection of a girl in the glass, glossy glass glare:1.2), (large legible text, latin alphabet lettering, hiragana text, signboard text, question mark:1.2), (full body:1.2), (feet, shoes, loafers:1.1), (distant shot, wide shot, small figure in a large room, tiny figure:1.2), (close-up, portrait, face focus, bust shot:1.1), (long cardigan, knee length cardigan, cardigan below the waist, cardigan covering the skirt:1.3), (untucked sweater, sweater hem hanging over the skirt, sweater covering the waistband:1.3), oversized baggy cardigan, dropped shoulders, (sleeves past wrists, sleeves past fingers, hands hidden in sleeves:1.25), arms crossed, hands behind back, (hair over one eye, bangs covering her eyes, one eye hidden behind hair:1.3), pearl necklace, heart, heart shape, heart pattern, heart shaped panel on the chest, printed motif, graphic print, logo on the sweater, two tone sweater, colour blocked top, patterned knit, bandeau, tube top, corset, purple top, lavender top, mauve knit, single merged blue garment, hoodie, hood, zipper, drawstring, brown tights, olive tights, grey tights, knee high socks, bare thighs, long skirt, skirt below the knee, hair ribbons, samurai warrior, person inside the armor, door, doorway, elevator, window, (cool blue lighting on her face, blue color cast over the whole image, monochrome blue tint:1.15), dark underlit scene, desaturated washed out colors, dutch angle, tilted camera, rotated composition, diagonal horizon, bird's eye view, top down view, low angle, worm's eye view, centered symmetrical composition, frame, border, multiple views, split panel, watermark, signature, speech bubble, letterboxing, handcuffs, dark skin, extra fingers, deformed hands, fused fingers
```

Cambios del CG 4 sobre el prompt del CG 3 (misma semilla):
- Positivo: `her face turned slightly toward the left side of the frame` → `her face turned toward the viewer`.
- Positivo: el bloque desde `(frozen expression, ...` hasta `other arm stiff at her side,` →
  `(quiet pleading expression, anxious searching eyes, lips pressed together:1.2), stiff shoulders, (looking straight at the viewer over the shoulders of the visitors:1.25), (one hand tightly gripping the edge of the headphones around her neck, fingers squeezing the ear cup:1.2), other arm stiff at her side,`
- Negativo: `(looking at viewer, eye contact:1.15),` →
  `(looking away, looking to the side, eyes looking down, closed eyes:1.15), (headphones lifted toward her ears, headphones half on:1.2),`

---

### cg_miku_banco · momento cálido

**Semilla:** ____ · **Keeper:** render 3 de la primera tanda. **Retoque:** ninguno.

**Líneas:** 21, de «Se quitó los audífonos del cuello y se los puso» (l. 887) a «Era la de no
querer que se acabara» (l. 933); 23 con el gesto «foto» (l. 923-925). Solo en la cálida. Las
l. 927-931 (se levanta y se despide) se narran sobre la imagen.

**El texto se adaptó a la imagen** (l. 887-893). En dos tandas el modelo no dibujó el auricular
compartido (lecciones de arriba). En el keeper ella lleva los audífonos puestos y la cabeza en el
hombro de él; ahora el auricular de su lado queda apretado contra el hombro y la música le llega a
él bajito, a través de la tela. Sigue siendo un gesto físico de ella y sigue «prestándole» la
música (l. 907).

**Protagonista:** solo su hombro y el brazo, con la manga corta azul marino, en el borde izquierdo,
cortados y sin pelo. Sin muñeca: el reloj no importa.

**Encuadre:** plano medio corto, de la cabeza al regazo, a la altura de los ojos de ella, sentada;
el museo (tejado de teja oscura) y árboles de primavera desenfocados, al atardecer.

**Del keeper:** la cabeza apoyada en su hombro; ojos cerrados, colorete y sonrisa quieta
(«Inmóviles, como la montaña», l. 917); la rebeca y el jersey en dos capas.

**Lo que se acepta:** la mano cerca de la mejilla; los ojos cerrados en vez de entornados.

**Descartados:** el 1, con pelo oscuro de él en la esquina; el 2 y el 4, sin la cabeza apoyada y
sujetándose ella el auricular (el 4 mira a cámara). La tanda 2 (banda saliendo de cuadro y brazo
en alto) dio cuatro estiramientos y no se usa.

Positivo (el de la primera tanda):
```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style, wide horizontal composition, cinematic close framing, (medium close shot of her seated on an outdoor bench, from her head down to her lap:1.25), small margin above her hair, camera at her seated eye level, horizon line roughly horizontal, her body on the right half of the frame, (her head tilted and resting on the shoulder of someone sitting beside her at the left of the frame:1.25), (her face in three quarter view toward the viewer, her face clearly visible:1.2), 1girl, solo, only one girl in the image, only one face in the image, nakano miku, medium length brown hair, chestnut brown hair, (long straight bangs, both eyes clearly visible:1.25), blue eyes, (eyes half closed, soft peaceful expression, gentle content smile, closed mouth:1.2), (deep blush across her cheeks:1.2), (blue over ear headphones shared between two people, one blue ear cup on her own ear, the headband stretched tight toward the upper left out of the frame:1.25), (one hand raised toward the upper left edge of the frame, holding the other ear cup out of the frame:1.2), other hand resting on her lap, sleeves ending at her wrists, (on the far left edge of the frame a blurred male shoulder and upper arm, short sleeved navy blue shirt sleeve on his upper arm, the rest of him cut off by the left frame edge and the top frame edge, out of focus:1.25), sharp focus on the girl, (two layered outfit, sky blue cardigan worn open over a pale grey sweater:1.3), plain light grey ribbed turtleneck sweater, solid pale grey knit, one uniform colour across the whole sweater, simple vertical ribbed texture, neat regular fit, sweater tucked into the skirt waistband, (short open knitted cardigan, waist length cardigan, cardigan hem ending at her waist:1.3), cardigan in medium sky blue, azure blue knit, slim fitted cardigan, smooth thin knit, natural shoulder seams, close fitting narrow sleeves, navy blue pleated skirt, outdoors, simple wooden park bench, a traditional stone museum building with a dark tiled roof softly out of focus behind them, trees with fresh green spring leaves, (warm orange sunset sky:1.15), background softly out of focus, only two or three recognizable background elements, (saturated golden orange sunset light on her face and hair:1.2), warm rim light along her hair and shoulders, long warm shadows, romantic atmosphere, quiet intimate moment, warm saturated colors, strong horizontal highlight bands in her hair, soft shading, clean lineart, natural hands with five fingers, anime background art
```

Negativo (el de la primera tanda):
```
(male face, boy's face, second face, male eyes, ear, cheek at the frame edge, male hair, dark hair at the frame edge, male head:1.3), (full male figure, male torso, male chest, male hand, male wrist, wristwatch, man sitting in the frame:1.2), (both ear cups on her ears, headphones worn normally, headphones around her neck:1.2), (earbuds, wired earphones, earphone cable, cord:1.15), (looking at viewer, eye contact, eyes wide open:1.2), (kiss, hug, arms around her, holding hands:1.2), (broad smile, grin, open mouth smile, laughing, teeth:1.15), crying, tears, sad, gloomy, sleeping with mouth open, (light blue sweater, pale blue turtleneck, blue sweater, sweater alone without a cardigan:1.2), (long cardigan, knee length cardigan, cardigan below the waist, cardigan covering the skirt:1.3), (untucked sweater, sweater hem hanging over the skirt:1.25), oversized baggy cardigan, dropped shoulders, (sleeves past wrists, sleeves past fingers, hands hidden in sleeves:1.25), (hair over one eye, bangs covering her eyes, one eye hidden behind hair:1.3), pearl necklace, heart, heart shape, heart pattern, floating hearts, sparkles, comic effects, printed motif, graphic print, logo on the sweater, two tone sweater, colour blocked top, patterned knit, purple top, lavender top, mauve knit, single merged blue garment, hoodie, hood, zipper, drawstring, hair ribbons, (2girls, multiple girls, duplicate character, twins:1.25), crowd, passersby, (full body:1.2), (legs, knees, feet, shoes:1.15), standing, (distant shot, wide shot, small figures:1.2), (extreme close-up, face only:1.15), (from behind, back view, back to the viewer:1.25), door, doorway, door frame, gate, elevator, large legible text, signboard text, latin alphabet lettering, kanji text, daytime blue sky, midday light, night, dark scene, (cool blue lighting, blue color cast over the whole image, monochrome blue tint:1.15), desaturated washed out colors, dutch angle, tilted camera, rotated composition, diagonal horizon, bird's eye view, top down view, low angle, worm's eye view, frame, border, multiple views, split panel, watermark, signature, speech bubble, letterboxing, handcuffs, dark skin, extra fingers, deformed hands, fused fingers
```

El prompt pedía el auricular compartido y el keeper salió con los dos puestos; se queda tal cual
para poder regenerarlo con su semilla.

---

### CG de la cita de Nino y fondo de la calle comercial (A09, 26/12/2026)

**Configuración:** la de los CG de A06, A07 y A08.
- Tsubaki.2 Pro (7.800), con campo negativo.
- LoRA de personaje `中野二乃 アニメ(サンプル)Tsubaki.2バージョン` a 0.8 + LoRA de serie a 0.3.
- 1280×720, tandas de 4, y después `escalar_cgs.py`.
- Pesos `(token:1.2)` entre 1.15 y 1.4.

**Fondo:** sin LoRA de personaje, con la de serie a 0.3. Se hizo antes que los CG.

| Imagen | Tandas | Keeper | Semilla | Retoque |
|---|---|---|---|---|
| `bg_calle_comercial` | 1 | Render 3 | 2093658684999107318 | Ninguno |
| `cg_nino_bolsas` | 1 | Render 4 | 2093660428255985701 | Manos retocadas por Adrian |
| `cg_nino_regateo` | 1 | Render 1 | 2093661730240985029 | Recorte y pantalón beige; manos retocadas por Adrian |
| `cg_nino_mancha` | 1 | Render 3 | 2093663359285946104 | Mancha y huella; manos retocadas por Adrian. La última línea y la mancha se subieron cuatro renglones para que la caja de texto no las tape. |
| `cg_nino_toldo` | 1 | Render 4 | 2093664733109257094 | Manos retocadas por Adrian |
| `cg_nino_cuello` | 3 | Tanda 3, render 1 | 2093668415825907459 | Barbilla y recorte; manos retocadas por Adrian |

**Lecciones nuevas de A09 (valen para los CG de Itsuki y los de los beats):**
- **Para que ella toque al protagonista:** `both her arms reaching out toward the left edge of the frame,
  both her hands resting on the ... of someone standing at the left edge` a 1.4, y al negativo
  `hands near her own face, hands under her chin, ...` a 1.4. Es la receta de `cg_ichika_escena` y dio 4 de 4.
- **`hands at chin height` lleva las manos a la barbilla de ella**, no a la altura de él (4 de 4). La altura se
  dice con el objeto que toca, nunca con una parte del cuerpo.
- **No vetar en el negativo lo que se pide:** `hands on his chest` en el negativo la separaba de él.
- **El POV con picado y las manos abajo se lee como otra cosa** (arrodillada, tirando de la ropa): 4 de 4
  descartados. Los gestos sobre el protagonista van de lado y con los dos de pie.
- **`folded cloth bags` sale como toallas** en 3 de 4. Para bolsas, `canvas tote bags with handles`.
- **`elderly vendor` con delantal puede salir como señora** (o con flequillo de chica). Si el texto dice
  que es un hombre, se corta la cabeza con el borde.
- **Una mancha con huella sale como sello de lacre** en la mayoría. Se elige por la cara y se repinta.
- **Con los brazos sobre el pecho, la torera se cierra** en casi todos los renders: se elige el que deja
  ver el cuerpo del pichi arriba y abajo.
- **La barbilla del protagonista asoma** en 3 de 4 con el bloque a 1.35. Si la pared de detrás es lisa, se
  borra; no se descarta el render.

**Bloque de continuidad** (sale del fondo):
- Tiendita: `teal and cream striped awning, slanted wooden ladder shelf filled with glass jars of golden
  honey, red preserves and colorful tins, light wooden counter, dark brown wooden shop interior with more
  jars on the shelves, potted green plants along the sidewalk, pale warm beige paving stones`.
- Calle: `light green striped awning over slanted wooden crates of tomatoes, carrots, leeks and onions, red
  and white striped awning, old two story shop buildings with cream plaster and light wood facades, trees
  with fresh green spring leaves`.

**Continuidad de objetos:** dos bolsas de tela, una crema y otra marrón claro. La tarjeta es la de
`cg_nino_receta` (Cap. 1): papel amarillento con renglones y tinta marrón rojiza.

---

### bg_calle_comercial · la calle desde el centro

**Contenido:** verdulería (toldo verde) y carnicería (toldo rojo) a la izquierda; la tiendita de importados
(toldo turquesa), con su estante en la acera, a la derecha. `bg_calle_comercial_tarde` sale por Transform.
También es el fondo de la polaroid de Nino en el corcho y de la intro de su minijuego.

**Del keeper:** el único con el estante entero a la vista al lado del sprite en `0.5`; la calle más larga;
tomates, y algo que pasa por cebollas, en la verdulería; sin gente ni letras.

**Lo que se acepta:** la calle se curva un poco; un listón del estante cruza las baldas; con el tinte de
tarde el cielo queda gris verdoso, como en el parque.

**Descartados:** el 1 (suplente), con el estante cortado y la tiendita cerrada; el 2, con la calle corta; el
4, cerrado por una fila de tiendas.

Positivo:
```
masterpiece, best quality, absurdres, scenery, outdoors, (no humans, empty shopping street, unoccupied, scenery only:1.2), camera at eye level, horizon line roughly horizontal, (frontal view straight down the middle of a neighborhood shopping street:1.2), medium distance view, narrow pedestrian street leading into the distance through the middle of the frame, (open empty space in the center of the frame:1.25), pale warm beige paving stones, small traditional japanese shotengai, old two story shop buildings with cream and light wood facades on both sides, open air street under the sky, (a greengrocer shopfront in the left foreground with a green and white striped awning:1.2), (slanted wooden crates full of red tomatoes, onions, carrots and leafy greens on the sidewalk under the green awning:1.2), small blank white price cards stuck in the crates, a butcher shop further down on the left with a red and white striped awning and a glass display counter, (a tiny imported food shop in the right foreground with a teal and cream striped awning:1.2), (a tall wooden shelf standing on the sidewalk under the teal awning, filled with glass jars, honey jars, colorful tins and bottles:1.25), open wooden shopfront with a small counter inside, a row of more small shops with yellow and orange fabric awnings in the distance, plain blank wooden signboards above the shops, potted plants beside the shopfronts, a few trees with fresh green spring leaves at the far end of the street, pale warm spring sky, soft light blue sky fading to warm cream near the horizon, bright warm morning sunlight, warm golden light on the paving stones, soft warm shadows under the awnings, bright colors, warm saturated colors, soft shading, detailed background, go-toubun no hanayome style, anime background art, wide shot
```

Negativo:
```
(1girl, 1boy, people, person, crowd, shopkeeper, customers, pedestrians, character, human figure, silhouette, mannequin:1.3), girl, boy, child, face, animal, cat, (large legible text, signboard text, latin alphabet lettering, japanese text, kanji text, hiragana text, vertical banner text, price numbers, logo:1.25), (stall in the center of the frame, crates in the center of the street, sign in the center of the street:1.2), (arcade roof, covered arcade, glass ceiling, indoors, shopping mall, supermarket interior:1.25), entrance arch, archway, gate, torii, elevator, elevator doors, sliding glass doors, car, truck, motorcycle, bicycle, traffic light, road markings, tall modern buildings, skyscrapers, tangled power lines, (paper lanterns, red lanterns, festival stalls, night market, food carts:1.2), hanging meat, whole fish, amusement park, ferris wheel, beach, night, sunset, dusk, orange evening sky, red sky, neon lights, rain, wet pavement, overcast sky, dark clouds, snow, autumn leaves, cherry blossoms, pink trees, dutch angle, tilted camera, rotated composition, diagonal horizon, fisheye, bird's eye view, top down view, aerial view, low angle, worm's eye view, frame, border, decorative frame, multiple views, split panel, letterboxing, blue color cast over the whole image, monochrome blue tint, desaturated washed out colors, blurry, watermark, text, signature
```

---

### cg_nino_bolsas · Llegada

**Protagonista:** fuera de cuadro; la cámara es él.

**Del keeper:** el único donde se leen como bolsas; torera abierta con la cinturilla a la vista; cara de
impaciencia, sin enfado. La lista y la tarjeta no salen: en el texto las saca después.

**El texto se adaptó a la imagen:** «Estaba en la puerta, con dos bolsas de tela dobladas en la mano.» →
«Me esperaba delante, con dos bolsas de tela vacías en la mano.»

**Lo que se acepta:** sale casi centrada y no se ve ninguna puerta.

Positivo:
```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style, wide horizontal composition, cinematic close framing, (cowboy shot:1.3), medium shot from her head down to her upper thighs, her figure filling most of the frame height, (hair ribbons fully inside the frame with a clear margin above, her head placed slightly lower in the frame:1.2), camera at eye level, her body upright and vertical in the frame, horizon line roughly horizontal, she stands off center toward the right half of the frame, (she faces the viewer, her front fully visible, her face clearly visible:1.2), her body turned very slightly to one side, 1girl, solo, only one person in the entire image, only one face in the image, nakano nino, short reddish pink hair, darker rose pink hair, shoulder length hair, large black and green ribbons tied on both sides of her head, twin ribbons, prominent hair ribbons, blue eyes, (impatient unimpressed expression, slight frown, small pout, closed mouth:1.2), chin slightly raised, (looking straight at the viewer:1.15), standing upright, (one arm extended forward toward the viewer at chest height, holding out two folded cloth bags:1.25), (two flat neatly folded canvas bags stacked in her hand, one cream colored and one light brown:1.25), plain fabric, other hand resting on her hip, elbow pointing outward, white blouse with a rounded peter pan collar, long sleeves, small lilac ribbon bow at the collar matching the dress, sleeveless lilac pinafore dress, light purple jumper dress, soft lavender colour, flared knee length skirt, short cropped knitted cardigan in deep plum purple, aubergine purple knit, purple toned dark cardigan, (open cardigan worn unbuttoned, lilac dress bodice clearly visible between the open sides:1.2), (cropped cardigan ending above the waist:1.2), small lilac buttons, outdoors, (standing on the sidewalk in front of a tiny imported food shop:1.15), (teal and cream striped awning crossing the top of the frame above her:1.15), (slanted wooden ladder shelf filled with glass jars of golden honey, red preserves and colorful tins on the left side of the frame:1.2), light wooden counter, dark brown wooden shop interior with more jars on the shelves behind her, potted green plants along the sidewalk, pale warm beige paving stones, jar labels too small to read, background softly out of focus, sharp focus on the girl, only two or three recognizable background elements, bright warm morning sunlight from the front, (saturated golden sunlight on her face and clothes:1.15), warm golden key light, warm rim light along her hair and shoulders separating her from the dark shop interior, warm saturated colors, the lilac dress clearly lighter than the background, strong horizontal highlight bands in her hair, soft shading, clean lineart, natural hands with five fingers, anime background art
```

Negativo:
```
(full body:1.2), (feet, shoes, socks:1.15), (distant shot, wide shot, small figure, tiny figure:1.2), (close-up, portrait, face focus, bust shot:1.15), (ribbon cut off by the top edge, hand cut off by the frame edge, bags cut off by the frame edge:1.2), (from behind, back view, back to the viewer, looking back over her shoulder:1.25), strict side profile view of the face, dutch angle, tilted camera, rotated composition, diagonal horizon, low angle, worm's eye view, bird's eye view, top down view, centered symmetrical composition, (smile, grin, open mouth, laughing:1.2), crying, tears, sad, gloomy, shouting, closed eyes, sweat drops, comic effects, (paper in her hand, shopping list, recipe card, letter, envelope, book, notebook, smartphone:1.25), (full shopping bags, bags full of groceries, vegetables in the bag, paper bag, plastic bag:1.2), (handbag, purse, shoulder bag, backpack, bag hanging from her arm:1.2), giant bag, printed bag, logo on the bag, (buttoned cardigan, closed cardigan:1.25), (long cardigan, cardigan below the waist:1.2), brown cardigan, maroon cardigan, burgundy cardigan, red cardigan, sky blue cardigan, blazer, navy blazer, school uniform, sailor collar, green skirt, pleated skirt, pink dress, magenta dress, burgundy dress, red dress, dark purple dress, apron, cleavage, large breasts, (long hair, very long hair, twintails, hair past the shoulders:1.25), (large legible text, signboard text, latin alphabet lettering, japanese text, logo:1.2), (2girls, multiple girls, duplicate character, twins:1.25), shopkeeper, customers, crowd, passersby, (male hand, male arm, hand in the foreground, extra hands, extra arms:1.2), male face, boy's face, second face, full male figure, elevator, elevator doors, sliding doors, door frame, reflections on glass, reflection of a girl, night, sunset, orange evening sky, paper lanterns, blue color cast over the whole image, monochrome blue tint, cool blue lighting on her face, dark underlit scene, desaturated washed out colors, frame, border, decorative frame, multiple views, split panel, watermark, signature, speech bubble, letterboxing, handcuffs, jewelry, dark skin, extra fingers, deformed hands, fused fingers
```

---

### cg_nino_regateo · la cita

**Protagonista:** el brazo con las dos bolsas, por el borde derecho. El comentario del .rpy pedía su
espalda; se cambió porque enseñaba la nuca y el pelo.

**Del keeper:** la ropa del CG 1, el tomate en una mano y la otra en alto, muy seria.

**Retoque:** recorte del original a x 96-1280, y 0-666 (1184×666), que deja fuera la cabeza del verdulero
porque parecía una señora; queda solo un trozo de delantal. Pantalón del protagonista, de gris a beige.

**Lo que se acepta:** el suelo muy amarillo; un trazo parecido a un «1» en los carteles.

Positivo:
```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style, wide horizontal composition, cinematic close framing, (cowboy shot:1.3), medium shot from her head down to her upper thighs, her figure filling most of the frame height, (hair ribbons fully inside the frame with a clear margin above, her head placed slightly lower in the frame:1.2), camera at eye level, her body upright and vertical in the frame, horizon line roughly horizontal, she stands near the center of the frame, (her body turned three quarters toward the left side of the frame:1.15), (her face in three quarter view, her face clearly visible:1.2), 1girl, solo, only one girl in the image, only one face in the image, nakano nino, short reddish pink hair, darker rose pink hair, shoulder length hair, large black and green ribbons tied on both sides of her head, twin ribbons, prominent hair ribbons, blue eyes, (very serious determined expression, stubborn haggling look, slightly furrowed eyebrows, mouth slightly open while talking:1.2), (eyes fixed on the vendor at the left edge of the frame:1.15), standing upright, (holding one ripe red tomato in one hand at chest height:1.25), (other hand raised at shoulder height with an open palm, firm bargaining gesture:1.2), both hands fully inside the frame, white blouse with a rounded peter pan collar, long sleeves, small lilac ribbon bow at the collar matching the dress, sleeveless lilac pinafore dress, light purple jumper dress, soft lavender colour, dress waistband visible, flared knee length skirt, short cropped knitted cardigan in deep plum purple, aubergine purple knit, purple toned dark cardigan, (open cardigan worn unbuttoned, lilac dress bodice clearly visible between the open sides:1.25), (cropped cardigan ending above the waist, long cardigan sleeves reaching the wrists:1.2), small lilac buttons, (out of focus in the lower left corner, the grey haired head and green apron shoulder of an elderly vendor, cut off by the frame edge:1.2), (on the far right edge of the frame a blurred male arm hanging down, short sleeved navy blue shirt sleeve, bare forearm, a large male hand carrying two bulging canvas tote bags, one cream colored and one light brown, the rest of him cut off by the right frame edge, out of focus:1.25), sharp focus on the girl, outdoors, greengrocer stall on a neighborhood shopping street, (slanted wooden crates of tomatoes, carrots, leeks and onions in front of her on the left side of the frame:1.2), small blank white price cards stuck in the crates, light green striped awning crossing the top of the frame, red and white striped awning further down the street, old two story shop buildings with cream plaster and light wood facades, trees with fresh green spring leaves, pale warm beige paving stones, background softly out of focus, only two or three recognizable background elements, bright warm morning sunlight from the front, (saturated golden sunlight on her face and clothes:1.15), warm golden key light, warm rim light along her hair and shoulders, warm saturated colors, the lilac dress clearly lighter than the background, strong horizontal highlight bands in her hair, soft shading, clean lineart, natural hands with five fingers, anime background art
```

Negativo:
```
(male face, boy's face, second face, male eyes, ear, cheek at the frame edge, black male hair, dark hair at the frame edge, young man's head:1.3), (full male figure, male torso, man standing in the center, man in sharp focus:1.2), (vendor looking at the viewer, young woman vendor, second girl:1.25), (2girls, multiple girls, duplicate character, twins:1.25), crowd, other customers, passersby, (looking at viewer, eye contact:1.2), (from behind, back view, back to the viewer, looking back over her shoulder:1.25), strict side profile view of the face, (smile, grin, laughing, cheerful:1.2), crying, tears, sad, gloomy, shouting, screaming, closed eyes, sweat drops, anger mark, comic effects, (many tomatoes in her hands, a tomato in each hand, apple, eating:1.2), (bags in her hands, bag on her arm, handbag, shoulder bag, backpack:1.2), plastic bag, paper bag, printed bag, logo on the bag, paper in her hand, shopping list, recipe card, smartphone, money, coins, wallet, (long dark sleeve on the male arm, wristwatch, bracelet:1.2), (third arm on the girl, extra arms, extra hands:1.2), (full body:1.2), (feet, shoes, socks:1.15), (distant shot, wide shot, small figure, tiny figure:1.2), (close-up, portrait, face focus, bust shot:1.15), (ribbon cut off by the top edge, hand cut off by the frame edge:1.2), dutch angle, tilted camera, rotated composition, diagonal horizon, low angle, worm's eye view, bird's eye view, top down view, (buttoned cardigan, closed cardigan, short sleeved cardigan:1.25), (long cardigan, cardigan below the waist:1.2), brown cardigan, maroon cardigan, burgundy cardigan, red cardigan, sky blue cardigan, blazer, navy blazer, school uniform, sailor collar, green skirt, pleated skirt, pink dress, magenta dress, burgundy dress, red dress, dark purple dress, apron on the girl, cleavage, large breasts, (long hair, very long hair, twintails, hair past the shoulders:1.25), (large legible text, signboard text, price numbers, latin alphabet lettering, japanese text, logo:1.2), glass jars, arcade roof, supermarket interior, elevator, sliding doors, night, sunset, orange evening sky, paper lanterns, festival stalls, blue color cast over the whole image, monochrome blue tint, cool blue lighting on her face, dark underlit scene, desaturated washed out colors, frame, border, decorative frame, multiple views, split panel, watermark, signature, speech bubble, letterboxing, handcuffs, jewelry, dark skin, extra fingers, deformed hands, fused fingers
```

---

### cg_nino_mancha · Grieta

**Protagonista:** fuera de cuadro.

**Del keeper:** la mirada en la tarjeta, sin lágrimas; la tarjeta grande y de frente, con la última línea
escrita a medias.

**Retoque:** el sello de lacre que dibujó PixAI se borró y en su sitio se pintó una mancha seca de color miel
con la huella de un dedo pequeño. El PNG retocado ya mide 1920×1080.

**Lo que se acepta:** las antenas tocan el borde; dos estantes en vez de uno; el papel, más gastado que en el
Cap. 1.

Positivo:
```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style, wide horizontal composition, cinematic close framing, (medium close shot from above her ribbons down to her waist:1.25), (hair ribbons fully inside the frame with a clear margin above, her head placed slightly lower in the frame:1.2), camera at eye level, her body upright and vertical in the frame, horizon line roughly horizontal, she stands off center toward the right half of the frame, (she faces the viewer, her front fully visible:1.15), (her head tilted down toward the card, her face clearly visible, both eyes visible below her bangs:1.2), 1girl, solo, only one person in the entire image, only one face in the image, nakano nino, short reddish pink hair, darker rose pink hair, shoulder length hair, large black and green ribbons tied on both sides of her head, twin ribbons, prominent hair ribbons, blue eyes, (quiet subdued expression, calm wistful look, closed mouth:1.2), relaxed level eyebrows, (eyes lowered, looking down at the card in her hands:1.25), (holding one old handwritten recipe card with both hands at chest height, the written side of the card facing the viewer:1.3), (worn pale yellow lined paper, creased corners, soft wrinkles:1.2), (lines of small rounded handwriting in faded reddish brown ink, writing too faded and small to read:1.15), (one single dark brown dried stain covering the last line near the bottom of the card, a small round fingerprint in the middle of the stain:1.3), her fingers holding only the side edges of the card, white blouse with a rounded peter pan collar, long sleeves, small lilac ribbon bow at the collar matching the dress, sleeveless lilac pinafore dress, light purple jumper dress, soft lavender colour, short cropped knitted cardigan in deep plum purple, aubergine purple knit, purple toned dark cardigan, (open cardigan worn unbuttoned, lilac dress bodice clearly visible between the open sides:1.25), long cardigan sleeves reaching the wrists, small lilac buttons, outdoors, in front of a tiny imported food shop, (slanted wooden ladder shelf filled with glass jars of golden honey, red preserves and colorful tins on the left side of the frame:1.15), dark brown wooden shop interior with more jars on the shelves behind her, teal and cream striped awning at the top edge of the frame, jar labels too small to read, background softly out of focus, sharp focus on the girl and the card, only two or three recognizable background elements, (warm golden sunlight falling on her face and on the card:1.2), soft warm shade behind her, warm rim light along her hair and shoulders separating her from the dark shop interior, quiet intimate moment, warm saturated colors, the pale yellow card clearly lighter than the lilac dress, strong horizontal highlight bands in her hair, soft shading, clean lineart, natural hands with five fingers, anime background art
```

Negativo:
```
(looking at viewer, eye contact, looking away to the side:1.25), (smile, grin, open mouth, laughing:1.2), (crying, tears, teary eyes, sobbing:1.2), angry, shouting, surprised, shocked, closed eyes, sweat drops, comic effects, (blood, red stain, blood stain, dripping liquid, wet paint:1.3), (many stains, several stains, stains on her clothes, dirty hands, dirty face:1.2), (heart shape, star shape, drawing on the card, printed picture, photograph, playing card, greeting card:1.2), (blank paper, empty card, back of the card facing the viewer:1.2), (two cards, two sheets of paper, stack of papers, notebook, book, envelope, clipboard, smartphone, pen:1.2), (large legible text, latin alphabet lettering, english text, signboard text, numbers, logo:1.2), (card covering her face, card covering her mouth:1.2), fingers covering the stain, bags in her hands, handbag, shoulder bag, jar in her hands, (full body:1.2), (legs, knees, shoes, feet:1.15), (distant shot, wide shot, small figure:1.2), (extreme close-up, face only:1.15), (ribbon cut off by the top edge, card cut off by the frame edge, hands cut off by the frame edge:1.2), (from behind, back view, back to the viewer, over the shoulder view:1.25), strict side profile view of the face, face hidden by her bangs, dutch angle, tilted camera, rotated composition, diagonal horizon, low angle, bird's eye view, top down view, (buttoned cardigan, closed cardigan, short sleeved cardigan:1.25), (long cardigan, cardigan below the waist:1.2), brown cardigan, maroon cardigan, burgundy cardigan, red cardigan, sky blue cardigan, blazer, navy blazer, school uniform, sailor collar, pink dress, magenta dress, burgundy dress, red dress, dark purple dress, apron, cleavage, large breasts, (long hair, very long hair, twintails, hair past the shoulders:1.25), (2girls, multiple girls, duplicate character, twins, child, little girl:1.25), shopkeeper, customers, crowd, passersby, (male hand, male arm, hand in the foreground, extra hands, extra arms:1.25), male face, boy's face, second face, full male figure, elevator, sliding doors, reflections on glass, reflection of a girl, night, sunset, orange evening sky, paper lanterns, blue color cast over the whole image, monochrome blue tint, cool blue lighting on her face, dark underlit scene, desaturated washed out colors, frame, border, decorative frame, multiple views, split panel, watermark, signature, speech bubble, letterboxing, handcuffs, jewelry, dark skin, extra fingers, deformed hands, fused fingers
```

---

### cg_nino_toldo · Decisión

**Protagonista:** fuera de cuadro. **Sin bolsas a sus pies:** en el texto las lleva él.

**Del keeper:** sujeta la tarjeta con las dos manos, del revés; labios apretados y mirada directa; la torera
más abierta de la tanda; el toldo, el estante y la carnicería se reconocen.

**Lo que se acepta:** sale centrada; más seria que con rabia.

Positivo:
```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style, wide horizontal composition, cinematic close framing, (cowboy shot:1.3), medium shot from her head down to her upper thighs, her figure filling most of the frame height, (hair ribbons fully inside the frame with a clear margin above, her head placed slightly lower in the frame:1.2), camera at eye level, her body upright and vertical in the frame, horizon line roughly horizontal, (she stands off center toward the left half of the frame:1.2), (she faces the viewer, her front fully visible, her face clearly visible:1.2), 1girl, solo, only one person in the entire image, only one face in the image, nakano nino, short reddish pink hair, darker rose pink hair, shoulder length hair, large black and green ribbons tied on both sides of her head, twin ribbons, prominent hair ribbons, blue eyes, (tense vulnerable expression, lips pressed tightly together, slightly furrowed eyebrows, holding back her feelings:1.25), (looking straight at the viewer, waiting for an answer:1.2), standing still, stiff shoulders, (pressing an old recipe card against her chest with both hands, both hands resting flat over the card:1.3), (one small worn pale yellow paper card with creased corners, the plain weathered back side of the card facing the viewer:1.2), elbows close to her body, white blouse with a rounded peter pan collar, long sleeves, small lilac ribbon bow at the collar matching the dress, sleeveless lilac pinafore dress, light purple jumper dress, soft lavender colour, dress waistband visible, flared knee length skirt, short cropped knitted cardigan in deep plum purple, aubergine purple knit, purple toned dark cardigan, (open cardigan worn unbuttoned, lilac dress bodice clearly visible between the open sides:1.25), (cropped cardigan ending above the waist, long cardigan sleeves reaching the wrists:1.2), small lilac buttons, outdoors, (standing in the shade under a teal and cream striped awning, the awning crossing the top of the frame above her:1.25), slanted wooden ladder shelf filled with glass jars of golden honey, red preserves and colorful tins at the left edge of the frame, (open sunny shopping street stretching into the distance on the right side of the frame:1.2), red and white striped awning, old two story shop buildings with cream plaster and light wood facades, trees with fresh green spring leaves, pale warm beige paving stones, background softly out of focus, sharp focus on the girl, only two or three recognizable background elements, bright golden sunlight on the street behind her, (soft warm shade under the awning, warm golden light reflected onto her face:1.15), her face clearly lit, strong warm rim light along her hair and shoulders, quiet tense moment, warm saturated colors, the lilac dress clearly readable in the shade, strong horizontal highlight bands in her hair, soft shading, clean lineart, natural hands with five fingers, anime background art
```

Negativo:
```
(smile, grin, open mouth, laughing:1.25), (crying, tears, teary eyes, sobbing:1.25), shouting, screaming, furious, surprised, shocked, scared, closed eyes, sweat drops, comic effects, (looking away, looking down, eyes closed:1.2), (handwriting on the card, writing facing the viewer, text on the card, wax seal, stamp, stain on the card, picture on the card:1.2), (two cards, two sheets of paper, stack of papers, large sheet of paper, scroll, notebook, book, envelope, letter, clipboard, smartphone, pen:1.2), heart shape, (card covering her face, card held up in front of her face:1.2), (bags in her hands, bag on her arm, shopping bags, handbag, shoulder bag, backpack, jar in her hands:1.2), (full body:1.2), (feet, shoes, socks:1.15), (distant shot, wide shot, small figure, tiny figure:1.2), (close-up, portrait, face focus, bust shot:1.15), (ribbon cut off by the top edge:1.2), (from behind, back view, back to the viewer, looking back over her shoulder:1.25), strict side profile view of the face, dutch angle, tilted camera, rotated composition, diagonal horizon, low angle, worm's eye view, bird's eye view, top down view, (buttoned cardigan, closed cardigan, short sleeved cardigan, purple sweater under the dress:1.25), (long cardigan, cardigan below the waist:1.2), brown cardigan, maroon cardigan, burgundy cardigan, red cardigan, sky blue cardigan, blazer, navy blazer, school uniform, sailor collar, green skirt, pleated skirt, pink dress, magenta dress, burgundy dress, red dress, dark purple dress, apron, cleavage, large breasts, (long hair, very long hair, twintails, hair past the shoulders:1.25), (large legible text, signboard text, latin alphabet lettering, japanese text, logo:1.2), (2girls, multiple girls, duplicate character, twins:1.25), shopkeeper, customers, crowd, passersby, (male hand, male arm, hand in the foreground, extra hands, extra arms:1.25), male face, boy's face, second face, full male figure, elevator, sliding doors, reflections on glass, reflection of a girl, night, sunset, orange evening sky, paper lanterns, rain, umbrella, (silhouette, face in shadow, dark underlit scene:1.2), blue color cast over the whole image, monochrome blue tint, cool blue lighting on her face, desaturated washed out colors, frame, border, decorative frame, multiple views, split panel, watermark, signature, speech bubble, letterboxing, handcuffs, jewelry, dark skin, extra fingers, deformed hands, fused fingers
```

---

### cg_nino_cuello · momento cálido

**Solo en la cálida.** Dos de pie, de lado, en la entrada de su edificio, con sol naranja sobre el hormigón y
los escalones de `bg_entrada_edificio`.

**Protagonista:** el pecho y el hombro por el borde izquierdo, con la camisa azul marino de manga corta sobre
la camiseta blanca. Sin barbilla ni pelo.

**Del keeper:** le sujeta la camisa con las dos manos, justo debajo del cuello; sonrojo hasta la nariz, ojos
bajos y boca entreabierta.

**Retoque:** se borró la barbilla de él y se recortó el original a x 0-1160, y 0-652 para acercarla. El PNG
retocado ya mide 1920×1080.

**El texto se adaptó a la imagen:** «Apartó la cara, totalmente roja.» → «Bajó la mirada, totalmente roja.»

**Tandas:** la 1.ª, en POV con picado, se descartó entera; en la 2.ª, de lado, las manos fueron a la barbilla
de ella; la 3.ª es la de abajo.

**Lo que se acepta:** los brazos estirados; las antenas tocan el borde.

Positivo (el de la tercera tanda):
```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style, wide horizontal composition, cinematic close framing, (medium shot of her standing, from above her ribbons down to her waist:1.25), (hair ribbons fully inside the frame with a clear margin above, her head placed slightly lower in the frame:1.2), camera at her eye level, her body upright and vertical in the frame, horizon line roughly horizontal, she stands near the center of the frame, (three quarter view of her, her body turned toward the left edge of the frame:1.2), (both her arms reaching out toward the left edge of the frame, both her hands resting on the shirt collar of someone standing at the left edge, her fingers holding the navy blue fabric of his collar:1.4), (her hands overlapping his shirt, her arms bridging the space between them:1.25), adjusting another's clothes, (in the left foreground a male shoulder and upper chest, open navy blue short sleeved shirt with a navy blue collar over a plain white t-shirt, cropped just above the collar by the top frame edge, the rest of him cut off by the left frame edge, slightly out of focus:1.3), (her face clearly visible in three quarter view:1.2), 1girl, solo, only one girl in the image, only one face in the image, nakano nino, short reddish pink hair, darker rose pink hair, shoulder length hair, large black and green ribbons tied on both sides of her head, twin ribbons, prominent hair ribbons, beautiful detailed blue eyes, (eyes lowered and glancing away to the side, too shy to look at him:1.25), (deep red blush across her cheeks and nose, blushing up to her ears:1.3), (flustered tender expression, small shy mouth, lips slightly parted as if the words just slipped out:1.2), soft vulnerable eyebrows, white blouse with a rounded peter pan collar, small lilac ribbon bow at the collar matching the dress, sleeveless lilac pinafore dress, light purple jumper dress, soft lavender colour, dress waistband visible, short cropped knitted cardigan in deep plum purple, aubergine purple knit, purple toned dark cardigan, (open cardigan worn unbuttoned, lilac dress bodice clearly visible between the open sides:1.2), (cropped cardigan ending above the waist, long cardigan sleeves reaching the wrists:1.2), small lilac buttons, entrance of a quiet apartment building at sunset, smooth pale concrete panel wall behind her glowing orange, a few dark teal steps and a metal handrail softly out of focus on the right side, background strongly out of focus, sharp focus on her face and hands, only two or three recognizable background elements, (warm golden orange sunset light pouring in from the street onto her face and hair:1.3), glowing rim light along her hair, ribbons and shoulders, long soft violet shadows on the concrete wall, soft light bloom, warm light reflected in her eyes, romantic atmosphere, quiet intimate moment, warm saturated colors, strong horizontal highlight bands in her hair, soft shading, clean lineart, natural hands with five fingers, anime background art
```

Negativo (el de la tercera tanda):
```
(hands near her own face, hands under her chin, hands on her own cheeks, fists under her chin, hands clasped together, hands on her own chest, hands on her own collar, holding her own ribbon, arms folded:1.4), (empty space between them, standing apart:1.2), (pov, first person view, high angle, from above, kneeling, sitting, crouching:1.25), (undressing, holding a blanket, hands at waist height:1.2), (looking at viewer, eye contact, looking up:1.25), (male face, boy's face, second face, male eyes, male head, male hair, dark hair at the frame edge, male chin, male jaw, ear, cheek at the frame edge:1.35), (full male figure, man in sharp focus, man in the center of the frame, male back:1.25), (male hand, male forearm reaching, third hand, extra hands, extra arms:1.25), (choking, strangling, hands on his face, pushing, punching:1.2), (white shirt collar on the man, dress shirt, necktie, bow tie, scarf, suit, blazer lapel, jacket, long sleeve on the male arm, hood:1.25), (kiss, kissing, hug, closed eyes:1.2), (angry, furious, shouting, scowl, crying, tears, sad, scared:1.2), (broad smile, grin, laughing, teeth:1.2), blank expression, bored, sweat drops, steam, floating hearts, heart symbols, sparkles, comic effects, holding a card, holding paper, holding bags, (full body:1.2), (legs, knees, shoes, feet:1.15), (distant shot, wide shot, small figure:1.2), (extreme close-up, face only:1.15), (ribbon cut off by the top edge:1.25), (from behind, back view, back to the viewer, strict side profile view of the face:1.25), face hidden by her bangs, dutch angle, tilted camera, rotated composition, diagonal horizon, low angle, worm's eye view, bird's eye view, top down view, (buttoned cardigan, closed cardigan, short sleeved cardigan, purple sweater under the dress:1.25), long cardigan, brown cardigan, maroon cardigan, burgundy cardigan, red cardigan, sky blue cardigan, navy cardigan, blazer, navy blazer, school uniform, sailor collar, pink dress, magenta dress, burgundy dress, red dress, dark purple dress, apron, cleavage, large breasts, (long hair, very long hair, twintails, hair past the shoulders:1.25), (2girls, multiple girls, duplicate character, twins:1.25), crowd, passersby, elevator, elevator doors, sliding doors, door, doorway, numbers on the wall, (large legible text, signboard text, latin alphabet lettering, japanese text, logo:1.2), shop awning, glass jars, daytime blue sky, midday light, night, (dark underlit scene, face in shadow, silhouette:1.2), (cool blue lighting on her face, blue color cast over the whole image, monochrome blue tint:1.2), desaturated washed out colors, frame, border, decorative frame, multiple views, split panel, watermark, signature, speech bubble, letterboxing, handcuffs, jewelry, dark skin, extra fingers, deformed hands, fused fingers, blurry face
```

---

### CG de la cita de Itsuki y fondo de la calle de puestos (A10, 27/12/2026)

**Configuración:** la de los CG de A06 a A09.
- Tsubaki.2 Pro (7.800), con campo negativo.
- LoRA de personaje `中野五月 サンプル(アニメ)Tsubaki.2バージョン` a 0.8 + LoRA de serie a 0.3.
- 1280×720, tandas de 4, y después `escalar_cgs.py`.
- Pesos `(token:1.2)` entre 1.15 y 1.45.

**Fondo:** sin LoRA de personaje, con la de serie a 0.3. Se hizo antes que los CG.

| Imagen | Tandas | Keeper | Semilla | Retoque |
|---|---|---|---|---|
| `bg_calle_puestos` | 1 | Render 1 | 2093973998564219231 | Ninguno; la noche lleva una capa de farolillos encendidos, con las costillas del papel |
| `cg_itsuki_libreta` | 1 | Render 4 | 2093975613241150187 | Manos, por Adrian |
| `cg_itsuki_puestos` | 1 | Render 3 | 2094094384526369602 | Manos, por Adrian. Se dibujó el arranque del hombro de él, porque el brazo parecía una pierna |
| `cg_itsuki_tachado` | 2 | Tanda 1, render 3 | 2094096561236617550 | Mesa, libreta y manos subidas; líneas de la página pintadas; ahoge completado. Manos, por Adrian |
| `cg_itsuki_taburete` | 1 | Render 1 | 2094100377105346472 | Boca neutra y pincho con trozos. Manos, por Adrian |
| `cg_itsuki_pincho` | 2 | Tanda 2, render 3 | 2094103888562446319 | Farolillos a la derecha, ahoge completado, mancha del codo borrada y lienzo ampliado. Ya mide 1920×1080 |

**Lecciones nuevas de A10 (valen para los CG de los beats y del cumpleaños):**
- **Un brazo que entra por el borde necesita el arranque del hombro**, o parece una pierna (CG 2).
- **La ropa se describe entera aunque la vaya a tapar una mesa.** Sin la falda en el prompt, los cuatro
  renders del CG 5 salieron con falda crema, y dos con la blusa de manga corta.
- **Sentada a la mesa y de frente, lo que hay sobre la mesa cae bajo la caja de texto** (4 de 4 en el CG 3).
  Pedir la cámara más alta no lo arregla: la tumba sobre la mesa (4 de 4). Sale mejor subir la mesa, el objeto
  y las manos en el retoque, y completar el fondo por arriba.
- **Comprobar cada CG con la caja real** (`ui/caja.png` en x 290, y 804): decidió el keeper del CG 5.
- **`earnest expectant expression` da sonrisa** en 4 de 4, con `smile` a 1.25 en el negativo. La mirada sale bien:
  se retoca la boca.
- **La libreta se abre siempre como un libro**, aunque se pida la espiral arriba.
- **Un brazo que cuelga, cortado por arriba, parece una pierna con pantalón corto.** Tiene que verse el arranque
  del hombro.
- **Para que del protagonista salga solo el brazo:** `only a male arm, ... the rest of him outside the frame beyond
  the right edge` a 1.4, sin nombrar su camiseta, y `male neck, male chest` en el negativo. 4 de 4 sin barbilla.
- **La receta de los dos brazos de ella hacia él** (A09) funciona también con él a la derecha.
- **El ahoge sale cortado por arriba en más de la mitad**, aunque se pida margen a 1.25. Se elige el entero o se
  completa en el retoque.
- **Un fondo con sol en el suelo no se vuelve noche con un Transform.** Hace falta encender algo: una capa PNG
  encima del mismo fondo.

**Bloque de continuidad** (sale del fondo): `narrow lane of small wooden food stalls, warm honey brown wooden walls
and counters, mustard yellow and cream striped awning, deep red awning, indigo blue awning, a straight row of
identical tall bright red paper lanterns with black caps hanging at the same height, warm beige stone paving, thin
white steam`.

**Continuidad de objetos:** la libreta es pequeña, de tapa roja lisa y sin espiral, y se abre como un libro. El icono
del minijuego (espiral arriba) se queda como está. El lápiz es amarillo. La bandeja de los pinchos es negra.

---

### bg_calle_puestos · la calle desde el centro

**Contenido:** puesto de bolitas de pulpo a la izquierda, vaporeras de bambú a la derecha, farolillos rojos en fila a
los dos lados y dos mesas altas al fondo. `bg_calle_puestos_noche` es el mismo fondo con un Transform y la capa
`calle_puestos_farolillos.webp`; la capa lleva las
costillas del papel. También es el fondo de la polaroid de Itsuki en el corcho y de su minijuego.

**Del keeper:** el único de frente y centrado, con los farolillos a la misma altura («Todos a la misma altura»). Rojos,
por «la cara tan roja como los farolillos».

**Lo que se acepta:** farolillos alargados; la pared del puesto de la izquierda, cerrada; dos taburetes a la vista,
que el sprite casi tapa; algo de sol en el suelo en la versión de noche.

**Descartados:** el 4 (suplente), con la calle hacia la izquierda; el 3, cerrado por una pared; el 2, en diagonal.

Positivo:
```
masterpiece, best quality, absurdres, scenery, outdoors, (no humans, empty food stall street, unoccupied, scenery only:1.2), camera at eye level, horizon line roughly horizontal, (frontal view straight down the middle of a narrow street of japanese food stalls:1.25), medium distance view, narrow pedestrian lane leading into the distance through the middle of the frame, (open empty space in the center of the frame:1.25), warm grey stone paving, (rows of small wooden street food stalls standing side by side on both sides of the lane:1.25), dark brown wooden stall frames and wooden counters, (a food stall in the left foreground with a mustard yellow and cream striped awning, an iron griddle full of round golden octopus balls on its counter:1.2), (thin white steam rising from the griddles:1.2), (a food stall on the right side with an indigo blue cloth awning, bamboo steamers stacked on its counter:1.15), more stalls with cream, orange and deep red cloth awnings further down the lane, (one straight row of identical round bright red paper lanterns hanging under the awnings along each side of the lane, all at the same height, evenly spaced:1.3), plain red paper lanterns in daylight, small blank cream paper price cards on the counters, plain blank wooden signboards above the stalls, (two tall small round wooden tables with a few wooden stools at the right side of the lane in the middle distance:1.15), old wooden buildings behind the stalls, a narrow strip of pale golden sky above the lane, (warm late afternoon sunlight, low golden sun:1.2), long soft shadows on the paving, warm golden light on the awnings and counters, bright colors, warm saturated colors, soft shading, clean lineart, detailed background, go-toubun no hanayome style, anime background art, wide shot
```

Negativo:
```
(1girl, 1boy, people, person, crowd, vendor, shopkeeper, cook, customers, pedestrians, character, human figure, silhouette, mannequin:1.3), girl, boy, child, face, animal, cat, (large legible text, signboard text, latin alphabet lettering, japanese text, kanji text, hiragana text, text on the lanterns, text on the curtains, vertical banner text, nobori flags, price numbers, logo:1.3), (stall in the center of the frame, table in the center of the frame, stools in the center of the frame, sign in the center of the street:1.25), (diagonal view of the street, side view of a single stall, close-up of food:1.2), (glowing lanterns, lit lanterns, lamps turned on, light bulbs, string lights, neon lights:1.2), (white lanterns, yellow lanterns, lanterns at different heights, crooked row of lanterns, lanterns in the center of the frame, giant lantern:1.2), (night, night market, dark sky, starry sky, dusk, blue hour, red sky, fireworks:1.25), midday light, bright blue sky, (arcade roof, covered arcade, glass ceiling, indoors, shopping mall, restaurant interior:1.25), entrance arch, archway, gate, torii, shrine, temple, elevator, elevator doors, sliding glass doors, (greengrocer, crates of vegetables, fruit stand, shelves of glass jars, teal awning, green awning:1.2), car, truck, food truck, motorcycle, bicycle, traffic light, road markings, tall modern buildings, skyscrapers, tangled power lines, hanging meat, whole fish, thick smoke covering the street, fire, flames, amusement park, ferris wheel, beach, rain, wet pavement, overcast sky, dark clouds, snow, autumn leaves, cherry blossoms, pink trees, dutch angle, tilted camera, rotated composition, diagonal horizon, fisheye, bird's eye view, top down view, aerial view, low angle, worm's eye view, frame, border, decorative frame, multiple views, split panel, letterboxing, blue color cast over the whole image, monochrome blue tint, desaturated washed out colors, blurry, watermark, text, signature
```

---

### cg_itsuki_libreta · Llegada

**Protagonista:** fuera de cuadro; la cámara es él.

**Del keeper:** el cartel en blanco encima, los farolillos en fila hacia el fondo, el ahoge entero, y la libreta y el
lápiz bien legibles.

**Lo que se acepta:** la mirada va un poco por encima de la página; el cartel sale muy amarillo.

Positivo:
```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style, wide horizontal composition, cinematic close framing, (cowboy shot:1.3), medium shot from her head down to her knees, her figure filling most of the frame height, (clear margin above her hair, her head placed slightly lower in the frame:1.25), camera at eye level, her body upright and vertical in the frame, horizon line roughly horizontal, (she stands off center toward the right half of the frame:1.2), (she faces the viewer, her front fully visible, her face clearly visible:1.2), her body turned very slightly to one side, 1girl, solo, only one person in the entire image, only one face in the image, nakano itsuki, very long bright red hair, deep crimson red hair, vivid red hair reaching past her waist, long flowing hair falling behind her back, (golden yellow star hair clips on both sides of her bangs:1.2), blue eyes, (very serious focused expression, studious concentrated look, closed mouth, level eyebrows:1.2), (eyes lowered, reading the small notebook in her hand, both eyes visible below her bangs:1.25), formal composed posture, standing straight, (holding a small open pocket notebook in one hand at chest height, the plain red back cover of the notebook facing the viewer, black spiral binding along its top edge:1.3), (a yellow wooden pencil held in her other hand, the pencil tip pointing at the notebook page:1.25), elbows close to her body, both hands fully inside the frame, cream blouse with long puffed sleeves, high ruffled collar, (long coral red flared maxi skirt with a small cherry print, small red cherries printed across the skirt:1.2), high waisted skirt, wide dark red sash belt tied in a bow at the front of her waist, outdoors, (standing at the entrance of a narrow lane of small wooden food stalls, a wide plain blank wooden signboard hanging across the top of the frame above her:1.2), warm honey brown wooden walls and counters, mustard yellow and cream striped awning, deep red awning, indigo blue awning, (a straight row of identical tall bright red paper lanterns with black caps hanging at the same height on the left side of the frame:1.2), plain red paper lanterns in daylight, warm beige stone paving, thin white steam rising from the stalls behind her, background softly out of focus, sharp focus on the girl, only two or three recognizable background elements, warm late afternoon sunlight from the front, (saturated golden sunlight on her face and clothes:1.15), warm golden key light, warm rim light along her hair and shoulders, warm saturated colors, strong horizontal highlight bands in her hair, soft shading, clean lineart, natural hands with five fingers, anime background art
```

Negativo:
```
(looking at viewer, eye contact, looking away to the side:1.2), (smile, grin, open mouth, laughing:1.25), crying, tears, sad, angry, shouting, surprised, closed eyes, sweat drops, comic effects, (writing facing the viewer, handwriting, text on the notebook, title on the cover, picture on the cover:1.25), (large notebook, big book, textbook, clipboard, tablet, smartphone, loose sheets of paper, scroll, menu, two notebooks:1.25), (notebook covering her face:1.2), (two pencils, pen, brush, chopsticks, skewer, food in her hands, eating:1.2), (bag, handbag, shoulder bag, backpack:1.2), (cropped head, hair cut off by the top edge, hand cut off by the frame edge:1.25), (full body, feet, shoes:1.15), (distant shot, wide shot, small figure, tiny figure:1.2), (close-up, portrait, face focus, bust shot:1.2), (from behind, back view, back to the viewer, looking back over her shoulder:1.25), strict side profile view of the face, centered symmetrical composition, dutch angle, tilted camera, rotated composition, diagonal horizon, low angle, worm's eye view, bird's eye view, top down view, (silver hair clips, missing hair clip, hair ribbons, two ahoge, multiple antenna hairs:1.2), short hair, twintails, ponytail, braid, (pink skirt, magenta skirt, purple skirt, green skirt, pleated skirt, short skirt, miniskirt, knee length skirt:1.25), strawberry print, apple print, floral print, polka dots, large print, plain skirt, school uniform, red vest, sweater vest, blazer, cardigan, sailor collar, short sleeves, kimono, yukata, apron, cleavage, large breasts, (2girls, 3girls, multiple girls, duplicate character, twins:1.25), vendor, shopkeeper, customers, crowd, passersby, (male hand, male arm, hand in the foreground, extra hands, extra arms:1.2), male face, boy's face, second face, full male figure, (large legible text, signboard text, text on the lanterns, latin alphabet lettering, japanese text, kanji text, hiragana text, price numbers, logo:1.3), (glowing lanterns, lit lanterns, night, night market, dusk, dark sky, neon lights:1.2), bright blue sky, torii, shrine, temple, elevator, sliding glass doors, glass jars, crates of vegetables, thick smoke, fire, blue color cast over the whole image, monochrome blue tint, cool blue lighting on her face, dark underlit scene, desaturated washed out colors, frame, border, decorative frame, multiple views, split panel, watermark, signature, speech bubble, letterboxing, handcuffs, jewelry, dark skin, extra fingers, deformed hands, fused fingers
```

---

### cg_itsuki_puestos · la cita

**Protagonista:** el brazo por el borde izquierdo, con manga corta azul marino.

**Del keeper:** el carrillo lleno y la cara seria a la vez, el ahoge entero y la bandeja en el centro, lejos de la caja.
**No sonríe a propósito:** la primera sonrisa completa es la del pastelito con forma de pez.

**Lo que se acepta:** el ahoge roza el borde de arriba; el cuello de volante, más abierto que en el sprite; la bandeja
parece un cuenco.

**Retoque:** se dibujó el arranque del hombro de él, porque el brazo parecía una pierna.

**El texto se adaptó a la imagen:** «Sopló la segunda y se la comió despacio, con los ojos cerrados.» → «… despacio,
muy concentrada.»

Positivo:
```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style, wide horizontal composition, cinematic close framing, (cowboy shot:1.3), medium shot from her head down to her upper thighs, her figure filling most of the frame height, (clear margin above her hair, her head placed slightly lower in the frame:1.25), camera at eye level, her body upright and vertical in the frame, horizon line roughly horizontal, she stands slightly right of the center of the frame, (her body turned three quarters toward the left side of the frame:1.15), (her face in three quarter view, her face clearly visible:1.2), 1girl, solo, only one girl in the image, only one face in the image, nakano itsuki, very long bright red hair, deep crimson red hair, vivid red hair reaching past her waist, long flowing hair falling behind her back, (golden yellow star hair clips on both sides of her bangs:1.2), blue eyes, (both cheeks round and full of food, stuffed cheeks, chewing with her mouth closed:1.35), (small closed mouth, serious dignified expression:1.2), (wide open shining blue eyes, delighted bright gaze, relaxed level eyebrows:1.2), light blush on her cheeks, looking toward the left edge of the frame, standing upright, (holding a small boat shaped wooden tray of round octopus balls in one hand at chest height, takoyaki covered in glossy brown sauce and green seaweed powder:1.3), (a thin wooden toothpick held upright in her other hand near her shoulder:1.25), both hands fully inside the frame, cream blouse with long puffed sleeves, high ruffled collar, (long coral red flared maxi skirt with a small cherry print, small red cherries printed across the skirt:1.2), high waisted skirt, wide dark red sash belt tied in a bow at the front of her waist, (on the far left edge of the frame a blurred male arm, short sleeved navy blue shirt sleeve on his upper arm, bare forearm hanging down, the rest of him cut off by the left frame edge, out of focus:1.25), sharp focus on the girl, outdoors, (standing next to a small wooden street food stall on the right side of the frame, an iron griddle full of round golden octopus balls on its counter behind her:1.2), (thin white steam rising from the griddle:1.2), mustard yellow and cream striped awning crossing the top right of the frame, warm honey brown wooden walls and counters, (narrow lane of wooden food stalls stretching into the distance on the left side of the frame:1.15), deep red awning, indigo blue awning, a straight row of identical tall bright red paper lanterns with black caps hanging at the same height, plain red paper lanterns in daylight, warm beige stone paving, background softly out of focus, only two or three recognizable background elements, warm late afternoon sunlight from the front, (saturated golden sunlight on her face and clothes:1.15), warm golden key light, warm rim light along her hair and shoulders, warm saturated colors, strong horizontal highlight bands in her hair, soft shading, clean lineart, natural hands with five fingers, anime background art
```

Negativo:
```
(broad smile, grin, open mouth, laughing, teeth, tongue:1.3), (food sticking out of her mouth, food held between her lips, toothpick in her mouth:1.25), (angry pout, annoyed, frowning, scowl:1.25), crying, tears, sad, surprised, scared, closed eyes, sweat drops, sparkles, comic effects, (live octopus, tentacles, squid:1.25), (large plate, bowl, big box, two trays, chopsticks, fork, skewer of meat:1.2), ice cream, candy, (notebook, book, pencil, smartphone, bag, handbag:1.2), (male face, boy's face, second face, male eyes, ear, cheek at the frame edge, male chin, male hair, dark hair at the frame edge, male head:1.3), (full male figure, male torso, man standing in the center, man in sharp focus:1.2), (long dark sleeve on the male arm, wristwatch, bracelet:1.2), (2girls, 3girls, multiple girls, duplicate character, twins:1.25), vendor, shopkeeper, customers, crowd, passersby, (third arm on the girl, extra arms, extra hands:1.2), (tray covering her face, hand covering her mouth:1.2), (cropped head, hair cut off by the top edge, hand cut off by the frame edge:1.25), (full body, feet, shoes:1.2), (distant shot, wide shot, small figure, tiny figure:1.2), (close-up, portrait, face focus, bust shot:1.15), (from behind, back view, back to the viewer, looking back over her shoulder:1.25), strict side profile view of the face, dutch angle, tilted camera, rotated composition, diagonal horizon, low angle, worm's eye view, bird's eye view, top down view, (silver hair clips, missing hair clip, hair ribbons, two ahoge, multiple antenna hairs:1.2), short hair, twintails, ponytail, braid, (pink skirt, magenta skirt, purple skirt, green skirt, pleated skirt, short skirt, miniskirt:1.25), strawberry print, floral print, polka dots, large print, plain skirt, school uniform, red vest, sweater vest, blazer, cardigan, sailor collar, short sleeves on the girl, kimono, yukata, apron, cleavage, large breasts, (large legible text, signboard text, text on the lanterns, latin alphabet lettering, japanese text, kanji text, hiragana text, price numbers, logo:1.3), (glowing lanterns, lit lanterns, night, night market, dusk, dark sky, neon lights:1.2), bright blue sky, thick smoke, fire, flames, elevator, sliding glass doors, blue color cast over the whole image, monochrome blue tint, cool blue lighting on her face, dark underlit scene, desaturated washed out colors, frame, border, decorative frame, multiple views, split panel, watermark, signature, speech bubble, letterboxing, handcuffs, jewelry, dark skin, extra fingers, deformed hands, fused fingers
```

---

### cg_itsuki_tachado · Grieta

**Protagonista:** fuera de cuadro.

**Cambio respecto al comentario del .rpy:** pedía solo la mano y la libreta; se hizo con ella, como las otras Grietas,
para que se vean las horquillas y el ahoge. La falda queda detrás de la mesa.

**Del keeper:** la mirada baja y la libreta de tapa roja. Vista desde enfrente, la última línea queda arriba, lejos de
la caja de texto.

**Retoque:** la mesa, la libreta y las manos se subieron 145 px (en 1280×720) y toda la imagen bajó 38 px para que cupiera
el ahoge, que se completó. Se pintaron las líneas de la página: todas tachadas menos una palabra corta, bajo la punta
del lápiz; ninguna se puede leer.

**Lo que se acepta:** las dos últimas líneas tachadas quedan bajo la caja; brazos algo cortos; encuadre simétrico.

**El texto se adaptó a la imagen:** «Todo menos una línea, al final.» → «Todo menos una línea.»

**Tandas:** la 2.ª, con la cámara más alta, se descartó entera (tumbada sobre la mesa). Los prompts son los de la 1.ª.

Positivo:
```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style, wide horizontal composition, cinematic close framing, (view from across a small wooden table, the table top filling the lower part of the frame:1.25), (a small open notebook lying flat on the table in the center foreground, large in the frame:1.35), (medium close shot of the girl seated behind the table, from above her hair down to her waist:1.25), (clear margin above her hair, her head placed slightly lower in the frame:1.25), her body upright, horizon line roughly horizontal, she sits slightly right of the center of the frame, (she faces the viewer, her head bowed toward the notebook, her face clearly visible, both eyes visible below her bangs:1.25), 1girl, solo, only one person in the entire image, only one face in the image, nakano itsuki, very long bright red hair, deep crimson red hair, vivid red hair reaching past her waist, long flowing hair falling behind her back, (golden yellow star hair clips on both sides of her bangs:1.2), blue eyes, (quiet hesitant expression, subdued wistful look, closed mouth, soft level eyebrows:1.25), (eyes lowered, looking down at the notebook page:1.3), (one hand holding a yellow wooden pencil above the page, the pencil tip hovering just over the paper:1.35), (her other hand resting flat on the table beside the notebook:1.2), (cream paper pages with several short rows of faint grey pencil scribbles, each row crossed out with one straight pencil line:1.2), writing too faint and small to read, (thin plain red cover edges visible around the pages:1.2), small pocket sized notebook, cream blouse with long puffed sleeves, high ruffled collar, wide dark red sash belt around her waist, outdoors, (seated at a tall round dark wooden table in a narrow lane of small wooden food stalls:1.15), warm honey brown wooden walls and counters behind her, deep red awning, indigo blue awning, a straight row of identical tall bright red paper lanterns with black caps hanging at the same height, plain red paper lanterns in daylight, background strongly out of focus, sharp focus on her face, her hand and the notebook, only two or three recognizable background elements, (low golden late afternoon sunlight falling on the notebook page and on her face:1.25), soft warm shade behind her, long soft pencil shadow on the paper, warm rim light along her hair and shoulders, quiet intimate moment, warm saturated colors, the cream page clearly the brightest area of the table, strong horizontal highlight bands in her hair, soft shading, clean lineart, natural hands with five fingers, anime background art
```

Negativo:
```
(looking at viewer, eye contact, looking away to the side, looking up:1.3), (smile, grin, open mouth, laughing:1.25), (crying, tears, teary eyes, sobbing:1.25), angry, scowl, shouting, surprised, shocked, bored, sleepy, closed eyes, sweat drops, comic effects, (holding the notebook up, notebook in her hands, notebook in front of her face, closed notebook, paper held in both hands:1.35), (large book, textbook, thick book, magazine, loose sheets of paper, letter, scroll, menu, clipboard, tablet, smartphone, two notebooks:1.25), (large legible text, latin alphabet lettering, english text, japanese text, kanji text, hiragana text, numbers on the page, signboard text, text on the lanterns, logo:1.3), (drawing on the page, printed picture, heart shape, star shape, stamp, red ink, blood:1.2), (two pencils, pen, brush, chopsticks, skewer in her hand, eraser, pencil in her mouth:1.2), (food, plate, bowl, cup, drink, tray covering the notebook:1.2), (chin resting on her hand, hand on her cheek, head resting on the table, arms folded, lying down:1.25), school desk, classroom, library, bookshelf, indoors, cafe interior, (hand covering the notebook, notebook cut off by the frame edge, notebook at the bottom edge of the frame:1.25), (cropped head, hair cut off by the top edge, hand cut off by the frame edge:1.25), (full body, legs, feet, shoes:1.2), standing, (distant shot, wide shot, small figure, tiny figure:1.2), (extreme close-up, face only:1.15), (from behind, back view, back to the viewer, over the shoulder view:1.3), strict side profile view of the face, face hidden by her bangs, dutch angle, tilted camera, rotated composition, diagonal horizon, low angle, worm's eye view, bird's eye view, top down view, (silver hair clips, missing hair clip, hair ribbons, two ahoge, multiple antenna hairs:1.2), short hair, twintails, ponytail, braid, school uniform, red vest, sweater vest, blazer, cardigan, sailor collar, short sleeves, kimono, yukata, apron, cleavage, large breasts, (2girls, 3girls, multiple girls, duplicate character, twins:1.25), vendor, shopkeeper, customers, crowd, passersby, (male hand, male arm, third hand, extra hands, extra arms:1.3), male face, boy's face, second face, full male figure, (glowing lanterns, lit lanterns, night, night market, dusk, dark sky, neon lights:1.2), bright blue sky, thick smoke, fire, blue color cast over the whole image, monochrome blue tint, cool blue lighting on her face, (dark underlit scene, face in shadow, silhouette:1.2), desaturated washed out colors, frame, border, decorative frame, multiple views, split panel, watermark, signature, speech bubble, letterboxing, handcuffs, jewelry, dark skin, extra fingers, deformed hands, fused fingers
```

---

### cg_itsuki_taburete · Decisión

**Protagonista:** fuera de cuadro; la cámara es él. **Ningún taburete vacío a su lado:** en el texto solo quedaba uno
libre.

**Del keeper:** ahoge entero, libreta cerrada con el lápiz, falda y cerezas a la vista, un solo pincho en la bandeja.

**Retoque:** la sonrisa se cambió por una boca neutra; al pincho se le separaron los trozos y se le añadió el palito por
la izquierda (parecía un cruasán).

**Lo que se acepta:** la cabeza ladeada; las manos tapan el lazo del fajín.

Positivo:
```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style, wide horizontal composition, cinematic close framing, (medium shot of her seated, from above her hair down to her knees:1.3), her figure filling most of the frame height, (clear margin above her hair, her head placed slightly lower in the frame:1.25), camera at her eye level, her body upright and vertical in the frame, horizon line roughly horizontal, (she sits off center toward the right half of the frame:1.2), (she faces the viewer, her front fully visible, her face clearly visible:1.2), her body turned very slightly to one side, 1girl, solo, only one person in the entire image, only one face in the image, nakano itsuki, very long bright red hair, deep crimson red hair, vivid red hair reaching past her waist, long flowing hair falling behind her back, (golden yellow star hair clips on both sides of her bangs:1.2), blue eyes, (earnest expectant expression, calm vulnerable look, closed mouth, soft level eyebrows:1.25), (looking straight at the viewer, waiting for an answer:1.25), (sitting upright on a tall wooden stool, straight back, knees together:1.25), formal composed posture, (holding a small closed pocket notebook with a plain red cover between both hands in front of her stomach:1.35), (a yellow wooden pencil resting against the notebook under her thumb:1.15), both hands fully inside the frame, cream blouse with long puffed sleeves, high ruffled collar, (long coral red flared maxi skirt with a small cherry print, small red cherries printed across the skirt, the skirt draped over her knees:1.25), high waisted skirt, wide dark red sash belt around her waist, outdoors, (a tall round dark wooden table beside her on the left side of the frame, its table top at the height of her elbows:1.25), (a small black rectangular tray on the table with one single grilled chicken skewer on it, glossy brown glaze:1.3), narrow lane of small wooden food stalls behind her, warm honey brown wooden walls and counters, deep red awning, indigo blue awning, (a straight row of identical tall bright red paper lanterns with black caps hanging at the same height:1.15), plain red paper lanterns in daylight, thin white steam, background softly out of focus, sharp focus on the girl, only two or three recognizable background elements, (low golden late afternoon sunlight from the side falling on her face and clothes:1.25), warm golden key light, long soft shadows, warm rim light along her hair and shoulders, quiet tense moment, warm saturated colors, strong horizontal highlight bands in her hair, soft shading, clean lineart, natural hands with five fingers, anime background art
```

Negativo:
```
(smile, grin, open mouth, laughing:1.25), (crying, tears, teary eyes, sobbing:1.25), angry, scowl, pout, shouting, surprised, scared, bored, sleepy, closed eyes, sweat drops, comic effects, (looking away, looking down, looking to the side:1.25), (open notebook, notebook pages visible, reading, writing:1.3), (large book, textbook, thick book, two notebooks, clipboard, tablet, smartphone, letter, loose paper, title on the cover, picture on the cover:1.25), (two pencils, pen, brush, chopsticks:1.2), (many skewers, two skewers, three skewers, full tray of food, large plate, bowl, takoyaki, noodles, cup, drink:1.3), (skewer in her hand, eating, food in her hands, food in her mouth:1.3), (empty stool, second stool, empty chair, chair with a backrest, bench, sofa:1.25), (table in front of her, table covering her skirt, sitting behind a table:1.25), (aquarium, fish tank, glass wall, window, cafe interior, indoors, pendant lamps:1.25), (cropped head, hair cut off by the top edge, hand cut off by the frame edge:1.25), (feet, shoes:1.1), (distant shot, wide shot, small figure, tiny figure:1.2), (close-up, portrait, face focus, bust shot:1.2), standing, kneeling, sitting on the floor, crossed legs, legs apart, bare legs, leaning on the table, lying on the table, chin resting on her hand, (from behind, back view, back to the viewer, looking back over her shoulder:1.25), strict side profile view of the face, centered symmetrical composition, dutch angle, tilted camera, rotated composition, diagonal horizon, high angle, low angle, worm's eye view, bird's eye view, top down view, (silver hair clips, missing hair clip, hair ribbons, two ahoge, multiple antenna hairs:1.2), short hair, twintails, ponytail, braid, (pink skirt, magenta skirt, purple skirt, green skirt, pleated skirt, short skirt, miniskirt, skirt above the knees:1.25), strawberry print, floral print, polka dots, large print, plain skirt, school uniform, red vest, sweater vest, blazer, cardigan, sailor collar, short sleeves, kimono, yukata, apron, cleavage, large breasts, (2girls, 3girls, multiple girls, duplicate character, twins:1.25), vendor, shopkeeper, customers, crowd, passersby, (male hand, male arm, hand in the foreground, extra hands, extra arms:1.25), male face, boy's face, second face, full male figure, (large legible text, signboard text, text on the lanterns, latin alphabet lettering, japanese text, kanji text, hiragana text, price numbers, logo:1.3), (glowing lanterns, lit lanterns, night, night market, dusk, dark sky, neon lights:1.2), bright blue sky, thick smoke, fire, blue color cast over the whole image, monochrome blue tint, cool blue lighting on her face, (dark underlit scene, face in shadow, silhouette:1.2), desaturated washed out colors, frame, border, decorative frame, multiple views, split panel, watermark, signature, speech bubble, letterboxing, handcuffs, jewelry, dark skin, extra fingers, deformed hands, fused fingers
```

---

### cg_itsuki_pincho · momento cálido

**Solo en la cálida.** De noche, con los farolillos encendidos a los dos lados. Distinto a propósito de `cg_miku_banco`:
él está a la derecha, ella tiene los ojos abiertos y va erguida, y lo que cuenta la escena son las manos.

**Protagonista:** solo el brazo, por el borde derecho. Es la muñeca **derecha**, la que no lleva reloj en ninguna rama.

**Del keeper:** su mano sobre la de él y la libreta debajo, por encima de la caja de texto; el pincho de tres trozos en
la otra mano; muy roja.

**Retoque:** se añadieron los farolillos de la derecha (solo había tela azul), se completó el ahoge, se borró una mancha
del codo de él y se amplió el lienzo por arriba y por la izquierda. El PNG retocado ya mide 1920×1080.

**El texto se adaptó a la imagen:** «Los taburetes estaban tan juntos que nuestros hombros se tocaban.» → «… que nuestras
rodillas se tocaban.» La mesa queda entre los dos.

**Tandas:** la 1.ª se descartó por la ropa (falda crema, mangas cortas) y porque asomaba la barbilla de él. La 2.ª es la
de abajo.

**Lo que se acepta:** el fondo de la derecha es una tela azul; la libreta queda en parte bajo la caja.

Positivo:
```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style, wide horizontal composition, cinematic close framing, (medium close shot of her seated at a small wooden table, from above her hair down to her hips:1.25), (clear margin above her hair, her head placed slightly lower in the frame:1.3), camera at her eye level, her body upright and vertical in the frame, horizon line roughly horizontal, she sits near the center of the frame, (the table top reaching the height of her chest, the table edge crossing the middle of the frame:1.35), (her front visible, her body turned slightly toward the right edge of the frame:1.15), (both her arms reaching toward the right side of the frame:1.25), (her hand resting on top of a larger male hand, her fingers covering the back of his hand, both hands lying on a small closed notebook with a plain red cover on the table:1.45), (her other hand raised at chest height, holding out one grilled chicken skewer with three separate pieces of glazed chicken on a thin wooden stick:1.3), (sitting side by side on two stools, her shoulder touching his upper arm:1.3), (on the right edge of the frame only a male arm, short navy blue shirt sleeve on his upper arm, bare forearm resting on the table, the rest of him outside the frame beyond the right edge, slightly out of focus:1.4), (her face clearly visible in three quarter view:1.2), 1girl, solo, only one girl in the image, only one face in the image, nakano itsuki, very long bright red hair, deep crimson red hair, vivid red hair reaching past her waist, long flowing hair falling behind her back, (golden yellow star hair clips on both sides of her bangs:1.2), blue eyes, (eyes open, glancing down and away toward the left side of the frame, too shy to look at him:1.3), (deep red blush across her cheeks and nose, blushing up to her ears:1.35), (flustered tender expression, small shy closed mouth, soft vulnerable eyebrows:1.2), (cream blouse with long puffed sleeves reaching her wrists, both forearms fully covered by cream fabric, ruffled cuffs at her wrists:1.4), high ruffled collar, (coral red skirt with a small cherry print, small red cherries printed across the coral red fabric:1.4), high waisted skirt, wide dark red sash belt around her waist, outdoors, (night scene, narrow lane of small wooden food stalls at night:1.25), (a straight row of glowing red paper lanterns with black caps, lit from inside with warm light, hanging at the same height behind them:1.3), dark brown wooden stall walls, deep red awning, indigo blue awning, dark indigo night sky, soft round lantern light bokeh, background strongly out of focus, sharp focus on her face and hands, only two or three recognizable background elements, (warm red and golden lantern light on her face, hair and clothes:1.3), her face clearly lit, glowing rim light along her hair and shoulders, soft light bloom, warm light reflected in her eyes, romantic atmosphere, quiet intimate moment, warm saturated colors, strong horizontal highlight bands in her hair, soft shading, clean lineart, natural hands with five fingers, anime background art
```

Negativo:
```
(short sleeves on the girl, puffy short sleeves, rolled up sleeves, elbow length sleeves, bare forearms on the girl:1.4), (white skirt, cream skirt, beige skirt, white dress, cream dress, one piece dress, plain skirt:1.4), (looking at viewer, eye contact, looking at him, looking up:1.3), (closed eyes, sleeping, head resting on his shoulder, leaning her head on him, lying on the table, leaning far forward:1.35), (male face, boy's face, second face, male eyes, male head, male neck, male hair, dark hair at the frame edge, male chin, male jaw, ear, cheek at the frame edge:1.4), (full male figure, male chest, white t-shirt, man in sharp focus, man in the center of the frame, male back:1.3), (his hand on her arm, his hand on top of her hand, man grabbing her:1.35), (hands near her own face, hand covering her mouth, hands on her own cheeks, hands clasped together, hands on her own chest, arms folded:1.35), (empty table, sitting apart, wide empty space between them:1.3), (open notebook, notebook pages visible, writing, large book, textbook, two notebooks, smartphone, letter:1.3), (table only at the bottom of the frame, hands cut off by the bottom edge, hands at the bottom of the frame:1.3), (many skewers, two skewers, meatball, single round piece of meat, fried chicken drumstick, eating, food in her mouth, skewer in his hand, plate, bowl, cup, drink, chopsticks:1.25), (broad smile, grin, open mouth, laughing, teeth:1.25), crying, tears, sad, angry, pout, scowl, scared, blank expression, bored, sweat drops, floating hearts, heart symbols, sparkles, comic effects, (kiss, kissing, hug:1.25), (third hand, extra hands, extra arms:1.3), (wristwatch, bracelet, ring, long sleeve on the male arm, necktie, jacket, hood:1.25), (cropped head, hair cut off by the top edge:1.3), (full body, knees, feet, shoes:1.2), (distant shot, wide shot, small figure:1.2), (extreme close-up, face only:1.15), (from behind, back view, back to the viewer, strict side profile view of the face:1.25), face hidden by her bangs, standing, dutch angle, tilted camera, rotated composition, diagonal horizon, high angle, low angle, worm's eye view, bird's eye view, top down view, (silver hair clips, missing hair clip, hair ribbons, two ahoge, multiple antenna hairs:1.2), short hair, twintails, ponytail, braid, (pink skirt, magenta skirt, purple skirt, green skirt, pleated skirt, miniskirt:1.2), school uniform, red vest, sweater vest, blazer, cardigan, sailor collar, kimono, yukata, apron, cleavage, large breasts, (2girls, 3girls, multiple girls, duplicate character, twins:1.25), vendor, shopkeeper, customers, crowd, passersby, (large legible text, signboard text, text on the lanterns, latin alphabet lettering, japanese text, kanji text, hiragana text, title on the cover, logo:1.3), (daytime, daylight, sunlight, blue sky, golden afternoon, unlit lanterns:1.3), fireworks, wooden bench, park, trees, indoors, cafe interior, thick smoke, fire, (dark underlit scene, face in shadow, silhouette:1.25), (blue color cast over the whole image, monochrome blue tint, cool blue lighting on her face:1.25), desaturated washed out colors, frame, border, decorative frame, multiple views, split panel, watermark, signature, speech bubble, letterboxing, handcuffs, jewelry, dark skin, extra fingers, deformed hands, fused fingers, blurry face
```

---

### cg_madre_foto · Rena con las cinco de niñas (A25, 24/12/2026)

**Qué es:** la foto que guarda Maruo e imprime Isanari; premio de 3 de 3 beats cálidos (CAP2_DEFINICION §9).
Tres piezas compuestas a 1920×1080: el fondo, Rena sola y las cinco niñas en grupo.

**Configuración:** Tsubaki.2 Pro (7.800), con campo negativo, 1280×720, tandas de 4. Sin LoRA de personaje.

| Pieza | LoRA de serie | Tandas | Keeper | ID de PixAI |
|---|---|---|---|---|
| Fondo | 0.3 | 1 | Render 4 | 2092963853692138752 |
| Las cinco niñas | 0.3 | 1 | Render 2 | ____ (pendiente) |
| Rena | 0.3 (la 1.ª tanda, a 0.2) | 2 | Render 1 de la segunda | 2092970010918729392 |

**Retoque:** una sola pasada en ChatGPT sobre el render de las niñas, para quitarles el flequillo (raya al
medio y frente descubierta, como en el anime). Rena no lleva ninguna edición.

**Composición:** `herramientas/componer_madre_foto.py` (fondo, Rena detrás y las niñas delante). Las niñas van a
1536 px de ancho y Rena al 99 %. Baja la saturación del fondo (el original mide 175 de media) y pone las sombras
con la luz desde la izquierda. El CG final mide 90 de saturación media: algo más que el 68-84 de referencia,
por la madera y el tatami. Se acepta.

**Para recomponer:** la tercera entrada del script es el render de las niñas **retocado en ChatGPT** (1672×941), no
el de PixAI, y no está en el repo: Adrian lo tiene en Descargas («Cinco hermanas de cabello rosa en tatami.png»).
Fondo y Rena se vuelven a bajar de PixAI. No se comprobó que el script reproduzca el CG final.

**Lo que se acepta:**
- La fila de cinco es simétrica y frontal: es la excepción de los CG de grupo (GUIA_ARTE §7).
- El flequillo de Rena le roza un ojo, como en el anime.
- La quinta niña queda algo más alta que las demás: tiene la cabeza ladeada.
- La carpa cuelga por dentro, junto a la ventana, y no fuera.

**Lecciones nuevas de A25:**
- **`bangs` siempre pinta flequillo**, aunque lleve delante `center parted`. Para una frente descubierta hay que
  describir la frente, no el flequillo.
- **Sin `go-toubun no hanayome style` en el positivo**, y con los peinados de las cinco en el negativo, la LoRA de
  serie a 0.3 dio cinco niñas idénticas en 4 de 4.
- **Cinco figuras iguales en una sola fila** salieron cinco en 4 de 4.
- **`from above her head` o `kneeling upright` dan picado** (4 de 4 en la primera tanda de Rena; se cambiaron los
  dos a la vez, así que no se sabe cuál pesa más). Con `cowboy shot`, `standing straight` y el picado a 1.35 en el
  negativo salió de frente en 4 de 4.
- **Rena no se convierte en Itsuki** ni a 0.2 ni a 0.3 con las estrellas y el ahoge en el negativo (0 de 8).
- **Para componer, la figura de detrás va sobre gris liso** (recorte limpio con camisa blanca y pelo rojo) y las de
  delante, dentro de un cuarto parecido, para que traigan su luz.
- **La edición de ChatGPT salió alineada** con el original (1-2 px) y más grande (1672×941). Por eso se usó entera y
  no con máscara, como manda la fórmula de Maruo: solo si se comprueba que no movió las caras.

#### Fondo

Positivo:
```
masterpiece, best quality, absurdres, scenery, indoors, (no humans, empty room, unoccupied, scenery only:1.2), small old japanese apartment living room, (straight frontal view of the back wall, back wall parallel to the frame:1.25), camera at the eye level of a person sitting on the floor, horizon line roughly horizontal at the middle of the frame, medium distance view, (wide open empty tatami floor in the center of the frame:1.25), worn golden green tatami mats with dark cloth borders, tatami floor filling the lower third of the frame, (closed plain fusuma panels in muted warm beige with thin dark wooden frames along the back wall:1.2), dark wooden pillar, aged ochre plaster wall, (a wooden framed window on the left side of the frame with bright spring daylight coming in:1.15), fresh green leaves outside the window, (a small colorful koinobori carp streamer hanging outside the window:1.1), a low dark wooden shelf with a few old books against the wall on the right edge of the frame, a folded low table leaning against the wall on the right edge, sparse humble room, few belongings, old but clean and cared for, (warm golden late morning sunlight falling across the tatami from the left:1.2), soft warm shadows, warm saturated colors, nostalgic atmosphere, soft shading, detailed background, go-toubun no hanayome style, anime background art
```

Negativo:
```
(1girl, 1boy, people, person, child, crowd, character, human figure, silhouette, doll, mannequin:1.3), face, portrait on the wall, framed photo, family altar, (table in the center of the frame, furniture in the center of the room, cushion in the center of the room, futon:1.25), (open door, open doorway, corridor, view into another room:1.2), western door, door knob, elevator, (corner of the room in the center, diagonal walls, two point perspective:1.2), luxurious room, large traditional mansion, ryokan, temple, tea room, japanese garden, tokonoma alcove, hanging scroll, painted fusuma, crane painting, floral pattern on the panels, modern apartment, sofa, bed, television, computer, air conditioner, bookshelf covering the wall, clutter, trash, broken walls, torn paper, food, cake, plates, cups, (large legible text, calendar, poster, signboard text, kanji text, latin alphabet lettering, logo:1.2), night, sunset, orange sky, rain, dark underlit room, (cool blue lighting, blue color cast over the whole image, monochrome blue tint:1.15), desaturated washed out colors, sepia, dutch angle, tilted camera, rotated composition, diagonal horizon, fisheye, bird's eye view, top down view, aerial view, low angle, worm's eye view, ceiling filling the frame, frame, border, decorative frame, multiple views, split panel, letterboxing, watermark, signature, blurry
```

Sin `sliding doors` en el negativo: borraría los paneles.

#### Las cinco niñas

Positivo (el del keeper; `center parted bangs` les puso el flequillo que luego se quitó):
```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, wide horizontal composition, (5girls, exactly five little girls sitting side by side in one single row:1.3), (identical quintuplet sisters, same face, same hair, same height, same dress:1.3), children, elementary school age, small child proportions, round childish faces, (all five at the same depth, evenly spaced across the frame, shoulder to shoulder:1.2), straight frontal view, camera at the eye level of the seated children, horizon line roughly horizontal, (their heads at the middle of the frame height, the upper third of the frame showing only the empty wall above their heads:1.3), full seated figures, knees near the bottom edge of the frame, (very long straight pink hair reaching the waist, soft coral pink hair, center parted bangs, long side locks, plain hair with no ribbons:1.25), blue eyes, (kneeling on the tatami in seiza, knees together, hands resting on their laps:1.2), (matching simple white sleeveless summer dresses with round necklines, long skirts covering their knees, thin lilac belt with a small lilac bow at the waist:1.25), (each girl with a different cheerful expression:1.2), one laughing with closed eyes, one with a big open mouth smile, one with a shy closed mouth smile, one giggling, one grinning proudly, looking at the viewer, indoors, small old japanese apartment living room, closed plain fusuma panels in muted warm beige with thin dark wooden frames along the back wall, golden green tatami mats with dark cloth borders, a wooden framed window on the left edge with bright spring daylight, sparse humble room, background slightly out of focus, (warm golden late morning sunlight from the left on their faces and hair:1.15), soft shadows on the tatami beneath them, strong horizontal highlight bands in their hair, warm colors, nostalgic family photo atmosphere, soft shading, clean lineart, natural hands with five fingers, anime background art
```

Negativo:
```
(6girls, six girls, sixth person, 4girls, four girls, extra person in the background:1.3), (adult, woman, mother, teenager, mature body, breasts, cleavage:1.3), 1boy, man, (different hairstyles, different hair colors, short hair, bob cut, brown hair, orange hair, blonde hair, black hair, dark red hair:1.3), (hair ribbons, hair bow, rabbit ear ribbon, headphones, star hair clips, hairband, hat, twintails, ponytail, braid:1.3), (different outfits, school uniform, sailor collar, blazer, cardigan, sweater, colored dress, patterned dress, short skirt, swimsuit, kimono:1.25), (standing, lying down, back view, facing away, girls behind other girls, two rows, girl in the foreground:1.25), (head near the top edge, heads cut off by the top edge, close-up, portrait:1.2), distant shot, tiny figures, crying, sad, angry, sleepy, blank expression, open door, table in front of them, food, cake, toys, large legible text, calendar, night, sunset, (cool blue lighting, blue color cast over the whole image:1.15), dark underlit scene, neon yellow, dutch angle, tilted camera, rotated composition, diagonal horizon, bird's eye view, top down view, low angle, worm's eye view, fisheye, frame, border, multiple views, split panel, watermark, signature, speech bubble, letterboxing, extra arms, extra hands, extra fingers, deformed hands, fused fingers
```

#### Rena (segunda tanda)

Positivo:
```
masterpiece, best quality, official anime screencap, visual novel character sprite, 1girl, solo, only one person in the entire image, only one face in the image, (straight front view, facing the viewer, camera at her eye level:1.3), (cowboy shot:1.2), standing straight, straight back, head upright, shoulders level, centered figure, (her whole head inside the frame, wide empty margin above her hair:1.3), (mature adult woman in her thirties, elegant mother, school teacher:1.25), slender build, long slim face, refined features, (long wavy dark red hair, deep crimson hair falling in loose waves over both shoulders and past her chest:1.25), (long side swept bangs parted on one side, bangs sweeping toward the left side of the image, forehead partly visible:1.25), (both eyes fully visible and uncovered, clear unobstructed face:1.2), (narrow calm violet blue eyes, long eyelashes:1.2), thin eyebrows, small pearl stud earrings, (composed face, the faintest beginning of a smile, closed lips, corners of the mouth barely lifting:1.25), (gentle eyes, quiet warmth in her gaze:1.15), looking straight at the viewer, arms relaxed straight down at her sides, (plain white collared button up shirt, buttoned up to the neck, long sleeves, loose modest fit:1.25), shirt tucked into a plain black high waisted skirt, (plain flat medium grey background, empty solid background:1.25), (evenly lit figure, soft frontal light, flat studio lighting:1.25), strong horizontal highlight bands in her hair, warm colors, clean lineart, soft anime shading, natural hands with five fingers
```

Negativo:
```
(from above, high angle, bird's eye view, top down view, looking down at her, foreshortening, leaning forward, bowing, head lowered:1.35), (head cut off by the top edge, cropped head, hair touching the top edge:1.3), (hard shadows, strong sunlight, dramatic lighting, backlight, rim light, face in shadow, high contrast:1.25), (hair across her nose, hair strand over her face, hair between the eyes, one eye hidden behind hair:1.25), (teenager, young girl, child, high school student, round childish face, big round eyes:1.3), (star hair clips, hair ornament, hair ribbon, hair bow, hairband, ahoge, one strand of hair sticking up, headphones:1.3), (straight blunt bangs, even fringe, hime cut, straight hair, short hair, ponytail, twintails, braid, bun:1.25), (pink hair, orange hair, brown hair, bright scarlet hair:1.2), (broad smile, grin, open mouth, teeth, laughing:1.25), crying, tears, sad, angry, frowning, blushing, heavy blush, sleepy, half closed eyes, closed eyes, glasses, heavy makeup, bright red lipstick, (cleavage, open collar, unbuttoned shirt, tight shirt, huge breasts:1.3), school uniform, sweater vest, blazer, jacket, necktie, neck ribbon, apron, short sleeves, kimono, necklace, (2girls, multiple girls, twins, duplicate character:1.25), 1boy, second face, extreme close-up, room, furniture, window, scenery, patterned background, gradient background, profile view, three quarter view, from behind, looking away, dutch angle, tilted camera, low angle, from below, (cool blue lighting, blue color cast over the whole image:1.15), desaturated washed out colors, frame, border, multiple views, split panel, text, watermark, signature, speech bubble, letterboxing, extra arms, extra hands, extra fingers, deformed hands, fused fingers
```

### Arte de la víspera: fondo de la sala y 4 CG (A28, 30/12/2026)

**Qué es:** `bg_sala` (la sala de los Uesugi, de noche) y `cg_vispera_regalos`, `_invitacion`, `_entrada` y
`_camara`. El fondo es un render con dos retoques. Los cuatro CG se componen por piezas a 1920×1080: cada
personaje se genera solo y la sala, la mesa y las cajas se ponen después.

**Composición:** `herramientas/componer_vispera/componer.py`. Con los mismos renders da el mismo resultado,
píxel a píxel (comprobado). Los renders no están en el repo: se vuelven a bajar de PixAI
con los ID de la tabla. `camara_isanari.png` es la edición de ChatGPT, no el render de PixAI.

| Pieza | Modelo | LoRA | Tandas | Keeper | Semilla o ID de PixAI | Coste |
|---|---|---|---|---|---|---|
| `bg_sala` | Tsubaki.2 Pro | Serie 0.3 | 1 | Render 4 | 2095111716714811315 | 7.800 |
| `regalos` · Raiha | Haruka v2 | Raiha 0.85 | 1 | Render 1 | 2095114165019699751 | 3.600 |
| `entrada` · Raiha | Haruka v2 | Raiha 0.85 | 1 | Render 1 | 2095116153053669485 | 3.600 |
| `invitacion` · Yotsuba | Tsubaki.2 Pro | Yotsuba 0.8 + serie 0.3 | 1 | Render 4 | 2095117372792465897 | 7.800 |
| `invitacion` · Raiha | Haruka v2 | Raiha 0.85 | 1 | Render 1 | 2095118673021684067 | 3.600 |
| `camara` · Isanari | Tsubaki.2 Pro | Serie 0.1 | 1 | Render 2 | 2095121242509240587 | 7.800 |
| `camara` · Raiha dormida | Haruka v2 | Raiha 0.85 | 1 | Render 4 | 2095122930071133964 | 3.600 |

Total: 37.800 tokens. Ningún arreglo de manos. Todo a 1280×720 y en tandas de 4. Haruka v2 con los ajustes
por defecto (28 pasos, Euler a, CFG 5); el campo negativo va incluido en los 3.600.

**Retoques:**
- `bg_sala`: saturación de 175 a 121 (el comedor mide 103) y reloj a las 8:54, por «Eran casi las 9».
- Reloj a otras horas, sobre el fondo ya hecho (`relojes.py`; recortes `images/bg/sala_reloj_*.webp`): 9:35 en el Mov. 4
  («más de las 9:30»), 9:55 en el Mov. 5 («casi las 10») y 6:55 en el despido temprano del Cap. 1 («Llegaste temprano»,
  pero ya «era de noche»).
- `camara`: una edición de ChatGPT sobre el render 2 de Isanari, con `isanari_neutral.png` de referencia. Salió
  alineada, a 1672×941, y se usó entera, sin máscara. El reloj del fondo marca las 9:55, por «Eran casi las 10».
- `entrada`: la tarjeta que dibujó el modelo se cambió por la entrada azul con el pez.
- `invitacion`: sobre redibujado (sin solapa, con el garabato del nombre y el tiburón) y llavero pasado del sobre a
  la hebilla del overol.
- Dibujado a mano: las cajas, la mesa, la cinta de los dedos y del pelo, el tubo de cartón, la entrada y los dos
  sobres.

**Las cajas:** mismo papel y misma cinta que `ui/album/regalo_frente.png` y `regalo_tapa.png`, sobre una caja más
plana. Miden 12×16×3,6 cm en el espacio de la mesa. Las dibuja `caja()` en `comun.py`, que sirve para cualquier otro
CG con los mismos regalos.

**Lo que se acepta:**
- En `regalos` y `entrada` el fondo está visto desde algo más abajo que la mesa. Se probó a igualarlo y Adrian
  prefirió la primera versión (30/12).
- En `regalos` y en `invitacion` la coleta sale cortada por arriba, como en `cg_raiha_correccion`.
- En `invitacion` la caja de texto tapa medio llavero.
- En `invitacion` el fondo no lleva la mesa baja: según el escondite tendría cajas encima, debajo o ninguna.
- En `camara` no se ve la rodilla de Isanari en el tatami: la tapa la mesa. La quinta caja roza el borde derecho.
- La caja del cumpleaños (`regalo_frente.png`) es más alta que las de los CG.

**Lecciones nuevas de A28:**
- **Generar al personaje solo, sobre gris liso, y poner el cuarto después.** Siete piezas, siete tandas. El picado,
  el suelo inventado o los muebles del render dejan de estropear la tanda.
- **`slightly from above` y `low table` dan picado de 45° en Haruka** (4 de 4) y suelo de madera. Con
  `straight front view, eye level` y `from above, high angle` en el negativo a 1.4, ninguno.
- **Igualar el horizonte del fondo con el de las figuras.** Si el cuarto se ve desde más abajo que ellas, la
  perspectiva no cuadra aunque el recorte sea perfecto (primera versión de `invitacion`). En `bg_sala`, el
  horizonte está hacia y = 540.
- **Con dos personajes de distinta edad, comparar el ancho de las cabezas.** La de Raiha va algo por debajo de la de
  Yotsuba.
- **Un objeto que el modelo no dibuja se puede poner detrás de una mano.** La caja abrazada de `entrada` no salió en
  ninguno de los cuatro; el brazo cruzado sobre el pecho, sí.
- **Haruka ignora `blank card`:** dibuja a Raiha o texto en la tarjeta (4 de 4).
- **El llavero se cuelga de lo que ella tenga en las manos** (4 de 4), igual que con el celular en A06.
- **`sleeping` da sonrisa con los ojos en arco** en 3 de 4: parece que se ríe. Se elige el de los párpados caídos.
- **Isanari de frente con la cámara:** a 0.1 la LoRA de serie da la pose en 4 de 4, con un sombreado más duro y
  anaranjado que el del juego. Se corrige en la misma edición de ChatGPT, pidiendo el sombreado del sprite.
- **El fondo gris de Tsubaki.2 trae textura.** Se recorta por color neutro, no por relleno.

#### bg_sala

Positivo:
```
masterpiece, best quality, absurdres, scenery, indoors, (no humans, empty room, unoccupied, scenery only:1.2), small old japanese apartment living room at night, (straight frontal view of the back wall, back wall parallel to the frame:1.25), camera at eye level, horizon line roughly horizontal, medium distance view, (a low rectangular honey brown wooden table in the center of the room, bare empty tabletop:1.25), (two flat square purple floor cushions on the tatami beside the table:1.25), golden green tatami mats with dark green cloth borders, (an open doorway in the back wall slightly right of the center, a small kitchen visible through it, a silver refrigerator standing in the kitchen:1.3), (a round wall clock with a plain white face hanging high on the back wall:1.2), (a plain brown wooden front door on the left side wall, a small lowered entryway with a few shoes in front of it:1.2), (closed plain cream fusuma panels with dark wooden frames and round black door pulls on the right side wall:1.2), a low wooden cabinet with a small old television against the back wall on the left, a small window above the cabinet showing dark navy night sky, a few tiny photo frames on the wall, (a square japanese ceiling lamp with a wooden frame and glowing cream paper shade hanging at the top center:1.2), warm honey brown wooden pillars and beams, cream plaster walls, open empty floor on the left and right sides of the table, humble home, few belongings, old but clean and cared for, (warm golden lamp light filling the room at night:1.2), soft warm shadows, warm saturated colors, soft shading, clean lineart, detailed background, go-toubun no hanayome style, anime background art, wide shot
```

Negativo:
```
(1girl, 1boy, people, person, child, crowd, character, human figure, silhouette, doll, mannequin:1.3), face, large portrait on the wall, family altar, (daylight, sunlight, sunbeams, bright window, blue daytime sky, sunset, orange sky:1.3), (food, cups, plates, books on the table, objects on the table, gift boxes, flowers:1.2), (many cushions, red cushions, blue cushions, chairs, sofa, bed, futon, high dining table, table legs taller than the cushions:1.2), (refrigerator inside the living room, stove in the living room, kitchen counter in the foreground, range hood:1.2), (corner of the room in the center, diagonal walls, two point perspective:1.2), elevator, elevator doors, metal door, glass door, luxurious room, large traditional mansion, ryokan, temple, tea room, japanese garden, tokonoma alcove, hanging scroll, painted fusuma, floral pattern on the panels, modern apartment, flat screen television, computer, air conditioner, clutter, trash, broken walls, torn paper, (large legible text, calendar, poster, signboard text, kanji text, latin alphabet lettering, logo:1.2), (two clocks, many clocks:1.2), (dark underlit room, horror atmosphere:1.2), (cool blue lighting, blue color cast over the whole image, monochrome blue tint:1.15), desaturated washed out colors, sepia, dutch angle, tilted camera, rotated composition, diagonal horizon, fisheye, bird's eye view, top down view, aerial view, low angle, worm's eye view, ceiling filling the frame, frame, border, decorative frame, multiple views, split panel, letterboxing, watermark, signature, blurry
```

#### cg_vispera_regalos · Raiha

Salió en picado y con suelo de madera. Se usó recortada. Para repetirla, mejor la base de `entrada`.

Positivo:
```
single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style,
medium shot, waist up, seen from across a low table, eye level, slightly from above, (her head in the upper half of the frame, whole ponytail inside the frame, empty margin above her hair:1.2), centered figure,
single character, raihau, 1girl, solo, only one person in the entire image, Raiha Uesugi, young girl, child, very long straight black hair with a faint dark navy blue tint, blue black hair, black eyebrows, hair reaching past her waist, straight blunt bangs across the forehead, high ponytail rising straight up from the top of her head and curving over to one side, small light lavender ribbon bow at the base of the ponytail, teal eyes, turquoise eyes, aqua eyes, light skin, pale skin,
(proud happy expression, big open mouth smile, raised eyebrows, chin slightly up:1.2), light blush, looking at the viewer,
kneeling on the floor behind the low table, back straight, (both hands raised at shoulder height beside her face, open palms facing the viewer, fingers spread:1.25), elbows bent, arms above the table,
striped shirt, loose short sleeves, white and salmon pink horizontal stripes, blue denim overalls,
(a wide low honey brown wooden table filling the lower half of the frame, bare empty tabletop, large clear wooden surface in front of her:1.3),
indoors, small old japanese living room at night, plain cream plaster wall behind her, warm brown wooden pillar, a small window with dark navy night sky on the left, an open doorway with a silver refrigerator in the kitchen beyond on the right, background softly out of focus, warm golden ceiling light from above, soft warm shadows, warm saturated colors, clean lineart
```

Negativo:
```
handcuffs, chains, shackles, cuffs, restraints, bondage, wrist cuffs, bracelet, jewelry, frame, border, multiple views, split screen, 2girls, 3girls, multiple girls, clones, duplicate, side by side, twins, 1boy, male face, dark skin, tan skin, text, bad hands, extra fingers, extra arms, pink hair, red hair, orange hair, salmon hair, brown hair, light brown hair, pink eyebrows, red eyebrows, brown eyes, hair down without ponytail, twintails, (objects on the table, food, cup, plate, book, notebook, pencil, paper, table lamp, gift box, present:1.3), (hands on the table, arms resting on the table, leaning on the table, arms crossed, hands together, hands on hips:1.2), closed eyes, frown, crying, tears, sad, standing, full body, legs, feet, chair, high dining table, (pov hands, hand in the foreground:1.2), close-up, face only, from behind, side view, profile, dutch angle, tilted, from below, bird's eye view, daylight, sunlight, blue daytime sky, dark underlit room, blue color cast, sparkles, stars, hearts, motion lines, watermark, signature, blurry face
```

#### cg_vispera_entrada · Raiha

Positivo:
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style,
medium shot, waist up, (straight front view, eye level, facing the viewer:1.3), body upright and vertical, centered figure, (her head in the upper half of the frame, whole ponytail inside the frame, wide empty margin above her hair:1.25),
single character, raihau, 1girl, solo, only one person in the entire image, Raiha Uesugi, young girl, child, very long straight black hair with a faint dark navy blue tint, blue black hair, black eyebrows, hair reaching past her waist, straight blunt bangs across the forehead, high ponytail rising straight up from the top of her head and curving over to one side, small light lavender ribbon bow at the base of the ponytail, teal eyes, turquoise eyes, aqua eyes, light skin, pale skin,
(indignant pouting expression, puffed cheeks, closed mouth pout, furrowed eyebrows, offended:1.3), light blush, looking at the viewer,
(one arm raised, holding up a small plain light blue paper card next to her head, card held between her fingers, blank card facing the viewer:1.3), (other arm hugging a plain white flat rectangular box tightly against her chest:1.3), box held high just below her chin,
striped shirt, loose short sleeves, white and salmon pink horizontal stripes, blue denim overalls,
(plain flat medium grey background, empty solid background:1.3), warm soft lighting from above, flat anime coloring, clean lineart
```

Negativo:
```
handcuffs, chains, shackles, cuffs, restraints, bondage, wrist cuffs, bracelet, jewelry, frame, border, multiple views, character sheet, split screen, 2girls, 3girls, multiple girls, clones, duplicate, side by side, twins, 1boy, male face, dark skin, tan skin, text, letters, bad hands, extra fingers, extra arms, third arm, pink hair, red hair, orange hair, salmon hair, brown hair, light brown hair, pink eyebrows, red eyebrows, brown eyes, hair down without ponytail, twintails, (smile, happy, grin, laughing:1.3), crying, tears, closed eyes, one eye closed, scared, (from above, high angle, looking down, bird's eye view, wooden floor, tatami:1.4), from below, from behind, side view, profile, dutch angle, tilted, leaning forward, full body, legs, feet, close-up, face only, (table, furniture, room, window, scenery, patterned background, gradient background:1.3), (ribbon on the box, gift bow, patterned box, colored box, open box, book, phone, envelope:1.25), (both hands on the box, card covering her face, box covering her face:1.2), sparkles, stars, hearts, motion lines, speech bubble, watermark, signature, blurry
```

#### cg_vispera_invitacion · Yotsuba

Positivo:
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, (cowboy shot:1.2), medium shot from her head down to her upper thighs, (camera at eye level, her body upright and vertical in the frame:1.25), (her whole head and ribbon inside the frame, wide empty margin above her ribbon:1.25), (her body turned three quarters toward the left side of the frame:1.3), she is on the right half of the frame, wide empty space on the left half of the frame, 1girl, solo, only one person in the entire image, only one face in the image, nakano yotsuba, short orange hair, bob cut, large green rabbit ear hair ribbon on top of her head, green hair bow, blue eyes, (very serious solemn expression, closed mouth, determined eyebrows, formal and earnest:1.25), light blush, (looking to the left, eyes looking toward the left side of the frame:1.25), kneeling upright, straight back, (both arms stretched forward toward the left, offering a green paper envelope with both hands:1.35), (one plain bright green rectangular envelope held flat by its edges in both hands at chest height, the front of the envelope facing the viewer:1.25), blank envelope, (small plush whale shark keychain dangling from the strap buckle of her overalls:1.15), dark navy blue whale shark plush with a white belly, loose fit overall shorts, baggy short dungarees in fresh mint green, green shoulder straps with buttons, (completely flat bib panel, wide stiff boxy bib, flat rectangular chest panel:1.2), one rectangular front pocket on the bib, loose white long sleeve t-shirt worn under the green bib, (sleeves pushed up to mid forearm, cuffed rolled sleeves bunched at the elbow, bare forearms:1.25), (plain flat medium grey background, empty solid background:1.35), warm soft light from above, strong horizontal highlight bands in her hair, warm colors, soft shading, clean lineart, natural hands with five fingers
```

Negativo:
```
(2girls, multiple girls, duplicate character, twins, second person, child:1.3), 1boy, male hand, extra hands, extra arms, third arm, (looking at viewer, eye contact, facing the viewer, straight front view:1.25), (back view, face turned away, strict side profile, face hidden by her bangs:1.2), (smile, grin, open mouth, laughing, happy:1.3), crying, tears, sad, angry, sweat drops, (from above, high angle, bird's eye view, top down view, low angle, dutch angle, tilted camera, leaning forward, bowing:1.3), (ribbon cut off by the top edge, head cut off, hands cut off by the frame edge:1.25), (full body, feet, shoes, socks:1.2), (close-up, portrait, face focus:1.2), (heart seal, wax seal, stamp, writing on the envelope, legible text, latin alphabet lettering, white envelope, stack of envelopes, many envelopes, letter paper:1.25), gift box, present, smartphone, phone, stopwatch, lanyard, bag, (room, furniture, window, floor, table, scenery, patterned background, gradient background, white background:1.3), (long sleeves covering her wrists, sleeves past her wrists:1.2), (breasts, large breasts, cleavage, chest curve under the bib, rounded bib, curved fitted bib:1.25), tight clothing, school uniform, blazer, sailor collar, yellow vest, neck ribbon, blue denim overalls, dark olive green overalls, bare midriff, (hard shadows, dramatic lighting, backlight:1.2), blue color cast over the whole image, desaturated washed out colors, frame, border, multiple views, split panel, speech bubble, watermark, signature, handcuffs, dark skin, extra fingers, deformed hands, fused fingers
```

#### cg_vispera_invitacion · Raiha

Positivo:
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style,
medium shot, from her head down to her hips, eye level, body upright and vertical, (three quarter view, her body and face turned toward the right side of the frame:1.35), (her head in the upper half of the frame, whole ponytail inside the frame, wide empty margin above her hair:1.25), wide empty space on the right side of the frame,
single character, raihau, 1girl, solo, only one person in the entire image, Raiha Uesugi, young girl, child, very long straight black hair with a faint dark navy blue tint, blue black hair, black eyebrows, hair reaching past her waist, straight blunt bangs across the forehead, high ponytail rising straight up from the top of her head and curving over to one side, small light lavender ribbon bow at the base of the ponytail, teal eyes, turquoise eyes, aqua eyes, light skin, pale skin,
(amazed happy surprise, small open mouth, wide eyes, raised eyebrows:1.25), light blush, (looking to the right and slightly down, eyes looking toward the right side of the frame:1.3), both eyes visible,
standing, straight back, (both hands closed into small loose fists held close against her chest:1.2), elbows bent and tucked in close to her body,
striped shirt, loose short sleeves, white and salmon pink horizontal stripes, blue denim overalls,
(plain flat medium grey background, empty solid background:1.3), warm soft lighting from above, flat anime coloring, clean lineart
```

Negativo:
```
handcuffs, chains, shackles, cuffs, restraints, bondage, wrist cuffs, bracelet, jewelry, frame, border, multiple views, character sheet, split screen, 2girls, 3girls, multiple girls, clones, duplicate, side by side, twins, 1boy, male face, dark skin, tan skin, text, letters, bad hands, extra fingers, extra arms, third arm, pink hair, red hair, orange hair, salmon hair, brown hair, light brown hair, pink eyebrows, red eyebrows, brown eyes, hair down without ponytail, twintails, (looking at viewer, eye contact, straight front view, facing the viewer:1.35), (strict side profile, from behind, back view, one eye hidden:1.25), (facing left, looking left:1.3), closed eyes, one eye closed, frown, angry, pout, crying, tears, scared, (from above, high angle, bird's eye view, wooden floor, tatami:1.35), from below, dutch angle, tilted, leaning forward, full body, legs, feet, close-up, face only, (holding an object, card, envelope, paper, box, book, phone:1.3), arms stretched out, reaching, waving, hands on hips, hands covering her mouth, (table, furniture, room, window, scenery, patterned background, gradient background:1.3), sparkles, stars, hearts, motion lines, speech bubble, watermark, signature, blurry
```

#### cg_vispera_camara · Isanari

Positivo:
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, (medium shot from his head down to his waist:1.25), (straight front view, eye level, facing the viewer:1.3), his body upright and vertical in the frame, (his whole head inside the frame, wide empty margin above his hair:1.25), centered figure, 1boy, solo, only one person in the entire image, only one face in the image, adult man in his late thirties, slim athletic build, narrow face, (messy dull sandy blond hair, short spiky hair, bangs falling over his forehead:1.2), (dark sunglasses pushed up on top of his head, resting in his hair:1.3), (narrow green eyes, small green eyes:1.25), thin eyebrows, (holding a black vintage film camera with both hands in front of one eye, taking a photo of the viewer, camera lens pointing straight at the viewer:1.35), (the other eye open and visible beside the camera:1.25), (warm crooked half smile visible below the camera, closed mouth, gentle teasing smile:1.25), elbows bent and close to his body, (dark charcoal grey short sleeve t-shirt, plain t-shirt, round neckline:1.25), bare forearms, muscular arms, brown leather belt, beige trousers, (plain flat medium grey background, empty solid background:1.35), warm soft light from above, warm colors, flat anime shading, clean lineart, natural hands with five fingers
```

Negativo:
```
(2boys, multiple boys, second person, duplicate character, 1girl, girl, child:1.3), extra hands, extra arms, third arm, (both eyes hidden, face completely covered by the camera, camera covering his mouth:1.3), (sunglasses over his eyes, wearing sunglasses on his face, eyeglasses, two pairs of glasses:1.3), (blue eyes, brown eyes, large round eyes, sparkling eyes, feminine face, androgynous, long eyelashes:1.25), (teenager, young boy, high school student, school uniform:1.25), (old man, grey hair, wrinkles, thick beard, mustache:1.2), long hair, ponytail, black hair, bright yellow hair, orange hair, (wide open mouth grin, laughing, teeth, angry, sad, serious:1.2), (smartphone, digital screen, tripod, video camera, camera strap across his face, flash of light, lens flare:1.2), (looking away, profile, side view, three quarter view, from behind:1.25), (from above, high angle, low angle, from below, dutch angle, tilted camera, leaning forward, foreshortening:1.3), (head cut off, hair cut off by the top edge:1.25), full body, legs, feet, close-up, face only, jacket, shirt collar, long sleeves, tank top, bare chest, necklace, earrings, (room, furniture, window, floor, table, scenery, patterned background, gradient background, white background:1.3), (hard shadows, dramatic lighting, backlight:1.2), blue color cast over the whole image, desaturated washed out colors, (text, brand name, logo, letters:1.2), frame, border, multiple views, split panel, speech bubble, watermark, signature, dark skin, extra fingers, deformed hands, fused fingers
```

Edición de ChatGPT (IMAGE 1, el render 2; IMAGE 2, `isanari_neutral.png`):
```
Edit IMAGE 1. IMAGE 2 is only a reference for the man's identity and drawing style.

CHANGE 1 - HAIR: replace his hair with the hair of the man in IMAGE 2: short, spiky, dull sandy brown-blond, same volume and same fringe. Complete the top of the hair so it is not cut off by the edge.
CHANGE 2 - FACE: redraw the visible part of his face as the same man in IMAGE 2: same face shape, jaw, nose, eyebrow and small narrow green eye. Only one eye is visible beside the camera. Keep a small closed-mouth half smile, no teeth.
CHANGE 3 - SUNGLASSES: replace them with the ones in IMAGE 2: thick black rectangular frames with dark grey lenses, resting in his hair above the forehead, straight and level.
CHANGE 4 - SHADING: use the flat, soft anime shading of IMAGE 2. Remove the hard orange light and the dark brown shadows. Skin tone like IMAGE 2. T-shirt dark charcoal grey like IMAGE 2, without the bright patch on the shoulder.

KEEP EXACTLY THE SAME: the pose, the size and position of the body and head, both hands and every finger, the camera and its lens, the arms, the belt, the framing, and the plain flat grey background.

Same line thickness everywhere, as if it had been painted in a single pass. Return the full image, horizontal 16:9, same framing as IMAGE 1. No text.
```

#### cg_vispera_camara · Raiha dormida

Positivo:
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style,
medium shot, eye level, front view, (whole head and ponytail inside the frame, wide empty margin around her:1.25), centered figure,
single character, raihau, 1girl, solo, only one person in the entire image, Raiha Uesugi, young girl, child, very long straight black hair with a faint dark navy blue tint, blue black hair, black eyebrows, straight blunt bangs across the forehead, high ponytail rising from the top of her head and falling to one side, small light lavender ribbon bow at the base of the ponytail, light skin, pale skin,
(sleeping peacefully, both eyes closed, relaxed face, tiny contented smile:1.35), light blush,
(sitting behind a table, slumped forward asleep, her head lying sideways on the tabletop, one cheek resting flat on the table:1.4), (her face turned toward the viewer, whole face visible:1.3), (both arms folded on the table around her head:1.2), long hair spreading over her shoulders and onto the table,
striped shirt, loose short sleeves, white and salmon pink horizontal stripes, blue denim overalls,
(plain empty light grey tabletop, plain flat medium grey background:1.3), warm soft lighting from above, flat anime coloring, clean lineart
```

Negativo:
```
handcuffs, chains, shackles, cuffs, restraints, bondage, wrist cuffs, bracelet, jewelry, frame, border, multiple views, character sheet, split screen, 2girls, 3girls, multiple girls, clones, duplicate, side by side, twins, 1boy, male face, dark skin, tan skin, text, letters, bad hands, extra fingers, extra arms, third arm, pink hair, red hair, orange hair, salmon hair, brown hair, light brown hair, pink eyebrows, red eyebrows, hair down without ponytail, twintails, (open eyes, half open eyes, one eye open, looking at viewer:1.4), crying, tears, sad, sick, unconscious, drooling, open mouth, (sitting upright, head up, chin on hands, head propped on her hand:1.35), (face hidden, face buried in her arms, from behind, back view:1.35), (from above, high angle, bird's eye view, top down view, wooden floor, tatami:1.35), from below, dutch angle, lying in bed, pillow, blanket, futon, full body, legs, feet, (food, cup, plate, book, notebook, paper, envelope, box, lamp:1.3), (room, furniture, window, scenery, patterned background, gradient background:1.25), zzz, sleep bubble, sparkles, stars, hearts, motion lines, speech bubble, watermark, signature, blurry
```

Salió con silla y pupitre de colegio en 2 de 4. Se quitan al componer.

---

## 3. Notas para la producción que sigue

- **Chibis (A11-A12):** llevan el atuendo entero, zapatos incluidos. La silueta de las
  piernas es lo que más se lee en el chibi: pantalón blanco, rodillas con calcetines,
  medias oscuras, muslos al aire y falda hasta el tobillo. Los renders de cuerpo entero
  de los sprites sirven de referencia del calzado.
- **CG de grupo** (`cg_foto_acuario`, la mesa y las fotos del cumpleaños): solo con el
  LoRA de serie, y cada hermana se describe por sus rasgos (GUIA §7). La contaminación
  más probable es la torera ciruela de Nino pasando a la rebeca de Miku. Hay que
  encerrarla en su dueña con `plum cropped cardigan only on this girl`.
- **Miku en chibis y CG de grupo:** rebeca corta a la cintura y jersey metido en la
  falda, como en sus sprites y en `cg_miku_acuario` (rehecho el 13/12).
- **El rosa de Ichika** solo está en el pelo y en el tirante. Su color en pantalla lo
  pone la interfaz: la cinta washi, la polaroid y la caja de texto.
- **`radiante`** es también el sprite del 60 % de la barra, que se recorta en busto
  (`sprite_busto()`). Por eso lo que la distingue va de cintura para arriba.

---

## 4. Texto para GUIA_ARTE §2 (ya copiado el 03/12; ver el cambio del 04/12 abajo)

```markdown
### Capítulo 2 · ropa de calle

Un solo atuendo por hermana **y por capítulo**: en el Cap. 2 las cinco van de calle en
todas las escenas, también dentro del departamento (cumpleaños del 5 de mayo). Por eso
nada de abrigos: lo que abriga es de punto. Los sprites se generan de cuerpo entero y
`normalizar_sprite.py` los corta bajo la rodilla, así que el calzado va en el prompt
pero solo aparece en CG, chibis, menú y polaroids.

| Hermana | Pelo y rasgo fijo | Vestuario del Cap. 2 | Calzado (CG, chibi, menú) |
|---|---|---|---|
| Ichika | Igual que en el Cap. 1. Sin lazos. | Suéter de punto amarillo pastel muy holgado, caído del hombro izquierdo (el prompt necesita reforzar el lado para que no se escape al derecho), mangas hasta media mano; tirante fino rosa #FFB7C5 a la vista; vaquero blanco recto con cinturón negro fino (en los sprites sale de pierna ancha/holgada, no ceñida). | Zapatillas blancas de lona |
| Nino | Corto, por encima del hombro, coral (lo da la LoRA); los mismos lazos negros con verde que en el Cap. 1. | Blusa blanca de cuello bebé y manga larga con lazo lila; pichi lila #C39BD3 (en los sprites sale más pálido, #C9B7D3) con cuerpo ceñido y vuelo a la rodilla; torera de punto ciruela, **abierta**, por encima de la cintura con botones lila (sale granate o malva si no se fuerza el ciruela). | Calcetines blancos con volante y merceditas ciruela (salen planas) |
| Miku | Castaño, media melena; audífonos azules **siempre al cuello**, sobre el cuello alto; flequillo largo y recto con **los dos ojos a la vista**, como en su sprite del Cap. 1. | Jersey de canalé gris perla de cuello alto, metido en la falda; rebeca celeste #5DADE2 corta, a la cintura, abierta y estrecha, mangas hasta la muñeca; falda plisada azul marino por encima de la rodilla; medias oscuras. | Mocasines azul marino |
| Yotsuba | Corto naranja; lazo verde de orejas de conejo. | Overol corto holgado verde fresco #58D68D (en los sprites sale lima) con tirantes abotonados y peto plano con bolsillo; camiseta blanca holgada de manga larga, remangada; piernas al aire. | Calcetines blancos cortos y zapatillas altas verdes y blancas |
| Itsuki | Rojo, por debajo de la cintura; horquillas de estrella doradas; un ahoge. | Blusa crema de manga larga abullonada y cuello alto de volante; falda larga roja coral #EC7063 de vuelo y talle alto con cerezas pequeñas; fajín ancho rojo oscuro anudado con lazo delante. | Calcetines blancos cortos y mocasines marrones |

**En fila:** torso amarillo / lila / celeste corto sobre gris / overol verde / falda roja; piernas
pantalón blanco / rodillas / medias oscuras / muslos / falda al tobillo. Si un render
nuevo rompe una de estas dos lecturas, se descarta aunque la cara esté bien.

**Lo que cada LoRA intenta cambiar:** Ichika → vaquero azul o falda verde, el suéter
caído de los dos hombros o de ninguno (hace falta reforzar "right shoulder fully
covered by the sweater" para que se sostenga del izquierdo), pantalón que cierra en
skinny en vez de pierna ancha. Nino → pelo largo, pichi burdeos o el blazer del Cap. 1, torera abotonada, granate o malva, falda que vuela hacia un lado.
Miku → capucha de la sudadera del Cap. 1, audífonos en las orejas o subidos a la cara por las manos, rebeca que se alarga y mangas que tapan las manos, collar de perlas (con `collarbone` en el prompt).
Yotsuba → overol vaquero azul o el chaleco amarillo del uniforme; con ropa
ceñida, el peto marca el pecho. Itsuki → cerezas que cambian de forma, falda rosa o
magenta, dos ahoges, fajín en lugar de cinturón (se acepta), falda midi.

**Set de sprites de calle** (`<h>_sprites/cap2/<h>_c2_<expresión>.png`): `c2_neutral`,
`c2_sonriendo`, `c2_sonrojada`, la propia y `c2_radiante`. Propias: Ichika `c2_guino`,
Nino `c2_arreglandose`, Miku `c2_escondida`, Yotsuba `c2_saludando`, Itsuki
`c2_orgullosa`. Solo LoRA de personaje a 0.8, sin LoRA de serie, misma semilla para
las cinco expresiones de una hermana, cuerpo entero y sin inclinarse (`leaning` dobla
las rodillas). Prompts completos: `docs/CAPITULO_2/FICHAS_VESTUARIO_CAP2.md`.
```

**Cambio del 04/12 en GUIA_ARTE §2** (el resto ya estaba copiado): sustituir el bloque
entero de «Capítulo 2 · ropa de calle» por el de arriba. Cambian la frase del calzado del
primer párrafo, la fila de Yotsuba, la línea de Yotsuba de «Lo que cada LoRA intenta
cambiar» y la última frase del set.

**Cambio del 10/12 en GUIA_ARTE §2** (sprites de Miku, A03): fila de Miku, «En fila» y
la línea de Miku de «Lo que cada LoRA intenta cambiar», ya aplicados arriba y en
GUIA_ARTE.

**Cambio del 12/12 en GUIA_ARTE §2** (sprites de Nino, A04): fila de Nino y su línea de
«Lo que cada LoRA intenta cambiar», ya aplicados arriba y en GUIA_ARTE.

**Cambio del 05/12 en GUIA_ARTE §2** (sprites de Ichika, A02): en la tabla de arriba ya
está aplicado el ajuste a la fila de Ichika (hombro reforzado, pantalón de pierna ancha)
y a su línea de «Lo que cada LoRA intenta cambiar». Si GUIA_ARTE.md todavía tiene la
versión del 04/12 sin este cambio, sustituir solo esos dos fragmentos por los de arriba.

---

## 5. Para CAP2_DEFINICION (Code lo copia)

**En §10 · Vestuario**, debajo de la lista del set de sprites:

```markdown
- **Atuendos decididos (A00, 02/12/2026):**

  | Hermana | Atuendo | Rasgo fijo | Expresión propia |
  |---|---|---|---|
  | Ichika | «El suéter, ahora puesto»: suéter amarillo pastel caído de un hombro, tirante rosa, vaquero blanco | Pelo corto sin lazos | `c2_guino` |
  | Nino | «Pichi y torera»: blusa con lazo lila, pichi lila, torera ciruela abierta | Pelo corto y lazos del Cap. 1 | `c2_arreglandose` |
  | Miku | «Cuello alto y rebeca»: jersey gris perla de cuello alto, rebeca celeste corta a la cintura, falda azul marino por encima de la rodilla, medias oscuras | Audífonos al cuello; los dos ojos a la vista | `c2_escondida` |
  | Yotsuba | «Overol verde»: overol corto verde, camiseta blanca remangada | Lazo verde | `c2_saludando` |
  | Itsuki | «Cerezas»: blusa crema de volante, falda roja hasta el tobillo con cerezas, fajín rojo oscuro | Horquillas de estrella y ahoge | `c2_orgullosa` |

  Descripción completa en GUIA_ARTE §2; prompts en `FICHAS_VESTUARIO_CAP2.md`.
- **Sprites de calle: sin LoRA de serie**, solo el de personaje a 0.8 (GUIA_ARTE §1),
  igual que los sprites del Cap. 1, del menú y del hub.
- **Lo que el guion ya da por hecho** (no cambiar el atuendo sin revisar estas líneas):
  Yotsuba no lleva tacón y la ropa se la eligió Ichika; Ichika la eligió ella («Parece
  tuya»); Nino lleva algo que abriga; Miku tiene manga larga, cuello alto que se sube y
  una prenda que se cierra; Itsuki va «normal» y lleva sus horquillas.
```

**En §11 · Sprites**, sustituye la fila del set de calle por:

```markdown
| Set de calle por hermana (`c2_neutral`, `c2_sonriendo`, `c2_sonrojada`, propia, `c2_radiante`). Propias: `c2_guino`, `c2_arreglandose`, `c2_escondida`, `c2_saludando`, `c2_orgullosa` | 25 |
```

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

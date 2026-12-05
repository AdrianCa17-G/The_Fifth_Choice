# Capítulo 2 — fichas de vestuario de calle (A00)

**Sesión del 02/12/2026.** Atuendos decididos para el Capítulo 2: uno por hermana para
todo el capítulo (acuario, citas, beats, víspera y el cumpleaños del 5 de mayo dentro del
departamento). Encajan con lo que dicen las líneas de `03_cap2_apertura.rpy` (G01).

**Revisión del 04/12/2026 (A01, sprites de Yotsuba):** los sprites se **generan de cuerpo
entero** y el script los corta bajo la rodilla. El calzado entra en los prompts. Se quita
`leaning` de todos los prompts. El overol de Yotsuba va holgado y con el peto plano, y sus
cinco prompts son los que salieron bien. Detalle en §0 y §2.

Fuentes: CAP2_DEFINICION §10 y §11, CRONOGRAMA_CAP2 §3, GUIA_ARTE §1, §2, §3, §6, §7,
§8 y §9, la apertura y las referencias canónicas que pasó Adrian.

---

## 0. Decisiones de la sesión

| Tema | Decisión |
|---|---|
| Ichika | A · «El suéter, ahora puesto» |
| Nino | B · «Pichi y torera» |
| Miku | A · «Cuello alto y rebeca larga» |
| Yotsuba | A · «Overol verde» |
| Itsuki | A · «Cerezas» |
| LoRA de los sprites | Lo que dice GUIA_ARTE §1: **sin LoRA de serie**, solo el de personaje a **0.8**, en Tsubaki.2 |
| 4.ª expresión (propia) | Gestos de la apertura: Ichika `c2_guino`, Nino `c2_arreglandose`, Miku `c2_escondida`, Yotsuba `c2_saludando`, Itsuki `c2_orgullosa` |
| Frase repetida | Se quita «Aquí dentro hace frío» de la opción práctica de Nino (l. 1289). Miku la conserva |
| Encuadre de generación (04/12) | **Cuerpo entero, de la cabeza a los pies.** Pedir el corte bajo la rodilla hacía que la LoRA doblara las rodillas para encajar |

**Reglas que han dado forma a los atuendos:**
- **Un atuendo para todo el capítulo, también dentro de casa.** Nada de abrigos ni
  plumíferos. Lo que abriga es siempre de punto: la torera de Nino y la rebeca larga de
  Miku.
- **En fila tienen que distinguirse sin verles la cara:**
  - Torso: amarillo, lila, celeste largo, overol verde y falda roja.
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
| Torera | Chaqueta de punto corta, por encima de la cintura, color ciruela, con botones pequeños lila |
| Calzado *(en el prompt; visible solo en CG, chibi y menú)* | Calcetines blancos con volante y merceditas color ciruela con tira |
| Rasgo fijo | Pelo corto, rosa más oscuro y apagado, y los lazos a ambos lados de la cabeza **tal como están en su sprite del Cap. 1** |

### Miku · «Cuello alto y rebeca larga»

**Idea:** la ropa va con los audífonos. Los azules están elegidos para ellos, y los
audífonos descansan sobre el cuello alto, que los enmarca: es la línea «Como si la
hubieras elegido pensando en ellos». Las medias oscuras siguen las del Cap. 1. Cubre los
tres gestos de la apertura:
- se toca la manga (rebeca);
- se sube el cuello hasta la nariz (jersey);
- se cierra la ropa (rebeca).

| Prenda | Descripción |
|---|---|
| Jersey | Fino, de canalé gris perla y cuello alto |
| Rebeca | Larga, hasta la rodilla, de punto celeste #5DADE2 y abierta. Las mangas le tapan media mano |
| Falda | Plisada, azul marino, por encima de la rodilla |
| Piernas | Medias oscuras (como en el Cap. 1) |
| Calzado *(en el prompt; visible solo en CG, chibi y menú)* | Mocasines azul marino |
| Rasgo fijo | Audífonos azules **al cuello, siempre**, apoyados sobre el cuello alto. Pelo castaño, media melena, el flequillo le tapa un ojo |

**Por qué no la sudadera:** en el Cap. 1 era la única que no iba de uniforme (GUIA §2).
Con las cinco de calle, otra sudadera no dejaría notar el cambio de capítulo.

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
| Cinturón | Ancho, rojo oscuro |
| Calzado *(en el prompt; visible solo en CG, chibi y menú)* | Calcetines blancos cortos y mocasines marrones |
| Rasgo fijo | Pelo rojo muy largo (más abajo de la cintura), horquillas de estrella doradas y un ahoge |

**Plan B del estampado:** si las cerezas cambian entre expresiones, se pasa a **lunares
blancos pequeños** en las cinco. Lo que no se puede hacer es mezclar las dos versiones
dentro del set.

---

## 2. Prompts de PixAI

**Configuración (GUIA §1 y §8):**
- **Modelo base: Tsubaki.2.** No tiene campo negativo, así que todo va en positivo.
- **LoRA de personaje a 0.8 y ninguno de serie.**
- Vertical **768×1280**, fondo blanco liso, **cuerpo entero de la cabeza a los pies**.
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
  el render original. Si no, el script se para con «no se pudo detectar la falda verde».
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

**nino_c2_neutral**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, empty space above the head, nakano nino, short reddish pink hair, darker rose pink hair, shoulder length hair, large black and green ribbons tied on both sides of her head, twin ribbons, prominent hair ribbons, blue eyes, calm neutral expression, closed mouth, composed look, arms crossed under her chest, white blouse with a rounded peter pan collar, long sleeves, small lilac ribbon bow at the collar, sleeveless lilac pinafore dress, light purple jumper dress, flared knee length skirt, short cropped knitted cardigan in dark plum purple, cropped cardigan ending above the waist, small lilac buttons, bare knees, white frilled socks, plum mary jane shoes with a strap, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**nino_c2_sonriendo**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, empty space above the head, nakano nino, short reddish pink hair, darker rose pink hair, shoulder length hair, large black and green ribbons tied on both sides of her head, twin ribbons, prominent hair ribbons, blue eyes, confident smile, closed mouth smile, chin slightly raised, both hands on her hips, elbows pointing outward, white blouse with a rounded peter pan collar, long sleeves, small lilac ribbon bow at the collar, sleeveless lilac pinafore dress, light purple jumper dress, flared knee length skirt, short cropped knitted cardigan in dark plum purple, cropped cardigan ending above the waist, small lilac buttons, bare knees, white frilled socks, plum mary jane shoes with a strap, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**nino_c2_sonrojada**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, empty space above the head, nakano nino, short reddish pink hair, darker rose pink hair, shoulder length hair, large black and green ribbons tied on both sides of her head, twin ribbons, prominent hair ribbons, blue eyes, blushing cheeks, pouting, looking away to the side, one hand gripping her other elbow, one arm across her body, white blouse with a rounded peter pan collar, long sleeves, small lilac ribbon bow at the collar, sleeveless lilac pinafore dress, light purple jumper dress, flared knee length skirt, short cropped knitted cardigan in dark plum purple, cropped cardigan ending above the waist, small lilac buttons, bare knees, white frilled socks, plum mary jane shoes with a strap, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**nino_c2_arreglandose** (expresión propia)
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, empty space above the head, nakano nino, short reddish pink hair, darker rose pink hair, shoulder length hair, large black and green ribbons tied on both sides of her head, twin ribbons, prominent hair ribbons, blue eyes, glancing to the side, focused expression, closed mouth, one hand raised to her head fixing her hair, fingers touching the hair near the ribbon, other hand resting on her hip, white blouse with a rounded peter pan collar, long sleeves, small lilac ribbon bow at the collar, sleeveless lilac pinafore dress, light purple jumper dress, flared knee length skirt, short cropped knitted cardigan in dark plum purple, cropped cardigan ending above the waist, small lilac buttons, bare knees, white frilled socks, plum mary jane shoes with a strap, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**nino_c2_radiante**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, empty space above the head, nakano nino, short reddish pink hair, darker rose pink hair, shoulder length hair, large black and green ribbons tied on both sides of her head, twin ribbons, prominent hair ribbons, blue eyes, bright happy smile, open mouth, sparkling eyes, both hands clasped together under her chin, white blouse with a rounded peter pan collar, long sleeves, small lilac ribbon bow at the collar, sleeveless lilac pinafore dress, light purple jumper dress, flared knee length skirt, short cropped knitted cardigan in dark plum purple, cropped cardigan ending above the waist, small lilac buttons, bare knees, white frilled socks, plum mary jane shoes with a strap, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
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

### Miku

LoRA: 中野三玖 アニメ(サンプル)Tsubaki.2バージョン · 0.8

**miku_c2_neutral**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, empty space above the head, nakano miku, medium length brown hair, chestnut brown hair, long bangs covering one eye, blue eyes, blue headphones around neck, headphones resting on collarbone, headphones resting on the turtleneck collar, calm gentle expression, quiet soft eyes, small closed mouth, peaceful look, arms relaxed at her sides, hands half hidden in the sleeves, light grey ribbed turtleneck sweater, pearl grey high neck knit, long open knitted cardigan in light sky blue, knee length cardigan, long cardigan sleeves covering half of her hands, navy blue pleated skirt, black pantyhose, dark tights, navy blue loafers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**miku_c2_sonriendo**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, empty space above the head, nakano miku, medium length brown hair, chestnut brown hair, long bangs covering one eye, blue eyes, blue headphones around neck, headphones resting on collarbone, headphones resting on the turtleneck collar, soft gentle smile, eyes slightly narrowed, hands lightly clasped in front of her waist, light grey ribbed turtleneck sweater, pearl grey high neck knit, long open knitted cardigan in light sky blue, knee length cardigan, long cardigan sleeves covering half of her hands, navy blue pleated skirt, black pantyhose, dark tights, navy blue loafers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**miku_c2_sonrojada**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, empty space above the head, nakano miku, medium length brown hair, chestnut brown hair, long bangs covering one eye, blue eyes, blue headphones around neck, headphones resting on collarbone, headphones resting on the turtleneck collar, light blush on her cheeks, looking down shyly, closed mouth, one hand holding her other arm, shoulders slightly raised, light grey ribbed turtleneck sweater, pearl grey high neck knit, long open knitted cardigan in light sky blue, knee length cardigan, long cardigan sleeves covering half of her hands, navy blue pleated skirt, black pantyhose, dark tights, navy blue loafers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**miku_c2_escondida** (expresión propia)
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, empty space above the head, nakano miku, medium length brown hair, chestnut brown hair, long bangs covering one eye, blue eyes, blue headphones around neck, headphones resting below the raised collar, pulling the turtleneck collar up over her mouth and nose with both hands, only her eyes visible above the collar, blushing, eyes looking to the side, both hands at her face, light grey ribbed turtleneck sweater, pearl grey high neck knit, long open knitted cardigan in light sky blue, knee length cardigan, long cardigan sleeves covering half of her hands, navy blue pleated skirt, black pantyhose, dark tights, navy blue loafers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**miku_c2_radiante**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, empty space above the head, nakano miku, medium length brown hair, chestnut brown hair, long bangs covering one eye, blue eyes, blue headphones around neck, headphones resting on collarbone, bright open smile, happy shining eyes, head tilted slightly, both hands holding the headphones around her neck, light grey ribbed turtleneck sweater, pearl grey high neck knit, long open knitted cardigan in light sky blue, knee length cardigan, navy blue pleated skirt, black pantyhose, dark tights, navy blue loafers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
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
  añade `faint calm smile`.
- **El pelo:** castaño. No se corrige.
- **El flequillo tapa un ojo:** si el script no encuentra los dos iris, `--ojos` a mano.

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

**itsuki_c2_neutral**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, feet slightly apart, centered figure, empty space above the head, nakano itsuki, very long bright red hair, deep crimson red hair, vivid red hair reaching past her waist, long flowing hair, golden star hair clips on both sides of her bangs, blue eyes, calm composed expression, closed mouth, serious polite look, hands folded neatly in front of her waist, cream blouse with long puffed sleeves, high ruffled collar, long red flared skirt, coral red maxi skirt with a small cherry print, high waisted skirt, wide dark red belt, short white socks, brown loafers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**itsuki_c2_sonriendo**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, feet slightly apart, centered figure, empty space above the head, nakano itsuki, very long bright red hair, deep crimson red hair, vivid red hair reaching past her waist, long flowing hair, golden star hair clips on both sides of her bangs, blue eyes, gentle polite smile, soft eyes, one hand raised touching a star hair clip, other hand resting on her skirt, cream blouse with long puffed sleeves, high ruffled collar, long red flared skirt, coral red maxi skirt with a small cherry print, high waisted skirt, wide dark red belt, short white socks, brown loafers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**itsuki_c2_sonrojada**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, feet slightly apart, centered figure, empty space above the head, nakano itsuki, very long bright red hair, deep crimson red hair, vivid red hair reaching past her waist, long flowing hair, golden star hair clips on both sides of her bangs, blue eyes, blushing, flustered, eyes looking away, one hand covering her mouth, other arm close to her body, cream blouse with long puffed sleeves, high ruffled collar, long red flared skirt, coral red maxi skirt with a small cherry print, high waisted skirt, wide dark red belt, short white socks, brown loafers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**itsuki_c2_orgullosa** (expresión propia)
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, feet slightly apart, centered figure, empty space above the head, nakano itsuki, very long bright red hair, deep crimson red hair, vivid red hair reaching past her waist, long flowing hair, golden star hair clips on both sides of her bangs, proud dignified expression, eyes closed, chin raised, closed mouth, one hand placed flat on her chest, other arm straight at her side, cream blouse with long puffed sleeves, high ruffled collar, long red flared skirt, coral red maxi skirt with a small cherry print, high waisted skirt, wide dark red belt, short white socks, brown loafers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**itsuki_c2_radiante**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, feet slightly apart, centered figure, empty space above the head, nakano itsuki, very long bright red hair, deep crimson red hair, vivid red hair reaching past her waist, long flowing hair, golden star hair clips on both sides of her bangs, blue eyes, bright happy smile, open mouth, sparkling eyes, both fists held up near her chest in excitement, cream blouse with long puffed sleeves, high ruffled collar, long red flared skirt, coral red maxi skirt with a small cherry print, high waisted skirt, wide dark red belt, short white socks, brown loafers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**Qué vigilar:**
- **El estampado de cerezas** se convierte en otras frutas, en lunares o en manchas, y
  cambia de una expresión a otra. Si en la primera tanda no aguanta, en los cinco
  prompts se cambia `with a small cherry print` por `with small white polka dots`. Todo
  el set lleva lo mismo.
- **La falda** tira a rosa o a magenta, como en su referencia ③, y entonces choca con
  Nino. Tiene que ser rojo coral.
- **El ahoge:** no va en el prompt, porque el token genera dos (GUIA §7). La LoRA suele
  ponerlo; si falta en alguna, se acepta antes que tener dos.
- **Las horquillas** salen amarillo plano o plateadas. Tienen que ser doradas, una a
  cada lado del flequillo.
- **`orgullosa` lleva los ojos cerrados:** `normalizar_sprite.py` no detecta el iris, así
  que hace falta `--ojos x1,y1,x2,y2` a mano (GUIA §5).
- **El pelo** tiene que pasar de la cintura. Si sale por el pecho, añade `very long hair`.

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
| Nino | Corto, por encima del hombro; los mismos lazos que en el Cap. 1. | Blusa blanca de cuello bebé y manga larga con lazo lila; pichi lila #C39BD3 con vuelo a la rodilla; torera de punto ciruela por encima de la cintura con botones lila. | Calcetines blancos con volante y merceditas ciruela |
| Miku | Castaño, media melena; audífonos azules **siempre al cuello**, sobre el cuello alto. | Jersey fino de canalé gris perla de cuello alto; rebeca larga celeste #5DADE2 hasta la rodilla, abierta, mangas hasta media mano; falda plisada azul marino; medias oscuras. | Mocasines azul marino |
| Yotsuba | Corto naranja; lazo verde de orejas de conejo. | Overol corto holgado verde fresco #58D68D (en los sprites sale lima) con tirantes abotonados y peto plano con bolsillo; camiseta blanca holgada de manga larga, remangada; piernas al aire. | Calcetines blancos cortos y zapatillas altas verdes y blancas |
| Itsuki | Rojo, por debajo de la cintura; horquillas de estrella doradas; un ahoge. | Blusa crema de manga larga abullonada y cuello alto de volante; falda larga roja coral #EC7063 de vuelo y talle alto con cerezas pequeñas (plan B: lunares blancos); cinturón ancho rojo oscuro. | Calcetines blancos cortos y mocasines marrones |

**En fila:** torso amarillo / lila / celeste largo / overol verde / falda roja; piernas
pantalón blanco / rodillas / medias oscuras / muslos / falda al tobillo. Si un render
nuevo rompe una de estas dos lecturas, se descarta aunque la cara esté bien.

**Lo que cada LoRA intenta cambiar:** Ichika → vaquero azul o falda verde, el suéter
caído de los dos hombros o de ninguno (hace falta reforzar "right shoulder fully
covered by the sweater" para que se sostenga del izquierdo), pantalón que cierra en
skinny en vez de pierna ancha. Nino → pelo largo, pichi burdeos o el blazer del Cap. 1.
Miku → capucha de la sudadera del Cap. 1, audífonos en las orejas, rebeca y jersey
fundidos. Yotsuba → overol vaquero azul o el chaleco amarillo del uniforme; con ropa
ceñida, el peto marca el pecho. Itsuki → cerezas que cambian de forma, falda rosa o
magenta, dos ahoges.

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
  | Nino | «Pichi y torera»: blusa con lazo lila, pichi lila, torera ciruela | Pelo corto y lazos del Cap. 1 | `c2_arreglandose` |
  | Miku | «Cuello alto y rebeca larga»: jersey gris perla de cuello alto, rebeca celeste hasta la rodilla, falda azul marino, medias oscuras | Audífonos al cuello | `c2_escondida` |
  | Yotsuba | «Overol verde»: overol corto verde, camiseta blanca remangada | Lazo verde | `c2_saludando` |
  | Itsuki | «Cerezas»: blusa crema de volante, falda larga roja con cerezas | Horquillas de estrella y ahoge | `c2_orgullosa` |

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

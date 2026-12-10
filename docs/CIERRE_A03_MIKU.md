# A03 · Sprites de calle de Miku · cierre (10/12/2026)

## 1. Renders elegidos

| Archivo | Render elegido | Semilla | `--ojos` | `--eje` |
|---|---|---|---|---|
| `miku_c2_neutral.png` | 3, tanda con la rebeca corta ya corregida (la 3.ª de neutral) | la del render (apúntala: es la base) | a mano | a mano |
| `miku_c2_sonriendo.png` | 1, única tanda | la de la neutral | a mano | a mano |
| `miku_c2_sonrojada.png` | 1, tanda de manos a la espalda (la 4.ª de sonrojada) | propia (aleatoria) | a mano | a mano |
| `miku_c2_escondida.png` | 4, tanda de cabeza ladeada (la 3.ª de escondida) | propia (aleatoria) | a mano | a mano |
| `miku_c2_radiante.png` | 2, única tanda | la de la neutral | a mano | a mano |

Las semillas de la tabla son las que acordamos; corrige la que hayas puesto distinta.

**`--ojos`:** en las pruebas con tus capturas el detector tomó los audífonos azules por iris.
Se apunta `--ojos x1,y1,x2,y2` (centro de cada pupila, primero la de la izquierda de la
imagen) y `--eje X` (centro de la cadera), siempre sobre el PNG original. Como las
semillas no son todas iguales, cada render lleva sus propias coordenadas. En `escondida`
la cabeza girada junta los ojos: su escala se comprueba contra la neutral (silueta del
pelo y ancho de hombros). Destino: `game/images/sprites/miku_sprites/cap2/`, y después
`limpiar_halo.py` (sin `--solo-halo`).

Pendiente de comprobar en los PNG originales: pelo sin tocar la fila 0 y dedos.

## 2. Desviaciones aceptadas (para pegar en FICHAS_VESTUARIO_CAP2.md)

**Lo que salió en los sprites de Miku (10/12):** por decisión de Adrian la rebeca pasa de
llegar a la rodilla a terminar en la cintura, estrecha, con las mangas hasta la muñeca y
las manos a la vista; el jersey va metido en la falda y es de corte
normal, no holgado. El celeste mide entre #5CAAD0 y #79BFD9 en las
capturas (objetivo #5DADE2). Las medias salen oscuras con tono café y algo translúcidas,
como en el Cap. 1. `sonrojada` cambia a las manos detrás de la espalda, para no
ensancharla ni confundirla con `escondida`; `escondida` va con la cabeza ladeada y una
sola mano subiendo el cuello. No se exigió la misma postura de piernas en las cinco: en la
prueba de normalizado el sprite se corta por encima de la rodilla. `cg_miku_acuario`
sigue con la rebeca larga y el jersey por fuera: queda pendiente retocarlo.

## 3. Correcciones a la ficha de Miku

- §1, tabla de Miku: rebeca a la cintura, mangas hasta la muñeca, jersey por dentro de la
  falda. Quitar «Holgado» y «Hasta la rodilla». El título «rebeca larga» ya no aplica.
- No cambiar: «se toca la manga», «se sube el cuello» y «se cierra la ropa» siguen
  funcionando con la rebeca corta.
- Quitar `headphones resting on collarbone` (probable causa del collar de perlas).
- Quitar los tokens de largo de rodilla y `hands half hidden in the sleeves`.
- «Qué vigilar → La silueta, contra el CG»: ya no manda el CG.
- El negativo de emergencia lleva `skirt below the knee` y `oversized baggy cardigan`,
  que siguen valiendo; no hizo falta usarlo.
- Sustituir los cinco prompts por los del apartado 5.

## 4. Otros documentos

**GUIA_ARTE §2, fila de Miku (columna de vestuario):**

```
Jersey de canalé gris perla de cuello alto, metido en la falda; rebeca celeste #5DADE2 corta, a la cintura, abierta y estrecha, mangas hasta la muñeca; falda plisada azul marino por encima de la rodilla; medias oscuras.
```

**GUIA_ARTE §2, «En fila»:** cambiar `celeste largo` por `celeste corto sobre gris`.

**GUIA_ARTE §2, «Lo que cada LoRA intenta cambiar» (Miku):**

```
Miku → capucha de la sudadera del Cap. 1, audífonos en las orejas o subidos a la cara por las manos, rebeca que se alarga y mangas que tapan las manos, collar de perlas (con `collarbone` en el prompt).
```

**CAP2_DEFINICION §10, fila de Miku:**

```
| Miku | «Cuello alto y rebeca»: jersey gris perla de cuello alto, rebeca celeste corta a la cintura, falda azul marino por encima de la rodilla, medias oscuras | Audífonos al cuello; los dos ojos a la vista | `c2_escondida` |
```

## 5. Prompts finales

LoRA: 中野三玖 アニメ(サンプル)Tsubaki.2バージョン · 0.8 · Tsubaki.2 Standard · 768×1280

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

**miku_c2_escondida**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, body facing the viewer, head turned to one side, face in three quarter view, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, centered figure, zoomed out, wide white margin above her hair, white space below her shoes, nakano miku, slender build, medium length brown hair, chestnut brown hair, long straight bangs, both eyes clearly visible, blue eyes, shyly turning her face away, eyes glancing sideways at the viewer, blushing, one hand holding the turtleneck collar up over her mouth and nose, fingers gripping the collar fabric in front of her mouth, mouth and nose hidden behind the collar, other arm hanging straight down at her side, blue headphones around neck, headphones sitting low on her shoulders, headphones far below her chin, narrow relaxed shoulders, plain light grey ribbed turtleneck sweater, solid light grey knit, one uniform colour across the whole sweater, simple vertical ribbed texture, neat regular fit, ribbed sweater tucked into the skirt waistband, short open knitted cardigan in medium sky blue, azure blue knit, waist length cardigan, cardigan hem ending at her waist, slim fitted cardigan, cardigan lying close against her sides, smooth thin knit, natural shoulder seams, close fitting narrow sleeves, sleeves ending at her wrists, navy blue pleated skirt, short pleated skirt, skirt fully visible below the cardigan, skirt hem ending above her knees, opaque black pantyhose, solid black tights, dark tights covering her legs all the way from the skirt down to her shoes, navy blue loafers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

**miku_c2_radiante**
```
masterpiece, best quality, official anime screencap, go-toubun no hanayome style, visual novel character sprite, 1girl, solo, only one person in the entire image, standing, front view, facing the viewer, full body, full body shot from head to feet, feet fully inside the frame, standing straight, legs straight, feet slightly apart, symmetrical upright stance, both legs parallel, weight evenly on both feet, centered figure, zoomed out, wide white margin above her hair, white space below her shoes, nakano miku, slender build, medium length brown hair, chestnut brown hair, long straight bangs, both eyes clearly visible, blue eyes, blue headphones around neck, headphones resting on the turtleneck collar, bright open smile, happy shining eyes, head tilted slightly, both hands holding the headphones around her neck, elbows close to her body, narrow relaxed shoulders, plain light grey ribbed turtleneck sweater, solid light grey knit, one uniform colour across the whole sweater, simple vertical ribbed texture, neat regular fit, ribbed sweater tucked into the skirt waistband, short open knitted cardigan in medium sky blue, azure blue knit, waist length cardigan, cardigan hem ending at her waist, slim fitted cardigan, cardigan lying close against her sides, smooth thin knit, natural shoulder seams, close fitting narrow sleeves, sleeves ending at her wrists, navy blue pleated skirt, short pleated skirt, skirt fully visible below the cardigan, skirt hem ending above her knees, opaque black pantyhose, solid black tights, dark tights covering her legs all the way from the skirt down to her shoes, navy blue loafers, plain white background, pure white background, evenly lit figure, flat studio lighting, clean lineart, soft anime shading, natural hands with five fingers
```

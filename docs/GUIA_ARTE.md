# Guía de arte — The Fifth Choice

Todo lo aprendido generando el arte del Prólogo y del Capítulo 1. **Es transversal**:
aplica a los capítulos que quedan. Leer antes de generar cualquier imagen nueva.

---

## 1. Plataformas y configuración

**PixAI** para generar y **Gemini** o **ChatGPT** para composiciones y correcciones locales
sobre imágenes ya generadas. PixAI en cuenta gratuita: 10.000 créditos diarios
que no caducan.

- **Modelo base por defecto: Tsubaki.2.**
- El LoRA debe coincidir con el modelo base o no hace nada y gasta créditos en
  silencio. Es el fallo más caro de la plataforma.
- **Tsubaki.2 se cobra por nivel de calidad, y el campo negativo viene con el
  nivel.** No depende del modelo base, como se creyó hasta el 06/12/2026; la idea
  de que «la cuenta gratuita no tiene negativo» venía de los niveles bajos.

  | Nivel | Coste | Qué da |
  |---|---|---|
  | Lite | 3.200 | Base. **Solo campo de prompt positivo.** Para tandas de prueba |
  | Standard | +1.000 → 4.200 | Más calidad y velocidad. Sigue sin campo negativo |
  | **Pro** | **+4.600 → 7.800** | **Añade el campo negativo** y sube detalle y refinado |
  | Ultra | +4.800 → 8.000 | Máximo detalle |

- **Qué nivel para qué:** tandas de prueba y descartes en **Lite**. **Sprites en
  Standard**: fondo blanco liso y figura plana, y lo que los rompe se arregla
  repitiendo el render. **CG en Pro**: ahí el negativo sí trabaja, porque hay
  fondo, luz y un primer plano que el positivo no puede acotar. Excepción: si en
  un set de sprites aparece **un elemento inventado** que el positivo no puede
  quitar (a Miku le salió un corazón malva en el pecho en dos tandas seguidas),
  sale más barato subir ese set a Pro que tirar tandas de Standard.
- **Con campo negativo, úsalo para lo que el positivo no puede:** elementos
  inventados (estampados, una segunda prenda, una segunda figura), la deriva al
  uniforme del Cap. 1, el pecho marcado bajo una prenda holgada, la cara del
  protagonista y el viraje de color de la escena. Base siempre útil:
  `handcuffs, chains, jewelry, frame, border, multiple views, 2girls, dark skin`.
- **Sin campo negativo (Lite y Standard), todo va en positivo y describiendo el
  resultado visible**, nunca lo que se quiere evitar.
- **Si el campo viene relleno, borra `simple background`, `transparent background`
  y `cropped`.** En sprites los dos primeros pelean con el fondo blanco liso y el
  tercero con el cuerpo entero; de ahí salían los marcos decorativos y los textos
  japoneses de la nada. En un CG hay que borrarlos igual, y por el motivo
  contrario: ahí sí queremos fondo descrito y primer plano cortado por el borde.
- Tsubaki.2 no tiene pasos ni CFG que tocar. Las palancas son **el prompt, la
  semilla y el nivel**.

### Compatibilidad de LoRA y modelo base

- **Tsubaki.2 es SD 1.5.** El LoRA de serie de Gotoubun es de esta familia.
- **Los LoRA marcados «Illustrious XL» son SDXL.** Con Tsubaki.2 no hacen nada.
  PixAI autoselecciona **Haruka v2** (SDXL) al cargarlos: no es coincidencia
  exacta pero sí compatible, aunque el LoRA rinde por debajo de su valor nominal.
  Por eso el de Raiha se usó a 0.85 y no a 0.75.
- **Haruka v2 cuesta 3.600 por tanda de 4 a 1280×720, con el campo negativo incluido** (A28, 30/12/2026;
  28 pasos, Euler a, CFG 5): menos de la mitad que un CG en Tsubaki.2 Pro.
- **Al cambiar de base se pierde el LoRA de serie**, que es de Tsubaki. Con un
  LoRA de personaje Illustrious se va sin LoRA de serie; el de personaje ya trae
  su estilo dentro.

### LoRA de personaje encontrados

| Personaje | LoRA | Base | Fuerza |
|---|---|---|---|
| Ichika | 中野一花 サンプル(アニメ)Tsubaki.2バージョン | Tsubaki.2 nativo | 0.8 |
| Nino | 中野二乃 アニメ(サンプル)Tsubaki.2バージョン | Tsubaki.2 nativo | 0.8 |
| Miku | 中野三玖 アニメ(サンプル)Tsubaki.2バージョン | Tsubaki.2 nativo | 0.8 |
| Yotsuba | 中野四葉 サンプル(アニメ)Tsubaki.2バージョン | Tsubaki.2 nativo | 0.8 |
| Itsuki | 中野五月 サンプル(アニメ)Tsubaki.2バージョン | Tsubaki.2 nativo | 0.8 |
| Raiha | «Raiha Uesugi - The Quintessential Quintuplets», trigger `raihau, hair bow, striped shirt, blue overalls` | Illustrious XL → usar Haruka v2 | 0.7 – 0.85 |
| Futaro (protagonista) | Existe en PixAI (dato de Adrian, 17/12/2026). Nombre: ____ | ____ | ____ |

**Raiha, lecciones de A13a (24/12/2026):**
- Haruka v2 con su LoRA: 0.85 en el sprite y 0.7 en el chibi.
- El prompt empieza por `single character, 1girl, solo, only one person in the entire image`, y el negativo lleva `2girls, multiple girls, clones, side by side`. Aun así suele duplicarla: si las figuras no se tocan, se separa una y sirve.
- Nunca escribir `camera` en el positivo: dibuja cámaras. `sparkling eyes` dibuja destellos.
- La coleta sale hacia cualquier lado aunque se pida: se voltea la imagen.
- Iconos: Tsubaki.2 Standard, LoRA de serie a 0.3, 1:1 y fondo verde liso, porque el papel claro se pierde sobre blanco. No pedir títulos: inventa palabras.
- La libreta del icono de Itsuki (tapa roja, espiral arriba, una página) no cambia, pero no es la de los CG de su cita (A10): ahí es pequeña, de tapa roja lisa, sin espiral, y se abre como un libro.
- El filo claro entre mechones no sale solo con `--tenir-borde`: en A13a se limpió además con un script
  de una sola vez (no está en `herramientas/`). Repetir los comandos no da el mismo PNG.

Las cinco hermanas tienen LoRA propio y **nativo de Tsubaki.2**: enganchan a su
valor nominal sin subirles la fuerza, al contrario que Raiha. Con LoRA de
personaje nativo la semilla deja de ser crítica para mantener el parecido entre
expresiones — conviene apuntarla igual, pero ya no obliga a rehacer sets enteros.

Con LoRA de personaje **hay que quitar la redundancia del prompt**, no sumarla:
competir con él es lo que rompe el parecido. El de Raiha trae los ojos turquesa
y el lazo lila del anime, y son el canon: no se corrigen.

**Futaro sí tiene LoRA de personaje en PixAI** (17/12/2026; hasta hoy aquí ponía que
no). Adrian quiere generar varias tandas con él para el personaje que el jugador va a
diseñar. **Las reglas del protagonista no cambian por esto:** se sigue encuadrando de
espaldas, desenfocado y cortado por el borde (§7). Todos los CG hechos hasta A07 van sin
su LoRA; sin ella, de frente sale como silueta negra.

### Pesos de LoRA — ya calibrados

| Caso | LoRA de serie | LoRA de personaje |
|---|---|---|
| Sprite individual de una hermana | **Ninguno** | 0.8 |
| CG individual | 0.3 | 0.7 – 0.8 |
| CG de grupo con las cinco | 0.3 | Ninguno |
| Maruo u otro adulto masculino | 0.1 | Ninguno |

- Los sprites de las hermanas se generan **solo con su LoRA de personaje**. El
  de serie encima metería un cambio de estilo justo en la hermana que se intenta
  emparejar, y el de personaje ya trae su propio estilo dentro.
- **0.3 es el techo del LoRA de serie.** Por encima aparece un artefacto
  constante: una banda blanca sobre el fleco. Si reaparece a 0.3, bajar a 0.2.
  **Cuidado con confundirlo con el brillo canónico.** Las hermanas llevan una
  hilera de rayas crema cruzando el flequillo que **no** es ese artefacto: es el
  brillo que trae su LoRA de personaje y la firma visual de §7. Se comprueba en
  un segundo mirando un sprite, que se genera **sin** LoRA de serie: si la banda
  también está ahí, es canon y no se toca ni se mete en el negativo. Comprobado
  con Ichika el 06/12/2026.
- **Sí se apilan LoRAs** (serie + personaje) para figuras individuales. Lo que
  no se puede es aplicarlos **por región**: en un CG de grupo contaminan a las
  cinco, así que en grupo se va solo con el de serie y se describe a cada
  hermana **por rasgos, no por nombre**.
- Con Maruo, el LoRA de serie a 0.2–0.3 le feminiza y envejece el rostro, le da
  volumen al pelo y le contagia ojos azules. A 0.1 se comporta.

---

## 2. Referencia de vestuario y pelo

**Obligatoria para cualquier arte nueva.** Si no está escrito, cada render les
pone otra ropa.

Un solo atuendo por hermana: el uniforme escolar, también dentro del
departamento. Ahorra un set entero de cuerpos y nadie lo cuestiona. Pero **el
uniforme no es igual entre las cinco**: lo único común es la falda verde
plisada, y esa diferencia es justo lo que las hace distinguibles en pantalla.
Ichika va sin blazer para no parecerse a Nino, que es la única con blazer.

| Hermana | Pelo | Vestuario |
|---|---|---|
| Ichika | Corto rosa pálido, flequillo en mechones separados de largo desigual con las puntas hacia dentro, silueta redondeada que se ahueca a los lados de la cara. Sin lazos. | Camisa blanca, suéter amarillo atado a la cintura, falda verde plisada. Sin blazer. |
| Nino | Corto, rosa más oscuro y apagado, lazos negros con verde a ambos lados de la cabeza. | Blazer azul marino con ribete blanco, camisa blanca abotonada, calcetas blancas altas. |
| Miku | Castaño, media melena. | Sudadera azul claro con capucha y cremallera, **audífonos azules colgados del cuello, nunca puestos**, medias oscuras. Sin blazer. |
| Yotsuba | Corto naranja, cinta verde en la cabeza. | Chaleco amarillo, camisa blanca de manga corta, lazo verde a cuadros. |
| Itsuki | Rojo intenso, muy largo (por debajo de la cintura), pasadores de estrella amarilla, un ahoge. | Chaleco rojo, camisa blanca de manga corta. Sin blazer. |

| Personaje | Pelo | Vestuario |
|---|---|---|
| Futaro | Negro corto, con un mechón levantado. | **Cárdigan gris claro abierto**, manga larga, camisa blanca de cuello debajo, pantalón azul marino. No es el blazer azul de las hermanas: son prendas distintas y no hay que mezclarlas. |
| Isanari | Rubio arena apagado, corto y en pinchos, gafas de sol apoyadas en la cabeza (en las dos expresiones). Ojos verdes. Atlético, brazos marcados. | Camiseta gris oscuro de manga corta, cinturón marrón, pantalón beige, zapatos marrones. |
| Raiha | Pelo negro con tinte azul marino, muy largo, flequillo recto, coleta alta que sube y se curva hacia un lado, lazo lila pequeño en la base. **Ojos turquesa, piel clara.** | Camiseta de rayas blancas y rosa coral de manga corta, overol vaquero azul con bajos remangados, sandalias. |

La marca en negrita de Raiha es una corrección que costó tandas: el modelo tira a
oscurecerle la piel y no cede sin tokens redundantes.

**Miku es la única que no va de uniforme**, y es decisión de guion, no límite de
la herramienta: la separa del bloque de hermanas justo en las escenas donde el
bloque es el problema. Sus audífonos van **siempre al cuello**. Subírselos es un
gesto narrativo —así cierra la puerta cuando alguien se acerca— y si un render se
los pone en las orejas, el gesto deja de existir y hay líneas de diálogo que
dejan de tener sentido. `headphones around neck, headphones resting on
collarbone, not wearing headphones on ears`.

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
| Itsuki | Rojo, por debajo de la cintura; horquillas de estrella doradas; un ahoge. | Blusa crema de manga larga abullonada y cuello alto de volante; falda larga roja coral #EC7063 de vuelo y talle alto con cerezas pequeñas (en los sprites sale coral algo más claro, y el bajo, a veces a media pantorrilla; no se ve en el juego); fajín ancho rojo oscuro anudado con lazo delante. | Calcetines blancos cortos y mocasines marrones |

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
magenta, dos ahoges, fajín en lugar de cinturón (se acepta), falda midi, ahoge que toca el borde de arriba, falda que vuela hacia un lado, proporción cabeza/cuerpo distinta entre renders.

**Set de sprites de calle** (`<h>_sprites/cap2/<h>_c2_<expresión>.png`): `c2_neutral`,
`c2_sonriendo`, `c2_sonrojada`, la propia y `c2_radiante`. Propias: Ichika `c2_guino`,
Nino `c2_arreglandose`, Miku `c2_escondida`, Yotsuba `c2_saludando`, Itsuki
`c2_orgullosa`. Solo LoRA de personaje a 0.8, sin LoRA de serie, misma semilla para
las cinco expresiones de una hermana, cuerpo entero y sin inclinarse (`leaning` dobla
las rodillas). Prompts completos: `docs/CAPITULO_2/FICHAS_VESTUARIO_CAP2.md`.

---

## 3. Estándar del set de sprites — cerrado, no cambiar

Toda expresión nueva tiene que salir con estas cuatro constantes o rompe la
continuidad del elenco:

- Lienzo **760 × 930 px**, PNG RGBA con transparencia real.
- Línea de ojos en la fila **y = 199**.
- Distancia interpupilar (IPD) ya escalada: **77,2 px**.
- Eje horizontal: **el centro de la falda** (eje del cuerpo), no el centro del
  bounding box, porque los brazos y el pelo suelto lo desplazan.

**Nombrar por expresión, nunca por rol.** La cara en reposo es `neutral` aunque
parezca aburrida o seria. Con el nombre puesto por lo que transmite, la primera
vez que haga falta la emoción de verdad no queda hueco: pasó con
`itsuki_neutral2` y volvió a pasar con `miku_aburrida`. Y en la declaración de
Ren'Py la expresión va como atributo con espacio, no con guion bajo — ahí está
explicado en `GUIA_RENPY.md`.

La normalización se hace **por distancia interpupilar**, lo único que no depende
del peinado, la pose ni los accesorios. Normalizar por altura de lienzo o por
bounding box fue el error original: las cinco medían 630×930 pero cada una estaba
a una escala distinta por dentro y en pantalla no parecían quintillizas.

### Escalas aplicadas

| Render | IPD crudo | Escala |
|---|---|---|
| `miku_neutral` (antes `miku_aburrida`) | 73,9 | 1,045 |
| `itsuki_molesta` | 60,8 | 1,270 |
| `yotsuba_sonriendo` | 76,4 | **1,011** |
| `nino_neutral` | 71,3 | 1,083 |
| `ichika_neutral` | 68,1 | 1,134 |
| `ichika_sonriendo` (ojos cerrados) | 105,8 | 0,730 |
| `itsuki_sorprendida` | 63,9 | 1,209 |
| `itsuki_timida` | 61,6 | 1,254 |
| `itsuki_sonriendo` | 53,9 | 1,431 |
| `itsuki_neutral` | 48,7 | **1,584** |

**Corrección del 26/11/2026.** Medidas en pantalla con el mismo detector de iris,
`itsuki_neutral` daba IPD 72,4 (con su `zoom 1.01`, 73,1) e `itsuki_timida` 72,8:
un 5–6 % más pequeñas que el resto del elenco (77 ± 2). Se reescalaron ×1,066 y
×1,060 **alrededor de la línea de ojos y del eje de la falda** (los ojos siguen a
729 px del borde de abajo), con filas extra arriba para que no se corte el ahoge:
lienzos de 760 × 946 y 760 × 945. Ahora miden 77,3 y 77,6.
Se quitaron los `zoom` propios de `00_definiciones.rpy` (Itsuki neutral 1.01 y
sonriendo 1.02; Yotsuba incomoda 0.99 y seria 0.98): con `pj` anclado abajo, un
zoom sube o baja los ojos (1.06 los subiría 44 px). **No corrijas el tamaño con
`zoom` en Ren'Py: corrige el PNG alrededor de los ojos.**

**Generar en vertical 768 × 1280 importa mucho.** Yotsuba y Nino vinieron así y
salieron a escala 1,01 y 1,08, prácticamente sin reescalar. Las cuatro de Itsuki
vinieron apaisadas a 1280 × 720 y necesitaron hasta 1,58 de ampliación. Se
compensa con realce con umbral, pero la resolución perdida no vuelve.

**Ojos cerrados: el arco del `^_^` engaña.** En `ichika_sonrisa` los centroides
de los arcos quedan más separados que las pupilas y sobreestiman el IPD un 10 %.
Se calibró comparando el perfil de silueta del pelo contra su propio neutral,
hasta dar con 0,730. Si vuelve a pasar, ese es el método.

El margen superior de 199 px lo fija el lazo de Yotsuba, el accesorio más alto
del elenco. El corte inferior lo fija Itsuki.

### Personajes que no miden lo que las hermanas

Normalizar por IPD iguala el **tamaño de la cabeza**, no la altura. Para un
adulto y una niña hay que mover además la línea de ojos, o los tres acaban con
la cara a la misma altura y la diferencia de estatura no existe.

Partiendo del set (IPD 77,2 con los ojos en 199) y de las alturas 178 / 165 / 138
cm, la escala del juego sale a **7,44 px por centímetro** y el suelo cae en la
fila 1348, muy por debajo del lienzo.

| | escala | fila de ojos | IPD final |
|---|---|---|---|
| Hermanas | referencia | 199 | 77,2 |
| Isanari | render completo (ver abajo) | 119 neutral, 129 sonrisa | ≈54 |
| Raiha | por altura | **388** | **68,3** |

A las hermanas y a Raiha el lienzo las corta a la misma altura física del suelo, unos 56 cm.
Eso es media pantorrilla en un adulto y por encima de la rodilla en una niña, que
es lo que pasaría en una foto real: la línea de corte es del encuadre, no del
personaje.

Tres cosas que no conviene volver a discutir:

- **Raiha no se normaliza por IPD.** Misma distancia entre pupilas significa misma
  cabeza, y una niña con cabeza de adolescente queda flotando respecto al suelo.
  Su IPD se deriva de la altura una sola vez (68,3) y se aplica igual a sus cuatro
  expresiones, para que la cara no cambie de tamaño al alternarlas.
- **Isanari va entero, no por IPD (v1.1).** Sus renders llegan encuadrados por
  encima de la rodilla y con la cabeza más pequeña respecto al cuerpo que las
  hermanas: forzar la IPD 77,2 lo dejaba enorme, ancho y con las piernas y el
  pelo cortados. Se mete el render completo a escala 0,665 y, para que se vea más
  alto sin ensancharlo, se estira solo el pantalón bajo las manos (`--alargar`).
  La sonrisa lleva 10 px más porque en su render la cabeza y el cinturón están
  más abajo: así ojos y cinturón coinciden al alternarlas.
- **No cortar nunca el pelo.** Si no cabe, el lienzo crece o baja la escala.

Receta (desde `herramientas/`):

```
python normalizar_extra.py isanari_neutral.png   ..\game\images\sprites\isanari_sprites\isanari_neutral.png --personaje isanari --ojos 535,170,617,168     --eje 568.5 --entero 0.665 --pelar 3 --alargar 50
python normalizar_extra.py isanari_sonriendo.png ..\game\images\sprites\isanari_sprites\isanari_sonrisa.png --personaje isanari --ojos 532.5,188,611,180 --eje 576.5 --entero 0.665 --pelar 3 --alargar 60
```

Lienzos finales: neutral 760 × 980, sonrisa 760 × 990.

Después quedan los huecos blancos entre los dedos (el fondo del render mide ~252
y no llega al umbral). Se borran con `borrar_en_puntos()` de `limpiar_halo.py` en
(220,734) y (538,744) en el neutral y (223,738) y (532,745) en la sonrisa, y un
borde de 1-2 px claros alrededor.

---

## 4. Recorte y limpieza de sprites

### Huecos blancos: fondo o ropa

Al recortar hay que decidir qué blanco encerrado es fondo (transparente) y cuál es
ropa (opaco). El criterio del entorno no vale: el hueco entre los dedos está
rodeado de piel igual que la raya de la camiseta lo está de tela.

La primera regla fue la pureza, y **no basta**. Con Ichika borraba su camisa
entera: mide 250,9–254,5 de pureza, exactamente lo mismo que el fondo, y los dos
parches del pecho (4151 y 3913 px) cumplían el umbral al pie de la letra.

**El discriminante que sí funciona es el color del contorno.** Un hueco de fondo
está rodeado de piel o pelo, que son cálidos; la ropa blanca y sus sombras son
frías. Un hueco encerrado se borra solo si cumple **las dos** condiciones:

- **Pureza media ≥ 253,5**, y
- **calidez del contorno (r − b) ≥ 20**.

Separación medida: hueco de pelo de Itsuki 254,8 / +66. Camisa de Ichika 253,7 /
+4. Dientes 250,9, protegidos por el filtro de pureza. No está al límite.

**El filtro de lineart del contorno se mide por luminancia, no por canal mínimo.**
Descartar la lineart con `min(r,g,b) > 120` parece razonable hasta que llega el
pelo rojo de Itsuki, cuyo canal mínimo ronda 70–111: el contorno entero se
descartaba y le quedaba un parche blanco de 3445 px, visible a leguas. Con
`media > 70` se quita la lineart negra sin tocar el pelo saturado. Área mínima
del hueco: 40 px.

**Excepción conocida — Yotsuba.** Su paleta es amarillo, naranja y verde, así que
su cuello blanco está pegado al chaleco amarillo y mide cálido igual que el pelo.
La regla no puede distinguirlos y le comió una tira del cuello. Sobre un PNG ya
recortado hay que usar `--solo-halo`; desde el render original sí funciona bien.

### Halo blanco del contorno

Los recortes binarios dejan los píxeles del borde con el blanco del fondo mezclado
dentro del color, y al componer sobre el fondo oscuro del apartamento se ve un
contorno lechoso. Yotsuba lo tenía: sus píxeles de borde promediaban RGB
(206, 190, 183).

Se corrige por **desmatteado**. El píxel guarda `C = a·C_real + (1−a)·255`, así
que se despeja `C_real`. No hace falta filtrar por color: si el píxel es blanco
de verdad, quitarle el blanco devuelve blanco. Solo se excluyen los alphas por
debajo de 0,28, donde la división amplifica el ruido.

**Y al escalar hay que premultiplicar el alpha.** Si se reescala el RGBA sin
premultiplicar, Lanczos mezcla el RGB de los píxeles transparentes —que sigue
siendo el blanco del fondo— dentro del borde.

**Aviso para no perder el tiempo:** la línea clara fina entre los mechones **no es
halo, es el dibujo**. Escaneando el render crudo aparece un píxel en
(207, 168, 169) entre dos valores de rojo oscuro. Es la separación de mechones que
dibuja el modelo. Si se intenta quitar, se rompe el pelo.

**Filo blanco casi opaco en renders con el fondo quitado por IA (Nino, A04, 12/12/2026).**
El recorte por IA dejó 2-3 px de blanco con alfa 140-210 alrededor de todo el contorno,
muy visible en el pelo coral. Ni el desmatteado ni `--tenir-borde` lo quitan: con alfa ≥ 200
el píxel cuenta como sólido y el teñido lo vuelve a pintar de blanco. Lo que funcionó, sobre
la salida de `limpiar_halo.py`:

1. Se borran los píxeles blanquecinos (luminancia > 200, saturación < 15, alfa < 240)
   **conectados al fondo** transparente. El blanco interior (cuello, dientes, brillos) es
   opaco y no se toca.
2. El anillo semitransparente que queda (alfa < 230) se tiñe con el color del píxel bueno
   más cercano (opaco y no blanquecino), conservando su alfa: el borde sigue suave.
3. **Estructuras finas protegidas con máscara**: lo que no sobrevive a una apertura de 7 px y
   tiene núcleo oscuro (las antenas de Nino, puntas de cintas y de mechones), más 2 px
   alrededor. Ahí no se borra nada: el filo se desmattea contra blanco con el color del
   núcleo (`alfa' = alfa·(255−lum)/(255−lum_núcleo)`), así que sobre blanco la línea queda
   idéntica y sobre oscuro pierde el filo. Se comprueba que la punta de cada antena sigue en
   la misma fila.
4. La neblina blanca que el recorte deja suelta junto a las antenas (alfa bajo, fuera de la
   máscara) se borra.

El interior de estos recortes mide alfa 254, no 255: al terminar se sube a 255.

**Repaso a mano de los sprites del Cap. 2 (Adrian, 31/12/2026).** Quitó lo blanco que los scripts no
alcanzaban en los 25 `c2` y en `raiha_emocionada.png`: el filo de las antenas de Nino, los huecos entre
mechones de Itsuki y motas sueltas lejos del cuerpo. Lienzo, altura del cuerpo y pose no cambian. **Los del
repo son ya los buenos:** si se vuelve a pasar `normalizar_sprite.py` o `limpiar_halo.py` desde el render, se
pierde el repaso.

---

## 5. Herramientas de post

Scripts de Python en `herramientas/`, **fuera de `game/`**. No son scripts
de Ren'Py. Requieren Python de python.org con `pillow`, `numpy` y `scipy`.

| Script | Qué hace |
|---|---|
| `normalizar_sprite.py` | Recorta el fondo y normaliza un sprite de hermana al estándar del set. Opciones: `--ojos`, `--eje`, `--huecos`, `--sin-huecos`. |
| `normalizar_estirado.py` | `normalizar_sprite.py` + encogido o estirado solo vertical del cuerpo desde una fila (`--corte`, `--factor`), en un único remuestreo desde el original. Con `--factor 1` da lo mismo que `normalizar_sprite.py`. |
| `limpiar_halo.py` | Sobre un sprite **ya normalizado**: desmatteado del contorno y borrado de huecos encerrados. `--solo-halo` para Yotsuba. `--tenir-borde` quita el filo plateado de los renders con fondo ya quitado por IA (Ichika Cap. 2); `--pelar` lo quita pero deja el borde dentado. |
| `normalizar_extra.py` | Lo mismo para Isanari y Raiha. Raiha por altura con su fila de ojos; Isanari con `--entero`, `--pelar` y `--alargar` (sección 3). |
| `escalar_cgs.py` | Pasa un lote de CG y fondos a 1920×1080 con Lanczos y WebP 95. Realce de nitidez **solo a las fuentes JPEG** y con umbral. |
| `generar_ui.py` | Genera los PNG de la interfaz en `game/ui/` (cajas, cintas, tarjetas, iconos, decoración por hermana). Ver `GUIA_UI.md` |
| `generar_logo.py` | Arma el logo del menú con los sprites `neutral` de las hermanas; con `cap2`, el del Cap. 2 (§10) |
| `recortar_icono.py` | Recorta un objeto sobre verde liso a un icono 512×512 RGBA, lado mayor 480 px (A13a y A26). |
| `recortar_menu.py` | Quita el fondo y recorta al contenido un sprite del menú (cuerpo completo) |
| `quitar_fondo_ia.py` |	Quita el fondo de un render con rembg (modelo de anime). Flujo: este → `normalizar_sprite.py` → `limpiar_halo.py --solo-halo` |
| `generar_fondos_collage.py` |	Fondos de pétalos del collage del beat casa, 1920×1080 WebP 90; con `album`, los de la víspera del Cap. 2 |
| `generar_album_cumple.py`, `generar_regalos_cumple.py` | Álbum de los cumpleaños y cajas de regalo del Cap. 2 (`game/ui/album/album_cumple_*` y `regalo_*`). Con playwright y pillow; los dos, en la misma carpeta |
| `generar_album_siguiente.py`, `generar_regalos_papa.py` | La página del 15 de abril (`album_cumple_siguiente.webp`) y los cinco regalos de Maruo (`regalo_papa_*`), en la misma carpeta que los dos anteriores. La máscara de la foto (`album_cumple_foto_mascara.png`) no tiene generador |
| `componer_vispera/` | Compone `bg_sala` y los 4 CG de la víspera (A28) con los renders de `renders_crudos/a28/`, que no están en el repo: `python componer.py`. Con `opencv-python`, `numpy`, `pillow`, `scipy` y `cairosvg`. En `comun.py`, `caja()` dibuja los regalos de campanitas en perspectiva: sirve para otros CG con los mismos regalos. Aparte, `relojes.py` cambia la hora del reloj de `bg_sala` (recortes `images/bg/sala_reloj_*.webp`) sin necesitar los renders, solo con `numpy` y `pillow` |
| `ajustar_transiciones.py` |	Cambia `fade` por `dissolve` en BG↔CG y escenas seguidas. Solo informa; `--aplicar escribe` |

```
python normalizar_sprite.py entrada.png salida.png
python limpiar_halo.py entrada.png salida.png [--solo-halo]
```

**Detección de ojos: `normalizar_sprite.py` busca iris azul.** Isanari los tiene
verdes y Maruo negros. `normalizar_extra.py` no detecta nada: exige
`--ojos x1,y1,x2,y2` con las coordenadas de las pupilas en el original. Con los
ojos cerrados la detección también falla.

Dos trampas ya resueltas en la detección: el umbral del azul subió a `b−r > 60` y
`b−g > 50`, y la búsqueda se restringe al 42 % superior de la figura. Con el
umbral flojo, los brillos azules del blazer de Ichika eran más grandes que su iris
y ganaban por tamaño: su neutral medía IPD 184 en vez de 68.

**Extensión inferior automática:** si el render venía cortado por el borde del
frame y al normalizar el contenido se queda hasta 30 px corto, el script prolonga
la última fila. Ahí solo hay pierna y el corte lo marca el encuadre. Es lo que
resolvió el problema de los 24 px de `itsuki_timida`.

Si se tiene el render original, siempre es mejor volver a pasar
`normalizar_sprite.py` que usar `limpiar_halo.py`: trabaja antes de recortar y
escalar, y el resultado es más limpio.

**Saturación de referencia del set:** los CG aprobados están entre **68 y 84** de
saturación media. Los que salgan muy por debajo se corrigen en el escalado, no
regenerando — salvo que el contenido justifique el color bajo.

---

## 6. Prompting

### Fórmula que funciona — bloques en este orden

1. `single seamless illustration, one continuous frame, widescreen visual novel CG, masterpiece, best quality, official anime screencap, go-toubun no hanayome style`
2. **Encuadre** — hay que forzarlo con tokens redundantes; el modelo tiende al
   plano medio centrado y a la figura de pie.
3. **Personaje** — `1girl, solo, only one person in the entire image` + nombre +
   rasgos + expresión.
4. **Pose y vestuario.**
5. **Background** — copiar literal entre CG para mantener la continuidad.
6. **Iluminación** + `deep focus, entire scene in sharp detail, clean lineart, natural hands with five fingers`.

### Reglas aprendidas

- **Nunca escribir «without X» ni «no X»**: el modelo ignora la negación
  gramatical y genera X. Nombrar lo que no quieres es pedirlo.
- **Excepción:** las etiquetas tipo danbooru sí funcionan aunque suenen a
  negación (`no humans`, `plain hair with no ribbons`). Son etiquetas entrenadas.
- Los descriptores difíciles (largo de pelo, estar sentada, expresión no
  sonriente) necesitan **2–3 tokens redundantes distintos**.
- Para expresiones serias funcionan mejor los conceptos en positivo
  (`calm neutral`, `subdued`, `closed mouth`) que las negaciones.
- Generar tandas de prueba con **steps bajos** antes de gastar créditos.

### Plantilla para fondos

```
masterpiece, best quality, absurdres, scenery, indoors, no humans,
[DESCRIPCIÓN DE LA ESCENA],
soft lighting, bright colors, pastel colors, soft shading,
detailed background, anime background art, wide shot
```

El que hace el trabajo es `no humans`. Si aun así se cuela una figura, reforzar
en positivo (`empty room, unoccupied, scenery only`) o cambiar la semilla.

Para el cuarto de Futaro añadir: `sparse room, bare walls, worn furniture, old
books, shabby, few belongings`. Los generadores tienden a hacer habitaciones
demasiado acogedoras, y la casa es de una familia que cuenta el dinero.

### Bloque de fondo del departamento

Copiar **literal** entre CG donde se ve la sala completa. Versión luz de tarde:

```
indoors, double height loft apartment living room, exposed red brick wall,
black metal staircase with glass railing leading to a second floor landing,
long horizontal built in aquarium glowing under the staircase, green aquatic
plants and a fish inside the tank, dark wooden cabinets covering the back wall,
white leather three seater sofa with cushions, low dark wood coffee table,
white shaggy rug, black leather armchair, small round table lamp,
dining table with dark chairs behind the sofa, kitchen counter on the right
with hanging pendant lights, dark hardwood floor, floor to ceiling window on
the left, low wide steps beside the window, dark wooden interior door in the
back wall,
warm late afternoon sunlight streaming through the tall window, long light rays
across the floor, soft warm shadows, teal glow from the aquarium, soft shading,
anime background art
```

**Noche:** el ventanal es lo único que delata la hora. Si el encuadre apunta a la
pared del fondo, el ventanal queda fuera de plano y el interior puede estar bien
iluminado sin contradecir la noche. El segundo párrafo pasa a:

```
warm interior lighting, all indoor lamps turned on, glowing pendant lights over
the counter, bright evenly lit room, teal glow from the aquarium, soft warm
shadows on the floor, soft shading, bright colors, anime background art
```

Las variantes `_anochecer` de los fondos de hub se declaran sin regenerar: 
`Transform("…webp", matrixcolor=BrightnessMatrix(-0.06) * SaturationMatrix(0.88) * TintMatrix("#e0d8f0"))`. 
`bg_departamento_anochecer` es un webp aparte.

### Ficha de prompt de Maruo

Adulto joven de treinta y pocos, delgado, cara estrecha de mandíbula suave, ojos
pequeños y negros de párpado caído, pelo negro muy corto con matiz verdoso solo
en los brillos y flequillo recto. Traje negro, camisa blanca, corbata azul
**sólida** (sin rayas). Trazo más plano que el de las hermanas.

```
young adult man in his early thirties, soft rounded jawline, plain simple face,
small narrow eyes, drooping half lidded eyes, black eyes, dark black eyes,
very short black hair, pure black hair, jet black hair with faint dark green
highlights, low volume hair, matte hair with minimal highlights,
simple flat shading on the face
```

El LoRA tira fuerte hacia los ojos azules de las hermanas: los tres tokens
redundantes de negro no son opcionales.

---

## 7. Estilo visual de los CG

Todos los CG comparten este lenguaje. Cualquier CG nuevo debe cumplirlo:

- **Plano cerrado y cámara con ángulo.** Nada de plano medio centrado y frontal:
  picado, contrapicado o dutch angle, con la figura ocupando casi todo el alto.
  **Pero el ángulo no se pide, se acota.** `slight dutch angle` y `low angle from
  slightly below` producen un picado de 30-40° y la figura se lee tumbada (A18a,
  dos tandas perdidas). Se fuerza lo contrario en positivo —`camera at eye level`,
  `her body upright and vertical in the frame`, `horizon line roughly
  horizontal`— y el ángulo se consigue con la **posición** de la cámara, no con su
  inclinación. Al matarlo, el modelo se va al extremo opuesto y la centra: hay que
  compensar con `off center toward the right half of the frame` y un giro leve del
  cuerpo. La escala también hay que forzarla con tres tokens: `figure filling the
  full height of the frame`, `her head near the top edge`, `her shoes near the
  bottom edge`.
  Y cuidado con los sustantivos de arquitectura: `entrance hall` le hace construir
  unas puertas de ascensor con jambas doradas a los lados. Si hace falta una
  puerta de verdad, se nombra como `open doorway with a warm lit corridor beyond`.
  Prompts completos de los CG del acuario, con sus negativos y su «qué vigilar»:
  `docs/CAPITULO_2/FICHAS_VESTUARIO_CAP2.md` §2bis.
- **El fondo se sugiere, no se describe entero.** Dos o tres elementos
  reconocibles (ladrillo, escalera, acuario, lámpara) y el resto recortado o
  desenfocado. Describir la sala completa produce una ilustración de catálogo de
  muebles.
- **Luz dorada muy saturada** en todos. Es lo que da unidad al set; un CG en tonos
  fríos canta aunque el encuadre sea perfecto.
- **Bandas de brillo horizontales muy marcadas en el pelo.** Lo trae el LoRA de
  serie y es parte de la firma visual: no hay que corregirlo.
- **Excepción:** los CG de grupo van en **plano frontal, las cinco en fila a la
  misma profundidad**. Es la disposición que mejor tolera el modelo, porque cada
  cara ocupa su propio espacio horizontal. Las composiciones a distintas
  profundidades son más cinematográficas y mucho más frágiles.

### CG compuestos por piezas (A28)

- **Generar a cada personaje solo, sobre gris liso, y poner el cuarto después:** el picado, el suelo inventado o
  los muebles del render dejan de estropear la tanda (siete piezas, siete tandas).
- **Igualar el horizonte del fondo con el de las figuras**, o la perspectiva no cuadra aunque el recorte sea
  perfecto. En `bg_sala` está hacia y = 540.

El resto de las lecciones, con los prompts: `docs/CAPITULO_2/FICHAS_VESTUARIO_CAP2.md` §2bis, «Arte de la víspera».
Se compone con `herramientas/componer_vispera/` (§5).

### CG con Futaro en cuadro — el POV

Estos CG se hacen sin su LoRA (existe, §1), y así de frente sale roto. El lenguaje ya validado en
`cg_manija_edificio` y `cg_itsuki_azotea` es el que se repite en todos los CG
nuevos donde él aparece:

- **Primer término inferior**, sus manos o antebrazos sosteniendo algo (el pomo,
  el cuaderno, el temario), **desenfocados y cortados por el borde del cuadro**.
- **Nunca la cara, nunca el torso entero, nunca de frente.** Si hay que verle el
  cuerpo, de espaldas y desenfocado.
- **Un solo personaje con LoRA en el frame.** Él no cuenta porque no es un
  personaje para el modelo: es un objeto en primer plano.

`cg_itsuki_apertura` (antes cg_pupitre_manana) y `cg_miku_estudio`
(antes cg_estudio_biblioteca) van con esta receta. La ventaja no es solo técnica:
un plano subjetivo obliga al jugador a mirar desde donde mira él, que es justo 
lo que hace el juego con el protagonista sin rostro.

### CG en pareja — misma semilla, un solo cambio

Cuando dos CG son el mismo plano con una diferencia deliberada —`cg_cinco_sentadas`
contra `cg_hermanas_estudiando`, o `cg_miku_biblioteca` contra `cg_miku_sorpresa`—
la lectura depende por completo de que todo lo demás coincida: encuadre, luz,
distancia, sitio. **Generarlos en la misma sesión, partiendo de la misma semilla,
y guardarla.** Si se hacen con semanas de diferencia no van a coincidir, y la
comparación que sostiene la escena deja de leerse: el jugador ve dos ilustraciones
distintas en vez de un antes y un después.

### CG de grupo — separar a las cinco

Ichika, Nino e Itsuki están las tres en la gama rosa-roja y el modelo las promedia:

- **Ichika:** `short light pink hair, pastel pink hair, soft baby pink hair, plain hair with no ribbons`
- **Nino:** `short reddish pink hair, darker rose pink hair, large black and green ribbons tied on both sides of her head, twin ribbons, prominent hair ribbons`
- **Itsuki:** `very long bright red hair, deep crimson red hair, vivid red hair reaching past her waist, long flowing hair, waist length hair`

`one strand of hair sticking up` para el ahoge de Itsuki tiende a generar **dos**
ahoges. Con el pelo rojo y las estrellas ya se distingue de sobra, así que se
puede omitir.

Yotsuba en manga corta necesita redundancia: `short sleeve white shirt, bare arms,
sleeves ending above the elbow`. El token que más trabaja es `bare arms`, porque
describe el resultado visible en vez del corte de la manga.

**Contaminación de vestuario:** con cinco figuras los atributos se difunden entre
vecinas (el chaleco rojo de Itsuki se le pasa a Nino, que están pegadas). Se
mitiga engordando el vestuario del afectado con redundancia y encerrando el
atributo en su dueña (`red vest only on this girl`).

**Jerarquía de qué defender cuando no sale todo:** primero que sean cinco, luego
los colores de pelo, luego las poses, y el vestuario al final. Un blazer mal
asignado se nota mucho menos que una sexta hermana.

### CG de serie con receta común

Cuando varios CG forman un set (los 5 de examen del final malo), llevan el mismo 
primer plano y solo cambia la hermana del fondo. Se generan en la misma sesión con
la misma semilla, y cada hermana tiene una silueta distinta que se lee al 30 %. 
`cg_maruo_espaldas`: Maruo de espaldas, LoRA de serie a 0.1; sin rostro visible no 
se puede feminizar.

---

## 8. Resoluciones y postproducción

- **CG y fondos:** generar a **1280×720** y escalar a 1920×1080 con Lanczos.
  Generar directo a 1920 produce composiciones duplicadas. Si la fuente es JPEG,
  aplicar realce de nitidez **con umbral** — el umbral evita amplificar los
  bloques de compresión en las zonas planas. Guardar en WebP calidad 95.
- **Sprites:** generar **siempre en vertical, 768×1280**, nunca apaisado. Un
  render apaisado corta las piernas demasiado arriba y arrastra a todo el elenco.
  Encuadre de cuerpo entero que llegue al menos por debajo de la rodilla, fondo
  blanco liso, sin sombra proyectada. Los sprites **no** pasan por el flujo de
  escalado: van por `normalizar_sprite.py`.

- **Lo que hay que leer en un CG va por encima de la caja de texto** (A09). La del Cap. 2 empieza
  hacia y = 805 en 1920×1080 y es translúcida. La mancha de `cg_nino_mancha` se subió cuatro
  renglones por esto: tenerlo en cuenta al componer y antes de dar el CG por aprobado.
- **Un fondo con sol en el suelo no se vuelve noche con un Transform** (A10): necesita una capa de luces
  encima, un PNG del mismo tamaño con transparencia (`calle_puestos_farolillos.webp`, con `Composite` sobre
  el fondo oscurecido). La capa no pasa por `escalar_cgs.py`, que por defecto le quita el alfa.
  Los farolillos de la capa llevan las costillas del papel: lisos, parecen óvalos pegados.

### Corrección local en Gemini — flujo validado

Para arreglar detalles de un CG ya generado sin volver a tirar tandas:

- Se le dan **dos imágenes**: el CG y el sprite de referencia del personaje.
- Se **numera cada cambio** («CHANGE 1», «CHANGE 2») y se identifica al personaje
  **por posición y rasgos, no por nombre**.
- Se enumera **explícitamente todo lo que debe quedar igual**: las otras hermanas,
  la mesa, el fondo, la iluminación.
- Se insiste en igualar grosor de línea, sombreado plano y gradación de color, y
  en que la edición parezca pintada en la misma pasada.
- Se pide la imagen completa al mismo encuadre y resolución.

**Riesgo:** cada pasada reinterpreta la imagen entera y puede **deshacer
correcciones anteriores** (pasó dos veces con el chaleco rojo de Nino). Además el
trazo se ablanda y el fondo pierde definición con cada iteración. Máximo dos o
tres ediciones encadenadas. Gemini comprime en JPEG y eso **no se recupera**:
subir el WebP por encima de 95 solo guarda los artefactos con más fidelidad.

### Lo que no funciona

Quitar personajes de fotogramas del anime por clonado o inpainting clásico. Se
intentó con un fotograma del comedor y falla: detrás de los personajes hay ollas,
muebles, patas de mesa y sombras que no son repetitivas, y no hay franjas limpias
de las que copiar. Para eso hace falta inpainting generativo o generar el fondo
desde cero.

---

## 9. Estado del set

**El arte del Capítulo 1 está cerrado**: sprites, expresiones, CG (Evento 6
incluido), chibis y sprites de menú y hub. No queda nada pendiente. Lo que sigue
son las lecciones que valen para todo lo que venga:

- **El pelo de Miku está resuelto.** Ganó el pelo castaño.
- **El lazo de Yotsuba puede venir cortado en el propio render** (verde en la
  fila 0 del PNG original de PixAI; no es la normalización): hay que regenerar
  con más margen arriba.
  Aunque el render venga entero, a veces el lazo no cabe en los 199 px que hay
  sobre los ojos. En ese caso, **no** se baja la IPD, porque Yotsuba quedaría
  más pequeña que sus hermanas:
  - Se usa `normalizar_sprite.py --extra-arriba N`, que añade N filas
    transparentes arriba (lienzo 760 × 930+N, ojos en 199+N). `pj` ancla por
    abajo, así que los ojos y la cabeza quedan donde las de las hermanas.
  - El script avisa si queda contenido en la fila 0.
  - Primer caso: `yotsuba_seria` (N = 50, 760 × 980). Desde el 26/11/2026 los
    cinco sprites de Yotsuba van así (lazo completo).
  - Itsuki, sprites de calle del Cap. 2: N = 30 (760 × 960) en los cinco.
  - Los bustos recortados desde arriba ya lo tienen en cuenta: `sprite_busto()`
    (`07_ui.rpy`) suma las N filas en la barra de progreso (`14_progreso_chicas.rpy`)
    y en las tarjetas de Finales (`final_sprite`, `08_extras.rpy`), y
    `busto()` del generador de imágenes de itch.io (`TFC_itchio/herramientas/
    generar_imagenes.py`) recorta desde la misma línea de ojos. Si añades otro
    recorte con coordenadas fijas, usa `sprite_busto()`.
- **Los sprites vienen con luz de estudio plana y los fondos con luz cálida.** Se
  arregla con un tinte cálido por escena aplicado a los sprites, no al fondo. No
  hay que regenerar nada.
- **La diferencia entre expresiones tiene que estar en la silueta.** Es la regla
  que sale de las cuatro fichas nuevas y vale para todas las que vengan: a un 30 %
  de tamaño la cara no se lee. `nino pillada` descruza los brazos, `yotsuba
  incomoda` ocupa menos ancho, `miku animada` se queda sin nada delante del
  cuerpo. Si dos expresiones tienen la misma silueta, en pantalla son la misma.

Expresiones que se añadieron en el Capítulo 1: Ichika `agotada` y `determinada`;
Nino `pillada`, `nerviosa` y `molesta`; Miku `animada`, `relajada` y `encogida`;
Yotsuba `neutral`, `incomoda` y `sorprendida`; Itsuki `timida` y `sorprendida`;
Raiha `preocupada`.

## 10. Sprites del menú principal

Son **exclusivos del menú** (los del hub son otros) y van de **cuerpo completo
hasta los zapatos**, a diferencia de los del juego, que se cortan bajo la rodilla.

- Generar en vertical 768×1280, solo con su LoRA de personaje (0.8), sin LoRA de
  serie. Una pose por hermana, según su personalidad.
- Quitar el fondo y recortar al contenido con `herramientas/recortar_menu.py`
  (Yotsuba con `--sin-huecos`). Van en `game/images/menu/`.
- **El tamaño se iguala por la coronilla, no por la altura total:** el lazo de
  Yotsuba y el ahoge de Itsuki cuentan en la altura y las encogían.
  `MENU_CORONILLA` (en `06_main_menu.rpy`) guarda la fila del PNG donde empieza el
  pelo; con `MENU_GUIA = True` aparece una línea verde que el pelo de las cinco
  debe tocar.
- Tras reemplazar un sprite, borrar `game/cache`.
- El logo se genera por script (`generar_logo.py`, desde `herramientas/`) con los sprites `neutral`: no
  regenerarlo con IA, porque las siluetas salían inconsistentes.
- Para publicar no se usa arte oficial: los PNG bajados de internet al principio se
  sustituyeron por estos.

### Menú del Capítulo 2 (U05, 19/12/2026)

El menú del Cap. 2 (`06b_menu_cap2.rpy`) es el álbum abierto, con las cinco dentro de una
foto grande. **Provisional:** salen los `c2_neutral` (el marco de la foto tapa su corte bajo
la rodilla) y el fondo del parque. Sale al terminar la apertura del Cap. 2, así que sus
sprites pueden llevar la ropa de calle sin adelantarla (27/12).

**[NUEVO] A23 (vie 15 ene, por la tarde). Los sprites son obligatorios y de cuerpo completo, igual que
los del Cap. 1 (decisión de Adrian, 19/12/2026); solo el fondo es prescindible:**
- **Cinco sprites** en `images/menu/cap2/<h>_menu_c2.png`: 768×1280, cuerpo completo hasta los
  zapatos, la ropa de calle de §2, mismo proceso que los del Cap. 1 (`recortar_menu.py`,
  Yotsuba con `--sin-huecos`). Posan para una foto: mirando a cámara, más alegres que los
  `c2_neutral` y con los brazos cerca del cuerpo (solo hay unos 200 px entre hermanas).
- **Un fondo** de primavera con cerezos, 1920×1080, sin personas, en
  `images/bg/cap2_menu/cerezos.webp`. Se ve recortado dentro de la foto: lo importante, al centro.
- **Al integrarlos (P01, sáb 16):** rutas en `MENU2_SPR` y `MENU2_FONDO`; `MENU2_CORONILLA` con la
  fila donde empieza el pelo (sin lazo, antenas ni ahoge); `MENU2_PIES = 815`, para que los
  zapatos queden dentro de la foto, y `MENU2_X` si se pisan.

**Logo del Cap. 2:** `python generar_logo.py cap2` → `images/Logo_Menu_cap2.png`. Sin parámetro
genera el del Cap. 1 (`Logo_Menu_v2.png`), que sale idéntico. Usa los `c2_neutral`; para otros
sprites, cambiar `SPRITES["cap2"]` y volver a ejecutarlo. El recorte espera el lienzo del juego
(760×930 más las filas del lazo o el ahoge), así que con los del menú hay que ajustar `silueta()`.

## 11. Sprites del hub

Exclusivos del mapa de hubs (game/images/hubs/<hermana>_hub.png). Una pose propia por hermana,
cintura para arriba, 768×1280, fondo blanco, solo LoRA de personaje a 0.8. Fondo quitado en 
Photoshop. No usan el estándar de 760×930: hub_sprite los escala por la altura real del contenido. 
Si un lazo o el ahoge sobresale, se pasa coronilla en HUB_DESTINOS (Yotsuba 124, Itsuki 90).
**Si se cambia un PNG de hubs/, hay que actualizar su par (arriba, abajo) en `_hub_bbox`** (`hub_mapa.rpy`):
son las filas del primer y el último píxel con alfa ≥ 20, medidas de antemano para no abrir el PNG en el juego.
Si se borra el par, el juego lo vuelve a medir solo.

**Cap. 2 (U04a, mapa «Flor de rutas»; también la pegatina de los collages de la víspera, U13):** otras cinco imágenes exclusivas, en
`game/images/hubs/cap2/<hermana>_hub.png`: pose y expresión propias del mapa (ni las del Cap. 1 ni
las de los sprites), con la ropa de calle del Cap. 2. PNG **transparente de 720 px de ancho y 1.280-1.295 de
alto** (los cinco reales, A21), cortado por la cintura o el fajín con corte recto abajo y con la cabeza pegada al
borde de arriba. **El código solo mira el ancho:** `corcho_foto` lo escala a 324 px (zoom = 324 / ancho) y la ventana
de la polaroid enseña 324×480 (27:40), o sea, solo las primeras ~1.067 filas: el corte recto de abajo queda fuera.
Cualquier ancho vale mientras la cara quede en la mitad de arriba. **Coronilla a la misma altura:** `CORCHO_PLANES` lleva `subir` (filas que se suben: Nino 16, Itsuki 93, Yotsuba 205; la coronilla de las cinco queda en la fila ~22) y el lazo, las antenas y el ahoge que sobresalen de la ventana se dibujan delante del marco (`corcho_pop`). Si se cambia una foto, se vuelve a medir `subir`. Sin fondo: el juego la pone delante del
fondo de su cita, dentro de la foto de su polaroid. No pasan por `hub_sprite`, `_hub_bbox` ni `coronilla`
(eso es solo del mapa de bandas del Cap. 1). Se limpian con `limpiar_halo.py --solo-halo`; a Nino, además, el filo
blanco con las antenas protegidas (§4) y la torera igualada a la de `nino_c2_neutral` (#743C57).

## 12. Chibis

Exclusivos de los minijuegos del Evento 6: `game/images/chibis/<hermana>_<expresion>.png`,
cinco expresiones por hermana (`neutral`, `feliz`, `animo`, `esfuerzo`, `triste`).
Los carga `mj_chibi()` en `10_mj_chibi.rpy` (`MJ_CHIBI_RUTA`); si falta un PNG,
pone de repuesto la flor de su color con la inicial.

- **La chibi general de la hermana va a zoom 1.0** (`mj_retrato`, en la columna
  del marco, pies en `MJ_CHIBI_X`/`MJ_CHIBI_Y`). Es también el último fotograma de
  la entrada del minijuego (`10_mj_transicion.rpy`): si cambia su tamaño o su
  sitio, deja de empalmar.
- **Las demás van más pequeñas** (`mj_chibi_vista`, zoom 0.34 por defecto), como
  las corredoras del relevo de Yotsuba.
- **Con la ropa de calle (Cap. 2, A11 y A12):** `game/images/chibis/cap2/<hermana>_<expresion>.png`,
  mismo formato. El mapa del hub los usa solos en cuanto existan, hermana por hermana (`corcho_chibi`,
  `hub_corcho.rpy`); si a una le falta una expresión sale su `neutral` de calle, así que conviene
  meter primero ese. Los minijuegos no miran esa carpeta: siguen con los del Cap. 1.
- **Raiha (Cap. 2, A13a, hecho el 24/12/2026):** un solo chibi, `raiha_neutral.png`, con el mismo
  formato (512×512, pies en la fila 496). Con `normalizar_chibi.py --hermana raiha` queda más pequeño
  que los de las hermanas (la coleta topa arriba): es correcto, es una niña. Sale a zoom 0.27 en su
  tarjeta de señuelo de «El juego de las cinco», a 0.26 en su ficha de «La ruta de los puestos» y a
  0.40, por azar, en el mapa del hub del Cap. 2.
- **Iconos de objetos de «El juego de las cinco»** (Cap. 2, A13): `game/images/mj_y3/<clave>.png`,
  512×512 con fondo transparente, el objeto solo y centrado: `guion`, `receta`, `entrada` y
  `libreta`. En difícil se ven en blanco y negro: que se reconozcan por la forma. El corazón
  y el llavero no llevan icono desde M03b (17/12/2026): el juego los recorta de
  `cg_yotsuba_rueda` y `cg_yotsuba_entradas` (`Y3_CG`). Los cuatro están hechos (A13a); se
  recortan de un render sobre verde liso con `recortar_icono.py`.
- **Fotos de comida de «La ruta de los puestos»** (Cap. 2, A27, hechas el 23/12/2026):
  `game/images/mj_it2/<clave>.webp`, 512×512, con su fondo (van en una polaroid: no se recortan).
  PixAI, Tsubaki.2, 1:1, 4 por prompt. **También sin personajes conviene el LoRA de las
  quintillizas, a 0.3:** comparado con el mismo prompt sin LoRA, da un dibujo más limpio y que se
  lee mejor en pequeño. Las cantidades no siempre salen (de cuatro, una con los cuatro pinchos y una
  con los dos pasteles): contarlas al elegir. Prompts: `MJ_ITSUKI_CAP2.md` §11.
- **La castella de «¿Qué le pasó al pastel?»** (A26, hecha el 25/12/2026): `game/images/mj_m4/`. Dos
  renders de PixAI y siete ediciones de ChatGPT, cada una subiendo otra vez la imagen base: salen con el
  mismo encuadre al píxel y basta un recorte común. Detalle en `MJ_MIKU_CAP2.md` §11.
- **Fotos de «Los pasos de la receta»** (Nino, M05b, hechas el 25/12/2026): `game/images/mj_n2/`,
  `.webp`, 512×512, RGB, con su fondo, sin recortar ni retocar. `sarten_carne_lista`, `olla_salsa` y
  `plato_ultima` son renders de PixAI; las otras ocho, ediciones sobre ellos (`sarten_cebolla_lista`
  se editó sobre `sarten_cebolla`). Las ediciones encajan con su base (menos de 1 px): no se alinean.
- **Los diez iconos de Ichika** (A26, hechos el 30/12/2026): `game/images/mj_i2/<clave>.png`, 256×256, transparentes;
  lista y prompts en la §11 de su ficha. Elegidos entre cuatro de cada uno, todos a la primera tanda. En la tarjeta se ven a
  **64×64**, sobre papel crema (sala) o azul claro (cocina): siluetas simples y con contraste. `recortar_icono.py` los saca a 512×512: reducirlos.

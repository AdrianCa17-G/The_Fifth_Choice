# N2 · Los pasos de la receta (Nino, Cap. 2)

Diseño de M01a (17/12/2026). Programado en M05a (vie 25/12/2026, adelantada del sáb 26;
`game/10_mj_nino_cap2.rpy`), con las reglas de turnos cerradas por Adrian ese día. Pulido en M05b
(mismo día, adelantada del dom 27), con su arte, dos fondos y los textos revisados.
Marco: `MARCO_COMUN.md`. **Si este documento y el código no coinciden, manda el código.**

## 1. En una línea

Nino cocina la receta que reescribió en la cita y el jugador decide el orden de los pasos
con dos fuegos. **Verbo: secuencia.** Sin reloj: va por turnos.

## 2. De dónde sale

- En la cálida de «La receta», Nino encontró la miel por lo que recordaba («Eran dulces. Al
  final, no al principio. La salsa brillaba») y reescribió la receta con su letra, detrás de
  la lista: «Una cucharada de miel. La que me salga.»
- El minijuego es esa receta, cocinada el 5 en la cocina (`bg_cocina`, del Cap. 1); la intro se lee todavía en la calle
  comercial de su cita (§13). Es la única cocina que se ve: el plato llega a la mesa del cumpleaños
  en la cena, no en la merienda de G11.
- «Calcula cinco solo para Itsuki»: en difícil, la última tanda es la suya.
- Solo se juega si la cita del Cap. 2 fue cálida. Clave: `n2`.

## 3. Qué ve el jugador

- **La intro**, solo en el primer intento: las reglas en el papel de la receta.
- **Arriba, la receta** en papel, con la letra de Nino: ocho tarjetas (las tandas comparten una, que
  cambia de nombre). Las hechas se tachan. Debajo, su línea: «Una cucharada de miel. La que me salga.»
- **En el centro, dos fuegos** (sartén y olla). Cada uno, su foto enmarcada y, fuera de ella: qué hay,
  un cuadro por turno (lleno o vacío), una frase con su estado (color y texto) y «Sacar».
- **Abajo, la tabla** (qué hay picado, caliente, frío, mezclado), **«Esperar»** y **«Servir»**. Tras un
  fallo, la tabla dice qué va a pasar y los dos botones dejan sitio a «Seguir».
- **HUD:** PASOS n / N; OPORTUNIDADES (mariposas); el recurso «LLEGAN EN» con los turnos que
  quedan (`recurso_txt=_("LLEGAN EN"), recurso_unidad=""`; `None` en asistida).

## 4. Qué hace

**Cada toque es un turno:** hacer un paso, echar la miel, sacar algo del fuego o «Esperar» (siempre
disponible). «Servir» no gasta turno. Tocar algo apagado tampoco: dice qué le falta.

- **La salsa va en la olla; la cebolla y las hamburguesas, en la sartén.** Una cosa por fuego.
- Lo que se pone al fuego empieza en 0 y suma 1 con cada toque posterior. **Está listo** al llegar a su
  duración y **se quema** al pasar de duración + margen. El toque que lo saca no le suma.
- **La cebolla está fría** cuando ha pasado un turno entero entre sacarla y mezclar.
- **La miel** se puede echar desde que a la salsa le falta un turno hasta que se quema. Antes de eso es
  un fallo, no un paso apagado. La salsa no se puede sacar sin miel, y lo dice.
- En difícil (margen 0) la miel solo tiene un turno bueno, el último de la salsa: si llega al tercer
  punto sin miel, ya no se salva, porque echarla también es un turno.
- Con 0 turnos y la receta entera hecha todavía se puede servir; «Esperar» se apaga.

## 5. La receta

Ingredientes: los de la tarjeta de la cita (carne molida, cebolla, pan rallado, leche, huevo,
nuez moscada, tomate para la salsa) y la miel.

| Paso | Dónde | Turnos | Necesita |
|---|---|---|---|
| Picar la cebolla | tabla | 1 | — |
| Sofreír la cebolla | sartén | 2 | picarla |
| Mojar el pan rallado en leche | tabla | 1 | — |
| Mezclar (carne, cebolla **ya fría**, pan, huevo, nuez moscada) | tabla | 1 | la cebolla, 1 turno fuera del fuego; el pan |
| Formar las hamburguesas | tabla | 1 | la mezcla |
| Salsa de tomate | olla | 3 | — |
| **Miel en la salsa** | olla | 1 | que a la salsa le falte un turno o menos: «al final» |
| Freír una tanda (1 / 2 / 3 según el nivel; en difícil la última es «las de Itsuki») | sartén | 2 | formar y la sartén libre |
| Sacar algo del fuego | — | 1 | que esté listo; la salsa, además, con miel |
| Esperar | — | 1 | — |
| Servir | — | 0 | todo hecho |

## 6. Acierto y fallo

- **Acierto:** servir dentro de los turnos.
- **Fallo:** algo se **quema** o la miel va antes de tiempo («La miel se quemó. Al final, no al
  principio.»). Se pierde una oportunidad y, al tocar «Seguir», **la cocina vuelve al momento justo
  antes de poner el plato quemado**, con sus turnos devueltos. Si fue la miel, se deshace solo ese toque.
  - **Justo antes, no justo después:** el buscador encuentra entre 3 y 10 cocinas (según el nivel) en
    las que, con el plato ya puesto, otra cosa se quema sin remedio. Volviendo a justo antes, ninguna.
  - Si se queman dos cosas a la vez, cuesta una sola oportunidad y se vuelve a la que se puso primero.
- Sin oportunidades o sin turnos, se pierde el intento.
- **Un paso al que le falta algo no se puede tocar:** sale apagado y dice qué le falta, sin
  castigo. Lo que se piensa es el orden, no las reglas.

## 7. Niveles

**Óptimo: 12, 16 y 20 turnos** (asistida, media, difícil). Lo dan dos buscadores hechos por separado
(el de Adrian y el de M05a). Está en `N2_OPTIMO` y `n2_autocomprobar()` lo vuelve a calcular: también
comprueba que cada nivel tiene solución dentro de sus turnos y que todo retroceso deja una cocina con
salida.

| | Asistida | Media | Difícil |
|---|---|---|---|
| Tandas | 1 | 2 | 3 («las de Itsuki») |
| Margen antes de quemarse | 2 turnos | 1 | 0: se saca el turno en que está hecho |
| Turnos | sin límite | óptimo + 3 (19) | óptimo + 2 (22) |
| Qué necesita cada paso (`ayuda`) | `viva`: la tarjeta dice qué le falta ahora, y se resalta lo que ya se puede | `tarjeta`: escrito, fijo | `receta`: solo la receta («Carne, huevo y cebolla fría.») |
| Oportunidades | 5 | 4 | 3 |

**A medio camino** (2 fallos), `mj_mezclar` da: desde difícil, 2 tandas, margen 1, 4 oportunidades, sin
límite y con la ayuda `viva`; desde media, 2 tandas, margen 2, 4 oportunidades, sin límite y `viva`.

Nivel base y caída tras un fallo: regla A del Cap. 2 (`MJ_YOTSUBA_CAP2.md` §6, CAP2_DEFINICION §9).

## 8. Cierre (sin respuesta mala)

Queda la última hamburguesa («Queda una en el plato. Nino sigue de pie.»). Nino: «¿Para quién es la última?»
- **Itsuki** (repite, como siempre): «Para Itsuki. Siempre repite.»
- **Nino** (ella, que nunca se sienta a comer): «Para ti. No te has sentado.»
- **A medias** (la parten entre los dos): «A medias, tú y yo.»

`datos["ultima"]` = `itsuki` / `nino` / `medias`. Saltado: no hay cierre. **Leerlo con
`datos.get("ultima")`:** sin jugar, `datos` queda vacío.

## 9. Qué lee

- `rama_cap("nino", 2)`: cálida.
- Los tres `*_beat_cap2`: el nivel base (regla A).
- `gesto_cap2["nino"]`, **solo si vale `lista`:** la receta trae al final «La sal», ya
  tachada, con su letra (en la cita ella la añadió a la lista que él tachaba). Una línea y
  cero reglas.

## 10. Qué escribe

`cumple_mj["nino"]`, con `datos = {quemados, turnos, optimo, tandas, ultima}`, del último intento.
`quemados` cuenta también la miel; `turnos` no cuenta los devueltos.

## 11. Extras

Su tarjeta en la pestaña «Capítulo 2», con el selector (`MJ_YOTSUBA_CAP2.md` §9): `"nino": "n2"` en `CUMPLE_MJ_JUEGO` (hecho). El Replay pasa
`ui_estilo = "album"` y `nino_rama_cap2 = "calida"`. El cierre se juega igual.

## 12. Lo que no repite de Compras para seis (N1′)

- Ni reloj ni cinta que se mueve.
- Nada de memorizar una lista ni de traducir del inglés.
- No hay sexto hueco: el cierre pregunta por una persona, no por qué apuntar.

## 13. Assets [NUEVO]

- **Arte propio, hecho (25/12/2026):** `images/mj_n2/`, `.webp`, 512×512, RGB, **con su fondo**: no se
  recortan, van enmarcadas en cada fuego. Están las once. Origen: `GUIA_ARTE.md`.

  | Archivo | Qué es | Si falta |
  |---|---|---|
  | `sarten_vacia`, `sarten_cebolla`, `sarten_carne`, `sarten_carne_lista` | **Necesarias** | papel liso con el nombre del plato |
  | `olla_vacia`, `olla_salsa` | **Necesarias** | papel liso con el nombre del plato |
  | `plato_ultima` (el cierre) | **Necesaria** | papel liso con el nombre del plato |
  | `sarten_cebolla_lista` | Opcional | `sarten_cebolla` |
  | `olla_salsa_miel` | Opcional | `olla_salsa` |
  | `sarten_quemada`, `olla_quemada` | Opcionales | la que hubiera en ese momento |

  - La comida, las sartenes y las ollas **no se dibujan con código ni se tiñen**, tampoco como provisional.
  - El estado (puntos, listo, a punto de quemarse, quemado) va siempre fuera de la imagen.
  - Con la miel quemada, la olla sigue con `olla_salsa`: la salsa no se pierde.
  - `n2_autocomprobar()` devuelve dos avisos, uno de necesarias y otro de opcionales; la etiqueta de
    prueba los enseña y el juego sigue.
- **Dos fondos (decisión de Adrian, 25/12):**
  - Intro: `bg_calle_comercial_tarde`, el lugar de su cita.
  - Al tocar «Empezar», fundido de 0,6 s a `bg_cocina`, sin bloquear la entrada ni gastar turno. Con
    Transiciones apagado, cambio directo.
  - Cocina, fallos y cierre: `bg_cocina`. Los reintentos no tienen intro: empiezan en la cocina.
  - `images/bg/cap2_citas/calle_comercial.webp` está desde A09 (26/12). Si faltara, la intro usa
    `bg_cocina`.
- Chibi de calle de Nino (A11).
- **Tamaños:** nada por debajo de 24 px en lo que dibuja este minijuego (las etiquetas del HUD, de 20,
  son del marco común). Tarjetas de 350×150; «Sacar», 352×80; «Esperar», 340×80; «Servir», 420×80.
- **Texto nuevo** (para traducir): todas las cadenas de `10_mj_nino_cap2.rpy`, revisadas en M05b.
  Frases enteras, una por caso.

## 14. Ecos y texto que necesita G12

**Hecho el 29/12/2026 (G12, Mov. 11).** El texto definitivo es el del .rpy. Este juego no guarda
`errores`: G12 lee `quemados`.

- **Llegada (23/12/2026):** la escena empieza en la calle comercial de su cita
  (`bg_calle_comercial_tarde`, A09): falta algo y Nino se lo lleva a comprarlo. Una o dos líneas y
  **pasa al minijuego sin cortar antes a la cocina**: la intro se juega sobre la calle y es el propio
  minijuego el que funde a `bg_cocina` (§13).
- **Antes:** Nino echa a todos de la cocina menos a él («Para eso viniste, ¿no? Para probar»).
- **Después, según `cumple_mj["nino"]`:**
  - ganado sin quemar nada: «Ni una quemada»;
  - ganado con algo quemado: la quemada se la da a él;
  - saltado: la hizo sola, de un tirón.
- **`ultima`:** quién se come la última en la mesa (tres líneas).
- **«El 5, la primera hamburguesa es tuya»** (despedida de la cálida): se cumple aquí.
- **Si `yotsuba_beat_cap2 == "calida"`:** Yotsuba se mancha la cara con la salsa, como antes
  (el recuerdo de Nino en la cálida).
- Líneas de fallo: las de `MJ_FALLOS["nino"]` («Tsk.», «...Otra vez. No mires.») sirven tal cual.

## 15. Cómo probar

`jump mj_probar_nino_cap2` (consola, Shift+O): `n2_autocomprobar()`, los dos avisos de imágenes y después
el minijuego con el álbum y la cita cálida; se elige el nivel y si él le tachó la lista.

**Probado en M05a (25/12/2026, testcases en copias, PC):** las tres dificultades ganadas con la solución
más corta y las tres respuestas del cierre; quemar la cebolla y la salsa y retroceder; la miel antes de
tiempo; la salsa sin miel; todos los avisos de paso apagado, sin gastar turno; servir con 0 turnos;
quedarse sin turnos y sin oportunidades; 2 fallos (medio camino), 4 (asistida) y 6 («Que lo haga
ella»); con y sin «La sal»; modos asistido y saltar; «Saltarlo» si ya se superó; Extras, desde la
tarjeta y volver; atrás bloqueado; guardar y cargar a mitad (el intento empieza de nuevo, como en los
demás); Transiciones apagado; sin imágenes, solo con las necesarias y con todas (de prueba, sin subir);
difícil, los fallos y los avisos, también con la variante táctil. `cumple_mj["nino"]` bien escrito y
`e6_mj` intacto. `n2_autocomprobar()` pasa, y se queja si se cambia un óptimo, una duración o los
turnos. Lint sin avisos nuevos.
**Sin comprobar:** un teléfono real, el sonido de oído, el arte de verdad y dos platos quemados a la vez
en pantalla (sí en `n2_autocomprobar()`).

**Probado en M05b (25/12/2026):** con las once imágenes, las tres dificultades ganadas, las tres
respuestas del cierre, la cebolla, las hamburguesas y la salsa quemadas, la miel antes de tiempo y la
salsa sin miel en difícil; fondos con un archivo de calle de prueba y sin él, con transiciones y sin
ellas, un reintento y desde Extras; variante táctil; lint.
**Sin comprobar:** un teléfono real.

**Inglés (27/12/2026, adelanto de TB-4):** `tl/english/10_mj_nino_cap2.rpy`, con capturas en PC y el
revisor sin avisos. Las frases de Nino se repasan después de RV4. Sin comprobar: un teléfono real.

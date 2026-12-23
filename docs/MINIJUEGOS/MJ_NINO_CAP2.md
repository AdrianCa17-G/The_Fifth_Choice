# N2 · Los pasos de la receta (Nino, Cap. 2)

Diseño de M01a (17/12/2026). Se programa en M05a (sáb 26) y se pule en M05b (dom 27).
Marco: `MARCO_COMUN.md`. Cuando exista el código, **si este documento y el código no
coinciden, manda el código.**

## 1. En una línea

Nino cocina la receta que reescribió en la cita y el jugador decide el orden de los pasos
con dos fuegos. **Verbo: secuencia.** Sin reloj: va por turnos.

## 2. De dónde sale

- En la cálida de «La receta», Nino encontró la miel por lo que recordaba («Eran dulces. Al
  final, no al principio. La salsa brillaba») y reescribió la receta con su letra, detrás de
  la lista: «Una cucharada de miel. La que me salga.»
- El minijuego es esa receta, cocinada el 5 en la cocina (`bg_cocina`, del Cap. 1: sin arte
  nuevo). Es la única cocina que se ve: el plato llega a la mesa del cumpleaños.
- «Calcula cinco solo para Itsuki»: en difícil, la última tanda es la suya.
- Solo se juega si la cita del Cap. 2 fue cálida. Clave propuesta: `n2`.

## 3. Qué ve el jugador

- **Arriba, la receta** en papel, con la letra de Nino: cada paso es una tarjeta. Las hechas
  se tachan.
- **En el centro, dos fuegos** (sartén y olla) con puntos que se llenan turno a turno, y
  **la tabla**.
- **HUD:** PASOS n / N; OPORTUNIDADES (mariposas); el recurso «LLEGAN EN» con los turnos que
  quedan (`recurso_txt=_("LLEGAN EN"), recurso_unidad=""`; `None` en asistida).

## 4. Qué hace

Toca una tarjeta y la hace. **Cada toque es un turno**, y en cada turno avanza lo que hay en
el fuego. Una tarjeta de fuego ocupa ese fuego hasta que se saca.

## 5. La receta

Ingredientes: los de la tarjeta de la cita (carne molida, cebolla, pan rallado, leche, huevo,
nuez moscada, tomate para la salsa) y la miel.

| Paso | Dónde | Turnos | Necesita |
|---|---|---|---|
| Picar la cebolla | tabla | 1 | — |
| Sofreír la cebolla | fuego | 2 | picarla |
| Mojar el pan rallado en leche | tabla | 1 | — |
| Mezclar (carne, cebolla **ya fría**, pan, huevo, nuez moscada) | tabla | 1 | la cebolla, 1 turno fuera del fuego; el pan |
| Formar las hamburguesas | tabla | 1 | la mezcla |
| Salsa de tomate | fuego | 3 | — |
| **Miel en la salsa** | fuego | — | solo en el último turno de la salsa: «al final» |
| Freír una tanda (1 / 2 / 3 según el nivel; en difícil la última es «la de Itsuki») | fuego | 2 | formar |
| Servir | — | — | todo hecho y nada quemado |

## 6. Acierto y fallo

- **Acierto:** servir dentro de los turnos.
- **Fallo:** algo se **quema**: se queda en el fuego más turnos de lo que da el margen, o la
  miel va antes de tiempo («La miel se quemó. Al final, no al principio.»). Se pierde una
  oportunidad y ese plato vuelve a empezar.
- Sin oportunidades o sin turnos, se pierde el intento.
- **Un paso al que le falta algo no se puede tocar:** sale apagado y dice qué le falta, sin
  castigo. Lo que se piensa es el orden, no las reglas.

## 7. Niveles

Las cifras se calibran en M05a con un buscador de la solución más corta (BFS sobre los
estados: fuegos, pasos hechos, turnos), que además comprueba que cada nivel tiene solución
dentro de sus turnos (autocomprobación, como `y3_autocomprobar`).

| | Asistida | Media | Difícil |
|---|---|---|---|
| Tandas | 1 | 2 | 3 («la de Itsuki») |
| Margen antes de quemarse | 2 turnos | 1 | 0: se saca el turno en que está hecho |
| Turnos | sin límite | óptimo + 3 | óptimo + 1 |
| Qué necesita cada paso | resaltado | escrito en la tarjeta | solo en la receta («la cebolla, fría») |
| Oportunidades | 5 | 4 | 3 |

Nivel base y caída tras un fallo: regla A del Cap. 2 (`MJ_YOTSUBA_CAP2.md` §6, CAP2_DEFINICION §9).

## 8. Cierre (sin respuesta mala)

Queda la última hamburguesa. Nino: «¿Para quién es la última?»
- **Itsuki** (repite, como siempre).
- **Nino** (ella, que nunca se sienta a comer).
- **A medias** (la parten entre los dos).

`datos["ultima"]` = `itsuki` / `nino` / `medias`. Saltado: no hay cierre y vale `None`.

## 9. Qué lee

- `rama_cap("nino", 2)`: cálida.
- Los tres `*_beat_cap2`: el nivel base (regla A).
- `gesto_cap2["nino"]`, **solo si vale `lista`:** la receta trae al final «La sal», ya
  tachada, con su letra (en la cita ella la añadió a la lista que él tachaba). Una línea y
  cero reglas.

## 10. Qué escribe

`cumple_mj["nino"]`, con `datos = {quemados, turnos, optimo, tandas, ultima}`.

## 11. Extras

Su tarjeta en la pestaña «Capítulo 2», con el selector (`MJ_YOTSUBA_CAP2.md` §9): basta con añadir `"nino": "n2"` a `CUMPLE_MJ_JUEGO`. El Replay pasa
`ui_estilo = "album"` y `nino_rama_cap2 = "calida"`. El cierre se juega igual.

## 12. Lo que no repite de Compras para seis (N1′)

- Ni reloj ni cinta que se mueve.
- Nada de memorizar una lista ni de traducir del inglés.
- No hay sexto hueco: el cierre pregunta por una persona, no por qué apuntar.

## 13. Assets [NUEVO]

- **Arte:** ninguno obligatorio. Tarjetas de texto sobre papel; los fuegos, con formas
  (`Solid` y puntos). Fondo: `bg_cocina` (Cap. 1).
- **Opcional:** iconos de los pasos (cebolla, sartén, olla, miel…), en A13 u otra tanda.
- Chibi de calle de Nino (A11).
- **Texto nuevo** (para traducir): ~10 tarjetas, las reglas, los avisos y el cierre.

## 14. Ecos y texto que necesita G12

- **Llegada (23/12/2026):** la escena empieza en la calle comercial de su cita
  (`bg_calle_comercial_tarde`, A09): falta algo y Nino se lo lleva a comprarlo. Una o dos líneas y
  corte a `bg_cocina`, donde se juega. El minijuego no cambia de fondo.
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

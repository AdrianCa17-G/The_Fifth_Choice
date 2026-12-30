# Y3 · El juego de las cinco (Yotsuba, Cap. 2)

Diseño de M01a (17/12/2026). Documenta M03a tal como está en `game/10_mj_yotsuba_cap2.rpy`
(15/12/2026) y el pulido de M03b (17/12/2026). Marco: `MARCO_COMUN.md`.
**Si este documento y el código no coinciden, manda el código.**

## 1. En una línea

Yotsuba enseña una foto de cerca y el jugador toca de quién es. **Verbo: observación.** Sin reloj.

## 2. Dónde va

- En el momento de Yotsuba en el cumpleaños (G12), **solo si su cita del Cap. 2 fue cálida**.
- `call mj_ejecutar("y3", "yotsuba")`. Fondo: `bg_parque_diversiones_atardecer`,
  el de su cita (23/12/2026; antes, `bg_departamento`).

## 3. Qué ve el jugador

- Arriba, la pregunta: «¿DE QUIÉN ES?», «¿QUIÉN LO LLEVA?» (llavero) o «¿QUIÉN LO DIBUJÓ?» (corazón).
- En el centro, una polaroid grande con la foto (`Y3_FOTO` = 380, washi de Yotsuba). En el
  pie, «?» hasta que se acierta y después el nombre.
- Abajo, una polaroid pequeña por hermana con su chibi (seis con Raiha), 200×236.
- HUD: FOTOS n / N y OPORTUNIDADES con su motivo. Sin recurso.

## 4. Las fotos de una partida (`y3_rondas`)

- **Detalles de la ropa de calle** (`Y3_DETALLES`), dos por hermana, recortados del
  `c2_neutral`. Primero sale uno de cada hermana y después se repite. Siempre hay al
  menos dos.
- **Un objeto por cita que se hizo** (`hub_visitadas_cap2`): el guion (Ichika), la tarjeta
  de receta (Nino), la entrada del museo (Miku), la libreta (Itsuki).
- **En difícil, el llavero del tiburón ballena:** lo lleva Yotsuba, idéntico al de Raiha (G11, Mov. 6).
  La foto es un recorte de `cg_yotsuba_entradas` (el llavero en el peto del overol).
- **La última, siempre:** el corazón de la muñeca, recortado de `cg_yotsuba_rueda`.
  «Me encontraste.»
- Los recortes de los CG (`Y3_CG`) se abren al fallar, como la ropa. Si algún día hay icono
  del objeto en `images/mj_y3/`, manda el icono.

## 5. Acierto y fallo

- **Acierto:** la foto se abre dos pasos más, el pie dice el nombre y el aviso dice qué era
  («Es de Nino: el lazo de la blusa.»). Chibi `feliz` + salto.
- **Fallo:** se pierde una oportunidad, esa hermana queda tachada para esa foto y la foto se
  abre ×1,5 (`Y3_ABRE`). El aviso explica el fallo y, si es un objeto, da la pista de dónde
  salió («Salió en el museo.»). Con Raiha y el llavero: «El de Raiha es idéntico, pero no es este.»
- **Sin oportunidades:** el intento se pierde y se vuelve al punto de control.
- Las oportunidades son **por intento**, no por foto.

## 6. Niveles (`MJ_PARAMS["y3"]`)

| Nivel | Fotos | Oportunidades | Recorte | Color | Raiha de señuelo | Punto de control |
|---|---|---|---|---|---|---|
| Difícil | 10 | 3 | 0,8 | blanco y negro | sí | 5 |
| Media | 8 | 4 | 1,1 | sí | no | 4 |
| Asistida | 5 | 6 | 1,6 | sí | no | 3 |

La dificultad sale de mirar: forma frente a color, recorte más cerrado, el señuelo. Nada de
cuentas ni de reflejos.

### Regla de dificultad base del Cap. 2 (M01a, regla A «Cómo las cuidaste»)

Vale para los minijuegos del cumpleaños (`cap=2`); el Cap. 1 no cambia.

- **Base:** se cuentan los beats cálidos del Cap. 2 (`yotsuba_beat_cap2`,
  `ichika_beat_cap2`, `miku_beat_cap2` == `"calida"`; `None` cuenta como no cálido).
  **2 o 3 → media; 0 o 1 → difícil.** Asistida nunca es base: es ayuda.
- **Tras un fallo:** la asistencia del Cap. 2 va **de la base hacia asistida** (en el Cap. 1
  iba un solo escalón y desde difícil el suelo era media). 2 fallos, medio camino
  (`mj_mezclar` con t = 0,5); 4 fallos, asistida. A los 6 se ofrece «Que lo haga ella», como ahora.
- **En Extras manda el selector**, siempre visible en la pestaña del Cap. 2, empezando en media.
- No da puntos, se puede saltar y se repite en Extras.
- **Código (M03b):** `mj_beats_calidos()`, `mj_nivel(cap)` y `mj_hasta(e, base)` en
  `10_minijuegos.rpy`; `mj_params_para` y `mj_nivel_efectivo` los usan con `e["cap"]`. Con
  `cap=1` el resultado es el de antes (comprobado con todos los juegos del Cap. 1, con y sin
  boost y en modo asistido, de 0 a 8 fallos).

## 7. Qué lee

- `rama_cap("yotsuba", 2)`: tiene que ser cálida (invariante I3 en `mj_iniciar`).
- `hub_visitadas_cap2`: qué objetos salen.
- Los tres `*_beat_cap2`: el nivel base (regla A).
- No lee `gesto_cap2`: no le hace falta.

## 8. Qué escribe

- `cumple_mj["yotsuba"]` = `{juego, resultado, intentos, fallos, nivel, boost, datos}`, con
  `datos = {errores, raiha, rondas}` (`raiha` = veces que se tocó a Raiha).
- Desde M03b, solo en `cumple_mj`: `beats` (0–3), los beats cálidos con los que se jugó.
  `boost` **no cambia de significado** (lo lee el menú de depuración y las partidas viejas lo
  guardan como True/False).
- `persistent.mj_jugado_y3` al jugar un intento; `persistent.mj_ganado_y3` al ganar fuera de Extras.

## 9. Extras (M03b)

- Extras → Minijuegos tiene dos pestañas, **Capítulo 1** y **Capítulo 2** (`cinta_boton`,
  como en Animaciones). Solo salen cuando ya se jugó algún minijuego del cumpleaños
  (`mj_hay_cap2()`); hasta entonces la pantalla es la del Cap. 1, igual píxel a píxel.
- **Capítulo 2:** una tarjeta por hermana en el mismo orden, sacada de
  `CUMPLE_MJ_JUEGO` (`10_minijuegos.rpy`; `y3`, `it2`, `m4`, `n2` e `i2`). Las que
  no existen o no se han jugado salen como «???» con «Juégalo en el cumpleaños.». El
  subtítulo dice «Yotsuba · Cumpleaños».
- Selector de dificultad siempre visible en la pestaña del Cap. 2 (no depende de
  `persistent.nino_beat_calido`); empieza en media.
- La tarjeta lanza `Replay("extra_mj")` con `mj_extra_cap = 2`, que salta a `extra_mj_cap2`:
  `ui_estilo = "album"`, `<hermana>_rama_cap2 = "calida"`, las cinco citas en
  `hub_visitadas_cap2` (salen todos los objetos), `bg_departamento` y el tema de la hermana.
  Como es un Replay, no toca `cumple_mj` de la partida ni marca `mj_ganado_y3`.
- **Arreglado en M04b (23/12/2026):** el chibi de una tarjeta ya jugada salía en sombra, y al volver
  a «Capítulo 1» se encogía. Al cambiar de pestaña, un Transform hereda las propiedades del que
  sustituye y solo repone las que se le pasan: por eso las dos variantes de `extra_mj_tarjeta`
  llevan `matrixcolor` y `alpha` explícitos.

## 10. Lo que no repite del Relevo de las cinco (Y2)

- Ni reloj ni reflejos: no hay «¡Ahora!».
- Sin carrera ni corredoras: las chibis son opciones.
- Los globos no usan testigo, tramo, meta ni vuelta.

## 11. Assets [NUEVO]

- Iconos de objetos (4: guion, receta, entrada, libreta; `images/mj_y3/<clave>.png`, 512×512):
  hechos (A13a, 24/12/2026). El corazón y el llavero no necesitan icono: salen de los CG de A06.
- Chibi de Raiha (`images/chibis/raiha_neutral.png`): hecho (A13a).
- Chibis de calle de las cinco (A11–A12). Hoy salen las del Cap. 1.

## 12. Ecos y texto que necesita G12

**Hecho el 29/12/2026 (G12, Mov. 10).** El texto definitivo es el del .rpy.

- **Antes:** Yotsuba propone el juego en la fiesta (1–2 líneas).
- **Después, según `cumple_mj["yotsuba"]`:**
  - ganado sin errores: «¡Nos conoces a todas!»;
  - ganado con errores: se ríe de lo que más se parece;
  - saltado: ella las dice todas de corrido.
- **Si `datos["raiha"] > 0`:** Raiha ya recuperó su llavero en G11 (Mov. 6) y Yotsuba lleva uno igual. Raiha
  solo puede bromear con que son idénticos.
- **El corazón** es la última foto: G12 no tiene que explicarlo, pero no debe repetirlo justo después.
- Líneas de fallo: las de `MJ_FALLOS["yotsuba"]` («¡Otra vez!») sirven tal cual.

## 13. Qué pulió M03b (17/12/2026)

1. La regla A y la caída hacia asistida, solo con `cap=2` (§6; campo `beats`). El Cap. 1 queda
   idéntico.
2. El antetítulo de la entrada: `call mj_transicion(tipo, h, titulo, cap)` guarda `mjtr_cap`;
   con `cap=2` pone «MINIJUEGO · CUMPLEAÑOS» en vez de la materia. Los dos estilos lo comparten.
3. La entrada en Extras (§9).
4. Fotos reales del corazón y del llavero (§4). `y3_autocomprobar` lee las escalas y la
   apertura máxima de `MJ_PARAMS` (antes, números fijos) y comprueba también los recortes de
   los CG y el medio camino difícil → asistida.
5. Comprobado con testcases en el PC: ganar con el señuelo en difícil; perder, caer hasta
   asistida y «Que lo haga ella»; media por la regla A con un reintento; asistida; «Ya
   superaste este minijuego» → saltar; Extras (pestañas, asistida, ganar, vuelta a Extras);
   rollback cerrado tras el minijuego; guardar y cargar con `cumple_mj`; guardar a mitad y
   cargar (el intento vuelve a empezar). `e6_mj` intacto en todos.

**Sin comprobar:** Android real y táctil.
**Fuera, salvo que se pida:** una foto que dependa del gesto (el boleto con las tres rayitas):
es arte y texto nuevos.

## 14. Cómo probar

`jump mj_probar_yotsuba_cap2` (consola, Shift+O): `y3_autocomprobar()` y después el
minijuego con el álbum y la cita cálida. El nivel sale de la regla A (1 o 2 beats cálidos; los
beats de la partida se restauran al acabar) o se fuerza; también se eligen las citas hechas.

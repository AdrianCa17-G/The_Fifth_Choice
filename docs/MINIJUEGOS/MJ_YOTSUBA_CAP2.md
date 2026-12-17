# Y3 · El juego de las cinco (Yotsuba, Cap. 2)

Diseño de M01a (17/12/2026). Documenta M03a tal como está en `game/10_mj_yotsuba_cap2.rpy`
(15/12/2026) y cierra lo que quedó pendiente para M03b. Marco: `MARCO_COMUN.md`.
**Si este documento y el código no coinciden, manda el código.**

## 1. En una línea

Yotsuba enseña una foto de cerca y el jugador toca de quién es. **Verbo: observación.** Sin reloj.

## 2. Dónde va

- En el momento de Yotsuba en el cumpleaños (G12), **solo si su cita del Cap. 2 fue cálida**.
- `call mj_ejecutar("y3", "yotsuba")`. Fondo: `bg_departamento` hasta que exista el
  departamento decorado.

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
- **En difícil, el llavero del tiburón ballena:** lo lleva Yotsuba, aunque es de Raiha (A5).
- **La última, siempre:** el corazón de la muñeca. «Me encontraste.»

## 5. Acierto y fallo

- **Acierto:** la foto se abre dos pasos más, el pie dice el nombre y el aviso dice qué era
  («Es de Nino: el lazo de la blusa.»). Chibi `feliz` + salto.
- **Fallo:** se pierde una oportunidad, esa hermana queda tachada para esa foto y la foto se
  abre ×1,5 (`Y3_ABRE`). El aviso explica el fallo y, si es un objeto, da la pista de dónde
  salió («Salió en el museo.»). Con Raiha y el llavero: «Es de Raiha, pero no lo lleva ella.»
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
- **En Extras manda el selector**, siempre visible en la fila del Cap. 2, empezando en media.
- No da puntos, se puede saltar y se repite en Extras.

## 7. Qué lee

- `rama_cap("yotsuba", 2)`: tiene que ser cálida (invariante I3 en `mj_iniciar`).
- `hub_visitadas_cap2`: qué objetos salen.
- Los tres `*_beat_cap2`: el nivel base (regla A).
- No lee `gesto_cap2`: no le hace falta.

## 8. Qué escribe

- `cumple_mj["yotsuba"]` = `{juego, resultado, intentos, fallos, nivel, boost, datos}`, con
  `datos = {errores, raiha, rondas}` (`raiha` = veces que se tocó a Raiha).
- En M03b: `boost` **no cambia de significado** (lo lee el menú de depuración y las partidas
  viejas lo guardan como True/False). Se añade un campo aparte, `beats` (0–3).
- `persistent.mj_jugado_y3` al jugar un intento; `persistent.mj_ganado_y3` al ganar fuera de Extras.

## 9. Extras (M03b)

- Extras → Minijuegos pasa a tener dos filas: **Capítulo 1** (las cinco de hoy) y
  **Capítulo 2** (una tarjeta por minijuego del cumpleaños, desbloqueada con
  `mj_jugado_<juego>`). Hoy `E6_MJ_JUEGO` solo admite uno por hermana.
- Selector de dificultad siempre visible en la fila del Cap. 2 (no depende de
  `persistent.nino_beat_calido`).
- El Replay pasa `ui_estilo = "album"`, `yotsuba_rama_cap2 = "calida"` y las cinco citas en
  `hub_visitadas_cap2`, para que salgan todos los objetos. Sin eso, el marco sale con el
  estilo del Cap. 1 y solo hay fotos de ropa.

## 10. Lo que no repite del Relevo de las cinco (Y2)

- Ni reloj ni reflejos: no hay «¡Ahora!».
- Sin carrera ni corredoras: las chibis son opciones.
- Los globos no usan testigo, tramo, meta ni vuelta.

## 11. Assets [NUEVO]

- Iconos de objetos (6, `images/mj_y3/<clave>.png`, 512×512, A13). Mientras falten, el objeto sale escrito.
- Chibi de Raiha (`images/chibis/raiha_neutral.png`, A13). Mientras falte, una «R».
- Chibis de calle de las cinco (A11–A12). Hoy salen las del Cap. 1.
- Fondo del departamento decorado.

## 12. Ecos y texto que necesita G12

- **Antes:** Yotsuba propone el juego en la fiesta (1–2 líneas).
- **Después, según `cumple_mj["yotsuba"]`:**
  - ganado sin errores: «¡Nos conoces a todas!»;
  - ganado con errores: se ríe de lo que más se parece;
  - saltado: ella las dice todas de corrido.
- **Si `datos["raiha"] > 0`:** Raiha reclama su llavero. Es un buen sitio para cobrar la
  siembra del llavero (CAP2_DEFINICION §9).
- **El corazón** es la última foto: G12 no tiene que explicarlo, pero no debe repetirlo justo después.
- Líneas de fallo: las de `MJ_FALLOS["yotsuba"]` («¡Otra vez!») sirven tal cual.

## 13. Qué pule M03b

1. La regla A y la caída hacia asistida, solo con `cap=2` (`mj_nivel`, `mj_params_para`,
   `mj_nivel_efectivo`; campo `beats`). El Cap. 1 queda idéntico.
2. El antetítulo de la entrada (`10_mj_transicion.rpy`, l. 281): hoy pone «MINIJUEGO ·
   JAPONÉS» (`E6_MATERIA`). Con `cap=2`, «MINIJUEGO · CUMPLEAÑOS». Es texto nuevo para traducir.
3. La entrada en Extras (§9).
4. Probar en táctil/Android y una partida guardada a mitad (pendientes de M03a).

**Fuera, salvo que se pida:** una foto que dependa del gesto (el boleto con las tres rayitas):
es arte y texto nuevos.

## 14. Cómo probar

`jump mj_probar_yotsuba_cap2` (consola, Shift+O): `y3_autocomprobar()` y después el
minijuego con el álbum, la cita cálida, el nivel base y las citas que se elijan.

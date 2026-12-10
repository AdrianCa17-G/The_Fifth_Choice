# Capítulo 2 — cronograma de producción (v1.3)

**Sesión de planificación del 30/11/2026, ajustada el 01/12 y rehecha el 05/12/2026**
(horario universitario real, día de descanso y arte recontado). Calendario semana por semana
para producir el Capítulo 2 y publicarlo como **v1.2**, en español e inglés a la vez. Es la
referencia de esta fase: cada chat o sesión nueva lo lee antes de empezar y, al terminar,
actualiza la tabla de **Seguimiento** (§10).

Fuentes: `docs/CAPITULO_2/CAP2_DEFINICION.md` (qué se hace), el análisis de la encuesta
(`claude/ANALISIS_ENCUESTA_CAP1.md`, en el Proyecto), `docs/CAPITULO_1/CAP1.md`, las guías
de `docs/`, `docs/MINIJUEGOS/` y `docs/PLAN_TRADUCCION_Y_ENCUESTA.md` (ritmos medidos en
la v1.1). Si este cronograma choca con CAP2_DEFINICION, manda la definición; si choca con
el código, manda el código.

**Qué cambió en la v1.3**
1. **Horario real:** jueves y viernes son días grandes (4 y 4,5 h). La semana pasa de ~16 h a ~20-24 h.
2. **Día de descanso: los lunes**, desde el **14 de diciembre** (clases pesadas: base de datos, practicum y ecuaciones; además ahorra tokens). La semana del 7 al 13 se trabaja completa, con el feriado del lunes 7 como día de arte.
3. **El arte creció de 36 a 45 CG.** Al definir la apertura (01/12) entraron 9 CG que ningún día tenía asignado: los **5 individuales del acuario**, `cg_raiha_tanque`, `cg_yotsuba_raiha`, el CG de la **víspera** y el del **reencuentro de Maruo e Isanari**. La tabla de assets de CAP2_DEFINICION §11 decía «Apertura: 1 CG de grupo» (corregida el 06/12, D04). El jueves como tercer día de arte es lo que paga esos 9 CG.
4. **Los tres recortes dejan de estar planificados** y pasan a ser palanca de emergencia (§7). Entran las interconexiones completas (7.000), los 2 CG por beat y los chibis con 5 expresiones.
5. **Las seis revisiones narrativas tienen día propio** (§3): ninguna comparte día con un paso de guion.
6. **Beta cerrada del 15 al 18 de enero** (P06) y **pase de lectura del inglés** (T07), que antes no existían.
7. **Dos mejoras quedan en lista de espera y se deciden en el PC2** (§7 bis), entre ellas los CG de los minijuegos.

---

## 1. Fechas clave

| Fecha | Hito |
|---|---|
| Mar 1 dic | Empezó el Capítulo 2 (con la apertura) |
| **Dom 20 dic** | Punto de control 1: guion hasta el beat de Ichika; **los 25 sprites de calle**; los 5 CG del acuario; 15 CG de citas |
| Jue 24 dic – Dom 3 ene | Vacaciones (familia el 24, 25, 31 y 1): se escriben la víspera y el cumpleaños entero |
| **Dom 3 ene** | Punto de control 2: todo el guion menos las interconexiones; RV1 y RV2; **decisión de las mejoras de la §7 bis** |
| **Jue 7 ene** | Guion completo (borrador corregido y pulido) |
| **Vie 8 ene** | Corte para colaboradores (ruso, turco y voces del Cap. 1 que entran en la v1.2) |
| Mié 30 dic – Mar 12 ene | Revisiones narrativas de personaje (seis, un día cada una) |
| **Mié 13 ene** | **Español congelado** |
| **Vie 15 ene** | Build de beta cerrada → **beta del 15 al 18** |
| **Dom 17 ene** | **Juego completo** (todo el arte, el código y el inglés) |
| Mar 19 – Mié 20 ene | Correcciones de la beta |
| **Vie 22 ene** | **Lanzamiento de la v1.2** |
| Lun 25 – Dom 31 ene | Exámenes finales: sin trabajo del juego |
| Vie 5 feb | Colchón: fecha de lanzamiento si se activa el plan B (§7) |

---

## 2. Supuestos y capacidad

**Horario universitario (05/12/2026)**

| Día | Clases | Trabajo del juego |
|---|---|---|
| Lunes | 07:00–13:00 (base de datos, practicum, ecuaciones) | **Descanso, desde el 14 dic.** Sin sesiones de Code |
| Martes | 07:00–13:00 | 2 h → un paso de guion + una sesión de Code |
| Miércoles | 07:00–13:00 | 2 h → un paso de guion + una sesión de Code |
| Jueves | 11:00–13:00 | **4 h → arte** (una tanda) + Code en paralelo; cabe además un diseño o una revisión |
| Viernes | 07:00–09:00 | **4,5 h → 1,5 h de redes + un paso de guion o una revisión** + Code |
| Sábado | — | 4 h → arte + Code |
| Domingo | — | 4 h → arte + Code |

- **Excepciones al descanso del lunes:** el **lunes 7** (feriado, día de arte completo) y el **lunes 28** (vacaciones, sin clases).
- **Días de vacaciones** (26-30 dic, 2-3 ene): 4 h, como un fin de semana. **Familia:** 24, 25 y 31 de diciembre y 1 de enero.
- **Días de arte por semana: 3** (jueves, sábado y domingo) en vez de 2. Es el cambio que sostiene todo lo demás.

| Semana | Fechas | Universidad | Horas |
|---|---|---|---|
| S1 | mar 1 – dom 6 dic | Semana 1, suave | ~16 ✅ (cerrada con un día de adelanto) |
| S2 | lun 7 – dom 13 dic | Semana 2 + feriado el lunes | ~24 (semana completa, sin descanso) |
| S3 | 14 – 20 dic | Semana 3 | ~20 |
| S4 | 21 – 27 dic | Semana 4: **exámenes** (21-23) + Navidad | ~14 |
| S5 | 28 dic – 3 ene | **Vacaciones** (no cuenta en la universidad) | ~20 |
| S6 | 4 – 10 ene | Semana 5, más carga | ~20 |
| S7 | 11 – 17 ene | Semana 6 | ~20 |
| S8 | 18 – 24 ene | Semana 7 | ~12 (beta, pruebas y lanzamiento) |
| S9 | 25 – 31 ene | Semana 8: **exámenes finales** | 0 |
| S10 | 1 – 7 feb | Fin del ciclo | Colchón (plan B) |

**Lo que cuesta el capítulo:** unas **130-150 h** de Adrian (antes 120-140; los 9 CG nuevos
suman 9-12 h).
- Guion (corregir los borradores y revisar el pulido): ~30 h.
- Arte (**45 CG**, 25 sprites, 25 chibis, 7 fondos, Maruo): ~55-60 h. Es el bloque más grande.
- Interfaz, minijuegos, código, inglés, beta, pruebas y publicación: ~50-60 h, casi todo supervisando sesiones de Claude Code.

La capacidad de la S2 a la S8 suma ~130 h. **Cuadra, pero sin holgura de sobra**: por eso las
mejoras de la §7 bis se deciden en el PC2 con los datos a la vista y no antes.

**Sigue dependiendo de tres condiciones:**
1. **El inglés se hace por tandas**, a medida que cada sección queda integrada. Una corrección posterior en español deja huérfana su línea en inglés: se anota y se rehace en T06 (proceso E2 de la v1.1).
2. **Claude Code trabaja mientras Adrian hace otra cosa:** interfaz, minijuegos e integración corren durante el arte o mientras se corrige un borrador.
3. **Los puntos de control mandan.** Si uno falla, se tira de la palanca que toque (§7) el mismo día, no la semana siguiente.

**Dónde está lo justo.** El arte: 19 tandas para 17 días de arte entre el 6 de diciembre y el
17 de enero. Las tardes de los viernes son el desahogo. Si el 3 de enero (PC2) el arte va al
día y no adelantado, las mejoras de la §7 bis no entran y se cierra ahí la discusión.

**Por qué el guion no se adelanta.** El guion lo limita el bucle de corrección (una sección
cada día y medio: se pule la de ayer y se escribe la siguiente), no las horas disponibles.
Las horas extra del jueves y el viernes van al arte, que sí escala con los días.

---

## 3. Cómo trabajamos

### Leyenda de herramientas
- **Chat** = Claude en claude.ai, dentro del Proyecto (lee las instrucciones, CAP2_DEFINICION y este cronograma).
- **Code** = Claude Code local sobre la carpeta del juego (edita los `.rpy`, genera PNG, hace commits).
- **Manual** = lo hace Adrian (PixAI, ChatGPT para Maruo, launcher de Ren'Py, itch.io).
- **Esfuerzo:** bajo / medio / alto. En Claude Code se fija con `/effort`; en el chat, el razonamiento extendido equivale a «alto».
- **Sesiones:** cuántos chats o sesiones nuevas calculo para la tarea.

**Por qué estos modelos**
- **Opus 5.5 · alto:** guion (voz de cada hermana, ramas que no se delatan, ecos), interfaz, minijuegos y todo lo que se propaga a todo el juego (estructura, continuidad, rollback).
- **Sonnet 5.5 · alto:** traducción en volumen (skill `traducir-tl`) e integración de escenas que siguen una plantilla ya hecha.
- **Sonnet 5.5 · medio:** redes, búsqueda de música, correcciones puntuales, documentación.

### Flujo de cada sección de guion
1. **Chat nuevo (Opus 5.5 · alto):** Claude escribe la sección completa en `.rpy` (con `decision_peso`, `sumar_punto`, ecos y `show` con posición) a partir de CAP2_DEFINICION y de las secciones ya pulidas.
2. **Adrian corrige** directamente sobre el texto: voz, chistes, lo que no le suena.
3. **Mismo chat (normalmente al día siguiente):** Claude pule. Comprueba que ninguna línea pase de ~100 caracteres, que las líneas importantes funcionen sin el nombre del MC (doblaje), que la cálida no siempre ocupe la misma posición del menú y que los assets nuevos estén marcados con `[NUEVO]`.
4. **Code:** integra la sección en su `.rpy`, hace el lint y el commit. Esa versión es la que entra en la tanda de inglés.
5. Los assets `[NUEVO]` de la sección pasan a la lista de arte del jueves o del fin de semana siguiente.

**Ritmo:** cada día de guion se pule la sección de ayer y se escribe y corrige la siguiente.
En vacaciones, con 4 h, entran dos pasos por día.

**Prompt de partida para cada sección (Chat):**
```
Sección: [G0X · nombre] del Capítulo 2. Lee CAP2_DEFINICION.md (§ de esta sección),
CRONOGRAMA_CAP2.md (§3) y las secciones ya pulidas: [lista de archivos].
Escribe la sección completa, lista para el juego, con todas sus ramas, sin pasar de
[N] palabras. Marca con [NUEVO] cada asset que no exista. Al final, lista los assets
[NUEVO], las variables que lees y escribes, y los ecos que siembras o cobras.
```

### Revisiones narrativas de personaje
Son seis: las cinco hermanas y una conjunta del **MC y los secundarios** (Raiha, Isanari y
Maruo), que en el Cap. 2 son color y no tienen trama. Sustituyen a la lectura global de G16.

**Regla nueva (v1.3): una revisión por día y ninguna comparte día con un paso de guion**
(ni borrador ni pulido). Sí puede convivir con un día de arte, porque el arte son esperas de
PixAI. Antes iban metidas en días que ya llevaban un pulido y un borrador, y ahí es donde se
perdía la calidad.

**Dos bloques, por dependencia:**
- **Bloque A, antes de las interconexiones:** Yotsuba e Ichika. G14 y G15 llevan sus celos, así que lo que salga de sus revisiones tiene que entrar antes de escribirlas.
- **Bloque B, después del guion completo:** Miku, Nino e Itsuki leen las interconexiones (los celos de la 6 son de Miku), y el MC y los secundarios se revisan al final, cuando está todo.

| ID | Personaje | Día | Material que lee |
|---|---|---|---|
| RV1 | Yotsuba | **Mié 30 dic** | Apertura, cita, beat, víspera, cumpleaños 1 y 2 |
| RV2 | Ichika | **Dom 3 ene** | Cita, beat, cumpleaños 1 a 3 |
| RV3 | Miku | **Vie 8 ene** | Cita, beat, cumpleaños, interconexiones (celos de la 6) |
| RV4 | Nino | **Sáb 9 ene** | Cita, beat de Miku (su línea), cumpleaños, interconexiones |
| RV5 | Itsuki | **Dom 10 ene** | Cita, cumpleaños, interconexiones |
| RV6 | MC y secundarios | **Mar 12 ene** | Pensamientos y opciones del MC; Raiha, Isanari y Maruo en la apertura, la víspera y el cumpleaños |

**Qué revisa cada una** (Chat nuevo, Opus 5.5 · alto, ~1 h de Adrian ahora que tiene día propio):
- Cómo responde ese personaje a la pregunta del capítulo en cada rama (cálida, tibia, fría y no visitada).
- Voz: la actitud base común y las marcas según la rama del Cap. 1, y que no haya frases con aire de IA.
- La escalera del romance: en la cálida, un gesto físico de ella y lo que él sabe en un pensamiento; en la tibia, como mucho un «casi»; nada en la fría.
- Que las opciones no se delaten y que la fría no suene cruel.
- Los ecos que cobra y siembra, y los celos dentro de sus límites (§7 de CAP2_DEFINICION).
- Los sprites: qué expresión de calle va en cada línea y si alguna escena pide una que no existe.
- Sale una lista de cambios línea por línea. Se aplican en el mismo chat y Code vuelve a integrar.

**Reglas:**
- No se reabren las decisiones de CAP2_DEFINICION: la revisión pule, no rediseña.
- Una línea que cambie después de su tanda de inglés queda huérfana y se rehace en T06.

---

## 4. Fases y camino crítico

| Fase | Semanas | Qué | Depende de |
|---|---|---|---|
| **F0 · Preparación** | S1 | Vestuario de calle, estructura del Cap. 2 en código, rollback, seguridad, correcciones a CAP2_DEFINICION | — |
| **F1 · Fundaciones** | S1–S7 | 25 sprites de calle, 25 chibis, interfaz «Álbum de primavera» | Vestuario |
| **F2 · Guion** | S1–S7 | Apertura → 5 citas → 3 beats → víspera → cumpleaños + chat → 6 interconexiones → revisiones | — |
| **F3 · Producción contra escena** | S1–S7 | **45 CG** y 7 fondos, integración en código, audio, minijuegos (cada uno después de su cita o beat), ecos, celos, `clima_cap2`, barra con leyenda | Escena escrita |
| **F4 · Congelación + inglés** | S2–S7 | Tandas de inglés por sección; cierre de las revisiones, congelación y pase de lectura | Sección integrada |
| **F5 · Beta y pruebas** | S7–S8 | Beta cerrada, rutas completas, partidas viejas, Maruo, `CAP2_DISPONIBLE` | F4 |
| **F6 · Lanzamiento** | S8 | Builds, itch.io, devlog, encuesta bilingüe | F5 |

**Orden de escritura:** citas de Yotsuba e Ichika primero (son las dos que la encuesta pide
cuidar); los beats después, porque leen la rama de cada cita; las interconexiones al final.

```
CAMINO CRÍTICO
GUION: apertura → citas → beats → víspera → cumpleaños → interc. → RV → CONGELACIÓN → últimas tandas EN → BETA → v1.2
         └─ cada sección pulida libera: su código, su tanda de inglés, sus CG/fondos
            y, si toca, el diseño de su minijuego

RAMAS QUE ALIMENTAN LAS PRUEBAS
Vestuario → 5 CG del acuario (estreno de la ropa) → sprites de calle → mapa del hub (polaroids) → barra
                                                  └→ chibis (25) → minijuegos
Interfaz «Álbum»: base y washi → cortinillas → «Hora de decidir» y polaroids → marco de minijuegos → 5 minijuegos

FUERA DEL CAMINO CRÍTICO (no bloquean la v1.2)
Guiones del fandub del Cap. 2 y paquetes de ruso y turco del Cap. 2 → después de lanzar, para la v1.3
```

---

## 5. Calendario semana por semana

Formato de cada fila: **ID · tarea · herramienta · modelo · esfuerzo · sesiones.**
Los ID son los de la tabla de seguimiento (§10). Los lunes sin marca son de descanso.

### S1 · mar 1 – dom 6 dic · arranque ✅ (cerrada con un día de adelanto)

Hecho: P00, D01, C01, G01, A00, G02, C02, X01, V01, A01, A02, D02, R01, U01, A18a.
El sábado 5 se adelantó el **borrador corregido de G03** (cita de Ichika), que era del lunes, y **U01** (base del álbum), que era del domingo 6.

| Día | Tarea | Herramienta | Modelo · esfuerzo | Sesiones |
|---|---|---|---|---|
| Dom 6 | **A18a · CG del acuario de Yotsuba, Ichika y Miku (3).** D04 · Corregir la tabla de assets de CAP2_DEFINICION §11 (CG 36 → 45) · *Code:* U01 · Base del álbum: papel, washi ×5, estilo por capítulo en `generar_ui.py` | Manual + Code | — · Opus 5.5 · alto | 1 |

### S2 · lun 7 – dom 13 dic · semana completa, sin descanso (~24 h)

Hecho hasta el jue 10: A18b, G03 (pulido), U02, G02b, G04 (pulido), C03a, C03b, G05 (borrador corregido), A03, U03 y G06 (borrador corregido).

| Día | Tarea | Herramienta | Modelo · esfuerzo | Sesiones |
|---|---|---|---|---|
| **Lun 7** (feriado) | **A18b · CG del acuario de Nino e Itsuki (2).** G03 · Pulido · *Code:* U02 · Cortinillas (obturador / paso de página) y sus sonidos | Manual + Chat + Code | Opus 5.5 · alto | 1 + 1 |
| Mar 8 | G04 · Cita de Miku «La guía»: borrador → corrección · *Code:* C03a · Hubs del Cap. 2 (mapa provisional hasta U04) + citas de Yotsuba e Ichika | Chat + Code | Opus 5.5 · alto | 1 + 1 |
| Mié 9 | G04 · Pulido. G05 · Cita de Nino «La receta»: borrador → corrección · *Code:* C03b · Integrar la cita de Miku | Chat + Code | Opus 5.5 · alto | 1 + 1 |
| **Jue 10** | **A03 · Sprites de calle de Miku (5).** G06 · Cita de Itsuki «La deuda»: borrador → corrección · *Code:* U03 · «Hora de decidir» (visor que enfoca) + tarjetas polaroid | Manual + Chat + Code | Opus 5.5 · alto | 1 + 1 |
| **Vie 11** | R02 · Reel + devlog (ropa de calle). G05 · Pulido · *Code:* T01 · Inglés, tanda 1: apertura + citas de Yotsuba, Ichika y Miku (~8.000) | Chat + Code | Sonnet 5.5 · medio · Opus 5.5 · alto · Sonnet 5.5 · alto | 2 + 1 |
| Sáb 12 | A04 · Sprites de calle de Nino (5). G06 · Pulido · *Code:* M02 · Marco de minijuegos «Álbum» + entrada y salida (página del álbum) | Manual + Chat + Code | Opus 5.5 · alto | 1 + 1 |
| Dom 13 | **A05 · Sprites de calle de Itsuki (5) → los 25 sprites cerrados** · *Code:* C04 · Integrar las citas de Nino e Itsuki | Manual + Code | — · Sonnet 5.5 · alto | 1 |

### S3 · lun 14 – dom 20 dic (~20 h) · punto de control 1

Primer lunes de descanso.

| Día | Tarea | Herramienta | Modelo · esfuerzo | Sesiones |
|---|---|---|---|---|
| Mar 15 | G07 · Beat de Yotsuba «La cuenta atrás» (1.600): borrador → corrección · *Code:* M03a · Minijuego de Yotsuba (observación) | Chat + Code | Opus 5.5 · alto | 1 + 1 |
| Mié 16 | G07 · Pulido. G08 · Beat de Ichika «El horario de las cinco»: borrador → corrección · *Code:* U04a · Mapa del hub en corcho con polaroids (ya hay sprites) | Chat + Code | Opus 5.5 · alto | 1 + 1 |
| **Jue 17** | **A06 · CG de la cita de Yotsuba (4 + cálido) + fondo del parque.** M01a · Diseño de los minijuegos de Yotsuba, Nino e Itsuki + regla de dificultad base del Cap. 2 (una ficha `MJ_<H>_CAP2.md` por minijuego) · *Code:* M03b · Pulir el de Yotsuba + U08 · Estilo del Cap. 2 para la caja «DECISIÓN» de las decisiones con peso | Manual + Chat + Code | Opus 5.5 · alto | 1 + 1 |
| **Vie 18** | R03 · Reel + devlog (las cinco con ropa de calle). Dejar programados R04 (25 dic) y R05 (1 ene). G08 · Pulido. AU01 · Elegir las 6 pistas con licencia **y decidir la 7.ª, la del acuario** (GUIA_AUDIO §2), más el tema del menú del Cap. 2 · *Code:* U04b · «Cita completada» (foto pegada con washi) | Chat + Code | Sonnet 5.5 · medio · Opus 5.5 · alto | 2 + 1 |
| Sáb 19 | A07 · CG de la cita de Ichika (5) + fondo del salón de actos · *Code:* U05 · Calendario de hojas (cuenta atrás) + menú principal del Cap. 2 con su logo (y la tarjeta del capítulo si hay título) | Manual + Code | — · Opus 5.5 · alto | 1 |
| Dom 20 | A08 · CG de la cita de Miku (5) + fondo del museo · *Code:* C05 · Integrar los beats de Yotsuba e Ichika + las pistas (AU02) y sus créditos en `16_creditos.rpy` y `CREDITOS.md`. T02 · Inglés, tanda 2 (~7.000) · **Punto de control 1** (§7) | Manual + Code | — · Sonnet 5.5 · alto | 2 |

### S4 · lun 21 – dom 27 dic · exámenes (21-23) + Navidad (~14 h)

Martes y miércoles, mínimos: el guion se hace solo si los exámenes lo permiten (si no, pasa al
sábado 26). Claude Code trabaja solo y Adrian revisa capturas.

| Día | Tarea | Herramienta | Modelo · esfuerzo | Sesiones |
|---|---|---|---|---|
| Mar 22 | G09 · Beat de Miku «El pastel»: borrador → corrección · *Code:* M04a · Minijuego de Itsuki (memoria) | Chat + Code | Opus 5.5 · alto | 1 + 1 |
| Mié 23 | G09 · Pulido. M01b · Diseño de los minijuegos de Ichika y Miku · *Code:* M04b · Pulir el de Itsuki | Chat + Code | Opus 5.5 · alto | 1 + 1 |
| Jue 24 – Vie 25 | **Familia (Nochebuena y Navidad).** R04 · Post programado | — | — | — |
| Sáb 26 | A09 · CG de la cita de Nino (5) + fondo de la calle comercial · *Code:* M05a · Minijuego de Nino (secuencia) | Manual + Code | — · Opus 5.5 · alto | 1 |
| Dom 27 | A10 · CG de la cita de Itsuki (5) + fondo de la calle de puestos → **los 25 CG de citas cerrados** · *Code:* M05b · Pulir el de Nino | Manual + Code | — · Sonnet 5.5 · medio | 1 |

### S5 · lun 28 dic – dom 3 ene · vacaciones (~20 h) · punto de control 2

Días de 4 h: dos pasos de guion por día. El lunes 28 se trabaja (no hay clases). Al terminar
la semana queda escrito todo menos las interconexiones.

| Día | Tarea | Herramienta | Modelo · esfuerzo | Sesiones |
|---|---|---|---|---|
| Lun 28 | G10 · Víspera (1.400): borrador → corrección → pulido. G11 · Cumpleaños 1: llegada (3 climas), mesa y regalos (~2.500): borrador → corrección · *Code:* C06 · Integrar el beat de Miku + la víspera | Chat + Code | Opus 5.5 · alto · Sonnet 5.5 · alto | 2 + 1 |
| Mar 29 | G11 · Pulido. **G12 · Cumpleaños 2: el momento de cada hermana y el texto de los minijuegos (~3.500), con un hueco de 10-11 líneas marcado `[NUEVO]` en cada momento para el posible CG de recompensa (§7 bis)**: borrador → corrección · *Code:* M06a · Minijuego de Ichika (lógica) | Chat + Code | Opus 5.5 · alto | 1 + 1 |
| **Mié 30** | G12 · Pulido. **RV1 · Revisión narrativa de Yotsuba (día propio)** · *Code:* M06b · Pulir el de Ichika | Chat + Code | Opus 5.5 · alto | 2 + 1 |
| Jue 31 – Vie 1 | **Familia (Año Nuevo).** R05 · Post programado | — | — | — |
| Sáb 2 | G13 · Cumpleaños 3: Maruo, Isanari, la pregunta y la foto (3 climas) + chat (~2.600): borrador → corrección. A14a · CG del beat de Yotsuba (2) · *Code:* C07 · Cumpleaños + chat + `clima_cap2` + `cumple_mj` | Chat + Manual + Code | Opus 5.5 · alto | 1 + 1 |
| **Dom 3** | G13 · Pulido. **RV2 · Revisión narrativa de Ichika** · *Code:* T03 · Inglés, tanda 3 (~5.500) · **Punto de control 2 + decisión de la §7 bis** | Chat + Code | Opus 5.5 · alto · Sonnet 5.5 · alto | 2 + 1 |

### S6 · lun 4 – dom 10 ene · semana 5 (~20 h) · guion completo

| Día | Tarea | Herramienta | Modelo · esfuerzo | Sesiones |
|---|---|---|---|---|
| Mar 5 | G14 · Interconexiones 1–3 (celos de Yotsuba en la 2): borrador → corrección · *Code:* M07a · Minijuego de Miku (deducción, el pastel) | Chat + Code | Opus 5.5 · alto | 1 + 1 |
| Mié 6 | G14 · Pulido. G15 · Interconexiones 4–6 (celos de Ichika y Miku): borrador → corrección · *Code:* M07b · Pulir el de Miku | Chat + Code | Opus 5.5 · alto | 1 + 1 |
| **Jue 7** | G15 · Pulido → **guion completo**. A19 · `cg_raiha_tanque`, `cg_yotsuba_raiha` y `cg_foto_acuario` + fondo del acuario · *Code:* C08 · Interconexiones + celos + eco de la fría | Chat + Manual + Code | Opus 5.5 · alto | 1 + 1 |
| **Vie 8** | R06 · Reel + devlog (lugares nuevos + minijuego). **Corte para colaboradores.** **RV3 · Revisión narrativa de Miku** · *Code:* T04 · Inglés, tanda 4 (~6.700) | Chat + Code | Sonnet 5.5 · medio · Opus 5.5 · alto · Sonnet 5.5 · alto | 2 + 1 |
| **Sáb 9** | A14b · CG de los beats de Ichika y Miku (4). **RV4 · Revisión narrativa de Nino** · *Code:* T05 · Inglés, tanda 5: interconexiones (~7.000) | Manual + Chat + Code | Opus 5.5 · alto · Sonnet 5.5 · alto | 1 + 1 |
| **Dom 10** | A11 · Chibis de Yotsuba, Itsuki y Nino (15). **RV5 · Revisión narrativa de Itsuki** · *Code:* U06 · Barra «páginas del álbum» con `radiante` al 60 % y la leyenda; chat y «Continuará» en estilo álbum. U07 · Tarjetas de Finales por progreso | Manual + Chat + Code | Opus 5.5 · alto | 1 + 1 |

### S7 · lun 11 – dom 17 ene · semana 6 (~20 h) · congelación, beta y juego completo

| Día | Tarea | Herramienta | Modelo · esfuerzo | Sesiones |
|---|---|---|---|---|
| **Mar 12** | **RV6 · Revisión narrativa del MC y los secundarios (día propio, sin arte)** · *Code:* C09 · Continuidad: `CAP2_DISPONIBLE = True`, `cap2_desde_menu`, partidas de la v1.1 (old-game), `cap3_inicio` provisional | Chat + Code | Opus 5.5 · alto | 1 + 1 |
| **Mié 13** | **G16 · Cierre: aplicar los cambios de las seis revisiones, palabras ≤ 50.000 y líneas ≤ 100 caracteres → ESPAÑOL CONGELADO** · *Code:* T06 · Rehacer en inglés las líneas huérfanas + inglés de la interfaz, minijuegos y créditos + revisor (`revisar_traduccion.py english`) | Chat + Code | Opus 5.5 · alto | 1 + 1 |
| **Jue 14** | A12 · Chibis de Ichika y Miku (10). A13 · Maruo, 2 sprites (PixAI + una edición de cara en ChatGPT) · *Code:* P01 · Checklist de rutas del Cap. 2 en ES y EN + pruebas automáticas (lint, revisor, saltos de depuración por clima) | Manual + Code | — · Opus 5.5 · alto | 1 |
| **Vie 15** | R07 · **Anuncio de la fecha + tráiler corto.** **T07 · Pase de lectura del inglés** (no solo el revisor: es la fuente del ruso y del turco) · *Code:* **P06 · Build privado de beta + guía de prueba** → **empieza la beta cerrada** | Chat + Code | Sonnet 5.5 · medio · Opus 5.5 · alto | 2 + 1 |
| Sáb 16 | A16 · CG del cumpleaños: la mesa + la foto ×3 (misma semilla) + A15b · departamento decorado · *Code:* X02 · Integrar lo que haya llegado de ruso, turco y voces del Cap. 1 | Manual + Code | — · Opus 5.5 · alto | 1 |
| Dom 17 | A20 · CG de la víspera (Raiha y los regalos) + CG del reencuentro de Maruo e Isanari. A17 · `cg_maruo_reunion` rehecho → **juego completo, 45 CG** | Manual | — | — |

### S8 · lun 18 – dom 24 ene · semana 7 (~12 h) · pruebas y lanzamiento

| Día | Tarea | Herramienta | Modelo · esfuerzo | Sesiones |
|---|---|---|---|---|
| Lun 18 | Descanso. **Último día de la beta** (los testers juegan el fin de semana) | — | — | — |
| Mar 19 | P02a · Aplicar los reportes de la beta; Adrian juega la checklist · *Code:* correcciones | Manual + Code | Sonnet 5.5 · medio | 1–2 |
| Mié 20 | P02b · Cerrar correcciones. D03 · CHANGELOG v1.2, GUIA_UI y MARCO_COMUN con el estilo del Cap. 2, CAP2_DEFINICION al día. P05 · Encuesta del Cap. 2 en ES y EN | Code + Chat | Sonnet 5.5 · medio | 1 + 1 |
| Jue 21 | P03 · Builds («Force Recompile» + «Update old-game») para Windows, Linux, Mac y Android, y prueba en un Android real | Manual | — | — |
| **Vie 22** | **P04 · Lanzamiento v1.2:** archivos en itch.io, página, devlog bilingüe. R08 · Reel de lanzamiento | Manual + Chat | Sonnet 5.5 · medio | 1 |
| Sáb 23 – Dom 24 | Solo un hotfix si algo se rompe. Dejar programado R09 (29 ene) | — | — | — |

### S9 · 25 – 31 ene · exámenes finales

**Sin trabajo del juego.** Solo sale el post programado del viernes 29 (agradecimiento y
primeras cifras).

### S10 · 1 – 7 feb · colchón y después del lanzamiento

- Si se activó el plan B (§7): las pruebas y el lanzamiento pasan a esta semana, con el lanzamiento el **viernes 5 de febrero**.
- Si no: X03 · guiones del fandub del Cap. 2 y X04 · paquetes de ruso y turco del Cap. 2 (desde el inglés de la v1.2), los dos para la v1.3. Lectura de la encuesta bilingüe.

---

## 6. Redes: un reel y un devlog cada viernes

**Reglas para no hacer spoilers:**
- Nunca mostrar: el CG cálido (el 5.º) de ninguna cita, el cumpleaños ni la foto, el texto de las opciones de una decisión ni la barra.
- Sí se puede mostrar: sprites de calle, **los CG del acuario**, interfaz, fondos, CG de Llegada y mecánicas de los minijuegos sin contexto.
- Duración de los reels: 45–55 s.

| Viernes | Hito | Material |
|---|---|---|
| 4 dic ✅ | Empieza el Capítulo 2 | La sakura y la estación + la pregunta del capítulo como lema |
| 11 dic | Ropa de calle | **Los CG del acuario de Yotsuba e Ichika** (es donde estrenan la ropa) + sus sprites |
| 18 dic | Las cinco con ropa de calle + el álbum | Las cinco en fila y la cortinilla del obturador |
| 25 dic | Navidad (programado el 18) | Felicitación con las cinco en ropa de calle |
| 1 ene | Año Nuevo (programado el 18) | «El Capítulo 2 llega en enero» |
| 8 ene | Nuevos lugares + minijuego | El mapa de corcho con las polaroids y 10 s de un minijuego, sin contexto |
| 15 ene | **Fecha de lanzamiento** | Tráiler corto con CG de Llegada y la interfaz |
| 22 ene | **Lanzamiento v1.2** | Reel de lanzamiento + devlog bilingüe |
| 29 ene | Exámenes (programado el 23-24) | Agradecimiento y primeras cifras |

Texto en pantalla en español con subtítulos en inglés. Las cuentas solo en inglés se
replantean después del lanzamiento.

---

## 7. Puntos de control y palancas

| Punto de control | Qué debe estar hecho | Si no se cumple |
|---|---|---|
| **PC1 · Dom 20 dic** | G01–G08; **A01–A05 (25 sprites)**; **A18 (5 CG del acuario)**; A06–A08 (15 CG de citas); U01–U05, U08; M02, M03; V01 | Palanca 1 |
| **PC2 · Dom 3 ene** | G09–G13; RV1, RV2; C06, C07; M04–M06; A09, A10, A14a; AU01 | Palancas 1 y 2; si faltan más de 2 tareas, plan B. **Aquí se decide la §7 bis** |
| **PC3 · Mié 13 ene** | Español congelado (G16) y RV1–RV6 aplicadas | Plan B |

**Las palancas, en este orden.** Los tres recortes de la v1.2 del cronograma ya **no están
planificados**: el capítulo se produce completo y esto solo se toca si un punto de control
falla.

1. **Las mejoras de la §7 bis no entran** (coste 0: solo es no añadir).
2. **Interconexiones de 7.000 a 4.000 palabras.** Ahorra ~4 h.
3. **CG de los beats de 2 a 1** (−3 CG, ~3 h). Las hermanas se quedan con 13 CG en la Galería en vez de 14.
4. **Chibis: 3 expresiones en vez de 5** (`neutral`, `feliz`, `animo`; −10 PNG). Las otras dos se mapean en `mj_chibi()`.
5. **La beta se acorta** a los dos días del fin de semana (16 y 17).

**Plan B:** el lanzamiento pasa al **viernes 5 de febrero**, después de los finales. El reel
del 15 de enero anuncia esa fecha, y la S9 sigue sin trabajo del juego.

---

## 7 bis. Mejoras candidatas (se deciden el 3 de enero, en el PC2)

Lista cerrada: nada entra aquí después del PC2. **Criterio: solo entran si el 3 de enero el
arte va adelantado** (A09, A10 y A14a hechos y algún chibi empezado). Si va al día, no entran
y se van a la v1.3.

| # | Mejora | Coste | Preparación que ya se hace |
|---|---|---|---|
| 1 | **1 CG de recompensa por minijuego** (5 CG, uno por hermana, después de su minijuego del cumpleaños; solo se ven en la rama cálida, como el 5.º CG de la cita). Cada hermana pasaría de 14 a 15 CG en la Galería | ~1,5 días de arte | **G12 (29 dic) deja el hueco de 10-11 líneas marcado `[NUEVO]` en el momento de cada hermana**, así la decisión no toca texto y no deja huérfanas sus traducciones |
| 2 | Más ecos de elecciones menores (lo que pidió el 66 % de la encuesta). Texto corto repartido, sin escenas nuevas | ~3-4 h de guion | Las revisiones narrativas ya salen con la lista de dónde faltan |

**Descartado y por qué:** 2 CG por minijuego en vez de 1 (el «antes» ya lo hace el marco del
álbum con su polaroid; serían 3 días de arte que no hay); una 4.ª cita por partida (rompe el
techo de 9 puntos en tres capítulos); más palabras (cada línea se paga cuatro veces: inglés,
ruso, turco y guion de fandub); un 6.º minijuego; empezar el Cap. 3.

---

## 8. Colaboradores y beta

- **Corte: viernes 8 de enero.** Lo que haya llegado para el Cap. 1 (ruso, turco y voces del fandub) entra en la v1.2. Lo que llegue después, en la v1.3. Avisados el 4 de diciembre (X01).
- **Beta cerrada (P06), del 15 al 18 de enero.** Con los traductores (Yekta y Invogram) y el fandub: ya leen el guion completo, así que no hay spoiler nuevo, y uno de ellos lee el inglés. Build privado, no público.
  - Qué se les pide: las tres rutas de clima del cumpleaños (`invitado` / `amigo` / `tutor`), los 5 minijuegos, una partida cargada de la v1.1 (old-game) y una en inglés.
  - El build del 15 puede llevar 2-4 CG en placeholder (los del 16 y el 17). Se avisa en la guía de prueba.
  - Los reportes se aplican el 19 y el 20. Nada que toque texto en español entra después del PC3 sin pasar por T06.
- **Ruso y turco del Cap. 2:** traducen desde el inglés, así que su paquete sale después de la v1.2 (X04).
- **Fandub del Cap. 2:** los guiones salen del español congelado (X03). Las voces del Cap. 2 van en la v1.3.

---

## 9. Documentación que cambia con esta fase

| Documento | Cambio | Cuándo |
|---|---|---|
| CAP2_DEFINICION §11 | **Tabla de assets: CG 36 → 45** (apertura 8 + sección Cap. 2) y chibis 5 → 25 | S1 (D04) |
| GUIA_ARTE §2, §9, §12 | Vestuario de calle, set del Cap. 2, chibis nuevos | S1 (D02 ✅) y S7 |
| GUIA_UI §1 y §4 | Estilo «Álbum de primavera» y sus recetas | S8 (D03) |
| MINIJUEGOS/MARCO_COMUN + fichas `MJ_<H>_CAP2.md` | Marco del Cap. 2 y los cinco minijuegos | S3–S6 |
| GUIA_AUDIO §3 y §9 | Las 6 pistas nuevas (y la 7.ª si se aprueba en AU01) | S3 (C05) |
| CHANGELOG | v1.2 | S8 (D03) |
| `16_creditos.rpy` + `CREDITOS.md` | Música nueva y colaboradores, siempre los dos a la vez | S3 y S7 |

---

## 10. Seguimiento

Estados: ⬜ pendiente · 🟨 en curso · ✅ hecho · ⚠️ con problemas (explicar en Notas)

| ID | Tarea | Fase | Depende de | Semana | Estado | Notas |
|---|---|---|---|---|---|---|
| V02 | Arreglo de Android (segundo plano y volumen) | F1 | — | — | ✅ | Hecho antes de empezar el Cap. 2 |
| P00 | Keystores fuera del repo y `.gitignore` | F0 | — | S1 | ✅ | |
| D01 | Subir cronograma + CAP2_DEFINICION (chibis 25) | F0 | — | S1 | ✅ | |
| C01 | Estructura del Cap. 2 en código | F0 | — | S1 | ✅ | |
| G01 | Apertura | F2 | — | S1 | ✅ | borrador corregido; pulido final tras las revisiones narrativas |
| A00 | Fichas de vestuario de calle | F0 | — | S1 | ✅ | |
| G02 | Cita de Yotsuba | F2 | G01 | S1 | ✅ | 6 movimientos; ~2.100 palabras sumando ramas; integrada en C02 |
| C02 | Integrar la apertura | F3 | C01, G01 | S1 | ✅ | Verificada con testcases; `miku_c2` y los cinco `c2_radiante` definidos en `00_definiciones.rpy` (subidos el 06/12/2026) |
| X01 | Aviso de corte a traductores y fandub | F0 | — | S1 | ✅ | |
| V01 | Rollback (`fix_rollback` + «Atrás») | F0 | — | S1 | ✅ | Política en GUIA_RENPY §3 |
| A01 | Sprites de calle · Yotsuba | F1 | A00 | S1 | ✅ | Cinco sprites c2 normalizados (commit a1d972c) |
| A02 | Sprites de calle · Ichika | F1 | A00 | S1 | ✅ | Cinco sprites c2, 760×930; halo con `--solo-halo` + `--tenir-borde` |
| D02 | GUIA_ARTE §2 con el vestuario del Cap. 2 | F0 | A00 | S1 | ✅ | |
| G03 | Cita de Ichika | F2 | G01 | S1–S2 | ✅ | Borrador corregido el sáb 5 (adelanto); pulido el lun 7 |
| A18 | **CG del acuario, 5 individuales** | F3 | A00, G01 | S1–S2 | ✅ | **Nuevo en la v1.3.** **a hecho el dom 6** (Yotsuba, Ichika, Miku; el de Miku con corrección de brazos y ojos en ChatGPT pegada con máscara) · Estrenan la ropa de calle. b hecho el lun 7 (Nino: B3 + edición en ChatGPT de ojos, manos y borde, más corrección a mano; Itsuki: render 1 sin retoque) · **Pendiente (10/12):** retocar `cg_miku_acuario` para la rebeca a la cintura y el jersey metido en la falda (cambio de A03) |
| D04 | **Corregir la tabla de assets de CAP2_DEFINICION §11** | F0 | — | S1 | ✅ | **Nuevo en la v1.3.** CG 36 → 45 |
| U01 | Base del álbum (papel, washi, estilo por capítulo) | F1 | — | S1–S2 | ✅ | Adelantado al sáb 5: `ui/album/` (papel + washi ×5, ~97 KB), `ui_estilo` y `ui_png()`; GUIA_UI §4 |
| U02 | Cortinillas | F1 | U01 | S2 | ✅ | Hecho el lun 7: `with obturador` (0,68 s, cambio de lugar dentro de una cita o de la apertura) y `with pagina` (0,72 s, hub, minijuego y secciones) en `13b_cortinillas_album.rpy`; solo con `ui_estilo` «album» (si no, dissolve mudo). Sonidos derivados de `camara` y `hoja` (sin material nuevo ni créditos). Prueba: `jump cortinillas_album_prueba`; GUIA_UI §4. Se integran en C03/C04/C05 |
| G02b | Menú de gesto de la cita de Yotsuba | F2 | G02 | S2 | ✅ | Pulido el lun 7; se integra en C03a el mar 8 |
| G04 | Cita de Miku | F2 | G01 | S2 | ✅ | Borrador y corrección el mar 8, pulido el mié 9; integrada en C03b |
| G05 | Cita de Nino | F2 | G01 | S2 | 🟨 | Borrador corregido el mié 9, `03_cap2_Nino.rpy` ya en `game/`, sin integrar; pulido el vie 11; integración en C04 el dom 13 |
| G06 | Cita de Itsuki | F2 | G01 | S2 | 🟨 | Borrador corregido el jue 10 (2.499 palabras sumando ramas), `03_cap2_Itsuki.rpy` ya en `game/`, sin integrar; pulido el sáb 12; integración en C04 el dom 13 con Nino. Cambios frente al plan en CAP2_DEFINICION §5 (libreta de deudas, la disculpa como «último hilo», CG 5 de los dos bajo los farolillos); variable `itsuki_disculpa_cap2` y hablante `puestera` en §12 |
| C03 | Hubs del Cap. 2 + citas de Yotsuba, Ichika y Miku | F3 | C02, G02–G04 | S2 | ✅ | C03a el mar 8 (hubs con mapa provisional + citas de Yotsuba e Ichika); C03b el mié 9 (cita de Miku) |
| U08 | Estilo del Cap. 2 para la caja «DECISIÓN» | F1 | U01, U03 | S3 | ⬜ | **Nuevo (10/12), jue 17.** La caja de arriba de cada decisión con peso («DECISIÓN», «¿Qué le dirás a…?» y el motivo) sigue con el estilo del Cap. 1 en el Cap. 2. **No se rehace:** misma caja, mismo tamaño (1340×240) y sitio, mismos textos, legibles; solo cambia el «vestido» al del álbum, como las polaroids de U03 (papel, cinta washi de su color, bordes suaves). Igual que U03: `if es_album` en `choice_peso`, el Cap. 1 idéntico, reutilizando `papel.png` y `washi_<h>.png` antes de crear PNG nuevos (si hacen falta, en `generar_ui.py album`; `ui_png()` ya está puesto). **Las cajas de diálogo no cambian** (decisión del 10/12). Comprobar con `jump decision_album_prueba` |
| U03 | «Hora de decidir» + tarjetas polaroid | F1 | U01 | S2 | ✅ | Hecho el jue 10 en `choice_peso` (`07_ui.rpy`), elegido por `ui_estilo` como U02: visor que se cierra y enfoca (`blur`), «clic» (`visor.mp3`, derivado de `camara`, sin material nuevo ni créditos) y polaroids (`Frame` de un PNG, mismos altos que el Cap. 1). `DEC_RITMOS_ALBUM`, listo a 1,45 s. PNG nuevos en `ui/album/` (`polaroid`, `polaroid_foto`, `visor`). Comprobado en el PC con testcases: las 5 hermanas, alturas de 1/2/3/6 líneas, salida directa en rollback, carga, saltar y Transiciones apagado, `dec_autocomprobar()` y el Cap. 1 idéntico píxel a píxel. **Sin comprobar:** Android real (coste del `blur` y del giro del texto en un teléfono pequeño) y el ritmo fino de la animación, que las capturas no siguen. Prueba: `jump decision_album_prueba`; GUIA_UI §4 |
| T01 | Inglés, tanda 1 | F4 | C02, C03 | S2 | ⬜ | |
| A03 | Sprites de calle · Miku | F1 | A00 | S2 | ✅ | Jue 10: cinco sprites c2, 760×930; `--ojos`/`--eje` a mano, `--tenir-borde`, rebeca igualada en `escondida` y `radiante`, cuerpo estirado en vertical para alinear el bajo de la falda (FICHAS §2). Rebeca corta a la cintura y jersey metido en la falda (FICHAS §1). **Pendiente:** retocar `cg_miku_acuario` (rebeca a la cintura, jersey metido en la falda) |
| A04 | Sprites de calle · Nino | F1 | A00 | S2 | ⬜ | |
| A05 | Sprites de calle · Itsuki | F1 | A00 | S2 | ⬜ | Cierra los 25 sprites el dom 13 |
| M02 | Marco de minijuegos «Álbum» | F1 | U01 | S2 | ⬜ | |
| C04 | Integrar citas de Nino e Itsuki | F3 | C03, G05, G06 | S2 | ⬜ | |
| G07 | Beat de Yotsuba | F2 | G02–G06 | S3 | ⬜ | |
| G08 | Beat de Ichika | F2 | G07 | S3 | ⬜ | |
| M01a | Diseño de los minijuegos de Yotsuba, Nino e Itsuki | F3 | G02, G05, G06 | S3 | ⬜ | |
| M03 | Minijuego de Yotsuba | F3 | M01a, M02 | S3 | ⬜ | |
| AU01 | Elegir las pistas con licencia | F3 | G02–G06 | S3 | ⬜ | 6 + decidir la 7.ª (acuario) + el tema del menú principal del Cap. 2. Créditos en `16_creditos.rpy` y `CREDITOS.md` |
| U04 | Mapa de corcho + «Cita completada» | F1 | U01, A01–A05 | S3 | ⬜ | Adelantado: los sprites están desde el dom 13 |
| U05 | Calendario de hojas + menú principal del Cap. 2 | F1 | U01, A01–A05 | S3 | ⬜ | El menú del Cap. 2 sustituye al del Cap. 1 al terminar el Cap. 1 (`persistent.cap1_estado`). Incluye el logo del Cap. 2 con los sprites `c2_` (`generar_logo.py`) y la tarjeta `cortinilla_cap2_inicio` si ya hay título. Tema del menú: el que salga de AU01 |
| A06 | CG de la cita de Yotsuba + fondo del parque | F3 | G02 | S3 | ⬜ | Jue 17 |
| A07 | CG de la cita de Ichika + salón de actos | F3 | G03 | S3 | ⬜ | |
| A08 | CG de la cita de Miku + museo | F3 | G04 | S3 | ⬜ | Dom 20. 5 CG: `cg_miku_vestibulo`, `cg_miku_armadura`, `cg_miku_estandarte`, `cg_miku_mirada` y `cg_miku_banco` (`images/cg/cap2_citas/`). Fondo: `bg_museo_sengoku` (`images/bg/cap2_citas/museo_sengoku.webp`; `bg_museo_sengoku_cierre` sale de él por Transform) |
| C05 | Integrar beats de Yotsuba e Ichika + música + créditos | F3 | C04, G07, G08, AU01 | S3 | ⬜ | |
| T02 | Inglés, tanda 2 | F4 | C04, C05 | S3 | ⬜ | |
| G09 | Beat de Miku | F2 | G08 | S4 | ⬜ | Si los exámenes lo permiten; si no, sábado 26 |
| M01b | Diseño de los minijuegos de Ichika y Miku | F3 | G08, G09 | S4 | ⬜ | |
| M04 | Minijuego de Itsuki | F3 | M01a, M02 | S4 | ⬜ | |
| A09 | CG de la cita de Nino + calle comercial | F3 | G05 | S4 | ⬜ | |
| A10 | CG de la cita de Itsuki + calle de puestos | F3 | G06 | S4 | ⬜ | Cierra los 25 CG de citas. CG (G06): `cg_itsuki_libreta`, `cg_itsuki_puestos`, `cg_itsuki_tachado`, `cg_itsuki_taburete`, `cg_itsuki_pincho`. Fondo: `bg_calle_puestos` (`images/bg/cap2_citas/calle_puestos.webp`; la versión de noche sale por Transform, no es otro archivo) |
| M05 | Minijuego de Nino | F3 | M01a, M02 | S4–S5 | ⬜ | |
| G10 | Víspera | F2 | G09 | S5 | ⬜ | |
| G11 | Cumpleaños 1 (llegada, mesa, regalos) | F2 | G10 | S5 | ⬜ | |
| C06 | Integrar beat de Miku + víspera | F3 | C05, G09, G10 | S5 | ⬜ | |
| G12 | Cumpleaños 2 (momentos de las cinco) | F2 | G11, M01a, M01b | S5 | ⬜ | **Deja el hueco `[NUEVO]` de 10-11 líneas por hermana para el CG de la §7 bis** |
| A14a | CG del beat de Yotsuba (2) | F3 | G07 | S5 | ⬜ | |
| M06 | Minijuego de Ichika | F3 | M01b, M02 | S5 | ⬜ | |
| G13 | Cumpleaños 3 + chat | F2 | G12 | S5 | ⬜ | |
| RV1 | Revisión narrativa · Yotsuba | F2 | G01–G12 | S5 | ⬜ | Mié 30, día propio |
| C07 | Integrar cumpleaños + chat + `clima_cap2` + `cumple_mj` | F3 | G11–G13, M03–M05 | S5 | ⬜ | Los de Ichika y Miku se enganchan en S6 |
| RV2 | Revisión narrativa · Ichika | F2 | G03, G08, G11–G13 | S5 | ⬜ | Dom 3, día propio |
| T03 | Inglés, tanda 3 | F4 | C06, C07 | S5 | ⬜ | |
| G14 | Interconexiones 1–3 | F2 | G02–G13, RV1, RV2 | S6 | ⬜ | Completas: 7.000 palabras |
| G15 | Interconexiones 4–6 | F2 | G14 | S6 | ⬜ | |
| M07 | Minijuego de Miku | F3 | M01b, M02 | S6 | ⬜ | |
| A19 | **`cg_raiha_tanque`, `cg_yotsuba_raiha`, `cg_foto_acuario` + fondo del acuario** | F3 | G01 | S6 | ⬜ | **Nuevo en la v1.3** (jue 7) |
| C08 | Integrar interconexiones + celos + eco de la fría | F3 | G14, G15 | S6 | ⬜ | |
| RV3 | Revisión narrativa · Miku | F2 | G15 | S6 | ⬜ | Vie 8, día propio |
| T04 | Inglés, tanda 4 | F4 | C07, RV3 | S6 | ⬜ | |
| A14b | CG de los beats de Ichika y Miku (4) | F3 | G08, G09 | S6 | ⬜ | Completo: ya no se recorta a 2 |
| RV4 | Revisión narrativa · Nino | F2 | G15 | S6 | ⬜ | Sáb 9, día propio |
| T05 | Inglés, tanda 5 (interconexiones) | F4 | C08 | S6 | ⬜ | |
| A11 | Chibis de Yotsuba, Itsuki y Nino (15) | F1 | A01, A04, A05 | S6 | ⬜ | 5 expresiones: ya no se recorta a 3 |
| RV5 | Revisión narrativa · Itsuki | F2 | G15 | S6 | ⬜ | Dom 10, día propio |
| U06 | Barra «páginas del álbum» + leyenda; chat y «Continuará» | F1 | U01, A01–A05 | S6 | ⬜ | |
| U07 | Tarjetas de Finales que crecen con el progreso | F1 | U06 | S6 | ⬜ | **Nuevo (07/12).** Mejor % por hermana en `persistent` (sembrado con `cap1_estado`), imágenes de `PROG_IMAGEN` y velo que baja con el %; sin sombra al 100 % (final conseguido). Diseño en CAP2_DEFINICION, «Tarjetas de Finales». Junto a U06, el dom 10 ene. Los sprites de boda aún no existen: hasta entonces el 90 enseña `radiante` |
| RV6 | Revisión narrativa · MC y secundarios | F2 | G01–G15 | S7 | ⬜ | Mar 12, día propio y sin arte |
| C09 | Continuidad, `CAP2_DISPONIBLE`, partidas v1.1 (old-game) | F5 | C07, C08 | S7 | ⬜ | |
| G16 | Cierre de las revisiones y congelación del español | F4 | RV1–RV6 | S7 | ⬜ | Mié 13 = PC3 |
| T06 | Inglés: líneas huérfanas + interfaz, minijuegos y créditos + revisor | F4 | G16, U01–U06, M03–M07 | S7 | ⬜ | |
| A12 | Chibis de Ichika y Miku (10) | F1 | A02, A03 | S7 | ⬜ | |
| A13 | Maruo, 2 sprites | F5 | — | S7 | ⬜ | |
| P01 | Checklist de rutas + pruebas automáticas | F5 | C09, T06 | S7 | ⬜ | |
| T07 | **Pase de lectura del inglés** | F4 | T06 | S7 | ⬜ | **Nuevo en la v1.3** (vie 15). Es la fuente del ruso y del turco |
| P06 | **Beta cerrada (build privado + guía de prueba)** | F5 | P01, T07 | S7 | ⬜ | **Nuevo en la v1.3.** Del 15 al 18 de enero (§8) |
| A16 | CG del cumpleaños (mesa + foto ×3) | F3 | G11, G13 | S7 | ⬜ | |
| A15 | Fondo del acuario (con A19) + departamento decorado | F3 | G01, G11 | S7 | ⬜ | |
| X02 | Integrar ruso, turco y voces del Cap. 1 recibidos | F5 | Corte 08/01 | S7 | ⬜ | |
| A20 | **CG de la víspera + CG del reencuentro de Maruo e Isanari** | F3 | G10, G13, A13 | S7 | ⬜ | **Nuevo en la v1.3** (dom 17) |
| A17 | `cg_maruo_reunion` rehecho | F5 | A13 | S7 | ⬜ | |
| P02 | Reportes de la beta + checklist jugada | F5 | P06, A16, A20 | S8 | ⬜ | 19 y 20 de enero |
| D03 | CHANGELOG v1.2 + GUIA_UI + MARCO_COMUN + CAP2_DEFINICION | F6 | P02 | S8 | ⬜ | |
| P05 | Encuesta del Cap. 2 en ES y EN | F6 | — | S8 | ⬜ | |
| P03 | Builds + prueba en Android real | F6 | P02 | S8 | ⬜ | |
| P04 | Lanzamiento v1.2 (itch.io, devlog) + R08 (reel) | F6 | P03 | S8 | ⬜ | Vie 22 |
| MJ-CG | CG de recompensa de los minijuegos (§7 bis, 5 CG) | F3 | PC2, G12 | S6–S7 | ⬜ | **Se decide el 3 de enero** |
| ECOS+ | Más ecos de elecciones menores (§7 bis) | F2 | PC2, RV1–RV6 | S6 | ⬜ | **Se decide el 3 de enero** |
| X03 | Guiones del fandub del Cap. 2 | — | G16 | S10 | ⬜ | v1.3 |
| X04 | Paquetes de ruso y turco del Cap. 2 | — | P04 | S10 | ⬜ | v1.3 |
| R01–R09 | Reel + devlog de cada viernes (§6) | — | — | S1–S9 | 🟨 | R01 ✅ |

# Capítulo 2 — cronograma de producción (v1.2)

**Sesión de planificación del 30/11/2026, ajustada el 01/12/2026** (vacaciones de fin de año
y semana de exámenes finales). Calendario semana por semana para producir el Capítulo 2 y
publicarlo como **v1.2**, en español e inglés a la vez. Es la referencia de esta fase: cada
chat o sesión nueva lo lee antes de empezar y, al terminar, actualiza la tabla de
**Seguimiento** (§10).

Fuentes: `docs/CAPITULO_2/CAP2_DEFINICION.md` (qué se hace), el análisis de la encuesta
(`claude/ANALISIS_ENCUESTA_CAP1.md`, en el Proyecto), `docs/CAPITULO_1/CAP1.md`, las guías
de `docs/`, `docs/MINIJUEGOS/` y `docs/PLAN_TRADUCCION_Y_ENCUESTA.md` (ritmos medidos en
la v1.1). Si este cronograma choca con CAP2_DEFINICION, manda la definición; si choca con
el código, manda el código.

---

## 1. Fechas clave

| Fecha | Hito |
|---|---|
| **Mar 1 dic** | Empieza el Capítulo 2 (con la apertura) |
| **Dom 20 dic** | Punto de control 1: las 5 citas y los beats de Yotsuba e Ichika escritos; 25 sprites de calle |
| Vie 25 dic – Dom 3 ene | Vacaciones: se escriben la víspera y el cumpleaños entero |
| **Dom 3 ene** | Punto de control 2: todo el guion menos las interconexiones; 3 minijuegos |
| **Mié 6 ene** | Guion completo (borrador corregido y pulido) |
| Mié 30 dic – Lun 11 ene | Revisiones narrativas de personaje (seis, dentro de los días de guion) |
| **Vie 8 ene** | Corte para colaboradores (ruso, turco y voces del Cap. 1 que entran en la v1.2) |
| **Mar 12 ene** | **Español congelado** |
| **Dom 17 ene** | **Juego completo** (todo el arte, el código y el inglés) |
| **Vie 22 ene** | **Lanzamiento de la v1.2** |
| Lun 25 – Dom 31 ene | Exámenes finales: sin trabajo del juego |
| Vie 5 feb | Colchón: fecha de lanzamiento si se activa el plan B (§7) |

---

## 2. Supuestos y capacidad

**Horas de Adrian**
- Lunes a jueves: hasta 2 h → guion (cada día, pulir la sección anterior y corregir la siguiente)
  y lanzar o revisar sesiones de Claude Code.
- Viernes: hasta 2 h → **solo contenido para redes** (reel + devlog semanal sin spoilers).
- Sábado y domingo: hasta 4 h → **arte** (una hermana por día) con una sesión de Claude Code
  en paralelo, aprovechando las esperas de PixAI.
- **Días de vacaciones** (26 al 30 de diciembre, 2 y 3 de enero): hasta 4 h, como un fin de
  semana. Libres para la familia: 24, 25 y 31 de diciembre y 1 de enero.
- Unas 16 h de desarrollo por semana normal.

**Calendario universitario.** Las semanas del cronograma van de lunes a domingo. La semana de
vacaciones (S5) no cuenta en la universidad, así que la semana 8 del bimestre es la S9.

| Semana | Fechas | Universidad | Horas de desarrollo |
|---|---|---|---|
| S1 | mar 1 – dom 6 dic | Semana 1, suave | ~14 |
| S2 | 7 – 13 dic | Semana 2, suave | ~16 |
| S3 | 14 – 20 dic | Semana 3, suave | ~16 |
| S4 | 21 – 27 dic | Semana 4: **exámenes** + Navidad; vacaciones desde el 25 | ~12 |
| S5 | 28 dic – 3 ene | **Vacaciones** (no cuenta) | ~20 |
| S6 | 4 – 10 ene | Semana 5, más carga (posibles exámenes adelantados) | ~14 |
| S7 | 11 – 17 ene | Semana 6 (posibles exámenes adelantados) | ~14 |
| S8 | 18 – 24 ene | Semana 7 | ~10 (pruebas y lanzamiento) |
| S9 | 25 – 31 ene | Semana 8: **exámenes finales**, fin del ciclo | 0 |
| S10 | 1 – 7 feb | Fin del ciclo | Colchón (plan B) |

**Lo que cuesta el capítulo en horas de Adrian:** unas 120-140 h.
- Guion (corregir los borradores de Claude y revisar el pulido): ~30 h.
- Arte (25 sprites, 25 chibis, 36 CG, 7 fondos, Maruo): ~45-50 h. Es el bloque más grande.
- Interfaz, minijuegos, código, inglés, pruebas y publicación: ~50-60 h, casi todo
  supervisando sesiones de Claude Code.

**Cuadra solo si se cumplen tres condiciones:**
1. **El inglés se hace por tandas**, a medida que cada sección queda integrada, y no todo al
   final. Una corrección posterior en español deja huérfana su línea en inglés: se anota y se
   rehace en la última tanda (proceso E2 de la v1.1).
2. **Claude Code trabaja mientras Adrian hace otra cosa:** las sesiones de interfaz, de
   minijuegos y de integración corren durante el arte del fin de semana o mientras se
   corrige un borrador.
3. **Hay recortes decididos de antemano** (§7), que se activan en los puntos de control.

**Margen.** Las vacaciones adelantan el guion: el cumpleaños queda escrito el 2 de enero y el
guion completo el 6. Lo más justo es el arte de la S7 (cuatro días de arte para cerrar beats,
acuario, cumpleaños y Maruo). Si se pasa, se activa el recorte 2 (§7). Si aun así no llega, el
plan B (5 de febrero) cae después de los finales, así que nunca se trabaja en la S9.

---

## 3. Cómo trabajamos

### Leyenda de herramientas
- **Chat** = Claude en claude.ai, dentro del Proyecto (lee las instrucciones, CAP2_DEFINICION y este cronograma).
- **Code** = Claude Code local sobre la carpeta del juego (edita los `.rpy`, genera PNG, hace commits).
- **Manual** = lo hace Adrian (PixAI, ChatGPT para Maruo, launcher de Ren'Py, itch.io).
- **Esfuerzo:** bajo / medio / alto. En Claude Code se fija con `/effort`; en el chat, el razonamiento extendido equivale a «alto».
- **Sesiones:** cuántos chats o sesiones nuevas calculo para la tarea.

**Por qué estos modelos**
- **Opus 5.5 · alto:** guion (voz de cada hermana, ramas que no se delatan, ecos), interfaz,
  minijuegos y todo lo que se propaga a todo el juego (estructura, continuidad, rollback).
- **Sonnet 5.5 · alto:** traducción en volumen (skill `traducir-tl`) e integración de escenas
  que siguen una plantilla ya hecha.
- **Sonnet 5.5 · medio:** redes, búsqueda de música, correcciones puntuales, documentación.

### Flujo de cada sección de guion
1. **Chat nuevo (Opus 5.5 · alto):** Claude escribe la sección completa en `.rpy` (con
   `decision_peso`, `sumar_punto`, ecos y `show` con posición) a partir de CAP2_DEFINICION
   y de las secciones ya pulidas.
2. **Adrian corrige** directamente sobre el texto: voz, chistes, lo que no le suena.
3. **Mismo chat (normalmente al día siguiente):** Claude pule. Comprueba que ninguna línea pase
   de ~100 caracteres, que las líneas importantes funcionen sin el nombre del MC (doblaje), que
   la cálida no siempre ocupe la misma posición del menú y que los assets nuevos estén marcados
   con `[NUEVO]`.
4. **Code:** integra la sección en su `.rpy`, hace el lint y el commit. Esa versión es la
   que entra en la tanda de inglés.
5. Los assets `[NUEVO]` de la sección pasan a la lista de arte del fin de semana siguiente.

**Ritmo de los días de guion:** cada día se pule la sección de ayer y se escribe y corrige la
siguiente. Así cada sección ocupa un día y medio, y ningún día queda solo con un pulido. En
vacaciones, con 4 h, entran dos pasos de guion por día.

**Prompt de partida para cada sección (Chat):**
```
Sección: [G0X · nombre] del Capítulo 2. Lee CAP2_DEFINICION.md (§ de esta sección),
CRONOGRAMA_CAP2.md (§3) y las secciones ya pulidas: [lista de archivos].
Escribe la sección completa, lista para el juego, con todas sus ramas, sin pasar de
[N] palabras. Marca con [NUEVO] cada asset que no exista. Al final, lista los assets
[NUEVO], las variables que lees y escribes, y los ecos que siembras o cobras.
```

### Revisiones narrativas de personaje
Como en el Cap. 1, una revisión por personaje y por sesión. Son seis: las cinco hermanas y una
conjunta del **MC y los secundarios** (Raiha, Isanari y Maruo), que en el Cap. 2 son color y no
tienen trama. **No añaden días:** sustituyen a la lectura global de G16 y ocupan los días de
guion que solo tenían un pulido.

**Cuándo:** cada una va cuando el material de ese personaje ya está escrito. Yotsuba e Ichika
se revisan **antes** de las interconexiones, que llevan sus celos, así que lo que salga de sus
revisiones entra directamente en G14 y G15.

| ID | Personaje | Día | Material que lee |
|---|---|---|---|
| RV1 | Yotsuba | Mié 30 dic | Apertura, cita, beat, víspera, cumpleaños 1 y 2 |
| RV2 | Ichika | Dom 3 ene | Cita, beat, cumpleaños 1 a 3 |
| RV3 | Miku | Mié 6 ene | Cita, beat, cumpleaños, interconexiones (celos de la 6) |
| RV4 | Nino | Jue 7 ene | Cita, beat de Miku (su línea), cumpleaños, interconexiones |
| RV5 | Itsuki | Jue 7 ene | Cita, cumpleaños, interconexiones |
| RV6 | MC y secundarios | Lun 11 ene | Pensamientos y opciones del MC; Raiha, Isanari y Maruo en la apertura, la víspera y el cumpleaños |

**Qué revisa cada una** (Chat nuevo, Opus 5.5 · alto, ~45 min de Adrian):
- Cómo responde ese personaje a la pregunta del capítulo en cada rama (cálida, tibia, fría y no visitada).
- Voz: la actitud base común y las marcas según la rama del Cap. 1, y que no haya frases con aire de IA.
- La escalera del romance: en la cálida, un gesto físico de ella y lo que él sabe en un pensamiento; en la tibia, como mucho un «casi»; nada en la fría.
- Que las opciones no se delaten y que la fría no suene cruel.
- Los ecos que cobra y siembra, y los celos dentro de sus límites (§7 de CAP2_DEFINICION).
- Los sprites: qué expresión de calle va en cada línea y si alguna escena pide una que no existe. Es la evaluación de sprites del Cap. 1, metida aquí.
- Sale una lista de cambios línea por línea. Se aplican en el mismo chat y Code vuelve a integrar.

**Reglas:**
- No se reabren las decisiones de CAP2_DEFINICION: la revisión pule, no rediseña.
- Una línea que cambie después de su tanda de inglés queda huérfana y se rehace en T06.

---

## 4. Fases y camino crítico

| Fase | Semanas | Qué | Depende de |
|---|---|---|---|
| **F0 · Preparación** | S1 | Vestuario de calle, estructura del Cap. 2 en código, rollback, seguridad, correcciones a CAP2_DEFINICION | — |
| **F1 · Fundaciones** | S1–S6 | 25 sprites de calle, 25 chibis, interfaz «Álbum de primavera» | Vestuario |
| **F2 · Guion** | S1–S7 | Apertura → 5 citas → 3 beats → víspera → cumpleaños + chat → 6 interconexiones → revisiones | — |
| **F3 · Producción contra escena** | S1–S7 | CG y fondos, integración en código, audio, minijuegos (cada uno después de su cita o beat), ecos, celos, `clima_cap2`, barra con leyenda | Escena escrita |
| **F4 · Congelación + inglés** | S2–S7 | Tandas de inglés por sección; cierre de las revisiones y congelación | Sección integrada |
| **F5 · Pruebas y v1.2** | S7–S8 | Rutas completas, partidas viejas, Maruo, `CAP2_DISPONIBLE` | F4 |
| **F6 · Lanzamiento** | S8 | Builds, itch.io, devlog, encuesta bilingüe | F5 |

**Orden de escritura:**
- Citas de Yotsuba e Ichika primero: son las dos que la encuesta pide cuidar (gancho y Grieta clara).
- Los beats después de las citas, porque leen la rama de cada cita.
- Las interconexiones al final: son el tejido entre bloques y lo primero que se recorta.

```
CAMINO CRÍTICO
GUION: apertura → citas → beats → víspera → cumpleaños → interc. → CONGELACIÓN → últimas tandas EN → PRUEBAS → v1.2
         └─ cada sección pulida libera: su código, su tanda de inglés, sus CG/fondos (≈1 semana después)
            y, si toca, el diseño de su minijuego

RAMAS QUE ALIMENTAN LAS PRUEBAS
Vestuario → sprites de calle → menú y mapa del hub (polaroids) → barra «páginas del álbum» (radiante)
                             └→ chibis (25) → minijuegos (mientras tanto, la flor de repuesto de mj_chibi)
Interfaz «Álbum»: base y washi → cortinillas → «Hora de decidir» y polaroids → marco de minijuegos → 5 minijuegos

FUERA DEL CAMINO CRÍTICO (no bloquean la v1.2)
Guiones del fandub del Cap. 2 y paquetes de ruso y turco del Cap. 2 → después de lanzar, para la v1.3
```

**El rollback va adelantado a F0:** así todos los menús del Cap. 2 se escriben y se prueban ya
con `fix_rollback`. (El arreglo de Android de la v1.2 ya está hecho.)

---

## 5. Calendario semana por semana

Formato de cada fila: **ID · tarea · herramienta · modelo · esfuerzo · sesiones.**
Los ID son los de la tabla de seguimiento (§10).

### S1 · mar 1 – dom 6 dic · arranque (~14 h)

| Día | Tarea | Herramienta | Modelo · esfuerzo | Sesiones |
|---|---|---|---|---|
| Mar 1 | P00 · Keystores fuera del repo y `*.keystore` en `.gitignore`. D01 · Subir este cronograma y corregir CAP2_DEFINICION (chibis 5 → 25). C01 · Estructura del Cap. 2: archivos `03_cap2_*.rpy`, labels con marcadores, variables nuevas (§12) con `default`, `save_name`, `hub_visitadas_cap2`, uso de `rama_cap` | Manual + Code | Opus 5.5 · alto | 1 |
| Mar 1 | G01 · Apertura (2.500 palabras): borrador → corrección | Chat | Opus 5.5 · alto | 1 |
| Mié 2 | G01 · Pulido. A00 · Fichas de vestuario de calle (5 atuendos, prompts PixAI, texto para GUIA_ARTE §2) | Chat | Opus 5.5 · alto | — + 1 |
| Jue 3 | G02 · Cita de Yotsuba «Un día sin cuenta» (1.900): borrador → corrección · *Code:* C02 · Integrar la apertura (plantilla del Cap. 2: ecos 1, 8 y 11, variantes de `e6_domingo`) | Chat + Code | Opus 5.5 · alto | 1 + 1 |
| Vie 4 | R01 · Devlog #1 + reel (§6). X01 · Mensaje a traductores y fandub con el corte del 08/01 | Chat | Sonnet 5.5 · medio | 1 |
| Sáb 5 | A01 · Sprites de calle de Yotsuba (5) · *Code:* V01 · Rollback (`fix_rollback` tras cada elección + botón «Atrás») | Manual + Code | — · Opus 5.5 · alto | 1 |
| Dom 6 | A02 · Sprites de calle de Ichika (5) · *Code:* D02 · GUIA_ARTE §2 con el vestuario del Cap. 2 | Manual + Code | — · Sonnet 5.5 · medio | 1 (corta) |

### S2 · 7 – 13 dic (~16 h)

| Día | Tarea | Herramienta | Modelo · esfuerzo | Sesiones |
|---|---|---|---|---|
| Lun 7 | G02 · Pulido. G03 · Cita de Ichika «La escena»: borrador → corrección · *Code:* U01 · Base del álbum: papel, washi ×5, estilo por capítulo en `generar_ui.py` | Chat + Code | Opus 5.5 · alto | 1 + 1 |
| Mar 8 | G03 · Pulido. G04 · Cita de Miku «La guía»: borrador → corrección · *Code:* U02 · Cortinillas (obturador / paso de página) y sus sonidos | Chat + Code | Opus 5.5 · alto | 1 + 1 |
| Mié 9 | G04 · Pulido. G05 · Cita de Nino «La receta»: borrador → corrección · *Code:* C03a · Hubs del Cap. 2 (mapa provisional hasta U04) + citas de Yotsuba e Ichika | Chat + Code | Opus 5.5 · alto | 1 + 1 |
| Jue 10 | G05 · Pulido. G06 · Cita de Itsuki «La deuda»: borrador → corrección · *Code:* C03b · Integrar la cita de Miku | Chat + Code | Opus 5.5 · alto · Sonnet 5.5 · alto | 1 + 1 |
| Vie 11 | R02 · Reel + devlog | Chat | Sonnet 5.5 · medio | 1 |
| Sáb 12 | A03 · Sprites de calle de Miku · *Code:* U03 · «Hora de decidir» (visor que enfoca) + tarjetas polaroid | Manual + Code | — · Opus 5.5 · alto | 1 |
| Dom 13 | A04 · Sprites de calle de Nino · *Code:* T01 · Inglés, tanda 1: apertura + citas de Yotsuba, Ichika y Miku (~8.000) | Manual + Code | — · Sonnet 5.5 · alto | 1 |

### S3 · 14 – 20 dic (~16 h) · punto de control 1

| Día | Tarea | Herramienta | Modelo · esfuerzo | Sesiones |
|---|---|---|---|---|
| Lun 14 | G06 · Pulido. G07 · Beat de Yotsuba «La cuenta atrás» (1.600): borrador → corrección · *Code:* C04 · Integrar las citas de Nino e Itsuki | Chat + Code | Opus 5.5 · alto · Sonnet 5.5 · alto | 1 + 1 |
| Mar 15 | G07 · Pulido. M01a · Diseño de los minijuegos de Yotsuba, Nino e Itsuki + regla de dificultad base del Cap. 2 (una ficha `MJ_<H>_CAP2.md` por minijuego) · *Code:* M02 · Marco de minijuegos «Álbum» + entrada y salida (página del álbum) | Chat + Code | Opus 5.5 · alto | 1 + 1 |
| Mié 16 | G08 · Beat de Ichika «El horario de las cinco»: borrador → corrección · *Code:* M03a · Minijuego de Yotsuba (observación) | Chat + Code | Opus 5.5 · alto | 1 + 1 |
| Jue 17 | G08 · Pulido. AU01 · Elegir las 6 pistas (5 citas + cumpleaños) con licencia, según GUIA_AUDIO §2 · *Code:* M03b · Pulir el de Yotsuba | Chat + Code | Opus 5.5 · alto · Sonnet 5.5 · medio | 1 + 1 |
| Vie 18 | R03 · Reel + devlog. Dejar programados R04 (25 dic) y R05 (1 ene) | Chat | Sonnet 5.5 · medio | 1 |
| Sáb 19 | A05 · Sprites de calle de Itsuki · *Code:* C05 · Integrar los beats de Yotsuba e Ichika + las 6 pistas (AU02) y sus créditos en `16_creditos.rpy` y `CREDITOS.md` | Manual + Code | — · Sonnet 5.5 · alto | 1 |
| Dom 20 | A06 · CG de la cita de Yotsuba (4 + cálido) + fondo del parque · *Code:* T02 · Inglés, tanda 2: citas de Nino e Itsuki + beats de Yotsuba e Ichika (~7.000) · **Punto de control 1** (§7) | Manual + Code | — · Sonnet 5.5 · alto | 1 |

### S4 · 21 – 27 dic · exámenes + Navidad; vacaciones desde el 25 (~12 h)

De lunes a miércoles, mínimos: el guion se hace solo si los exámenes lo permiten (si no, pasa
al sábado 26). Claude Code trabaja solo y Adrian revisa capturas.

| Día | Tarea | Herramienta | Modelo · esfuerzo | Sesiones |
|---|---|---|---|---|
| Lun 21 | G09 · Beat de Miku «El pastel»: borrador → corrección · *Code:* U04a · Mapa del hub en corcho con polaroids | Chat + Code | Opus 5.5 · alto | 1 + 1 |
| Mar 22 | G09 · Pulido · *Code:* U04b · «Cita completada» (foto pegada con washi) | Chat + Code | Opus 5.5 · alto | — + 1 |
| Mié 23 | M01b · Diseño de los minijuegos de Ichika y Miku · *Code:* U05 · Calendario de hojas (cuenta atrás) + menú principal del Cap. 2 | Chat + Code | Opus 5.5 · alto | 1 + 1 |
| Jue 24 – Vie 25 | **Familia (Nochebuena y Navidad).** R04 · Post programado | — | — | — |
| Sáb 26 | A07 · CG de Ichika + fondo del salón de actos · *Code:* M04a · Minijuego de Itsuki (memoria) | Manual + Code | — · Opus 5.5 · alto | 1 |
| Dom 27 | A08 · CG de Miku + fondo del museo · *Code:* M04b · Pulir el de Itsuki | Manual + Code | — · Sonnet 5.5 · medio | 1 |

### S5 · 28 dic – 3 ene · vacaciones (~20 h) · punto de control 2

Días de 4 h: dos pasos de guion por día. Al terminar la semana queda escrito todo menos las
interconexiones.

| Día | Tarea | Herramienta | Modelo · esfuerzo | Sesiones |
|---|---|---|---|---|
| Lun 28 | G10 · Víspera (1.400): borrador → corrección → pulido. G11 · Cumpleaños 1: llegada (3 climas), mesa y regalos (~2.500): borrador → corrección · *Code:* C06 · Integrar el beat de Miku + la víspera | Chat + Code | Opus 5.5 · alto · Sonnet 5.5 · alto | 2 + 1 |
| Mar 29 | G11 · Pulido. G12 · Cumpleaños 2: el momento de cada hermana y el texto de los minijuegos (~3.500): borrador → corrección. A14a · CG del beat de Yotsuba (2) · *Code:* M05a · Minijuego de Nino (secuencia) | Chat + Manual + Code | Opus 5.5 · alto | 1 + 1 |
| Mié 30 | G12 · Pulido. G13 · Cumpleaños 3: Maruo, Isanari, la pregunta y la foto (3 climas) + chat (~2.600): borrador → corrección. RV1 · Revisión narrativa de Yotsuba (§3) · *Code:* M05b · Pulir el de Nino | Chat + Code | Opus 5.5 · alto · Sonnet 5.5 · medio | 2 + 1 |
| Jue 31 – Vie 1 | **Familia (Año Nuevo).** R05 · Post programado | — | — | — |
| Sáb 2 | G13 · Pulido. A09 · CG de Nino + fondo de la calle comercial · *Code:* C07 · Cumpleaños + chat + `clima_cap2` + minijuegos del cumpleaños (`cumple_mj`; los de Ichika y Miku se enganchan al terminarlos) | Chat + Manual + Code | Opus 5.5 · alto | — + 1 |
| Dom 3 | RV2 · Revisión narrativa de Ichika. A10 · CG de Itsuki + fondo de la calle de puestos · *Code:* T03 · Inglés, tanda 3: beat de Miku, víspera y cumpleaños 1 (~5.500) · **Punto de control 2** | Chat + Manual + Code | Opus 5.5 · alto · Sonnet 5.5 · alto | 1 + 1 |

### S6 · 4 – 10 ene · semana 5 de la universidad (~14 h) · guion completo

| Día | Tarea | Herramienta | Modelo · esfuerzo | Sesiones |
|---|---|---|---|---|
| Lun 4 | G14 · Interconexiones 1–3 (celos de Yotsuba en la 2): borrador → corrección · *Code:* M06a · Minijuego de Ichika (lógica) | Chat + Code | Opus 5.5 · alto | 1 + 1 |
| Mar 5 | G14 · Pulido. G15 · Interconexiones 4–6 (celos de Ichika y Miku): borrador → corrección · *Code:* M06b · Pulir el de Ichika | Chat + Code | Opus 5.5 · alto · Sonnet 5.5 · medio | 1 + 1 |
| Mié 6 | G15 · Pulido → **guion completo**. RV3 · Revisión narrativa de Miku · *Code:* M07a · Minijuego de Miku (deducción, el pastel) | Chat + Code | Opus 5.5 · alto | 1 + 1 |
| Jue 7 | RV4 · Revisión narrativa de Nino. RV5 · Revisión narrativa de Itsuki · *Code:* M07b · Pulir el de Miku | Chat + Code | Opus 5.5 · alto · Sonnet 5.5 · medio | 2 + 1 |
| Vie 8 | R06 · Reel + devlog. **Corte para colaboradores** | Chat | Sonnet 5.5 · medio | 1 |
| Sáb 9 | A11 · Chibis de Yotsuba, Itsuki y Nino (15) · *Code:* C08 · Interconexiones + celos + eco de la fría. T04 · Inglés, tanda 4: cumpleaños 2 y 3 + chat (~6.700) | Manual + Code | — · Sonnet 5.5 · alto | 2 |
| Dom 10 | A12 · Chibis de Ichika y Miku (10). A13 · Maruo, 2 sprites (PixAI + una edición de cara en ChatGPT) · *Code:* T05 · Inglés, tanda 5: interconexiones (~7.000). U06 · Barra «páginas del álbum» con `radiante` al 60 % y la leyenda; chat y «Continuará» en estilo álbum | Manual + Code | — · Sonnet 5.5 · alto · Opus 5.5 · alto | 2 |

### S7 · 11 – 17 ene · semana 6 (~14 h) · español congelado y juego completo

| Día | Tarea | Herramienta | Modelo · esfuerzo | Sesiones |
|---|---|---|---|---|
| Lun 11 | RV6 · Revisión narrativa del MC y los secundarios · *Code:* G16 · Cierre: aplicar los cambios de las revisiones y comprobar palabras ≤ 50.000 y líneas ≤ 100 caracteres | Chat + Code | Opus 5.5 · alto · Sonnet 5.5 · medio | 1 + 1 |
| Mar 12 | **Español congelado.** A14b · CG de los beats de Ichika y Miku (1.ª parte) · *Code:* T06 · Rehacer en inglés las líneas huérfanas + inglés de la interfaz, minijuegos y créditos + revisor (`revisar_traduccion.py english`) | Manual + Code | — · Opus 5.5 · alto | 1 |
| Mié 13 | A14b · CG de los beats (2.ª parte) · *Code:* C09 · Continuidad: `CAP2_DISPONIBLE = True`, `cap2_desde_menu`, partidas de la v1.1 (old-game), `cap3_inicio` provisional | Manual + Code | — · Opus 5.5 · alto | 1 |
| Jue 14 | A17 · `cg_maruo_reunion` rehecho · *Code:* P01 · Checklist de rutas del Cap. 2 en ES y EN + pruebas automáticas (lint, revisor, saltos de depuración por clima) | Manual + Code | — · Opus 5.5 · alto | 1 |
| Vie 15 | R07 · **Anuncio de la fecha + tráiler corto** | Chat | Sonnet 5.5 · medio | 1 |
| Sáb 16 | A15 · Fondo del acuario + CG del acuario (grupo) + departamento decorado · *Code:* X02 · Integrar lo que haya llegado de ruso, turco y voces del Cap. 1 | Manual + Code | — · Opus 5.5 · alto | 1 |
| Dom 17 | A16 · CG del cumpleaños: la mesa + la foto ×3 (misma semilla) + retoques · **Juego completo** | Manual | — | — |

### S8 · 18 – 24 ene · semana 7 (~10 h) · pruebas y lanzamiento

| Día | Tarea | Herramienta | Modelo · esfuerzo | Sesiones |
|---|---|---|---|---|
| Lun 18 – Mar 19 | P02 · Adrian juega la checklist (2 h/día) y Claude Code corrige | Manual + Code | Sonnet 5.5 · medio | 1–2 |
| Mié 20 | D03 · CHANGELOG v1.2, GUIA_UI y MARCO_COMUN con el estilo del Cap. 2, CAP2_DEFINICION al día. P05 · Encuesta del Cap. 2 en ES y EN | Code + Chat | Sonnet 5.5 · medio | 1 + 1 |
| Jue 21 | P03 · Builds («Force Recompile» + «Update old-game») para Windows, Linux, Mac y Android, y prueba en un Android real | Manual | — | — |
| **Vie 22** | **P04 · Lanzamiento v1.2:** archivos en itch.io, página, devlog bilingüe y reel de lanzamiento | Manual + Chat | Sonnet 5.5 · medio | 1 |
| Sáb 23 – Dom 24 | Solo un hotfix si algo se rompe. Dejar programado R09 (29 ene) | — | — | — |

### S9 · 25 – 31 ene · exámenes finales

**Sin trabajo del juego.** Solo sale el post programado del viernes 29 (agradecimiento y
primeras cifras).

### S10 · 1 – 7 feb · colchón y después del lanzamiento

- Si se activó el plan B (§7): las pruebas y el lanzamiento pasan a esta semana, con el
  lanzamiento el **viernes 5 de febrero**.
- Si no: X03 · guiones del fandub del Cap. 2 y X04 · paquetes de ruso y turco del Cap. 2
  (desde el inglés de la v1.2), los dos para la v1.3. Lectura de la encuesta bilingüe.

---

## 6. Redes: un reel y un devlog cada viernes

**Reglas para no hacer spoilers:**
- Nunca mostrar: el CG cálido (el 5.º) de ninguna cita, el cumpleaños ni la foto, el texto
  de las opciones de una decisión ni la barra.
- Sí se puede mostrar: sprites de calle, interfaz, fondos, CG de Llegada y mecánicas de los
  minijuegos sin contexto.
- Duración de los reels: 45–55 s.

| Viernes | Hito | Material |
|---|---|---|
| 4 dic | Empieza el Capítulo 2 | La sakura y la estación (primavera) + la pregunta del capítulo como lema |
| 11 dic | Ropa de calle | Sprites de Yotsuba e Ichika (`neutral` y `sonriendo`) |
| 18 dic | Las cinco con ropa de calle + el álbum | Las cinco en fila y la cortinilla del obturador |
| 25 dic | Navidad (programado el 18) | Felicitación con las cinco en ropa de calle |
| 1 ene | Año Nuevo (programado el 18) | «El Capítulo 2 llega en enero» |
| 8 ene | Nuevos lugares + minijuego | El mapa de corcho con las polaroids y 10 s de un minijuego (Yotsuba o Itsuki), sin contexto |
| 15 ene | **Fecha de lanzamiento** | Tráiler corto con CG de Llegada y la interfaz |
| 22 ene | **Lanzamiento v1.2** | Reel de lanzamiento + devlog bilingüe |
| 29 ene | Exámenes (programado el 23-24) | Agradecimiento y primeras cifras |

Texto en pantalla en español con subtítulos en inglés. Las cuentas solo en inglés se
replantean después del lanzamiento, según la proporción de público en inglés.

---

## 7. Puntos de control y recortes

| Punto de control | Qué debe estar hecho | Si no se cumple |
|---|---|---|
| **PC1 · Dom 20 dic** | G01–G08, A01–A05, U01–U03, M02, V01 | Activar el recorte 1 |
| **PC2 · Dom 3 ene** | G09–G13, RV1, RV2, C06, C07, M03–M05, A06–A10, U04, U05 | Recortes 1 y 2; si faltan más de 2 tareas, plan B |
| **PC3 · Mar 12 ene** | Español congelado (G16) | Plan B |

**Recortes, en este orden:**
1. **Interconexiones de 7.000 a 4.000 palabras.** Es lo que CAP2_DEFINICION señala como primer sitio donde recortar. Ahorra ~4 h.
2. **CG de los beats de 2 a 1** (−3 CG, ~3 h; libera los días 12 y 13 de enero). Ichika, Miku y Yotsuba se quedan con 12 CG en la Galería en vez de 13.
3. **Chibis: 3 expresiones en vez de 5** (`neutral`, `feliz`, `animo`; −10 PNG). Las otras dos se mapean en `mj_chibi()`.

**Plan B:** el lanzamiento pasa al **viernes 5 de febrero**, después de los finales. El reel del
15 de enero anuncia esa fecha, y la S9 sigue sin trabajo del juego.

---

## 8. Colaboradores

- **Corte: viernes 8 de enero.** Lo que haya llegado para el Cap. 1 (ruso, turco y voces
  del fandub) entra en la v1.2. Lo que llegue después, en la v1.3, para evitar
  miniactualizaciones. Se les avisa el 4 de diciembre (X01).
- **Ruso y turco del Cap. 2:** traducen desde el inglés, así que su paquete sale después de la
  v1.2 (X04). La regla de congelar vale también para ellos: una línea cambiada en español deja
  huérfanas tres traducciones.
- **Fandub del Cap. 2:** los guiones salen del español congelado (X03). Las voces del Cap. 2
  van en la v1.3. Las líneas importantes del Cap. 2 ya se escriben para que funcionen sin el
  nombre del MC.

---

## 9. Documentación que cambia con esta fase

| Documento | Cambio | Cuándo |
|---|---|---|
| CAP2_DEFINICION §11 | Chibis 5 → 25 (5 expresiones × 5 hermanas) | S1 (D01) |
| GUIA_ARTE §2, §9, §12 | Vestuario de calle, set del Cap. 2, chibis nuevos | S1 (D02) y S6 |
| GUIA_UI §1 y §4 | Estilo «Álbum de primavera» y sus recetas | S8 (D03) |
| MINIJUEGOS/MARCO_COMUN + fichas `MJ_<H>_CAP2.md` | Marco del Cap. 2 y los cinco minijuegos | S3–S8 |
| GUIA_AUDIO §3 y §9 | Las 6 pistas nuevas | S3 (C05) |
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
| G02 | Cita de Yotsuba | F2 | G01 | S1–S2 | ✅ | 6 movimientos; ~2.100 palabras sumando ramas; integrada en la sesión de C02 |
| C02 | Integrar la apertura | F3 | C01, G01 | S1 | ✅ | Verificada con testcases (variantes de `e6_domingo`, ecos 1, 8 y 11, `miku_c2`); `miku_c2` y los cinco `c2_radiante` definidos en `03_cap2_apertura.rpy` (pendiente subirlos a 00_definiciones). "Aquí dentro hace frío" (opción práctica de Miku) se queda: el código es el definitivo |
| X01 | Aviso de corte a traductores y fandub | F0 | — | S1 | ✅ | |
| V01 | Rollback (`fix_rollback` + «Atrás») | F0 | — | S1 | ✅ | Rollback activado; cada elección queda fija (`screen choice` + `mapa_hub`) y también lo anterior al cargar; «Atrás» neutro en el menú rápido. Política en GUIA_RENPY §3 |
| A01 | Sprites de calle · Yotsuba | F1 | A00 | S1 | ✅ | Cinco sprites c2 normalizados en `yotsuba_sprites/cap2/` (commit a1d972c) |
| A02 | Sprites de calle · Ichika | F1 | A00 | S1 | ✅ | Cinco sprites c2 en `ichika_sprites/cap2/`, 760×930. `--eje` 351 / 334 / 358 / 334 / 331 (neutral, sonriendo, sonrojada, guino, radiante); `--ojos` a mano en sonrojada, guino y radiante, por registro del pelo contra la neutral. Halo: `--solo-halo` + `--tenir-borde` (nuevo en `limpiar_halo.py`); `--pelar` dejaba el borde dentado |
| D02 | GUIA_ARTE §2 con el vestuario del Cap. 2 | F0 | A00 | S1 | ✅ | Texto de las fichas (§4) copiado al final de GUIA_ARTE §2 |
| G03 | Cita de Ichika | F2 | G01 | S2 | ⬜ | |
| G04 | Cita de Miku | F2 | G01 | S2 | ⬜ | |
| G05 | Cita de Nino | F2 | G01 | S2 | ⬜ | |
| G06 | Cita de Itsuki | F2 | G01 | S2–S3 | ⬜ | |
| U01 | Base del álbum (papel, washi, estilo por capítulo) | F1 | — | S2 | ✅ | 05/12: `ui/album/` (papel + washi ×5, ~97 KB), `ui_estilo` y `ui_png()`; GUIA_UI §4 |
| U02 | Cortinillas | F1 | U01 | S2 | ⬜ | |
| C03 | Hubs del Cap. 2 + citas de Yotsuba, Ichika y Miku | F3 | C02, G02–G04 | S2 | ⬜ | La cita de Yotsuba ya está integrada |
| U03 | «Hora de decidir» + tarjetas polaroid | F1 | U01 | S2 | ⬜ | |
| T01 | Inglés, tanda 1 | F4 | C02, C03 | S2 | ⬜ | |
| A03 | Sprites de calle · Miku | F1 | A00 | S2 | ⬜ | |
| A04 | Sprites de calle · Nino | F1 | A00 | S2 | ⬜ | |
| G07 | Beat de Yotsuba | F2 | G02–G06 | S3 | ⬜ | |
| G08 | Beat de Ichika | F2 | G07 | S3 | ⬜ | |
| C04 | Integrar citas de Nino e Itsuki | F3 | C03, G05, G06 | S3 | ⬜ | |
| M01a | Diseño de los minijuegos de Yotsuba, Nino e Itsuki + dificultad base | F3 | G02, G05, G06 | S3 | ⬜ | |
| M02 | Marco de minijuegos «Álbum» | F1 | U01 | S3 | ⬜ | |
| M03 | Minijuego de Yotsuba | F3 | M01a, M02 | S3 | ⬜ | |
| AU01 | Elegir las 6 pistas con licencia | F3 | G02–G06 | S3 | ⬜ | |
| C05 | Integrar beats de Yotsuba e Ichika + música (AU02) + créditos | F3 | C04, G07, G08, AU01 | S3 | ⬜ | |
| T02 | Inglés, tanda 2 | F4 | C04, C05 | S3 | ⬜ | |
| A05 | Sprites de calle · Itsuki | F1 | A00 | S3 | ⬜ | |
| A06 | CG de Yotsuba + fondo del parque | F3 | G02 | S3 | ⬜ | |
| G09 | Beat de Miku | F2 | G08 | S4 | ⬜ | Si los exámenes lo permiten; si no, sábado 26 |
| U04 | Mapa de corcho + «Cita completada» | F1 | U01, A01–A05 | S4 | ⬜ | |
| M01b | Diseño de los minijuegos de Ichika y Miku | F3 | G08, G09 | S4 | ⬜ | |
| U05 | Calendario de hojas + menú principal del Cap. 2 | F1 | U01, A01–A05 | S4 | ⬜ | |
| A07 | CG de Ichika + salón de actos | F3 | G03 | S4 | ⬜ | |
| A08 | CG de Miku + museo | F3 | G04 | S4 | ⬜ | |
| M04 | Minijuego de Itsuki | F3 | M01a, M02 | S4 | ⬜ | |
| G10 | Víspera | F2 | G09 | S5 | ⬜ | |
| G11 | Cumpleaños 1 (llegada, mesa, regalos) | F2 | G10 | S5 | ⬜ | |
| C06 | Integrar beat de Miku + víspera | F3 | C05, G09, G10 | S5 | ⬜ | |
| G12 | Cumpleaños 2 (momentos de las cinco) | F2 | G11, M01a, M01b | S5 | ⬜ | |
| A14a | CG del beat de Yotsuba (2) | F3 | G07 | S5 | ⬜ | |
| M05 | Minijuego de Nino | F3 | M01a, M02 | S5 | ⬜ | |
| G13 | Cumpleaños 3 + chat | F2 | G12 | S5 | ⬜ | |
| RV1 | Revisión narrativa · Yotsuba | F2 | G01–G12 | S5 | ⬜ | |
| A09 | CG de Nino + calle comercial | F3 | G05 | S5 | ⬜ | |
| C07 | Integrar cumpleaños + chat + `clima_cap2` + `cumple_mj` | F3 | G11–G13, M03–M05 | S5 | ⬜ | Minijuegos de Ichika y Miku se enganchan en S6 |
| RV2 | Revisión narrativa · Ichika | F2 | G03, G08, G11–G13 | S5 | ⬜ | |
| A10 | CG de Itsuki + calle de puestos | F3 | G06 | S5 | ⬜ | |
| T03 | Inglés, tanda 3 (beat de Miku, víspera, cumpleaños 1) | F4 | C06, C07 | S5 | ⬜ | |
| G14 | Interconexiones 1–3 | F2 | G02–G13, RV1, RV2 | S6 | ⬜ | |
| M06 | Minijuego de Ichika | F3 | M01b, M02 | S6 | ⬜ | |
| G15 | Interconexiones 4–6 | F2 | G14 | S6 | ⬜ | |
| RV3 | Revisión narrativa · Miku | F2 | G04, G09, G11–G15 | S6 | ⬜ | |
| M07 | Minijuego de Miku | F3 | M01b, M02 | S6 | ⬜ | |
| RV4 | Revisión narrativa · Nino | F2 | G05, G09, G11–G15 | S6 | ⬜ | |
| RV5 | Revisión narrativa · Itsuki | F2 | G06, G11–G15 | S6 | ⬜ | |
| A11 | Chibis de Yotsuba, Itsuki y Nino | F1 | A01, A04, A05 | S6 | ⬜ | |
| C08 | Integrar interconexiones + celos + eco de la fría | F3 | G14, G15 | S6 | ⬜ | |
| T04 | Inglés, tanda 4 (cumpleaños 2 y 3 + chat) | F4 | C07, RV3–RV5 | S6 | ⬜ | |
| A12 | Chibis de Ichika y Miku | F1 | A02, A03 | S6 | ⬜ | |
| A13 | Maruo, 2 sprites | F5 | — | S6 | ⬜ | |
| T05 | Inglés, tanda 5 (interconexiones) | F4 | C08 | S6 | ⬜ | |
| U06 | Barra «páginas del álbum» + leyenda; chat y «Continuará» | F1 | U01, A01–A05 | S6 | ⬜ | |
| RV6 | Revisión narrativa · MC y secundarios | F2 | G01–G15 | S7 | ⬜ | |
| G16 | Cierre de las revisiones y congelación del español | F4 | RV1–RV6 | S7 | ⬜ | |
| A14b | CG de los beats de Ichika y Miku (4) | F3 | G08, G09 | S7 | ⬜ | Recorte 2 → 2 CG |
| T06 | Inglés: líneas huérfanas + interfaz, minijuegos y créditos + revisor | F4 | G16, U01–U06, M03–M07 | S7 | ⬜ | |
| C09 | Continuidad, `CAP2_DISPONIBLE`, partidas v1.1 (old-game) | F5 | C07, C08 | S7 | ⬜ | |
| A17 | `cg_maruo_reunion` rehecho | F5 | A13 | S7 | ⬜ | |
| P01 | Checklist de rutas + pruebas automáticas | F5 | C09, T06 | S7 | ⬜ | |
| A15 | Acuario (fondo + CG de grupo) + departamento decorado | F3 | G01, G11 | S7 | ⬜ | |
| X02 | Integrar ruso, turco y voces del Cap. 1 recibidos | F5 | Corte 08/01 | S7 | ⬜ | |
| A16 | CG del cumpleaños (mesa + foto ×3) | F3 | G11, G13 | S7 | ⬜ | |
| P02 | Jugar la checklist + correcciones | F5 | P01, A15, A16 | S8 | ⬜ | |
| D03 | CHANGELOG v1.2 + GUIA_UI + MARCO_COMUN + CAP2_DEFINICION | F6 | P02 | S8 | ⬜ | |
| P05 | Encuesta del Cap. 2 en ES y EN | F6 | — | S8 | ⬜ | |
| P03 | Builds + prueba en Android real | F6 | P02 | S8 | ⬜ | |
| P04 | Lanzamiento v1.2 (itch.io, devlog, reel) | F6 | P03 | S8 | ⬜ | |
| X03 | Guiones del fandub del Cap. 2 | — | G16 | S10 | ⬜ | v1.3 |
| X04 | Paquetes de ruso y turco del Cap. 2 | — | P04 | S10 | ⬜ | v1.3 |
| R01–R09 | Reel + devlog de cada viernes (§6) | — | — | S1–S9 | 🟨 | R01 (devlog #1 + reel) ✅ |

# Plan: traducción al inglés (v1.1) + encuesta

**Periodo:** lunes 23 de noviembre a viernes 4 de diciembre de 2026
**Descanso previo:** viernes 20, sábado 21, domingo 22 (sin abrir Ren'Py)
**Inicio del Cap. 2:** sabado 5, domingo 6 o lunes 7 de diciembre

> Este archivo es la referencia de esta fase. Cada chat o sesión nueva debe leerlo antes de empezar
> y actualizar la tabla de **Progreso** al terminar. Una copia vive en `docs/PLAN_TRADUCCION_Y_ENCUESTA.md`
> del repo, para que Claude Code también la lea.

---

## 1. Datos de partida (medidos en el repo, 21/11/2026)

- Diálogo y narración: **~5.850 líneas, ~46.000 palabras**.
- No existe `game/tl/`. El sistema de traducción se monta desde cero.

| Archivo | Palabras aprox. |
|---|---|
| 02_cap1_evento6.rpy | 13.000 |
| 02_cap1_conexiones.rpy | 8.800 |
| 02_cap1_beat_casa.rpy | 3.900 |
| 01_prologo.rpy | 3.800 |
| 02_cap1_final_malo.rpy | 3.200 |
| 02_cap1_apertura.rpy | 2.200 |
| 02_cap1_beat_Nino.rpy | 1.700 |
| 02_cap1_Miku / Yotsuba / Ichika / Nino / Itsuki | 1.200–1.700 c/u (~7.700 en total) |
| 02_cap1_beat_Itsuki.rpy | 1.000 |
| Interfaz, minijuegos, chat, boletín, créditos | poco texto, pero repartido en muchos archivos |

**Ritmo supuesto:** borrador con IA + revisión completa de Adrian = **7.000–9.000 palabras al día**.
Si un día va más lento, se usa el colchón del viernes 4. No se recorta la fase de pruebas.

---

## 2. Reglas de la fase

1. **Congelar el texto en español de la v1.0.** Ren'Py enlaza cada traducción a un hash de la línea original.
   Si se corrige una línea en español, su traducción queda huérfana. Las erratas en español se anotan
   en `docs/ERRATAS_ES.md` (en el repo The_Fifth_Choice_Cap1) y se corrigen todas juntas al final, regenerando la traducción de esas líneas.
2. **Nunca editar los .rpy del juego para traducir.** Todo va en `game/tl/english/`.
3. Se respeta `docs/GLOSARIO_EN.md` (se crea el día 1): nombres, honoríficos, materias, voz de cada personaje.
4. Ninguna línea en inglés supera ~100 caracteres (dos líneas de la caja de texto).
5. Se conservan intactas las interpolaciones y etiquetas: `[mc]`, `{i}`, `{b}`, `{w}`, `{nw}`, `{color}`, etc.
6. Los créditos en inglés se traducen vía `tl/`. Si cambia el texto de `16_creditos.rpy`, también cambia `CREDITOS.md`.
   Sin mencionar a Gemini ni ChatGPT.
7. Antes de tocar interfaz o motor: `docs/GUIA_UI.md` y `docs/GUIA_RENPY.md`.
8. Al terminar cada sesión: commit + push, y actualizar la tabla de **Progreso**.

---

## 3. Calendario

**Leyenda de herramientas**
- **Chat** = Claude en claude.ai, dentro de este proyecto (lee las instrucciones y este plan).
- **Code** = Claude Code local sobre la carpeta del juego (edita archivos y hace commits).
- **Esfuerzo**: bajo / medio / alto. En Claude Code se fija con `/effort`. En el chat, el razonamiento extendido equivale a "alto".

| Día | Tarea | Herramienta | Modelo · esfuerzo | ¿Sesión nueva? |
|---|---|---|---|---|
| **Lun 23** | A. Encuesta en español lista para Google Forms y publicada | Chat | Sonnet 5.5 · medio | Sí (chat nuevo) |
| **Lun 23** | B. Montar `tl/english`, selector de idioma, glosario, inventario de texto fuera del diálogo | Code | Opus 5.5 · alto | Sí |
| **Mar 24** | C1. Prólogo + apertura (~6.000) | Code | Sonnet 5.5 · alto | Sí |
| **Mar 24** | C2. Los 5 eventos de hermana (~7.700) | Code | Sonnet 5.5 · alto | Sí |
| **Mar 24** | C3. Beats de Itsuki, Nino y casa + final malo (~9.800) | Code | Sonnet 5.5 · alto | Sí |
| **Mié 25** | C4. Conexiones (~8.800) | Code | Sonnet 5.5 · alto | Sí |
| **Mié 25** | C5. Evento 6, primera mitad (~6.500) | Code | Sonnet 5.5 · alto | Sí |
| **Mié 25** | C6. Evento 6, segunda mitad (~6.500) | Code | Sonnet 5.5 · alto | Puede seguir la del Dom 29 si el contexto no está lleno; si no, nueva |
| **Jue 26** | D. Interfaz, minijuegos, chat de grupo, boletín, créditos, imágenes con texto | Code | Opus 5.5 · alto | Sí |
| **Jue 26*** | E1. Control automático (revisor) + pruebas manuales, primera mitad | Code | Opus 5.5 · alto | Sí |
| **Jue 26*** | E2. Pruebas manuales, segunda mitad + correcciones | Code | Sonnet 5.5 · medio | Puede seguir la del Mié 2 |
| **Vie 27** | F1. Builds Windows/Android/Linux, publicar v1.1 | Manual (launcher) | — | — |
| **Vie 27** | F2. Página de itch bilingüe, devlog v1.1, encuesta en inglés, textos de redes | Chat | Sonnet 5.5 · medio | Sí (chat nuevo) |
| **Vie 27** | Colchón. Si sobra: leer las respuestas de la encuesta y erratas en español | Chat | Opus 5.5 · alto | Sí |

**Por qué estos modelos**
- **Opus 5.5 · alto**: tareas de motor e interfaz (montaje, imágenes, revisor), donde un error se propaga a todo el juego.
- **Sonnet 5.5 · alto**: traducción en volumen. Rinde bien con un glosario claro y cuesta bastante menos. Si un día
  el tono de un personaje no convence (humor de Nino, Isanari, juegos de palabras), repetir ese bloque con Opus.
- **Sonnet 5.5 · medio**: encuesta, página, redes y correcciones puntuales.
- Una sesión de Code por día de traducción: cada día lee el glosario y archivos grandes, y una sesión
  demasiado larga empieza a perder detalles.

---

## 4. Prompts listos para copiar

### A · Lun 23 · Encuesta (Chat, Sonnet 5.5 · medio, chat nuevo)

```
Lee docs/PLAN_TRADUCCION_Y_ENCUESTA.md del proyecto. Hoy toca la tarea A: la encuesta en español
para jugadores del Prólogo + Cap. 1 de The Fifth Choice.

Requisitos:
- Para Google Forms, con secciones y saltos condicionales. Duración de 5 a 8 minutos, unas 15-20 preguntas.
- Primero preguntar qué jugó cada persona (plataforma, hasta dónde llegó, despido temprano,
  qué eventos de hermana jugó, si jugó más de una partida), porque cada partida ve solo 3 de los 5 eventos.
- Calificar del 1 al 5 a cada personaje (Ichika, Nino, Miku, Yotsuba, Itsuki, Raiha, Isanari, Maruo
  y el protagonista), con la opción "no jugué su evento".
- Escalas antes que sí/no. Nada en negativo. Sin edad exacta. Contacto opcional solo para avisar del Cap. 2.
- Incluir: historia, ritmo, peso de las decisiones, minijuegos (dificultad y diversión), barra de progreso,
  bugs, lo mejor, lo que cambiarías, qué esperan del Cap. 2, recomendación de 0 a 10.
- Sin spoilers en el enunciado de las preguntas.

Entrégame: título, texto de bienvenida, cada sección con sus preguntas, el tipo de pregunta de Forms,
las opciones y la lógica de salto. Después, un texto corto para publicar el enlace en el devlog de itch,
en TikTok y en Instagram.
```

### B · Lun 23 · Montaje de la traducción (Code, Opus 5.5 · alto, sesión nueva)

```
Lee docs/PLAN_TRADUCCION_Y_ENCUESTA.md, docs/GUIA_RENPY.md y docs/GUIA_UI.md antes de tocar nada.
Hoy toca la tarea B: preparar el juego para la traducción al inglés. Todavía no traduzcas diálogo.

1. Verifica que no existe game/tl/. Indícame cómo generar las plantillas desde el launcher de Ren'Py 8.5.3
   (Generate Translations → idioma "english") o genéralas tú por línea de comandos si es posible. Revisa
   que se hayan creado los archivos en game/tl/english/ y que el bloque "translate english strings" incluya
   los textos de la interfaz.
2. Busca texto visible que NO entre en las plantillas: cadenas sin _() en screens, minijuegos, chat de grupo,
   boletín, barra de progreso, créditos, hub_mapa, extras, notificaciones, y textos armados con Python.
   Envuélvelos con _() o la solución correcta de Ren'Py, sin cambiar el texto en español.
3. Añade un selector de idioma (Español / English) en Preferencias, con el estilo de GUIA_UI.md.
   Código completo, cada show con su posición. Déjalo preparado para añadir más idiomas (ver sección 6: ruso).
4. Haz un inventario de imágenes con texto incrustado (boletín, carteles, títulos, chat, etc.) en
   docs/IMAGENES_CON_TEXTO.md: ruta, qué texto lleva y cómo se reemplazará en inglés (imagen alternativa en
   game/tl/english/ con la misma ruta relativa, o Text de Ren'Py). Comprueba en la documentación de Ren'Py
   8.5.3 cómo funciona el reemplazo de imágenes por idioma antes de proponerlo.
5. Crea docs/GLOSARIO_EN.md con: nombres (orden y escritura), honoríficos (te pido que me plantees la decisión:
   conservar -kun/-san/-chan o adaptarlos), materias (Japonés y Literatura = una sola materia), apodos,
   términos recurrentes, y una ficha de voz en inglés para cada personaje (Ichika, Nino, Miku, Yotsuba,
   Itsuki, Raiha, Isanari, Maruo, el protagonista y el narrador), basada en cómo hablan en los .rpy.
   Deja marcadas con [DECIDIR] las dudas que tenga que resolver yo.
6. Crea docs/ERRATAS_ES.md (en el repo The_Fifth_Choice_Cap1) vacío, con una cabecera que explique para qué sirve.
7. Ejecuta lint y confirma que el juego arranca y cambia de idioma, aunque las líneas sigan en español.
8. Copia este plan a docs/PLAN_TRADUCCION_Y_ENCUESTA.md si no está y marca la tarea B como hecha en Progreso.
   Commit y push.
```

### C1 a C6 · Traducción diaria (Code, Sonnet 5.5 · alto, sesión nueva cada día)

Cambia solo la línea de **ARCHIVOS DE HOY**.

```
Lee docs/PLAN_TRADUCCION_Y_ENCUESTA.md (sección 2, Reglas) y docs/GLOSARIO_EN.md completos.
Hoy toca traducir al inglés.

ARCHIVOS DE HOY: <ver tabla>
  C1: tl/english/01_prologo.rpy + 02_cap1_apertura.rpy
  C2: tl/english/02_cap1_Ichika, _Nino, _Miku, _Yotsuba, _Itsuki
  C3: tl/english/02_cap1_beat_Itsuki, _beat_Nino, _beat_casa, _final_malo
  C4: tl/english/02_cap1_conexiones.rpy
  C5: tl/english/02_cap1_evento6.rpy, primera mitad (hasta el label que marques como corte)
  C6: tl/english/02_cap1_evento6.rpy, resto

Cómo trabajar:
- Rellena solo los bloques "translate english" de game/tl/english/. No toques los .rpy en español.
  Lee el .rpy original al lado para tener contexto (quién habla, qué pasa en la escena, qué rama es).
- Inglés natural, no literal. Respeta la ficha de voz de cada personaje del glosario. Adapta los chistes
  en vez de traducirlos palabra por palabra.
- Máximo ~100 caracteres por línea. Conserva [mc] y todas las etiquetas {...} exactamente igual.
- Las opciones de menú también se traducen y deben caber en sus botones.
- Avanza por bloques de escena. Al terminar cada archivo, muéstrame una muestra de 10-15 líneas
  representativas (incluye humor y momentos emotivos) para que yo revise el tono antes de seguir.
- Si encuentras una errata en el español, NO la corrijas: anótala en docs/ERRATAS_ES.md (en el repo The_Fifth_Choice_Cap1).
- Si un término no está en el glosario, decídelo, añádelo al glosario y avísame.
- Al final: ejecuta lint, cuenta cuántas líneas de los archivos de hoy quedaron sin traducir (debe ser 0),
  actualiza Progreso en el plan, commit y push.
```

### D · Jue 26 · Todo lo que no es diálogo (Code, Opus 5.5 · alto, sesión nueva)

```
Lee docs/PLAN_TRADUCCION_Y_ENCUESTA.md, docs/GLOSARIO_EN.md, docs/IMAGENES_CON_TEXTO.md,
docs/GUIA_UI.md y docs/GUIA_RENPY.md. Hoy toca la tarea D.

1. Traduce el bloque "translate english strings" completo: menús, preferencias, extras, guardado/carga,
   confirmaciones, minijuegos, chat de grupo, boletín, barra de progreso, hub_mapa y notificaciones.
   Revisa que cada texto quepa en su botón o caja. Si no cabe, propón un texto más corto antes que achicar la letra.
2. Créditos: traduce 16_creditos.rpy vía tl/ y añade la sección en inglés a CREDITOS.md, para mantenerlos
   sincronizados. Sin mencionar a Gemini ni ChatGPT.
3. Imágenes con texto: aplica para cada una la solución acordada en IMAGENES_CON_TEXTO.md. Las que haya que
   rehacer a mano, déjalas listadas con el texto exacto en inglés y su tamaño en píxeles.
4. Lint, prueba de arranque en inglés, actualizar Progreso, commit y push.
```

### E1 · Jue 26 · Revisor automático + pruebas (Code, Opus 5.5 · alto, sesión nueva)

```
Lee docs/PLAN_TRADUCCION_Y_ENCUESTA.md y docs/GLOSARIO_EN.md. Hoy toca la tarea E1: control de calidad.

1. Escribe un script en tools/revisar_traduccion.py (solo biblioteca estándar) que recorra game/tl/english/
   y reporte: líneas vacías o idénticas al español; líneas de más de 100 caracteres; [mc] o etiquetas {…}
   que no coincidan con el original; términos del glosario escritos de otra forma; nombres mal escritos.
   Que el idioma sea un parámetro (english por defecto), para reutilizarlo con el ruso.
   Ejecútalo y corrige lo que reporte.
2. Ejecuta lint de Ren'Py y corrige.
3. Arma docs/CHECKLIST_PRUEBAS_EN.md con todas las rutas que hay que jugar en inglés: prólogo, cada uno de
   los 5 eventos en sus 3 ramas, despido variante A y variante B, final malo, los 5 minijuegos, chat de grupo,
   boletín, barra de progreso, créditos y «Continuará», menús y extras, Android (tamaño de texto en pantalla
   pequeña). Usa la consola o los saltos de debug del juego (11_e6_debug.rpy) para llegar rápido a cada punto.
4. Yo juego la checklist. Lo que te reporte, lo corriges. Actualiza Progreso, commit y push.
```

### E2 · Jue 26 · Cierre de pruebas (Code, Sonnet 5.5 · medio; puede seguir la sesión E1)

```
Seguimos con docs/CHECKLIST_PRUEBAS_EN.md. Te voy pasando lo que encuentro jugando; corrige cada punto,
vuelve a ejecutar tools/revisar_traduccion.py y lint al final. Después aplica las erratas de
docs/ERRATAS_ES.md (en el repo The_Fifth_Choice_Cap1) al español, regenera la traducción solo de esas líneas y tradúcelas. Sube la versión a 1.1
en options.rpy, escribe el changelog en docs/CHANGELOG.md, actualiza Progreso, commit y push.
```

### F2 · Vie 27 · Página, devlog y encuesta en inglés (Chat, Sonnet 5.5 · medio, chat nuevo)

```
Lee docs/PLAN_TRADUCCION_Y_ENCUESTA.md y docs/CHANGELOG.md del proyecto. Hoy publico la v1.1 con inglés.

Necesito:
1. Descripción bilingüe para la página de itch.io (adriankiller17.itch.io/the-fifth-choice): primero en
   inglés, después en español. Que se entienda que es un fan game gratis ("name your own price") y que
   nada depende de donar. Plataformas: Windows, Android, Linux, Mac. Sin spoilers.
2. Devlog de la v1.1 en los dos idiomas: qué cambió y enlaces a las encuestas.
3. La encuesta de la tarea A traducida al inglés, con la misma estructura para poder comparar las respuestas.
4. Textos cortos para TikTok (@thefifthchoiceo_o) e Instagram (@thefifthchoice) anunciando la versión en inglés.
```

### Vie 27 · Colchón / análisis (Chat, Opus 5.5 · alto, chat nuevo)

```
Lee docs/PLAN_TRADUCCION_Y_ENCUESTA.md. Te paso las respuestas de la encuesta (CSV exportado de Google Forms).
Analízalas: cuántas respuestas hay y qué tan representativas son, calificación media por personaje según
cuántos jugaron su evento, temas que se repiten en las respuestas abiertas, bugs reportados y qué esperan
del Cap. 2. Separa lo que se repite de las opiniones aisladas y dime qué conviene tener en cuenta para el
Cap. 2, sin cambiar su estructura.
```

---

## 5. Progreso

| Tarea | Estado | Fecha | Notas |
|---|---|---|---|
| A · Encuesta ES | ✅ | 23/11 | Se ha generado mas de 200 respuestas de los usuarios en poco tiempo, las respuestas son demasiado útiles para el desarrollo del juego |
| B · Montaje tl / selector / glosario | ✅ | 23/11 | `tl/english` generado por CLI (36 archivos, `new` = copia del español). Texto de interfaz y Python marcado con `_()`/`__()`. Selector en Opciones (tabla `IDIOMAS`). GLOSARIO_EN, IMAGENES_CON_TEXTO (ninguna imagen con texto en español), ERRATAS_ES (en el repo The_Fifth_Choice_Cap1). 5 [DECIDIR] en el glosario. Las etiquetas de prueba (`prueba`, debug del E6) no se marcaron: no hace falta traducirlas. |
| C1 · Prólogo + apertura | ✅ | 24/11 | 733 bloques + 16 cadenas traducidas; lint sin errores en los archivos de hoy; tono aprobado por Adrian. La placa «Estudiante Nueva» se traduce en la tarea D (`tl/english/00_definiciones.rpy`). Líneas idénticas al español a propósito: nombres y «...». Chiste de «jad tu» adaptado (glosario §11). 1 errata anotada. |
| C2 · 5 eventos | ✅ | 24/11 | Ichika 199, Nino 197, Miku 198, Yotsuba 206, Itsuki 170 bloques + 25 cadenas de menú; lint sin errores; 0 líneas sin traducir (las 25 idénticas al español son «...», «Itsuki.» y «No.»). Tono revisado por Adrian archivo por archivo; Ichika y Nino repasadas después para quitar frases con aire de IA. 1 errata anotada (Itsuki:148). |
| C3 · Beats + final malo | ✅ | 24/11 | beat_Itsuki 121, beat_Nino 198, beat_casa 361, final_malo 479 bloques + 7 cadenas de menú; lint sin errores; 0 líneas sin traducir (las 21 idénticas al español son «...», «No.» y nombres). Tono revisado por Adrian archivo por archivo. 0 erratas. Los recuerdos de beat_casa reutilizan las frases ya traducidas en C1/C2. |
| C4 · Conexiones | ✅ | 25/11 | 1.161 bloques + 16 cadenas de menú; lint sin errores; 0 líneas sin traducir (las 6 idénticas al español son «...» y nombres). Tono aprobado por Adrian. 8 erratas anotadas (7 de tildes/punto y el cartel «Casa de Futaro» con nombre fijo; en inglés va `[nombre_jugador]'s House`). Decisiones en glosario §13. De paso se retocó la línea de la sal de Miku (`02_cap1_Miku.rpy`). |
| C5 · Evento 6 (1/2) | ✅ | 25/11 | Corte en `e6_despues` (lunes + 5 exámenes de la mañana, ~6.400 palabras): 645 bloques + 11 cadenas (rótulos del HUD); lint sin errores; 0 líneas sin traducir en esa mitad. Tono revisado por Adrian. 1 errata anotada (Nino: «Aun»). Decisiones en glosario §14. |
| C6 · Evento 6 (2/2) | ✅ | 25/11 | De `e6_despues` al final: 768 bloques + 7 cadenas (menú del domingo y rótulo del viernes); lint sin errores (5.453 = 5.453 bloques); 0 líneas sin traducir (las 6 idénticas son «...», «Yotsuba...», «Itsuki...» y «Maruo.»). 0 erratas nuevas. Decisiones en glosario §15. Tono aprobado por Adrian. De paso se humanizaron 29 líneas de Prólogo y Apertura que sonaban rígidas o a IA, y se unificó la cita de la libreta ("Head-on, all five at once, I always lose.") en apertura, evento 6 y final malo. Pendiente para D: chat de grupo y boletín animado del Evento 6. |
| D · Interfaz, minijuegos, créditos, imágenes | ✅ | 26/11 | Bloque `translate english strings` completo en los 34 archivos de `tl/english` (menús, opciones, extras, guardado, confirmaciones, minijuegos y burbujas de los chibis, chat, boletín, progreso, mapa, créditos): 1.209 cadenas; 0 sin traducir (las 342 idénticas son 315 del motor en `common.rpy`, el título y 26 a propósito: unidades, nombres, «EXTRAS»). Lint sin errores (5.453 = 5.453 bloques). Prueba de arranque en inglés con 26 pantallas capturadas + repaso de las corregidas: todo cabe. Acortados para caber: «End of Prologue», la pista del final de Nino y la nota de la calculadora de Itsuki. Créditos: `tl/english/16_creditos.rpy` + sección inglesa en `CREDITOS.md` (sin Gemini ni ChatGPT). Imágenes: ninguna que rehacer. **Cambios de código fuera de `tl/` (solo código, el texto en español no cambia):** `ui_num()` en `07_ui.rpy` y sus 5 usos en los minijuegos (separadores de miles y decimales según el idioma); `_()` → `__()` en 5 textos con `substitute False` que salían en español (cabecera de guardado automático/rápido, título de la cortinilla de minijuego, 2 reglas de Nino); letras de página A/R del guardado marcadas con `_()`. Fechas de guardado en orden de EE. UU. con una entrada manual en `tl/english/09_menus_sistema.rpy`. `!t` → `!tc` en «[tiempo_restante] left». Decisiones en glosario §16. 2 erratas anotadas (teclas Av./Re. pág. cruzadas en Ayuda, «El climax»). Sin probar: pantalla pequeña de Android, tarjetas de decisión y cortinillas en movimiento. |
| E1 · Revisor + checklist | ✅ | 26/11 | `tools/revisar_traduccion.py` (solo biblioteca estándar, idioma como parámetro; `--autotest`): vacías, idénticas, >100 caracteres, opciones de menú más largas que el español, `[…]`/`{…}` distintas del original, personaje cambiado, glosario y nombres. 6.650 entradas (5.441 de diálogo + 1.209 cadenas); se excluyen las etiquetas `*_prueba` de consola y el glosario no se aplica a `common.rpy` (motor). Primera pasada: 36 avisos, 25 de ellos ruido ya resuelto en el script (unidades, teclas, motor). Corregido: «protagonist» → «main character» (final malo), 5 líneas de los Extras «próximamente» sin traducir, 19 opciones de menú acortadas para no pasar del español, con sus repeticiones (cita de Yotsuba en el E6, burbujas del chat del sábado, 2 líneas del protagonista); lista en glosario §17. Ahora 0 avisos. Lint sin errores (5.453 = 5.453 bloques). `docs/CHECKLIST_PRUEBAS_EN.md`: 2 rutas reales (A: Ichika→Nino, B: Itsuki→Miku→Yotsuba) que cubren los 15 eventos, despido A y B y el E6 real; 5 corridas de `e6_debug`; minijuegos, chat, boletín, progreso, créditos, menús y Android con `RENPY_VARIANT`. Checklist jugada por Adrian (26/11): todo verificado, 0 fallos reportados. Al cerrar, revisor (0 avisos) y lint (5.453 = 5.453) repetidos. |
| E2 · Pruebas + erratas + v1.1 | ✅ | 26/11 | Sin fallos de pruebas pendientes. Aplicadas las 19 erratas de `ERRATAS_ES.md`, en el repo The_Fifth_Choice_Cap1 (HUD: `07_ui.rpy` distingue «Queda un examen»; cartel con `[nombre_jugador]`; teclas de Ayuda). Regeneradas con `translate english` y re-enlazadas 10 líneas de diálogo y 8 cadenas (1 nueva), sin cambiar el inglés salvo «Page Up/Down» en Ayuda. Versión 1.1, `docs/CHANGELOG.md`. Revisor 0 avisos (6.651), lint sin errores (5.453 = 5.453). |
| F1 · Builds y publicación | 🟨 | 28/11 | Parte previa hecha: logo regenerado con los sprites nuevos (`generar_logo.py` compensa los lienzos altos), CHANGELOG al día, versión 1.1, lint sin errores, revisor 0 avisos (6.589), `tl/english` en git. Paquete de prueba de Windows sin `docs`, `tools`, `herramientas` ni keystores. Arreglo de audio/pantalla negra en Android: sin aplicar, no entra en la 1.1. Falta compilar y publicar. |
| F2 · Página, devlog, encuesta EN | ⬜ | | |
| R0 · Respuesta del traductor de ruso | ✅ | 28/11 | Respondió. Pendiente: si traduce desde el español o desde el inglés, y su nombre para los créditos |
| R1 · Preparar tl/russian + fuente + paquete | ✅ | 01/12 | Traductor: **winbed13** (Discord), voluntario, traduce desde el inglés; nombre para los créditos pendiente. `tl/russian` por CLI (36 archivos, 5.391 bloques = español) tras copiar `common.rpy` del SDK (`launcher/game/tl/russian/common.rpy`): 281 cadenas del motor ya en ruso; la generación añadió 77 que no traía (quedan en inglés) y 43 viejas que el juego no usa. `tools/referencia_traduccion.py` ahora **rellena** los huecos sin traducir con el inglés (además del comentario `# english:`; se mantuvo ese marcador y no `# EN:` porque lo leen el revisor y la guía del turco): solo toca líneas iguales al español o al inglés de la pasada anterior, así que vale también para el turco sin pisar lo traducido. Revisor: lo idéntico al inglés ya contaba como pendiente; nuevo: en ruso (`NO_LATINOS`) los nombres y unidades tampoco valen como «iguales» («Nino.» → «Нино.»). Ruso: 6.633 entradas, 6.295 pendientes, 0 avisos; inglés sigue en 0 avisos. **Fuentes:** solo Shippori Mincho no tiene cirílico (faltan 67 de 70); Klee One, M PLUS Rounded, Noto Sans JP, Noto Serif y DejaVuSans sí (fontTools). **[Corregido en R4, 23/12: Klee One lo tiene, pero a ancho completo; en ruso también se cambia.]** Decidido: `translate russian python` cambia Shippori → **Noto Serif SemiBold** (ya en el juego y en los créditos: no cambia `CREDITOS.md` ni `16_creditos.rpy`). **Selector:** «Русский» en `IDIOMAS` con `{font=…NotoSerif…}` (el botón usa Shippori) y en `IDIOMAS_EN_PRUEBA`: solo sale con `config.developer` (nunca en una build, que además excluye `tl/russian/**`). Lint sin errores (ruso 5.391 bloques). Prueba en ruso con 11 líneas de prueba en cirílico (prólogo, placa de Raiha, menú principal, opción del primer menú, chat, título del minijuego en mayúsculas, botón «Русский» en español): sin cuadritos; líneas quitadas (archivos iguales byte a byte a los de antes), arnés borrado, partidas restauradas (sumas iguales). **Paquete** `dist_traductores/russian_v1.zip` (fuera de git): 34 archivos de `tl/russian` (sin `common.rpy` ni `showcase_devlog*.rpy`; sin los 12 bloques `*_prueba` ni el botón «Empezar el Capítulo 2», que no está publicado) + `GLOSSARY_EN.md` (= `docs/GLOSSARY_EN_RU.md`, sacado de `TRANSLATOR_GUIDE_EN.md` §3, §5 y §6; el `GLOSARIO_EN.md` en español no se envía) + `README_TRANSLATOR.md` (= `docs/README_TRANSLATOR_RU.md`). Total: **6.273 líneas, 50.802 palabras en inglés**; prólogo: **435 líneas, 3.849 palabras**. Prueba: `01_prologo.rpy`. |
| R2 · Prueba (prólogo) revisada | — | 14/12 | Suprimida: entrega completa de una vez (ver «Reglas comunes») |
| R3 · Traducción completa recibida | ✅ | 23/12 | Entrega de **winbed13** en un zip: 34 de 34 archivos `.rpy`, sin nada más dentro, mismos números de línea, BOM y CRLF que `russian_v1`. 6.214 líneas cambiadas, todas texto entre comillas; 0 cambios en ids, `old`, comentarios o código. Únicos fallos técnicos: `[mc]` cambiado por «братишка» y similares en 9 líneas de Raiha y 4 caracteres invisibles U+200B (quitados al integrar). Copia intacta fuera de git |
| R4 · Integración + build privada de prueba | 🟨 | 23/12 | **Integrado y oculto; NO publicable todavía: vuelve a winbed13.** Integración: 6.273 de 6.273 textos colocados (5.379 diálogos + 894 cadenas), 0 huérfanos; el Cap. 2 que genera el CLI, borrado. Sin traducir del juego: `screens` («Back»), `06_main_menu` («Start Chapter 2») y las 2 cadenas de `18_puntos_control` (en inglés desde el 25/12, con T-UI). Lint sin errores (solo las imágenes del Cap. 2 que ya faltaban). Revisor: 6.635 entradas, 86 pendientes (77 de `common.rpy`), 93 avisos: larga 58, menu 35. **Calidad** (muestra de unas 15 líneas por archivo + búsquedas automáticas): interfaz, minijuegos y créditos bien; en la narración y los pensamientos las hermanas salen en masculino: 377 de las 585 líneas que en inglés empiezan por «She» empiezan en ruso por «Он/Его» (629 líneas por revisar en total). Parece traducido desde el comentario en español y sin revisar. Además, errores de sentido: «oración» → plegaria, «papel» → periódico, «aprobaron» → dieron el visto bueno, «hermanito» para Futaro. **Medido con el layout del juego:** diálogo, 5 líneas de 5.379 ocupan 3 líneas (`apertura` 1884; `beat_casa` 239, 1170, 1254, 2381); las 64 opciones de menú caben. **Fuente (corrige R1):** Klee One tiene cirílico pero lo dibuja a ancho completo (345 líneas no cabían); en ruso ahora también cambia a M PLUS Rounded Medium, como en turco. **Capturas:** sin cuadritos; la frase del menú principal no choca con los iconos. No caben o van muy justos: 2 materias del boletín, la nota y el título del cuaderno de Itsuki, 3 globos de chibi, «Комната для репетиций» en el mapa, el título del chat y «Выключить весь звук». **Del juego, no de la traducción (sin tocar):** «arrastrado» del cuaderno de Itsuki salía en español en todos los idiomas (`10_mj_itsuki.rpy:681`, sin `_()`; arreglado el 25/12), y en ruso los miles salen con punto (7.200); la pantalla del nombre dice «Футаро» y el campo trae «Futaro». **Visto el 23/12 con la revisión del turco:** `[nombre_h!t]` siempre da el nombre en nominativo («Ичика») y en 11 líneas de `02_cap1_conexiones` el ruso pide otro caso (2479, 2500, 2521, 2710, 2731, 3627, 3648, 3669, 6182, 6210, 6238); añadido al mensaje para winbed13 (parte 2). **Enviado a winbed13 el 23/12:** lista de arreglos en inglés y las 629 líneas (en `dist_traductores/`, fuera de git). **Segunda entrega (01/01/2027), integrada, pasos 1 a 5 de 8:** 34 archivos, 1.568 textos cambiados (625 de las 629 líneas), solo texto entre comillas; formato, etiquetas, `[mc]` e invisibles bien; 6.273 de 6.273 colocados. Comparada con `dfad7f6` (la copia intacta del 23/12 ya no está). Revisor: 91 pendientes (+5: unidades `1 m = 100 cm`, iguales a propósito), 77 avisos (larga 45, menu 32). Lint sin errores del ruso. «She» → «Он/Его»: 0 de 585 (antes 377); en 45 líneas queda «его» y es el objeto. Las 11 de `[nombre_h!t]`, las 5 de 3 renglones y los textos que no cabían están reescritos. No vino la lista de 48 textos de interfaz (ni «Back» → «Назад»). **Pasos 6 a 8 (01/01):** muestra de unas 14 líneas por archivo de diálogo y 4 por el resto: 13 errores de sentido sueltos, ninguno de género de las hermanas que se repita. Medido con el layout: 0 de 5.379 líneas pasan de 2 renglones (con la primera entrega, la misma medida da las 5 de antes) y las 59 opciones de diálogo no son más anchas que antes. Capturas de menú, Opciones, mapa, chat, boletín, los 5 minijuegos, créditos y «Continuará»: todo cabe salvo la última palabra de la nota de Itsuki (`10_mj_itsuki` 148) y «Математика», que toca «Английский» en el boletín. Sin captura: los globos de chibi (medidos: 1 palabra pasa por 1 px), el título del cuaderno, y la barra. **Veredicto: lista para la build privada; para publicar faltan esos retoques, los 48 textos y su nombre para los créditos.** Mensaje en `dist_traductores/winbed13_message_2.txt` (sin enviar). Para la build: quitar `"russian"` de `IDIOMAS_EN_PRUEBA` y su `build.classify` de `options.rpy` |
| R5 · Publicar v1.2 con ruso + créditos | ⬜ | | |
| T0 · Acuerdo con Yekta | ✅ | 27/11 | Acuerdo cerrado: voluntario, sin pago, con crédito. Traduce desde el inglés. Nombre en créditos: «Yekta» |
| T1 · Preparar tl/turkish + fuente + paquete | ✅ | 28/11 | `tl/turkish` generado por CLI: 35 archivos, 5.391 bloques (= inglés) y 1.209 cadenas en 34 bloques `translate turkish strings` (el inglés tiene 1 más: la fecha `{#file_time}` añadida a mano; el turco usa el orden español, día/mes). `tools/referencia_traduccion.py turkish`: 6.600 huecos, 0 sin referencia; se puede repetir sin duplicar. Arranque en turco probado con «Türkçe» en el selector (3 botones caben); después se quitó de `IDIOMAS` hasta T4. **Fuentes (decidido, opción B):** Shippori Mincho y Klee One no tienen ğ Ğ ş Ş İ. Solo en turco, `translate turkish python` (`09_menus_sistema.rpy`) cambia por archivo con `config.font_replacement_map` Shippori → **Noto Serif SemiBold** (peso 600, como Shippori; OFL, en `game/fonts/` con `OFL_NotoSerif.txt`) y Klee One → M PLUS Rounded Medium; alcanza a `HUD_FUENTE` (comprobado con captura). `HUB_FUENTE` es M PLUS Rounded, que ya tiene las 12. `translate None python` y `translate english python` vacían el mapa al volver. Noto Serif y M PLUS Rounded también tienen cirílico (Klee One sí, Shippori no). Noto Serif añadida a `16_creditos.rpy` y `CREDITOS.md`. **Mayúsculas:** `ui_mayus()` (`07_ui.rpy`) en los 6 sitios de texto visible (cinta del lugar, título de menú, secciones de Extras, cuaderno de Itsuki, materia del minijuego, inicial del jugador en el chat); la guía pide `!t` en vez de `!tc`. Minijuego de Nino: notas en turco («bal»), confirmado. Build: `options.rpy` excluye `game/tl/turkish/**`, `game/tl/russian/**` y `game/showcase_v11.rpy*`. Lint sin errores (el bloque 5.392 es de `showcase_devlog*.rpy`), revisor de inglés 0 avisos, arranque en español e inglés probado. Guía `docs/TRANSLATOR_GUIDE_EN.md`; paquete `dist_traductores/turkish_v1.zip` (fuera de git). Prueba: `01_prologo.rpy` |
| T2 · Prueba (prólogo) revisada | ✅ | 30/11 | **Entrega completa de Yekta** (antes: parcial hasta la l. 610, 87 líneas, 28/11). Seguridad: 1 salto de línea dentro de las comillas en la l. 1198 (3.033 líneas en vez de 3.032); unido sin cambiar el texto. Después, línea a línea igual al original: 361 líneas cambiadas, todas texto entre comillas en bloques `translate turkish` + 9 `new` del bloque de strings; UTF-8 con BOM, CRLF, sin invisibles ni código. Revisor: 434 de 435 traducidas; **1 pendiente (l. 1030, narración de la rama «apuntes»)**; 0 etiquetas cambiadas, 0 líneas >100, 0 `¿ ¡`, 0 letras rotas; aviso de nombre «Yotsuma» (l. 1688); 2 opciones más largas que el español (l. 2995 y 3020), pero caben en el botón. Strings: «Prolog» y las 3 opciones del menú de la l. 512 traducidas. Correcciones del 28/11 aplicadas: 225, 414, 596, 603 (mayúscula), bit yeniği en 386/393/400/414, «beş katı» en 351, espacios de 218/386/407/484; a medias la 295 (quitó el espacio y quedó «bırak..»). Lint sin errores. Partida en turco con «Türkçe» en local (ya quitado) por las 3 ramas de cada menú: ~1.230 capturas, todo el texto en ≤ 2 líneas, opciones y placas (Noto Serif) caben, İ ı ğ ş se ven bien; placas «Profesor», «Estudiante Nueva», «Las quintillizas» y la cortinilla siguen en español (otros archivos). Partidas y `persistent` restaurados byte a byte. **Arreglos técnicos enviados a Yekta:** l. 1030 sin traducir, «Yotsuma» (1688), «bırak..» (295), espacios sobrantes en 659, 1072 y 1296. Sugerencias de idioma aparte (de/da, ki, mayúsculas, hala/hâlâ). Siguiente archivo: `02_cap1_apertura.rpy`. **Corrección de Yekta (30/11):** 14 líneas, solo texto, mismas 3.032 líneas. Los arreglos técnicos quedan aplicados (1030, 1688, 295, 659, 1072, 1296); de idioma aplicó todo salvo «Sonra ki» (603) y «sonunda ki» (1807); en 1877 dejó un solo punto. «Well, well» = «Bak hele», anotado en la guía. Revisor: 435/435, 0 pendientes, 2 avisos de largo de opción (2995 y 3020) ya comprobados en pantalla: caben. Lint sin errores. |
| T2b · Apertura (`02_cap1_apertura.rpy`) revisada | ✅ | 01/12 | Primera revisión en el repo nuevo. **Seguridad:** faltaba la comilla de cierre en la l. 1919 (`raiha "Bu kadar!`, traducción completa de «That's it!»). Se restauró el original, se guardó la entrega en `dist_traductores/recibidos/` (fuera de git) y se añadió solo la comilla. Después, línea a línea igual al original: 2.161 = 2.161 líneas, 301 cambiadas (todas texto entre comillas en bloques `translate turkish` o `new`), UTF-8 con BOM, CRLF, 0 invisibles, comillas balanceadas en todo el archivo. **Revisor:** 308 de 310; pendientes la l. 806 (sigue en español) y la 841 (frase en inglés que lee el protagonista: idéntica a propósito). 0 etiquetas cambiadas, 0 `¿ ¡`, 0 letras rotas. 2 líneas >100 (1884 con 102, 2080 con 101) y 1 opción más larga que el español (2134), y en pantalla caben las 3. Strings: «Bölüm 1» y las 6 opciones traducidas. **Lo que el revisor no ve:** 5 nombres de lugar en español dentro de las etiquetas de color (1576, 1667, 1716, 1793, 1898; en 1730 sí pone «kütüphane»). También `..` en 764, 1632 y 1667, un espacio sobrante en la 22 y falta el punto final en la 974. **Coherencia con el prólogo:** bit yeniği, beş katı y Bak hele no aparecen en este archivo. «Abi» y «hâlâ» van como en el prólogo. La cita de la libreta (2080) aparece aquí por primera vez y fija la versión para el E6 y el final malo. Lint sin errores (5.391 = 5.391). Partida en turco con «Türkçe» en local (ya quitado): 3 ramas (opciones 0, 1 y 2 de los dos menús y las 5 hermanas de la adivinanza en tres órdenes), 931 capturas, todas llegan a `cap1_interconexion_1` sin traceback. Todo el texto en ≤ 2 líneas, opciones y placas caben, İ ı ğ ş bien. La cortinilla «CAPÍTULO 01» sigue en español (otro archivo). Partidas y `persistent` restaurados (sumas SHA-256 iguales: 47 + 2 archivos). **Enviado a Yekta:** arreglos técnicos (comilla 1919, l. 806, 5 lugares, `..`, espacio 22, punto 974, cita de la libreta) y, aparte, sugerencias de idioma (de/da, ki, posibles erratas, mayúsculas). Siguiente archivo: `02_cap1_conexiones.rpy` (1.158 bloques, puede ir por partes). |
| T2c · Conexiones (`02_cap1_conexiones.rpy`) revisada | 🟨 | 23/12 | **Integrada; falta la corrección de Yekta.** Entrega guardada en `dist_traductores/recibidos/02_cap1_conexiones_yekta_2026-12-21.rpy` (fuera de git). **Base:** HEAD = `turkish_v1.zip` (el zip está en `dist_traductores/` del repo The_Fifth_Choice_Cap1), sin diferencias. **Seguridad:** 8.182 líneas en vez de 8.183: en la l. 1611 faltaba la comilla de cierre y la línea vacía siguiente. Corregido sobre una copia, junto con `[nombre_jugaoor]` → `[nombre_jugador]` en el cartel de la casa (l. 8182). Después, línea a línea igual a la base: 1.166 líneas cambiadas, todas texto entre comillas; UTF-8 con BOM, CRLF, comillas balanceadas, 0 invisibles, 0 código. **Revisor:** 1.172 de 1.173; pendiente la l. 4278 (sigue en español). 19 avisos: larga 11 (101–121), menu 6, nombre 2 («Yotsubayı» 4061, «Mikun'nun» 7036). 0 etiquetas distintas, 0 `¿ ¡`, 0 honoríficos, 0 letras rotas, 0 etiquetas de color en el archivo; `..` en 4 líneas, 11 con espacios sobrantes, la 7232 con la frase repetida. Strings: las 16 traducidas (12 opciones, 1 frase de menú y 3 lugares). **Leída entera frente al inglés:** buen tono, pero unas 30 líneas cambian el sentido (p. ej. 3109 «escaleras» → «estrellas», 3130 «conversión» → «iniciar un chat», 4495 «no es asunto tuyo» → «no es culpa tuya») y los sufijos pegados a `[nombre_h!t]` (6 líneas) y a `[nombre_jugador]` no valen para todos los nombres. **Coherencia:** Abi, kağıt/kâğıt (mezclados también en el prólogo), Çatı katı y Apartman, como en el prólogo; bit yeniği, beş katı y la cita de la libreta no aparecen; «Well, well» (1954) va como «Vay vay» y debe ser «Bak hele»; ciencias sale como «fen» y como «kimya». El cartel usa `[nombre_jugador]`. Lint sin errores (solo las imágenes del Cap. 2 que faltan). **Prueba en turco** en una copia (scratchpad, `--savedir` aparte, «Türkçe» solo allí): 50 recorridos por las 6 conexiones, con hubs y beats sustituidos por un atajo que fija hermana y rama; salen los 1.157 bloques de diálogo, con las 5 hermanas, las 3 ramas, los 3 climas, el ultimátum y los dos despidos. Medido con el layout: todo en ≤ 2 líneas; las 12 opciones caben (2 ocupan dos renglones); placas y cinta del lugar bien («ÇATI KATI», «FUTARO'UN EVİ»). No cubierto: el paso real por los hubs y los beats, ni Android; el chat sigue en español (otro archivo). Partidas, `persistent` y `.rpyc` iguales (sumas SHA-256: 58 + 237 archivos). **Mensaje para Yekta** en `dist_traductores/yekta_message_conexiones.txt` (fuera de git), con los números de línea del archivo del repo: **enviado el 23/12**. Siguiente archivo: `02_cap1_evento6.rpy`, por mitades con corte en `e6_despues` si lo prefiere. |
| T3 · Traducción completa recibida | 🟨 | | Por archivos, a su ritmo, sin fecha fija. Recibidos y revisados: prólogo (T2), apertura (T2b) y conexiones (T2c, falta su corrección). Sigue `02_cap1_evento6.rpy` |
| T4 · Integración + build privada de prueba | ⬜ | | «Türkçe» ya está en `IDIOMAS`. Para publicarlo: quitar `"turkish"` de `IDIOMAS_EN_PRUEBA` (`09_menus_sistema.rpy`) y quitar `build.classify("game/tl/turkish/**", None)` de `options.rpy` |
| T5 · Publicar con turco + créditos | ⬜ | | v1.2 junto al ruso o v1.3, según cuál termine antes |
| FR0 · Acuerdo con Wayk | ✅ | 13/12 | **Wayk**, voluntario, sin pago, traduce desde el inglés. Créditos: «Wayk». Después quiere hacer el japonés. Prefijo FR (y no F) porque F1/F2 ya son las tareas de publicación de la v1.1. |
| FR1 · Preparar tl/french + fuentes + paquete | ✅ | 13/12 | `tl/french` por CLI tras copiar `common.rpy` del SDK (`launcher/game/tl/french/common.rpy`). El CLI generó también los 15 `03_cap2_*` y 8 cadenas del Cap. 2 en `00_definiciones` (Verdulero, Vendedor, Puestera) y `08_extras` (5 CG del acuario): **borrados**, solo se traduce el Cap. 1. Quedan 35 archivos con los mismos bloques y cadenas que `tl/russian` en cada uno (`common.rpy` aparte). `tools/referencia_traduccion.py french`: 6.615 huecos, 13 sin referencia, todos en `common.rpy` (menú de desarrollador del motor, ya en inglés; el ruso también los tiene). **Fuentes (fontTools):** Shippori Mincho, Klee One, M PLUS Rounded y Noto Sans JP tienen todas las letras francesas, « » ’ y U+00A0; solo les falta el espacio fino **U+202F** (Noto Serif sí lo tiene) y a Shippori y Noto Sans JP la «Ÿ» (casi no se usa). Decidido: sin cambio de fuentes; la guía pide U+00A0 y prohíbe U+202F (comprobar al integrar). `translate french python` solo vacía el mapa de fuentes (`fuentes_idioma({})`), como el inglés. **Mayúsculas:** `ui_mayus()` = `.upper()` fuera del turco: é→É, ç→Ç, œ→Œ, æ→Æ comprobado. **Selector:** «Français» en `IDIOMAS` y en `IDIOMAS_EN_PRUEBA` (solo con `config.developer`); `options.rpy` excluye `game/tl/french/**` de la build. Lint: sin errores; solo los 45 avisos de imágenes y audio del Cap. 2 que faltan (ya estaban). Revisor: francés 6.603 entradas, 6.275 pendientes, 0 avisos; inglés 0 avisos. Prueba de arranque en francés en una **copia** del proyecto (scratchpad, `--savedir` aparte; el repo y las partidas no se tocaron): menú principal, Opciones con título en mayúsculas («RÉGLAGES « ÇŒ ÉÈ »») y 2 líneas del prólogo con acentos, « » y U+00A0. Todo se ve, sin cuadritos; «Français» cabe en el selector con 4 idiomas, justo. Copia borrada. **Paquete** `dist_traductores/french_v1.zip` (fuera de git): 34 archivos de `tl/french` (sin `common.rpy`, sin los 12 bloques `*_prueba` ni «Empezar el Capítulo 2») + `GLOSSARY_EN.md` (= `docs/GLOSSARY_EN_FR.md`) + `README_TRANSLATOR.md` (= `docs/README_TRANSLATOR_FR.md`). Frente al ruso: 1 cadena más, «Atrás» del menú rápido (V01, posterior al 01/12). Total: **6.274 líneas, 50.901 palabras en inglés**; prólogo: **435 líneas, 3.852 palabras**. Prueba: `01_prologo.rpy`. Fecha límite: 08/01/2027 para la v1.2; si no, v1.3. |
| FR2 · Prólogo revisado (excepción única) | ✅ | 21/12 | Wayk mandó el prólogo antes de terminar; se revisó como **única** excepción a la entrega completa, para cazar los patrones antes del resto. Entrega original en `dist_traductores/recibidos/01_prologo_fr_wayk.rpy` (fuera de git). **Seguridad:** solo formato del archivo: sin BOM, finales LF y sin la línea en blanco final (3.031 líneas en vez de 3.032). Pasado a UTF-8 con BOM + CRLF y añadida la línea final, sin tocar el texto. Después, línea a línea igual al original: 3.032 = 3.032, 428 cambiadas (todas texto entre comillas en bloques `translate french` + 8 `new`), comillas balanceadas, 0 invisibles, 0 código/ids/comentarios tocados. **Revisor:** 434 de 435; la única «pendiente» es «Prologue» (2990), igual en francés: no es un olvido. 0 etiquetas ni `[mc]` cambiadas, 0 `¿ ¡`, 0 letras rotas, 0 honoríficos, 0 «Futaro» fijo, nombres bien. 7 líneas >100 (617, 925, 1513, 1996, 2094, 2402, 2661; 101–104) y 7 de 8 opciones más largas que el inglés (la mayor, 3010: 53 frente a 37). **Francés:** 0 U+202F; U+00A0 delante de ? (46), ! (49) y : (6), 0 `;`, 0 espacios normales ni signos pegados (1 «...?» en 148, igual que el inglés); « » con U+00A0 dentro en los 7 pares, 0 comillas rectas o “ ” en el texto visible; apóstrofo recto ' siempre. **Tu/vous** (no mandó lista; deducida y coherente en todo el archivo): Futaro ↔ cada hermana, Raiha e Isanari: *tu*; Futaro a las cinco juntas: *vous*; Maruo ↔ Futaro: *vous* en los dos sentidos; profesor → Futaro: *tu* (Futaro le dice «monsieur»). Lint sin errores (solo los 24 avisos de imágenes del Cap. 2 que faltan). Partida en francés en una **copia** (scratchpad, `--savedir` aparte; ya borrada; el repo y las partidas no se tocaron): 3 ramas (opciones 0/0/0, 1/1/1 y 2/0/2 de los 3 menús; el 2.º solo tiene 2), 1.226 capturas, las 426 líneas de diálogo vistas, **todas en ≤ 2 líneas** (medido con el layout del texto, no a ojo), opciones y placas caben, sin cuadritos. Las placas «New Student» y «The Quintuplets» salen en inglés (otro archivo, `00_definiciones`). **Calidad:** buen francés, voces bien llevadas (Nino cortante, Ichika burlona, Miku con «... », Yotsuba enérgica, Itsuki formal). 2 errores de sentido: 743 («ton examen valait cent points» = el examen valía 100, no que sacó 100) y 1639 («Wow, quel froid» = qué frío hace, no qué frío eres). **Enviado a Wayk:** formato del archivo, las 7 líneas largas y la opción 3010, los 2 errores de sentido, patrones (largo de la narración, opciones, frases repetidas del glosario §2.7, «tuteur», lista tu/vous) y sugerencias de idioma aparte. Desde aquí, entrega completa del resto del Cap. 1 de una vez (FR3). |
| FR3 · Traducción completa recibida | ⬜ | | Fecha límite 08/01/2027 para la v1.2; si no, v1.3. Avisado el 23/12: sin «de» ni «que» justo antes de `[nombre_h!t]` («d'Ichika») |
| FR4 · Integración + build privada de prueba | ⬜ | | Quitar `build.classify("game/tl/french/**", None)` de `options.rpy`; comprobar que no haya U+202F |
| FR5 · Publicar con francés + créditos | ⬜ | | Quitar `"french"` de `IDIOMAS_EN_PRUEBA`; créditos «Wayk» |
| I0 · Acuerdo con Lye | ✅ | 14/12 | **Lye**, voluntario, sin pago, traduce **desde el español**. Créditos: «@RealistikLye». |
| I1 · Preparar tl/italian + fuentes + paquete | ✅ | 14/12 | `tl/italian` por CLI tras copiar `common.rpy` del SDK (`launcher/game/tl/italian/common.rpy`). Borrados los 15 `03_cap2_*` y las 8 cadenas del Cap. 2 (`00_definiciones`, `08_extras`), como en el francés: mismos bloques y cadenas que `tl/french` en cada archivo (`common.rpy` aparte). **Sin `tools/referencia_traduccion.py`** (rellenaría con el inglés): los huecos traen el español y su comentario en español (6.604 huecos, 0 sin su línea en español). **Revisor:** lo idéntico al español ya contaba como pendiente; nuevo para todos los idiomas: una línea idéntica con ¿ ¡ («¿No?», «¿¿Nino??») cuenta como pendiente y no como traducida; reglas `italian` (sin honoríficos, sin ¿ ¡). Italiano: 6.592 entradas, 6.283 pendientes, 0 avisos; inglés 0 avisos; ruso y francés sin cambios; turco de 9 a 7 avisos (los 2 de glosario eran «¿…?» sin traducir, ahora pendientes). **Fuentes (fontTools):** Shippori Mincho, Klee One, M PLUS Rounded, Noto Sans JP y Noto Serif tienen à è é ì í ò ó ù ú À È É Ì Ò Ù « » ’ (y Í Ó Ú “ ” … — U+00A0): sin cambio; `translate italian python` solo vacía el mapa. `ui_mayus()` = `.upper()`: è→È, à→À comprobado (también dentro del juego). **Selector:** «Italiano» en `IDIOMAS` y en `IDIOMAS_EN_PRUEBA`; `options.rpy` excluye `game/tl/italian/**`. Lint sin errores (los 45 avisos del Cap. 2 de siempre). Prueba de arranque en una **copia** (scratchpad, `--savedir` aparte): 2 líneas del prólogo (diálogo y libreta) y el título de Opciones con acentos, « » y ’: todo se ve; la copia se borró y el repo no se tocó. **Con 5 idiomas el selector no cabe** (solo en modo desarrollador: los nombres se pisan y «Italiano» se corta); ver I3 (resuelto el 25/12 con el selector de banderas, U17). **Paquete** `dist_traductores/italian_v1.zip` (fuera de git): 34 archivos de `tl/italian` (sin `common.rpy`, sin los 12 bloques `*_prueba` ni «Empezar el Capítulo 2») + `GLOSARIO.md` (= `docs/GLOSARIO_TRADUCTOR_ES.md`, en español, sin notas internas; `GLOSARIO_EN.md` no se envía) + `README_TRADUCTOR.md` (= `docs/README_TRADUCTOR_IT.md`). Total: **6.274 líneas, 48.004 palabras en español**; prólogo: 435 líneas, 3.798 palabras. Sin fila de prueba: entrega completa. |
| I2 · Traducción completa recibida | ⬜ | | Entrega única (Prólogo + Cap. 1). Fecha límite 08/01/2027 para la v1.2; si no, v1.3 |
| I3 · Integración + build privada de prueba | ⬜ | | Revisor + lint. Quitar `build.classify("game/tl/italian/**", None)` de `options.rpy`. El selector de banderas ya admite los siete (U17, 25/12) |
| I4 · Publicar con italiano + créditos | ⬜ | | Quitar `"italian"` de `IDIOMAS_EN_PRUEBA`; créditos «@RealistikLye» en `16_creditos.rpy` y `CREDITOS.md` |
| PT1 · Preparar tl/portuguese, glosario, bandera, revisor y prólogo | ⬜ | | Adelanto del dom 3 ene, antes de las 19:00 (cronograma §5 bis) |
| PT2 · Resto del Cap. 1 | ⬜ | | |
| PT3 · Cap. 2 | ⬜ | | Desde el español ya congelado |
| PT4 · Revisión de una persona nativa | ⬜ | | Adrian la pide en una publicación en enero |
| PT5 · Publicar | ⬜ | | Solo con PT4 hecha. v1.3; si no llega, v1.4 |
| TB-4 (adelanto) · Interfaz del Cap. 2: minijuegos de Nino y Miku y cortinillas | ✅ | 27/12 | 196 cadenas; revisor sin avisos y lint; comprobado con capturas en PC. Sin diálogo del Cap. 2 ni menús de las etiquetas de prueba. Las plantillas, en una copia con `translate english --strings-only` (no crea bloques de diálogo), quitando los menús de prueba. Lo que falta de TB-4, en el cronograma (§10) |

Estados: ⬜ pendiente · 🟨 en curso · ✅ hecho · ⚠️ con problemas (explicar en Notas)

---

## Reglas comunes a las traducciones de colaboradores

**Entrega completa (desde el 14/12/2026, todos los idiomas).** Ya no hay prueba del prólogo. Cada traductor
entrega la traducción **completa del Prólogo + Cap. 1 de una vez**, sin entregas parciales. Al integrarla, el
control es solo el automático: `tools/revisar_traduccion.py <idioma>` + lint (y lo propio de cada idioma, como
buscar U+202F en el francés). Si falla algo, se le devuelve la lista de arreglos técnicos. Las filas R2 y FR2
quedan suprimidas. **Yekta (turco) sigue por archivos** (T2, T2b, T2c): el 23/12 se revisó `02_cap1_conexiones` suelto
y el Evento 6 puede llegar en dos mitades, con el corte en `e6_despues`.
**Excepción única (21/12):** el prólogo francés de Wayk se revisó aparte (FR2) porque ya lo había mandado; no
se repite con nadie más.
**Lo que enseñó el ruso (R4, 23/12):** el control automático no basta para saber si se puede publicar. La entrega de
winbed13 pasó el revisor sin avisos de etiquetas y el lint sin errores, y aun así las hermanas salían en masculino.
Lo destapó leer unas 15 líneas por archivo y comparar los pronombres con el inglés («She» → «Он»). El español omite
el sujeto: quien traduce mirando el comentario en español pierde el «ella». También hay que medir con el layout del
juego (GUIA_RENPY §3) y mirar capturas: el revisor cuenta caracteres, no lo que cabe.
**Lo que enseñó el turco (T2c, 23/12):**
- Leer el archivo entero frente al inglés: el revisor daba 1.172 de 1.173 y aun así unas 30 líneas decían otra cosa.
  Fallan sobre todo las palabras con dos sentidos («conversion», «gap», «classes»), «look for» y el «you» plural.
- Buscar sufijos o preposiciones pegados a una variable (`\]['’][a-zçğıöşü]+` en turco): el valor cambia y no se declina.
- Comprobar que cada `[variable]` es igual que en el original: una mal escrita rompe el juego al mostrarse.
- Si se corrige el formato, mandar al traductor el archivo del repo: los números de línea ya no son los suyos.
- Corregir con Python en modo binario, no con `sed -i` de Git Bash, que quita los CRLF.

**Textos de interfaz nuevos desde la v1.1 (25/12, francés, italiano, ruso y turco).** Lista de 48 en
`dist_traductores/textos_interfaz_nuevos_desde_v1.1.txt`; la devuelven con su idioma al final de cada línea.
Al recibirla:
1. Comprobar que estén los 48.
2. Comprobar que las comillas, `[…]` y `{…}` sean iguales.
3. Comprobar que «Continuar», «Cargar» y «Punto de control guardado», citados dentro de otras frases, coincidan
   con la traducción de sus botones.
4. Pasarlos a `tl/<idioma>`, ejecutar el revisor y lint.

**Publicar un idioma:** quitarlo de `IDIOMAS_EN_PRUEBA` y quitar su `build.classify` de `options.rpy`. El selector
admite los siete; el japonés está en la lista, apagado hasta tener carpeta en `tl/`.

## 6. Traducción al ruso (colaborador externo, después de la v1.1)

**Contexto (22/11/2026):** una persona interesada se ofreció a traducir el juego al ruso, revisar el texto y probar la build.
Se le respondió que sí, pero que empiece **después de publicar la v1.1 en inglés**. Se le dejó claro que es una
colaboración **voluntaria y sin pago**, con crédito en el juego. Quedó pendiente que diga si lee español o si
traducirá desde el inglés, y por dónde prefiere hablar (itch, Discord o email).

**Actualización (01/12/2026):** el traductor es **winbed13**, se habla por **Discord** y traduce **desde el inglés**
(no lee español). Falta que diga con qué nombre quiere aparecer en los créditos.

**Actualización (23/12/2026):** entregó el Prólogo + Cap. 1 completos. Está integrado y oculto, pero no se publica
todavía (R4). El mensaje con los arreglos y la lista de 629 líneas están escritos en `dist_traductores/` (fuera de git);
**enviados el 23/12**. Si la segunda entrega llega antes del corte del 8 de enero, entra en la v1.2; si no, en la v1.3.

**Qué se le da y qué no**
- Sí: los archivos de `game/tl/russian/`, el glosario **en inglés** (`docs/GLOSSARY_EN_RU.md`; el `GLOSARIO_EN.md` está
  en español y con notas internas, no se envía), las reglas (`docs/README_TRANSLATOR_RU.md`) y, más adelante, una build privada.
  El juego ya lo puede descargar de itch para ver el contexto de cada escena.
- No: el repo, los .rpy del juego, imágenes, audio ni acceso a la cuenta de itch. El repo sigue sin compartirse hasta terminar el juego.
- Señal de alerta: que pida dinero por adelantado o acceso a cuentas o al repo.

**Reglas para el traductor**
1. Solo rellena los bloques `translate russian` de los archivos que se le envían; no cambia nada más.
2. `[mc]` y todas las etiquetas `{…}` quedan exactamente igual.
3. ~100 caracteres por línea como máximo (dos líneas de la caja de texto). Las opciones de menú deben caber en su botón.
4. Respeta el glosario (nombres, honoríficos, voz de cada personaje).
5. La versión rusa se publica solo en la página oficial de itch, gratis como el resto del juego.
6. Crédito en `16_creditos.rpy` y `CREDITOS.md` (los dos a la vez), con el nombre que él elija.

**Pasos (Adrian + Claude Code)**
1. **R1 · Preparar** (después de F1, sesión de Code, Opus 5.5 · alto; no ocupa más de una sesión):
   - Generar `game/tl/russian/` desde el launcher (Generate Translations → "russian").
   - Si traduce desde el inglés: `python tools/referencia_traduccion.py russian` (hecho en T1) pone, junto a cada
     hueco de `tl/russian`, la línea en inglés de `tl/english` como comentario (las plantillas solo traen el español).
     La guía para traductores ya existe en inglés: `docs/TRANSLATOR_GUIDE_EN.md` (cambiar `turkish` por `russian`).
   - **Fuente con cirílico:** comprobar si las fuentes del juego tienen caracteres cirílicos. Si no, definir una
     fuente alternativa solo para el ruso (consultar GUIA_UI.md y GUIA_RENPY.md antes). Hecho: Shippori → Noto Serif
     (R1) y Klee One → M PLUS Rounded (R4).
   - «Русский» ya está en el selector (`IDIOMAS`).
   - Imágenes con texto: por ahora quedan en inglés en la versión rusa, salvo que él quiera traducirlas
     (en ese caso se le pasa la lista de `IMAGENES_CON_TEXTO.md` con texto y tamaño).
   - Armar el paquete (zip con `tl/russian/` + glosario + estas reglas) y enviárselo.
   - **Hecho el 01/12** (detalle en Progreso, R1). Para rehacer el zip: copiar `tl/russian/*.rpy` sin `common.rpy`
     ni `showcase_devlog*.rpy`, quitar los bloques `translate russian *_prueba*` y las cadenas aún no publicadas,
     y añadir `docs/README_TRANSLATOR_RU.md` → `README_TRANSLATOR.md` y `docs/GLOSSARY_EN_RU.md` → `GLOSSARY_EN.md`.
2. ~~**R2 · Prueba corta:** primero solo el prólogo. Revisar con traductor automático y, si se puede, con alguien
   que hable ruso. Si la calidad convence, sigue con el resto.~~ Suprimida (14/12): entrega completa (ver «Reglas comunes»).
3. **R3 · Traducción completa:** de una vez, a su ritmo, sin fecha fija. No bloquea el Cap. 2.
4. **R4 · Integrar:** copiar sus archivos a `game/tl/russian/`, ejecutar `tools/revisar_traduccion.py russian` y lint,
   generar una build privada (Google Drive, no itch) para que él la pruebe y reporte errores. Para esa build, quitar
   `build.classify("game/tl/russian/**", None)` de `options.rpy` y `"russian"` de `IDIOMAS_EN_PRUEBA`
   (`09_menus_sistema.rpy`). Después de copiar sus archivos, volver a pasar Generate Translations → "russian" y
   `tools/referencia_traduccion.py russian`: recuperan los bloques que no se le enviaron (`*_prueba`, «Empezar el Capítulo 2»).
   El CLI genera también el Cap. 2: borrar los `03_cap2_*`, `06b_menu_cap2`, `10_mj_itsuki_cap2`, `10_mj_yotsuba_cap2`, `10_mj_miku_cap2`, `10_mj_nino_cap2`, `10_mj_ichika_cap2`,
   `13b_cortinillas_album`, `hub_corcho` y las cadenas del Cap. 2 de `00_definiciones`, `08_extras`, `14_progreso_chicas`
   y `16_creditos`. **Primera pasada hecha el 23/12; segunda entrega integrada el 01/01** (sin regenerar con el CLI). Revisada y medida; falta la build privada (fila R4).
5. **R5 · Publicar v1.2:** builds en itch, créditos actualizados, devlog mencionándolo.

**Capítulos 2 y 3:** al publicar cada capítulo nuevo se repite el ciclo solo con el texto nuevo. La regla de congelar
el español también vale para el ruso: si se corrige una línea en español, su traducción rusa queda huérfana y hay que avisarle.

## 7. Traducción al turco (colaborador externo, después de la v1.1)

Contexto (27/11/2026): Yekta se ofreció a traducir al turco y aceptó la
colaboración voluntaria, sin pago y con crédito como «Yekta». Traduce desde el inglés.
No recibe el repo, ni los .rpy del juego, ni imágenes ni audio.

Qué se le da, qué no y reglas: las mismas de la sección 6, cambiando `russian` por `turkish`.

1. T1 · Preparar (después de F1; misma sesión que R1, Opus 5.5 · alto):
   - Generar `game/tl/turkish/` (Generate Translations → "turkish").
   - `python tools/referencia_traduccion.py turkish` pone la línea en inglés como comentario junto a cada hueco
     (obligatorio). Si cambia el inglés, volver a ejecutarlo: rehace los comentarios sin duplicarlos.
   - Fuente: comprobar ğ Ğ ş Ş ı İ ç Ç ö Ö ü Ü (sobre todo ı e İ). Si falta alguna, fuente alternativa solo para turco.
   - Mayúsculas: buscar .upper()/.lower()/.title() o transformaciones de estilo en texto visible;
     en turco i → İ e ı → I, y Python no lo hace bien por defecto.
   - «Türkçe» ya está en el selector. Imágenes con texto quedan en inglés salvo que él quiera traducirlas.
   - Paquete por Discord: `dist_traductores/turkish_v1.zip` = `tl/turkish/` + `docs/TRANSLATOR_GUIDE_EN.md`
     (reglas, cómo rellenar un bloque y glosario en inglés, sin spoilers ni datos internos). `dist_traductores/` no va a git.
     El zip enviado está en la carpeta `dist_traductores/` del repo The_Fifth_Choice_Cap1, no en la de este.
2. T2 · Prueba corta: solo el prólogo, revisado con traductor automático o alguien que hable turco.
3. T3 · Traducción completa: a su ritmo y por archivos (ver «Reglas comunes»). No bloquea el Cap. 2.
4. T4 · Integrar: `tools/revisar_traduccion.py turkish` + lint + build privada (Google Drive).
5. T5 · Publicar: builds, créditos en 16_creditos.rpy y CREDITOS.md, devlog.

Caps. 2 y 3: como traduce desde el inglés, cada capítulo le llega después de terminar el inglés.
Si cambia una línea en español o en inglés, hay que avisarle.

## 8. Traducción al francés (colaborador externo)

Contexto (13/12/2026): **Wayk** se ofreció a traducir al francés. Voluntario, sin pago,
traduce **desde el inglés**. Nombre para los créditos: **«Wayk»**. Cuando termine el francés quiere hacer el japonés.
Solo el Cap. 1 (prólogo incluido); el Cap. 2 se le pasa cuando esté publicado y traducido al inglés.

Qué se le da, qué no y reglas: las mismas de la sección 6, cambiando `russian` por `french`, más:
- Fecha límite: **08/01/2027** para entrar en la v1.2; si no llega, sale en la v1.3, sin prisa.
- Puntuación francesa: « » y espacio sin corte **U+00A0** antes de ? ! : ; y dentro de « ». Nunca **U+202F**:
  las fuentes del juego no lo tienen (FR1).
- Tu/vous: lo decide él por pareja de personajes y manda la lista con la traducción.

1. FR1 · Preparar: hecho el 13/12 (detalle en Progreso). Para rehacer el zip: como el ruso (§6, R1), con
   `docs/README_TRANSLATOR_FR.md` → `README_TRANSLATOR.md` y `docs/GLOSSARY_EN_FR.md` → `GLOSSARY_EN.md`.
   Si se vuelve a pasar Generate Translations → "french", borrar otra vez los `03_cap2_*` y las 8 cadenas del Cap. 2
   (o rehacer cuando el Cap. 2 tenga inglés).
2. ~~FR2 · Prueba corta: solo el prólogo, revisado con traductor automático o alguien que hable francés.~~
   Suprimida (14/12): entrega completa (ver «Reglas comunes»). Hecha el 21/12 como excepción única, porque
   Wayk ya había mandado el prólogo (detalle en Progreso).
3. FR3 · Traducción completa: de una vez, fecha límite arriba.
4. FR4 · Integrar: `tools/revisar_traduccion.py french` + lint + buscar U+202F + build privada (Google Drive);
   quitar `build.classify("game/tl/french/**", None)` de `options.rpy` para esa build.
5. FR5 · Publicar: builds, créditos («Wayk») en `16_creditos.rpy` y `CREDITOS.md`, devlog; quitar `"french"`
   de `IDIOMAS_EN_PRUEBA`. El selector ya admite los siete (U17).

## 9. Traducción al italiano (colaborador externo)

Contexto (14/12/2026): **Lye** se ofreció a traducir al italiano. Voluntario, sin pago, traduce
**desde el español** (el único que no pasa por el inglés). Crédito exacto: **«@RealistikLye»**.
Solo el Cap. 1 (prólogo incluido); el Cap. 2 se le pasa cuando esté publicado.

Qué se le da, qué no y reglas: las mismas de la sección 6, cambiando `russian` por `italian`, pero **todo en
español**: glosario `docs/GLOSARIO_TRADUCTOR_ES.md` (versión en español de `GLOSSARY_EN_RU.md`; el
`GLOSARIO_EN.md` sigue siendo interno) y reglas `docs/README_TRADUCTOR_IT.md`. Además:
- Entrega única: Prólogo + Cap. 1 completos (ver «Reglas comunes»).
- Fecha límite: **08/01/2027** para entrar en la v1.2; si no llega, sale en la v1.3, sin prisa.
- Tú/usted del español → *tu*/*Lei*; ¿ ¡ fuera (el revisor los marca).

1. I1 · Preparar: hecho el 14/12 (detalle en Progreso). **No ejecutar `tools/referencia_traduccion.py italian`**:
   rellenaría los huecos con el inglés. Para rehacer el zip: como el ruso (§6, R1), con
   `docs/README_TRADUCTOR_IT.md` → `README_TRADUCTOR.md` y `docs/GLOSARIO_TRADUCTOR_ES.md` → `GLOSARIO.md`.
   Si se vuelve a pasar Generate Translations → "italian", borrar otra vez los `03_cap2_*` y las 8 cadenas del Cap. 2.
2. I2 · Traducción completa: de una vez, fecha límite arriba.
3. I3 · Integrar: copiar sus archivos, Generate Translations → "italian" (recupera los `*_prueba` y
   «Empezar el Capítulo 2»), `tools/revisar_traduccion.py italian` + lint + build privada (Google Drive); quitar
   `build.classify("game/tl/italian/**", None)` de `options.rpy` para esa build. El selector ya admite los siete
   idiomas (U17): no hay que rehacerlo.
4. I4 · Publicar: builds, créditos («@RealistikLye») en `16_creditos.rpy` y `CREDITOS.md`, devlog; quitar
   `"italian"` de `IDIOMAS_EN_PRUEBA`.

## 10. Traducción al portugués de Brasil

Contexto (27/12/2026): va en la **v1.3**, oculto hasta entonces. Se traduce **desde el español**,
mirando el inglés para no perder quién habla ni el género: el español omite el sujeto, y eso fue lo
que falló en el ruso (ver «Reglas comunes»). Las fuentes del juego ya tienen todas las letras.

1. **PT1 · Preparar:** `tl/portuguese` (Generate Translations), glosario, bandera, revisor y prólogo.
   Igual que los demás idiomas a medias: fila en `IDIOMAS`, en `IDIOMAS_EN_PRUEBA` y excluido de la
   build en `options.rpy`. Del CLI, borrar los archivos y cadenas del Cap. 2, como en el francés.
2. **PT2 · Resto del Cap. 1.**
3. **PT3 · Cap. 2**, desde el español ya congelado.
4. **PT4 · Revisión de una persona nativa.** Adrian la pide en una publicación en enero.
5. **PT5 · Publicar**, solo con PT4 hecha. Si no llega a la v1.3, va a la v1.4.

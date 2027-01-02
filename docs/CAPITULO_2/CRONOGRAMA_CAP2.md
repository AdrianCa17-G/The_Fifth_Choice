# Capítulo 2 — cronograma de producción (v1.6)

**Sesión de planificación del 30/11/2026, ajustada el 01/12, rehecha el 05/12 y reordenada el
12/12/2026** (el inglés pasa a ir detrás de las revisiones narrativas); última versión, la v1.6, del
27/12/2026. Calendario semana por
semana para producir el Capítulo 2 y publicarlo como **v1.2**, en español e inglés a la vez.
Es la referencia de esta fase: cada chat o sesión nueva lo lee antes de empezar y, al terminar,
actualiza la tabla de **Seguimiento** (§10).

Fuentes: `docs/CAPITULO_2/CAP2_DEFINICION.md` (qué se hace), el análisis de la encuesta
(`claude/ANALISIS_ENCUESTA_CAP1.md`, en el Proyecto), `docs/CAPITULO_1/CAP1.md`, las guías
de `docs/`, `docs/MINIJUEGOS/` y `docs/PLAN_TRADUCCION_Y_ENCUESTA.md` (ritmos medidos en
la v1.1). Si este cronograma choca con CAP2_DEFINICION, manda la definición; si choca con
el código, manda el código.

**Estado a 02/01/2027 (semana 5).** Guion: la apertura, las cinco citas, los tres beats, la víspera y el cumpleaños 1
(G11) están escritos, pulidos e integrados con su música (C05, C06 y C07a); el cumpleaños 2 (G12) está escrito, pulido e integrado (C07b); el cumpleaños 3 y su chat (G13), en borrador e integrados (C07), a falta del pulido del dom 3. Arte: 25 sprites de calle (contorno repasado a mano por Adrian, 31/12), 5 CG del acuario y
5 de la cita de Yotsuba, 5 de la cita de Ichika, 5 de la cita de Miku, 5 de la cita de Nino (A09) y 5 de la de Itsuki (A10): **los 25 CG de citas, cerrados**; la sala de los Uesugi y los 4 CG de la víspera (A28); `cg_madre_foto` (A25), y Raiha `emocionada`, su chibi y los 4 iconos de Yotsuba (A13a), y las 11 fotos del minijuego de Nino (M05b). Música: las 7 pistas y el tema del menú, en el juego (AU01), y el pase de música y SFX de todo lo escrito hasta G12, con 14 efectos y un ambiente nuevos, escuchado y aprobado por Adrian (AU02, primera parte). Interfaz: calendario de hojas, menú principal y tarjeta del Cap. 2 (U05; los dos, desde el 27/12, al terminar la apertura), la tarjeta para quien viene de la v1.1, la barra «páginas del álbum», el chat y el «Continuará» en estilo álbum (U06), las tarjetas de Finales que crecen con el progreso (U07) y los puntos de control con «Continuar» (U11), el cuarto del protagonista de día (U12) los chibis del mapa del hub (U04c) los collages del beat de casa en la Galería (U08) y los de la víspera (U13, C06), la Galería del Cap. 2 con su sección desplegable (U14), el historial del chat con scroll (U09) y escribir el mensaje del sábado (U16), y las cinco cortinillas que faltaban (U15; Encuentro, 5 de mayo y Cinco deseos ya salen en el juego; la de fin, desde C07; la del final malo se engancha en C10). Minijuegos del cumpleaños: el de Yotsuba, terminado (M03), y el de Itsuki, terminado (M04, con fotos propias: A27); el de Miku, terminado (M07) y con el arte de su castella (A26); el de Nino, terminado (M05) y con su arte; el de Ichika, terminado (M06) y con sus iconos (A26). El vie 25, fuera del plan: selector de idioma con banderas (U17), ocultar la interfaz (U18), la Guía (U19) y T-UI casi completa. El dom 27, adelanto de TB-4: el inglés de interfaz de los minijuegos de Nino y Miku y de las cortinillas (lo que falta, en TB-4). **Punto de control 1 (dom 20) cumplido**, comprobado contra el repo:
las cinco citas están en los hubs y se juegan enteras con `jump cap2_citas_prueba`. Del menú faltan los cinco sprites de cuerpo completo (A23, obligatorios).
R04 y R05 ya están programados.

**Arte movido a días más holgados (30/12/2026, pedido por Adrian)**
1. **Los CG de los beats salen del jue 7:** Yotsuba y Miku (4), el **sáb 2**; Ichika (2) y el fondo del restaurante,
   el **dom 3**, después de RV2.
2. **A19 (el acuario)** pasa del sáb 9 al **jue 7**.
3. **A33 [NUEVO] · La lista final de CG del cumpleaños**, para que la sección «Capítulo 2» llegue a **27**. Hay 10
   fijos (4 de la apertura, 4 de la víspera y 2 del final malo) y **17 sitios para el cumpleaños**. Todos los del
   cumpleaños con nombre (A16, A20, A24, A30 y `cg_maruo_pregunta`) son candidatos y pueden caer; solo está
   hecho `cg_madre_foto`. Se eligen el **dom 3**, con G11, G12 y G13 pulidos: escenas con peso, de unas 11-13 líneas
   como mínimo y sin máximo fijo; nada de relleno. **Si sobran sitios, pueden ir a las interconexiones** (sin
   obligación; provisional hasta que estén escritas): se decide el **vie 8**. El
   **sáb 9** queda libre para la primera tanda; el resto se reparte al cerrar la lista. Con las secciones de las
   hermanas, el capítulo queda en **hasta 68 CG**.
4. **El final malo tiene 2 CG** (CAP2_DEFINICION §2): las dos variantes comparten `cg_final_malo_sala`, y la foto de
   las cinco con Raiha sale solo en la B, como golpe final.
5. **Sin día todavía**, como antes: A30, A31 (en las secciones de las hermanas), A32 y `cg_maruo_pregunta`.

**Qué cambió en la v1.6 (27/12/2026)**
Ninguna fecha de lanzamiento se mueve y todo lo previsto hasta el 3 de enero se queda en su día.
1. **Adelantos con el doble de uso** (§5 bis): segundas sesiones de Code, del 27 dic al 3 ene, con
   trabajo posterior al 3 de enero.
2. **Fandub (X03) sin fecha fija:** no antes del 13 de enero y solo con el lote del Cap. 1 entregado.
3. **Arte y tokens de PixAI** (§2), con su orden de gasto. A10 quedó 🟨 y se cerró el mismo dom 27.
4. **Portugués de Brasil** en la v1.3 (§11; PLAN_TRADUCCION §10).
5. **Maruo:** A17 se puede adelantar en ChatGPT y, si sale antes que A13b, fija su cara (§3).
6. **Dos propuestas sin aprobar** (§8 ter): sprites de Isanari (A29) y logros.
7. **Segunda sesión del 27:** si sobran tokens se adelanta A14b + A22 antes que A19; los 5 CG de
   recompensa pasan a la v1.3 (el mismo día se descartaron) y los ecos se deciden solo por el guion (§7 bis). Hecho el adelanto
   de TB-4: el inglés de interfaz de M05, M07 y U15. A14b + A22 pasan al jue 7 y A19 al sáb 9.

**Qué cambió en la v1.5 (21/12/2026)**
1. **Final malo del Cap. 2** con dos variantes (CAP2_DEFINICION §2). Sustituye al
   clima `tutor`. Tareas nuevas G17 y C10 (con día desde el 22/12, §10).
2. **Premio por los beats:** con 2 de 3, boost + CG 46; con 3 de 3, además la escena
   de la madre y `cg_madre_foto`. G13 crece ~1.000 palabras. Arte nuevo A24 y A25,
   con día desde el 22/12. **El capítulo pasa de 45 a 47 CG.**
3. **Finales: 9** (5 románticos, 3 malos —uno por capítulo— y el secreto). Las
   tarjetas de Extras se reorganizan en C10.
4. **Guiones del fandub del Cap. 2: todos juntos** (X03 se adelanta desde la S10). La fecha
   fija del miércoles 13 de enero queda sustituida en la v1.6.
5. **La v1.3 queda definida (§11):** del 15 al 20 de febrero, con corte para los
   colaboradores dos semanas antes, el avatar del MC (versión completa) y el japonés
   (Wayk). El Cap. 3 se define en paralelo.
6. **Puntos de control automáticos + botón «Continuar»** en el menú principal (U11),
   por la petición de un jugador. Sin pregunta en pantalla: guarda solo y avisa en
   una esquina.
7. Nada de esto mueve la v1.2 (22 de enero). Las tareas nuevas tienen
   día desde el 22/12 (§5 y §10). **El jueves 24 deja de ser descanso** (decisión de Adrian, 22/12).

**Qué cambió en la v1.4 (12/12/2026)**
1. **El inglés ya no va detrás de las integraciones, sino detrás de las revisiones narrativas.** Las revisiones cambian, añaden y quitan líneas; traducir antes dejaba huérfana cada línea tocada. Las cinco tandas antiguas (T01–T05) quedan **anuladas** y se sustituyen por tres bloques (§3 bis). T01, que tocaba el viernes 11, no se hizo: correcto.
2. **RV6 (MC y secundarios) se adelanta al viernes 8 de enero**, al principio del bloque B en vez de al final. Es la única revisión que reparte cambios por todo el capítulo (los pensamientos del MC están en cada escena); poniéndola primera, ninguna tanda de inglés queda expuesta. RV3, RV4 y RV5 corren al 9, 10 y 12.
3. **La beta sale el domingo 17 con el juego completo**, sin CG en placeholder, y corre hasta el martes 19.
4. **U06 y U07 se adelantan al domingo 20 de diciembre** (ocupan el hueco de Code que deja la tanda de inglés anulada), y C09 al viernes 8 de enero.

**Qué cambió en la v1.3 (05/12/2026)**
1. **Horario real:** jueves y viernes son días grandes (4 y 4,5 h). La semana pasa de ~16 h a ~20-24 h.
2. **Día de descanso: los lunes**, desde el 14 de diciembre. La semana del 7 al 13 se trabajó completa, con el feriado del lunes 7 como día de arte.
3. **El arte creció de 36 a 45 CG** (los 5 individuales del acuario, `cg_raiha_tanque`, `cg_yotsuba_raiha`, la víspera y el reencuentro de Maruo e Isanari). El jueves como tercer día de arte es lo que paga esos 9 CG.
4. **Los tres recortes dejan de estar planificados** y pasan a ser palanca de emergencia (§7).
5. **Las seis revisiones narrativas tienen día propio** (§3).
6. **Beta cerrada** (P06) y **pase de lectura del inglés** (T07).
7. **Más ecos en lista de espera**, que se deciden en el PC2; los CG de recompensa van a la v1.3 (§7 bis; **descartados el 27/12**).

---

## 1. Fechas clave

| Fecha | Hito |
|---|---|
| Mar 1 dic | Empezó el Capítulo 2 (con la apertura) |
| **Dom 20 dic** | Punto de control 1: guion hasta el beat de Ichika; **los 25 sprites de calle**; los 5 CG del acuario; 15 CG de citas |
| Jue 24 dic – Dom 3 ene | Vacaciones (familia el 25, 31 y 1; el 24 se trabaja): se escriben la víspera y el cumpleaños entero |
| **Dom 3 ene** | Punto de control 2: todo el guion menos las interconexiones; RV1 y RV2; **decisión de los ecos (§7 bis)** |
| **Jue 7 ene** | Guion completo (borrador corregido y pulido) |
| **Vie 8 ene** | Corte para colaboradores + **RV6**, la revisión que toca todo el capítulo |
| Mié 30 dic – Mar 12 ene | Las seis revisiones narrativas, un día cada una (§3) |
| **Sáb 9 ene** | Empieza el inglés del diálogo (§3 bis) |
| **Mié 13 ene** | **Español congelado** (PC3) |
| **Vie 15 ene** | **Inglés completo** |
| **Dom 17 ene** | **Juego completo** (hasta 68 CG) → build de beta → **beta del 17 al 19** |
| Mar 19 – Mié 20 ene | Correcciones de la beta |
| **Vie 22 ene** | **Lanzamiento de la v1.2** |
| Lun 25 – Dom 31 ene | Exámenes finales: sin trabajo del juego |
| Vie 5 feb | Colchón: fecha de lanzamiento si se activa el plan B (§7) |
| ≈ 1–6 feb | Corte para los colaboradores de la v1.3 (§11) |
| 15–20 feb | **Lanzamiento de la v1.3** (§11). Si se activa el plan B, se corre |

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

- **Excepciones al descanso del lunes:** el lunes 7 (feriado) y el **lunes 28** (vacaciones, sin clases).
- **Días de vacaciones** (26-30 dic, 2-3 ene): 4 h, como un fin de semana. **Familia:** 24, 25 y 31 de diciembre y 1 de enero.
- **Días de arte por semana: 3** (jueves, sábado y domingo). Es el cambio que sostiene todo lo demás.
- **Una sesión de Code por día.** Es el cupo real del calendario: cada tarea de Code ocupa un día, y por eso mover una obliga a mover otra. Excepción: los adelantos de la §5 bis.

| Semana | Fechas | Universidad | Horas |
|---|---|---|---|
| S1 | mar 1 – dom 6 dic | Semana 1, suave | ~16 ✅ |
| S2 | lun 7 – dom 13 dic | Semana 2 + feriado el lunes | ~24 (semana completa, sin descanso) |
| S3 | 14 – 20 dic | Semana 3 | ~20 |
| S4 | 21 – 27 dic | Semana 4: **exámenes** (21-23) + Navidad | ~14 + el jue 24 |
| S5 | 28 dic – 3 ene | **Vacaciones** (no cuenta en la universidad) | ~20 |
| S6 | 4 – 10 ene | Semana 5, más carga | ~20 |
| S7 | 11 – 17 ene | Semana 6 | ~20 |
| S8 | 18 – 24 ene | Semana 7 | ~12 (beta, pruebas y lanzamiento) |
| S9 | 25 – 31 ene | Semana 8: **exámenes finales** | 0 |
| S10 | 1 – 7 feb | Fin del ciclo | Colchón (plan B) |

**Lo que cuesta el capítulo:** unas **130-150 h** de Adrian.
- Guion (corregir los borradores y revisar el pulido): ~30 h.
- Arte (**hasta 68 CG**, 25 sprites, 25 chibis + el de Raiha, 9 fondos, Maruo, 14 iconos de minijuego (hechos), 5 fotos del mapa del hub): ~57-62 h. Es el bloque más grande. (Las horas son de cuando eran 63: con A33, unas 5 más.)
- Interfaz, minijuegos, código, inglés, beta, pruebas y publicación: ~50-60 h, casi todo supervisando sesiones de Claude Code.

**Sigue dependiendo de tres condiciones:**
1. **El inglés va detrás de las revisiones** (§3 bis), en tres bloques, y ninguna línea de diálogo se traduce antes de la revisión de su personaje.
2. **Claude Code trabaja mientras Adrian hace otra cosa:** interfaz, minijuegos, integración y traducción corren durante el arte o mientras se corrige un borrador.
3. **Los puntos de control mandan.** Si uno falla, se tira de la palanca que toque (§7) el mismo día, no la semana siguiente.

**Dónde está lo justo.** Dos sitios:
- **El arte:** 21 tandas (con A21, las fotos del mapa del hub, y A23, el menú) para 18 días de arte (con el jue 24) entre el 6 de diciembre y el 17 de enero. Las tardes de los viernes son el desahogo.
- **El inglés del 9 al 15 de enero:** seis sesiones de Code seguidas, sin un día de respiro. El ritmo medido en la v1.1 (Prólogo + Cap. 1, ~37.000 palabras y 6.589 entradas, del 24 al 27 de noviembre) es de unas 9-10.000 palabras por sesión; las ~50.000 del Cap. 2 son 5-6. Cuadra, pero si una sesión se cae hay que tirar de palanca el mismo día. La víspera salió ~5.600 palabras más larga: su cuerpo se traduce en TA-2 y sus collages en TB-2 (24/12).

**Por qué el guion no se adelanta.** Lo limita el bucle de corrección (una sección cada día y
medio), no las horas. Las horas extra del jueves y el viernes van al arte, que sí escala con
los días.

### Arte: tokens de PixAI (30/12/2026)

- Entran **30.000 al día, a las 19:00**. Un CG que sale a la primera cuesta **12.600** (7.800 la
  tanda + 4.800 las manos); con 1,5 tandas de media (como Miku y Nino), unos **16.500**. Una tanda
  de sprites, **3.200**. En Haruka v2 (Raiha), una tanda de CG, **3.600**.
- **Saldo (30/12, noche):** **183.500** entre las tres cuentas (44.500 + 108.000 + 31.000), con lo de las 19:00 ya
  reclamado y los iconos de Ichika (A26) ya pagados. No se pasan de una cuenta a otra. Son 47.100 más de lo
  previsto para esa noche (136.400), aun con los iconos pagados (unos 32.000): casi 50.000 son de unos quiz; el
  resto, unos 29.000, sin identificar (las otras dos cuentas subieron 20.000 cada una, no 10.000).
- **Falta** (sin A28; se le descuenta lo que tenía previsto, 58.200–77.700: 4 CG y un fondo):
  - Lo imprescindible: 259.800–333.300. Se alcanza entre el **2 y el 4 de enero**.
  - Todo el arte de la lista de 52 CG: 379.800–453.300, entre el **6 y el 8**.
  - Con los 11 CG añadidos el 28/12 (6 de la sección y los 5 individuales; 138.600–181.500): 518.400–634.800,
    entre el **11 y el 15**, con el juego completo previsto para el 17. No incluye las 5 fotos del álbum (A32). En
    horas, unas 11 más (a ~1 h por CG). En el PC2, elegir cuáles entran.
  - Con 5 más, hasta llenar los 27 de la sección (A33; 63.000–82.500): 581.400–717.300, entre el **13 y el 17**. Es lo más justo del plan.
  - Supone reclamar a diario desde el 31 y que los tokens no caducan.
- **Orden de gasto:** A14a, A14b + A22, A19, A33, A32, A13b, A24, A16, A30, A15b, A20, A23 (los cinco
  sprites) y A31. Al final: chibis (A11, A12) y el fondo con cerezos.
- Antes de A19 (jue 7) hay que decidir la ropa del protagonista en `cg_foto_acuario`. La apertura se pule después
  (lun 11): el pulido cuenta con lo que se ve en esos CG.
- Donde el texto lo permita, **las manos quedan fuera de cuadro**.

---

## 3. Cómo trabajamos

### Leyenda de herramientas
- **Chat** = Claude en claude.ai, dentro del Proyecto (lee las instrucciones, CAP2_DEFINICION y este cronograma).
- **Code** = Claude Code local sobre la carpeta del juego (edita los `.rpy`, genera PNG, hace commits).
- **Manual** = lo hace Adrian (PixAI, ChatGPT para Maruo, launcher de Ren'Py, itch.io).
- **Esfuerzo:** bajo / medio / alto. En Claude Code se fija con `/effort`; en el chat, el razonamiento extendido equivale a «alto».

**Por qué estos modelos**
- **Opus 5.5 · alto:** guion (voz de cada hermana, ramas que no se delatan, ecos), interfaz, minijuegos y todo lo que se propaga a todo el juego.
- **Sonnet 5.5 · alto:** traducción en volumen (skill `traducir-tl`) e integración de escenas que siguen una plantilla ya hecha.
- **Sonnet 5.5 · medio:** redes, búsqueda de música, correcciones puntuales, documentación.

### Flujo de cada sección de guion
1. **Chat nuevo (Opus 5.5 · alto):** Claude escribe la sección completa en `.rpy` (con `decision_peso`, `sumar_punto`, ecos y `show` con posición) a partir de CAP2_DEFINICION y de las secciones ya pulidas.
2. **Adrian corrige** directamente sobre el texto: voz, chistes, lo que no le suena.
3. **Mismo chat (normalmente al día siguiente):** Claude pule. Comprueba que ninguna línea pase de ~100 caracteres, que las líneas importantes funcionen sin el nombre del MC (doblaje), que la cálida no siempre ocupe la misma posición del menú y que los assets nuevos estén marcados con `[NUEVO]`.
4. **Code:** integra la sección en su `.rpy`, hace el lint y el commit.
5. Los assets `[NUEVO]` de la sección pasan a la lista de arte del jueves o del fin de semana siguiente.

**Lecciones de G09**
- Antes de proponer una escena, listar los recursos que ya usaron las demás (objetos, giros, tipo de Grieta) para no repetirlos.
- Las opciones funcionan mejor como gestos que como posturas: «decir la verdad», «mentir» y «rehacerlo» se delataban.
- La posición de la cálida se decide mirando todos los menús juntos: iba 3.ª-2.ª-1.ª y se notaba la escalera.
- La motivación de un personaje se dice clara. Si al leerla hay que interpretarla, se reescribe.
- Las líneas con `miku_c2` nunca llevan «...» escrito.
- Antes de poner «ayer» o «anoche», comprobar el horario de Golden Week del beat de Ichika.
- Los jugadores echan de menos la música en los silencios: en escenas nuevas, cambiar de pista en vez de cortarla.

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

**Reglas:**
- **Una revisión por día.** Ninguna comparte día con un paso de guion (ni borrador ni pulido). Sí puede convivir con un día de arte, porque el arte son esperas de PixAI.
- No se reabren las decisiones de CAP2_DEFINICION: la revisión pule, no rediseña.
- **Cada revisión se aplica el mismo día** y Code vuelve a integrar. Al terminar, Code corre `revisar_traduccion.py english` para dejar la lista de huérfanas medida, no supuesta.

**Tres bloques, por dependencia:**
- **Bloque A, antes de las interconexiones:** Yotsuba e Ichika. G14 y G15 llevan sus celos, así que lo que salga de sus revisiones tiene que entrar antes de escribirlas.
- **Bloque B, en cuanto hay guion completo: RV6 primero.** Es la única revisión que reparte cambios por todo el capítulo. Yendo primera, cada tanda de inglés posterior sale limpia (§3 bis). El precio es que el MC se revisa con Miku, Nino e Itsuki aún sin pulir; es barato, porque su voz no depende del pulido de ellas.
- **Bloque C:** Miku, Nino e Itsuki, que leen las interconexiones (los celos de la 6 son de Miku). En cuanto cada una queda aplicada, su material se puede traducir.

| ID | Personaje | Día | Material que lee |
|---|---|---|---|
| RV1 | Yotsuba | **Mié 30 dic** | Apertura, cita, beat, víspera, cumpleaños 1 y 2 |
| RV2 | Ichika | **Dom 3 ene** | Cita, beat, cumpleaños 1 a 3 |
| **RV6** | **MC y secundarios** | **Vie 8 ene** | Pensamientos y opciones del MC en todo el capítulo; Raiha, Isanari y Maruo en la apertura, la víspera y el cumpleaños |
| RV3 | Miku | **Sáb 9 ene** | Cita, beat, cumpleaños, interconexiones (celos de la 6) |
| RV4 | Nino | **Dom 10 ene** | Cita, beat de Miku (su línea), cumpleaños, interconexiones |
| RV5 | Itsuki | **Mar 12 ene** | Cita, cumpleaños, interconexiones |

**Qué revisa cada una** (Chat nuevo, Opus 5.5 · alto, ~1 h de Adrian):
- Cómo responde ese personaje a la pregunta del capítulo en cada rama (cálida, tibia, fría y no visitada).
- Voz: la actitud base común y las marcas según la rama del Cap. 1, y que no haya frases con aire de IA.
- La escalera del romance: en la cálida, un gesto físico de ella y lo que él sabe en un pensamiento; en la tibia, como mucho un «casi»; nada en la fría.
- Que las opciones no se delaten y que la fría no suene cruel.
- Los ecos que cobra y siembra, y los celos dentro de sus límites (§7 de CAP2_DEFINICION).
- Los sprites: qué expresión de calle va en cada línea y si alguna escena pide una que no existe.
- Sale una lista de cambios línea por línea.
- **Para la v1.3 (§11, 21/12/2026), dos listas cortas aparte, sin cambiar el texto:** momentos donde falta un efecto de sonido
  (o hay uno que no encaja) y líneas clave candidatas al sonido de «línea clave». Solo se apuntan; no se integran en la v1.2.
- **La longitud de su cita (regla de Adrian, 19/12/2026):** unas 2.500 palabras. Solo se amplía la de
  Miku (RV3) y, quizá, la de Nino (RV4), antes de su inglés; luego se vuelve a medir (CAP2_DEFINICION §10).

---

### Las caras de los adultos (24/12/2026)

Una sola cara aprobada por adulto, usada en todo:

- **Madre:** la de `cg_madre_foto` (A25).
- **Isanari:** la de su sprite actual.
- **Maruo:** la de sus sprites (A13b), salvo que `cg_maruo_reunion` (A17) salga antes: entonces la
  fija ese CG y los sprites la copian.

A17 se adelanta en ChatGPT el mar 5 de enero, con límite el mié 13, antes de A13b (27/12/2026); si
no sale, se queda el dom 17. Siguen siendo 2
sprites; si hace falta un tercero, se decide al terminar G13.

Una edición por cara, siempre desde el original y pegada con máscara. Vale para A13, A17, A20 y A25.

## 3 bis. Traducción al inglés: el orden manda

**El problema.** En Ren'Py cada bloque de traducción cuelga de la línea en español. Si la línea
cambia, su inglés queda huérfano y hay que rehacerlo. Las revisiones narrativas cambian, añaden
y quitan líneas, así que **traducir una sección antes de revisar a sus personajes es traducirla
dos veces**. Por eso T01 (viernes 11 de diciembre) no se hizo y las cinco tandas antiguas quedan
anuladas.

**La regla:** ninguna línea de diálogo se traduce antes de que estén aplicadas las revisiones de
los personajes que hablan en ella. En diciembre no se traduce ni una línea de diálogo.

**Los tres bloques**

| ID | Cuándo | Qué | Por qué es seguro |
|---|---|---|---|
| **T-UI** 🟨 | **Adelantada al vie 25 dic** (resto en TB-4) | Interfaz del álbum, los minijuegos ya construidos y los créditos. **Sin diálogo** | Ninguna revisión narrativa toca estos textos. Saca de la última semana la parte más pesada del antiguo T06. M05, M07 y U15, hechos el 27/12; queda para TB-4: M06 y las tres líneas de fallo de Itsuki |
| **TA-1** | **Sáb 9 ene** | Apertura + cita y beat de **Yotsuba** (~8.000) | RV1 (30 dic) y RV6 (8 ene) aplicadas |
| **TA-2** | **Dom 10 ene** | Cita y beat de **Ichika** + víspera, Mov. 1-5 (~9.400) | RV1 (30 dic), RV2 (3 ene) y RV6 aplicadas |
| **TB-1** | **Mar 12 ene** | Citas de **Miku** y **Nino** + beat de Miku (~8.000) | RV3 (9 ene) y RV4 (10 ene) aplicadas |
| **TB-2** | **Mié 13 ene** | Cita de **Itsuki** + collages de la víspera + cumpleaños 1 (~9.700) | RV5 aplicada el 12; el español queda congelado ese mismo día (G16) |
| **TB-3** | **Jue 14 ene** | Cumpleaños 2 y 3 + chat (~19.400) | Después del congelado |
| **TB-4** | **Vie 15 ene** | Interconexiones (~7.000) + final malo (~1.800) + **huérfanas que queden** + interfaz y minijuegos nuevos + `revisar_traduccion.py english` → **inglés completo** | Después del congelado |

**Qué puede quedar huérfano.** Solo lo que una revisión toque **después** de su tanda. Con RV6
el día 8 y cada hermana traducida detrás de la suya, lo único que queda expuesto son las líneas
de Yotsuba e Ichika que RV3, RV4 o RV5 muevan de rebote (una línea de otra hermana dentro de una
escena compartida). Eso se recoge en TB-4 y se mide con el revisor, no se adivina.

**Después del congelado (13 ene) no entra ningún cambio de español** que no pase por TB-4. Los
reportes de la beta que toquen texto se aplican el 19 y el 20, y su inglés con ellos.

---

## 4. Fases y camino crítico

| Fase | Semanas | Qué | Depende de |
|---|---|---|---|
| **F0 · Preparación** | S1 | Vestuario de calle, estructura del Cap. 2 en código, rollback, seguridad, correcciones a CAP2_DEFINICION | — |
| **F1 · Fundaciones** | S1–S7 | 25 sprites de calle, 25 chibis, interfaz «Álbum de primavera» | Vestuario |
| **F2 · Guion** | S1–S7 | Apertura → 5 citas → 3 beats → víspera → cumpleaños + chat → 6 interconexiones → revisiones | — |
| **F3 · Producción contra escena** | S1–S7 | **hasta 68 CG** y 8 fondos, integración en código, audio, minijuegos, ecos, celos, `clima_cap2`, barra con leyenda | Escena escrita |
| **F4 · Revisiones, congelación e inglés** | S5–S7 | Las seis revisiones → congelación → los tres bloques de inglés → pase de lectura | Revisión aplicada |
| **F5 · Beta y pruebas** | S7–S8 | Beta cerrada, rutas completas, partidas viejas, Maruo, `CAP2_DISPONIBLE` | F4 |
| **F6 · Lanzamiento** | S8 | Builds, itch.io, devlog, encuesta bilingüe | F5 |

**Orden de escritura:** citas de Yotsuba e Ichika primero (son las dos que la encuesta pide
cuidar); los beats después, porque leen la rama de cada cita; las interconexiones al final.

```
CAMINO CRÍTICO
GUION: apertura → citas → beats → víspera → cumpleaños → interc. → RV6 → RV de hermanas → CONGELACIÓN
                                                             └→ inglés de cada bloque detrás de su revisión → BETA → v1.2

RAMAS QUE ALIMENTAN LAS PRUEBAS
Vestuario → 5 CG del acuario (estreno de la ropa) → sprites de calle → mapa del hub (polaroids) → barra
                                                  └→ chibis (25) → minijuegos
Interfaz «Álbum»: base y washi → cortinillas → «Hora de decidir» y polaroids → marco de minijuegos → 5 minijuegos

FUERA DEL CAMINO CRÍTICO (no bloquean la v1.2)
Guiones del fandub del Cap. 2 (no antes del 13 ene) y paquetes de traducción del Cap. 2 → voces y traducciones en la v1.3 (§11)
```

---

## 5. Calendario semana por semana

Formato de cada fila: **ID · tarea · herramienta.** Los ID son los de la tabla de seguimiento
(§10). Los lunes sin marca son de descanso.

### S1 · mar 1 – dom 6 dic · arranque ✅

Hecho: P00, D01, C01, G01, A00, G02, C02, X01, V01, A01, A02, D02, R01, U01, A18a.
El sábado 5 se adelantó el borrador corregido de G03 y U01 (base del álbum), que era del domingo.

### S2 · lun 7 – dom 13 dic · semana completa, sin descanso (~24 h)

Hecho hasta el domingo 13: A18b, G03, U02, G02b, G04, C03a, C03b, G05, A03, U03, A04,
G06, M02, A05, A18c y C04: **los 25 sprites de calle están cerrados y las cinco citas, en
los hubs**. **T01 queda anulado** (§3 bis).

| Día | Tarea | Herramienta |
|---|---|---|
| Lun 7 (feriado) ✅ | A18b · CG del acuario de Nino e Itsuki (2). G03 · Pulido · *Code:* U02 · Cortinillas y sus sonidos | Manual + Chat + Code |
| Mar 8 ✅ | G04 · Cita de Miku «La guía»: borrador → corrección · *Code:* C03a · Hubs del Cap. 2 + citas de Yotsuba e Ichika | Chat + Code |
| Mié 9 ✅ | G04 · Pulido. G05 · Cita de Nino «La receta»: borrador → corrección · *Code:* C03b · Integrar la cita de Miku | Chat + Code |
| Jue 10 ✅ | A03 · Sprites de calle de Miku (5). G06 · Cita de Itsuki «La deuda»: borrador → corrección · *Code:* U03 · «Hora de decidir» + tarjetas polaroid + caja «DECISIÓN» | Manual + Chat + Code |
| Vie 11 ✅ | R02 · Devlog en reel (semanas 1 y 2) + presentación del Discord. G05 · Pulido · *Code:* **T01 anulado** → sin sesión de traducción | Chat |
| Sáb 12 ✅ | A04 · Sprites de calle de Nino (5). G06 · Pulido · *Code:* M02 · Marco de minijuegos «Álbum» + entrada y salida | Manual + Chat + Code |
| Dom 13 ✅ | A05 ✅ · Sprites de calle de Itsuki (5) → **los 25 sprites cerrados**. A18c ✅ · Retoque de `cg_miku_acuario` (rebeca a la cintura, jersey metido en la falda) · *Code:* C04 ✅ · Integrar las citas de Nino e Itsuki | Manual + Code |

### S3 · lun 14 – dom 20 dic (~20 h) · punto de control 1

| Día | Tarea | Herramienta |
|---|---|---|
| Mar 15 ✅ | G07 · Beat de Yotsuba «La cuenta atrás» (1.600): borrador → corrección · *Code:* M03a · Minijuego de Yotsuba (observación) | Chat + Code |
| Mié 16 ✅ | G07 · Pulido. G08 · Beat de Ichika «El horario de las cinco»: borrador → corrección · *Code:* U04a · Mapa del hub en corcho con polaroids | Chat + Code |
| **Jue 17** ✅ | A06 · CG de la cita de Yotsuba (4 + cálido) + fondo del parque. M01a · Diseño de los minijuegos de Yotsuba, Nino e Itsuki + regla de dificultad base (`MJ_<H>_CAP2.md`) · *Code:* M03b · Pulir el de Yotsuba | Manual + Chat + Code |
| **Vie 18** ✅ | R03 ✅ · Reel + devlog (las cinco con ropa de calle). R04 (25 dic) y R05 (1 ene) programados ✅. G08 ✅ · Pulido. AU01 · Elegir las 6 pistas con licencia (5 citas + cumpleaños), la 7.ª (acuario) y, aparte, el tema del menú del Cap. 2: **pasó al sáb 19** · *Code:* U04b · «Cita completada» (foto pegada con washi): **pasó al sáb 19, hecha** | Chat + Code |
| Sáb 19 | A07 ✅ · CG de la cita de Ichika (5) + fondo del salón de actos. A21 ✅ · Las 5 fotos del mapa del hub (PixAI, GUIA_ARTE §11) · *Code:* U04b ✅ · «Cita completada» (venía del vie 18). U05 ✅ · Calendario de hojas + menú principal del Cap. 2 con su logo, su tarjeta y su tema (AU01 ✅) | Manual + Code |
| Dom 20 ✅ | A08 ✅ · CG de la cita de Miku (5) + fondo del museo · *Code:* **U06 ✅ · Barra «páginas del álbum» (40 % `c2_sonriendo`, 60 % `c2_radiante`) y la leyenda; chat y «Continuará» en estilo álbum. U07 ✅ · Tarjetas de Finales por progreso** (adelantadas al hueco que deja T02) · **Punto de control 1 ✅** (§7) | Manual + Code |

### S4 · lun 21 – dom 27 dic · exámenes (21-23) + Navidad (~14 h + el jue 24)

Martes y miércoles, mínimos: el guion se hace solo si los exámenes lo permiten (si no, pasa al
sábado 26). Claude Code trabaja solo y Adrian revisa capturas.

| Día | Tarea | Herramienta |
|---|---|---|
| Mar 22 | G09 ✅ · Beat de Miku «El pastel»: borrador → corrección · *Code:* **C05 ✅ · Integrar los beats de Yotsuba e Ichika + música + créditos** (primero: C06 depende de ella). M04a ✅ · Minijuego de Itsuki (memoria), lógica | Chat + Code |
| Mié 23 | G09 · Pulido ✅. M01b ✅ · Diseño de los minijuegos de Ichika y Miku · **A27 ✅ · Fotos de los puestos para el minijuego de Itsuki** [NUEVO] · *Code:* M04b ✅ · Pulir el de Itsuki. **U12 ✅ · El cuarto del MC de día** [NUEVO]. **U04c ✅ · Chibis en el mapa** | Chat + Code |
| **Jue 24** (día de trabajo, decidido el 22/12) | Por orden; lo que no quepa vuelve a su día de antes (entre paréntesis). G10 · Víspera (7.422, con el texto de los collages): borrador ✅; pulido, lun 28. A25 ✅ · `cg_madre_foto`. A13a ✅ · Raiha `emocionada`, su chibi y los 4 iconos (jue 14) · *Code:* **U08 ✅ · Collages del beat de casa en la Galería** → **U13 ✅ · Collages de la víspera** → **cinta de lugar del Cap. 2 ✅** (C06) → **U09 ✅ · Historial del chat con scroll** + casos de prueba en Android real ✅ (dom 27) → **U16 · Escribir en el chat del sábado ✅** (no estaba en el plan) | Chat + Manual + Code |
| Vie 25 | **Familia (Navidad).** R04 · Post programado. *Fuera del plan:* **U17 ✅ · U18 ✅ · U19 ✅**, T-UI adelantada (🟨) y **M07a ✅** · Minijuego de Miku (adelantada del mar 5), con el arte de su castella (de A26) · **M07b ✅** · Pulido del de Miku (adelantada del mié 6) · **M05a ✅** · Minijuego de Nino (adelantada del sáb 26) · **M05b ✅** · Pulido, arte y fondos (adelantada del dom 27) | Chat + Code |
| Sáb 26 | A09 ✅ · CG de la cita de Nino (5) + fondo de la calle comercial · *Code:* libre de M05a (adelantada el vie 25) · al soltar la calle, mirar la intro de Nino | Manual + Code |
| Dom 27 | A10 ✅ · CG de la cita de Itsuki (5) + fondo de la calle de puestos → **los 25 CG de citas cerrados** · *Code:* libre de M05b (adelantada el vie 25). **U15 ✅ · Las cortinillas que faltan del Cap. 2** [NUEVO] | Manual + Code |

### S5 · lun 28 dic – dom 3 ene · vacaciones (~20 h) · punto de control 2

Días de 4 h: dos pasos de guion por día. El lunes 28 se trabaja (no hay clases).

| Día | Tarea | Herramienta |
|---|---|---|
| Lun 28 | G10 ✅ · Víspera: pulido. G11 ✅ · Cumpleaños 1: llegada (2 climas), mesa, álbum, pastel, regalos y los 18 (6.705) · *Code:* **C06 ✅ · Integrar el beat de Miku + la víspera**. **C07a ✅ · Integrar G11** | Chat + Code |
| Mar 29 | G11 · Pulido ✅. **G12 · Cumpleaños 2: el momento de cada hermana y el texto de los minijuegos**: escrito y corregido movimiento a movimiento (9.755 palabras); pulido el mié 30 ✅ (10.040) · *Code:* **U14 ✅ · La Galería del Cap. 2**. **M06a ✅** · Minijuego de Ichika (lógica) | Chat + Code |
| **Mié 30** | G12 · Pulido ✅. **RV1 · Revisión narrativa de Yotsuba (día propio)** ✅. **A28 · Arte de la víspera** ✅: `bg_sala` y los 4 CG (`regalos`, `invitacion`, `entrada`, `camara`) · *Code:* **C07b ✅ · Integrar G12** (adelantada al mar 29). **M06b ✅** · Pulir el de Ichika. **A26 ✅ · Iconos de Ichika** (adelantada del vie 8). **AU02 ✅ · Primera parte del pase de música y SFX** (adelantada del jue 14) | Chat + Manual + Code |
| Jue 31 – Vie 1 | **Familia (Año Nuevo).** R05 · Post programado | — |
| Sáb 2 | G13 · Cumpleaños 3: Maruo, Isanari, la pregunta (en un tramo `[NUEVO]` de 11 a 13 líneas) y la foto (2 climas) + chat (~2.600): borrador → corrección. **A14a · CG del beat de Yotsuba (2)** y **A14b · CG del beat de Miku (2)** (este, adelantado del jue 7) · *Code:* C07 · Cumpleaños 3 + chat | Chat + Manual + Code |
| **Dom 3** | G13 · Pulido. **RV2 · Revisión narrativa de Ichika** y, después, **A14b · CG de su beat (2) + A22 · Fondo del restaurante familiar** (adelantados del jue 7) · *Code:* libre de T-UI (adelantada el vie 25; lo que falta va a TB-4) · **Punto de control 2 + decisión de la §7 bis**. Por decidir en el PC2, junto con los demás CG del cumpleaños: `cg_regalos_abiertos` (G11) y `cg_maruo_pregunta` (G13; si entra, su día se elige en el PC2, no el dom 17). Si no caben, v1.3. **A33 · Con G13 ya pulido, se repasa todo el cumpleaños y se cierra la lista final de sus CG** (17 sitios, hasta los 27), y se fijan los días de todos, de A31 y de A32. **En el PC2 se decide A29** (sprites de Isanari, §8 ter) | Chat + Manual + Code |

### S6 · lun 4 – dom 10 ene · semana 5 (~20 h) · guion completo y arranque del inglés

| Día | Tarea | Herramienta |
|---|---|---|
| Lun 4 (descanso) | **G17 · Final malo del Cap. 2 (~1.800):** borrador → corrección; el pulido, mar 5. Ocupa el lunes de descanso (confirmado por Adrian el 22/12) | Chat |
| Mar 5 | G14 · Interconexiones 1–3 (celos de Yotsuba en la 2): borrador → corrección · *Code:* libre de M07a (adelantada el vie 25); U20 · Chat individual y pulido de U21. **A17 · `cg_maruo_reunion`: adelanto en ChatGPT** (límite el mié 13, §3) | Chat + Manual + Code |
| Mié 6 | G14 · Pulido. G15 · Interconexiones 4–6 (celos de Ichika y Miku): borrador → corrección · *Code:* libre de M07b (adelantada el vie 25) y de U14 (hecha el mar 29/12); solo ajustar sus filas si el PC2 cambia la lista de CG | Chat + Code |
| **Jue 7** | G15 · Pulido → **guion completo**. A19 · `cg_raiha_tanque`, `cg_yotsuba_raiha`, `cg_foto_acuario` y `cg_tren_acuario` + fondo del acuario (adelantada del sáb 9) · *Code:* C08 · Interconexiones + celos + eco de la fría | Chat + Manual + Code |
| **Vie 8** | R06 · Reel + devlog (lugares nuevos + minijuego). **A26 ✅** (hecha el mié 30/12). **Corte para colaboradores.** **RV6 · Revisión narrativa del MC y los secundarios** (la que toca todo el capítulo). A33: si sobran sitios de CG, ver si alguna interconexión pide uno (opcional) · *Code:* **C09 · Continuidad: `CAP2_DISPONIBLE`, `cap2_desde_menu`, partidas de la v1.1 (old-game), `cap3_inicio` provisional**. **C10 · Final malo + premios de los beats** (antes de C09) | Chat + Code |
| **Sáb 9** | **A33 · Primera tanda de CG del cumpleaños (5)** [NUEVO], de la lista cerrada el dom 3. `cg_final_malo_sala`. **RV3 · Revisión narrativa de Miku** · *Code:* **TA-1 · Inglés: apertura + cita y beat de Yotsuba** | Manual + Chat + Code |
| **Dom 10** | A11 · Chibis de Yotsuba, Itsuki y Nino (15). **RV4 · Revisión narrativa de Nino** · *Code:* **TA-2 · Inglés: cita y beat de Ichika + víspera (Mov. 1-5)** | Manual + Chat + Code |

### S7 · lun 11 – dom 17 ene · semana 6 (~20 h) · congelación, inglés y beta

| Día | Tarea | Herramienta |
|---|---|---|
| Lun 11 (descanso) | **G01 · Apertura: pulido final** (decidido por Adrian el 30/12). Ocupa el lunes de descanso. Las líneas que cambien después de TA-1 (sáb 9) se recogen en TB-4 | Chat |
| **Mar 12** | **RV5 · Revisión narrativa de Itsuki** (última) · *Code:* **TB-1 · Inglés: citas de Miku y Nino + beat de Miku**. **A24 · CG 46** | Chat + Manual + Code |
| **Mié 13** | **G16 · Cierre: aplicar los cambios de las seis revisiones, medir las palabras (orientativo: 60.000) y líneas ≤ 100 caracteres → ESPAÑOL CONGELADO (PC3)**. Límite del adelanto de A17 (si no sale, dom 17) · *Code:* **TB-2 · Inglés: cita de Itsuki + collages de la víspera + cumpleaños 1** | Chat + Code |
| **Jue 14** | A12 · Chibis de Ichika y Miku (10). A13 · Maruo, 2 sprites (PixAI + una edición de cara en ChatGPT); Raiha y los iconos, adelantados al jue 24 · *Code:* **TB-3 · Inglés: cumpleaños 2 y 3 + chat**. **AU02 · Segunda parte del pase de música y SFX:** conexiones, G13 y su chat, y el final malo (primero la tabla; nada cambia sin aprobarla; la primera parte, hecha el 30/12) | Manual + Code |
| **Vie 15** | R07 · **Anuncio de la fecha + tráiler corto**. Por la tarde, A23 · Sprites del menú del Cap. 2 (5), **de cuerpo completo, obligatorios** + fondo con cerezos [NUEVO] · *Code:* **TB-4 · Inglés: interconexiones + final malo + huérfanas + interfaz y minijuegos nuevos + revisor → INGLÉS COMPLETO** | Chat + Code |
| **Sáb 16** | A16 · CG del cumpleaños: la mesa + la foto ×3 (misma semilla). A15b · Departamento decorado. **T07 · Pase de lectura del inglés** (no solo el revisor: es la fuente del ruso y del turco) · *Code:* P01 · Checklist de rutas en ES y EN + pruebas automáticas (lint, revisor, saltos de depuración por clima) + integrar A23 en el menú y **U10 · fotos de perfil del chat con los chibis del Cap. 2** [NUEVO] + casos de prueba en Android real | Manual + Chat + Code |
| **Dom 17** | A20 · CG del reencuentro de Maruo e Isanari + `cg_tres_foto` [NUEVO] (la última). A17 · `cg_maruo_reunion` rehecho (si no se adelantó, §3) → **juego completo, hasta 68 CG** · *Code:* **P06 · Build privado de beta + guía de prueba → empieza la beta (17 al 19)** | Manual + Code |

### S8 · lun 18 – dom 24 ene · semana 7 (~12 h) · pruebas y lanzamiento

| Día | Tarea | Herramienta |
|---|---|---|
| Lun 18 | Descanso. La beta corre | — |
| Mar 19 | **Último día de la beta.** P02a · Aplicar reportes; Adrian juega la checklist · *Code:* correcciones + X02 · Integrar lo que haya llegado de ruso, turco y voces del Cap. 1 | Manual + Code |
| Mié 20 | P02b · Cerrar correcciones (y su inglés). D03 · CHANGELOG v1.2, GUIA_UI y MARCO_COMUN con el estilo del Cap. 2, CAP2_DEFINICION al día. P05 · Encuesta del Cap. 2 en ES y EN | Code + Chat |
| Jue 21 | P03 · Builds («Force Recompile» + «Update old-game») para Windows, Linux, Mac y Android, y prueba en un Android real | Manual |
| **Vie 22** | **P04 · Lanzamiento v1.2:** archivos en itch.io, página, devlog bilingüe. R08 · Reel de lanzamiento | Manual + Chat |
| Sáb 23 – Dom 24 | Solo un hotfix si algo se rompe. Dejar programado R09 (29 ene) | — |

### S9 · 25 – 31 ene · exámenes finales

**Sin trabajo del juego.** Solo sale el post programado del viernes 29 (agradecimiento y
primeras cifras).

### S10 · 1 – 7 feb · colchón y después del lanzamiento

- Si se activó el plan B (§7): las pruebas y el lanzamiento pasan a esta semana, con el lanzamiento el **viernes 5 de febrero**.
- Si no: X04 · paquetes de traducción del Cap. 2 (desde el inglés de la v1.2; el
  italiano, desde el español), lectura de la encuesta bilingüe, arranque de la v1.3
  (§11) y definición del Cap. 3 en paralelo.
- Al definir el Cap. 3 **se deciden los logros** (§8 ter).

---

## 5 bis. Adelantos con el doble de uso (27 dic – 3 ene)

Son **segundas sesiones de Code**, con trabajo posterior al 3 de enero. La tarea de cada día de la
§5 no cambia.

| Día | Adelanto | Era del |
|---|---|---|
| Dom 27 | ✅ TB-4, solo el inglés de interfaz de M05, M07 y U15 | vie 15 |
| Lun 28 | U14, la Galería del Cap. 2: ✅ hecha el mar 29/12, con los CG del cumpleaños como provisionales hasta el PC2 | mié 6 |
| Mar 29 | De C10, solo las tarjetas de Finales. De C09, solo el punto (4): la partida de la v1.1 que falló | vie 8 |
| Mié 30 | AU02, primera parte: ✅ música y SFX de todo lo escrito hasta G12, aprobados de oído. El resto sigue detrás de G16 | jue 14 |
| Sáb 2 | P01, solo las pruebas automáticas de rutas de lo que ya existe | sáb 16 |
| Dom 3, antes de las 19:00 | PT1, preparar el portugués (PLAN_TRADUCCION §10) | nuevo |

**Reglas:**
- La tarea del día va primero.
- Si no hay cuota, el adelanto vuelve a su fecha y nada más se mueve.
- El 31 y el 1 no hay sesiones.
- No se adelantan G14, G15, G17, las revisiones narrativas (RV) ni el inglés del diálogo.

---

## 6. Redes: un reel y un devlog cada viernes

**Reglas para no hacer spoilers:**
- Nunca mostrar: el CG cálido (el 5.º) de ninguna cita, el cumpleaños ni la foto, el texto de las opciones de una decisión ni la barra.
- Sí se puede mostrar: sprites de calle, los CG del acuario, interfaz, fondos, CG de Llegada y mecánicas de los minijuegos sin contexto.
- Duración de los reels: 45–55 s (el del 11 de diciembre, que junta las semanas 1 y 2, dura unos 35 s).

| Viernes | Hito | Material |
|---|---|---|
| 4 dic ✅ | Empieza el Capítulo 2 | Carrusel: la sakura y la estación + la pregunta del capítulo como lema |
| 11 dic ✅ | Ropa de calle + citas + **Discord** | Primer devlog en reel, con los avances de las semanas 1 y 2 |
| 18 dic ✅ | Las cinco con ropa de calle + el álbum | Las cinco en fila, primeros planos, «Hora de decidir» del álbum y la Llegada de Yotsuba (`redes/R03_2026-12-18.md`) |
| 25 dic | Navidad (programado) | Felicitación con las cinco en ropa de calle |
| 1 ene | Año Nuevo (programado) | «El Capítulo 2 llega en enero» |
| 8 ene | Nuevos lugares + minijuego | El mapa de corcho con las polaroids y 10 s de un minijuego, sin contexto. **R06 va en español y en inglés.** Pendiente: aprobar el guion, dos voces y ~10 s del minijuego de Yotsuba grabados en cada idioma (su inglés ya está: se puede grabar ya) |
| 15 ene | **Fecha de lanzamiento** | Tráiler corto con CG de Llegada y la interfaz |
| 22 ene | **Lanzamiento v1.2** | Reel de lanzamiento + devlog bilingüe |
| 29 ene | Exámenes (programado el 23-24) | Agradecimiento y primeras cifras |

Texto en pantalla en español con subtítulos en inglés. 
**Cuentas en inglés (decidido el 22/12).** TikTok e Instagram en inglés, aparte y como
prueba; textos, calendario y publicación en [`redes/REDES_INGLES.md`](redes/REDES_INGLES.md).
Cinco vídeos ya montados (28 y 30 dic; 1, 3 y 5 ene). Desde el viernes 8 de enero (R06,
Avance 3), el mismo devlog sale en español y en inglés, uno en cada cuenta. Después del 22 de
enero se revisa si se sigue, por clics y descargas más que por vistas.

**Cómo se hacen ahora los reels:** Adrian aprueba el guion y genera la voz; Claude, en el chat
del Proyecto, monta el vídeo vertical 1080×1920 con el arte y el audio del repo. Ya no hace
falta un showcase, salvo para enseñar jugabilidad real, que se graba aparte. Siguen las reglas
de spoilers de arriba.

**Lo aprendido (datos del 22/12):**
- «Mi novela visual»: 87.879 vistas en Instagram, 96,9 % de no seguidores, 6,1 compartidos por
  cada 100 vistas y 739 seguidores. Las rutas de Itsuki y Miku: 3,3 y 3,1 compartidos por cada
  100 vistas.
- Funciona mejor explicar qué es el juego que presentar a una sola hermana.
- En TikTok, en el vídeo de la v1.1, la mayoría se fue en el segundo 2: el gancho va en la
  primera frase y en grande en pantalla.
- Los vídeos en inglés duran entre 23 y 38 s. La regla de 45–55 s de los reels queda por
  revisar.
- Cierre con pregunta y voto: 🎬 Ichika, 🦋 Nino, 🎧 Miku, 🍀 Yotsuba, ⭐ Itsuki.

---

## 7. Puntos de control y palancas

| Punto de control | Qué debe estar hecho | Si no se cumple |
|---|---|---|
| **PC1 · Dom 20 dic** | G01–G08; **A01–A05 (25 sprites)**; A18 (5 CG del acuario); A06–A08 (15 CG de citas); U01–U06; M02, M03; V01 | Palanca 1 |
| **PC2 · Dom 3 ene** | G09–G13; RV1, RV2; C06, C07; M04–M06; A09, A10, A14a, A14b, A22; AU01 | Palancas 1 y 2; si faltan más de 2 tareas, plan B. **Aquí se decide la §7 bis** Inglés del cumpleaños: TB-3 ya no cabe en una sesión. Ending del Cap. 2 (U23): aprobado el 2/1; falta decidir el día. Quita también la tarjeta «Fin del capítulo» repetida: el álbum se cierra una sola vez. |
| **PC3 · Mié 13 ene** | Español congelado (G16) y RV1–RV6 aplicadas | Plan B |
| **PC4 · Vie 15 ene** | **Inglés completo** (TB-4 cerrado y revisor sin avisos) | Palanca 5 y, si falta más de una tanda, plan B |

**Las palancas, en este orden.** Los tres recortes de la v1.2 del cronograma ya **no están
planificados**: el capítulo se produce completo y esto solo se toca si un punto de control falla.

**Antes que cualquier palanca cae lo prescindible:** el fondo con
cerezos de A23 (sin él, queda el parque). **Los cinco sprites de A23 no se caen:** el menú no se publica
con los `c2_` cortados; si el viernes 15 no salen, se mueven de día, siempre antes del lanzamiento.

1. **Los ecos de la §7 bis no entran** (coste 0: solo es no añadir).
2. **Interconexiones de 7.000 a 4.000 palabras.** Ahorra ~4 h de guion y una media sesión de inglés.
3. **CG de los beats de 2 a 1** (−3 CG, ~3 h). Ichika, Miku y Yotsuba se quedan con un CG menos en la Galería. **Desde el 30/12** estos CG se hacen el 2 y el 3 de enero: si ya están, esta palanca no ahorra nada.
4. **Chibis: 3 expresiones en vez de 5** (`neutral`, `feliz`, `animo`; −10 PNG). Las otras dos se mapean en `mj_chibi()`.
5. **La beta se acorta** a dos días (18 y 19) y el build sale con los CG del 17 en placeholder.

**Si faltan tokens de PixAI**, lo primero que cede son el fondo con cerezos y los
chibis, en ese orden: el juego ya funciona sin ellos (§2).

**Plan B:** el lanzamiento pasa al **viernes 5 de febrero**, después de los finales. El reel del
15 de enero anuncia esa fecha, y la S9 sigue sin trabajo del juego.

---

## 7 bis. Mejoras candidatas (los ecos se deciden el 3 de enero, en el PC2)

Lista cerrada: nada entra aquí después del PC2.

- **Los 5 CG de recompensa de los minijuegos quedan descartados** (27/12), también para la v1.3: no
  caben en la cuadrícula 3×3 de la Galería. La página del Cap. 2 de Ichika, Miku y Yotsuba ya tiene
  9 cuadros y pasaría a 10. (Los `cg_<h>_cumple` de A31 son otra cosa: van antes del minijuego y ya cuentan en esos 9.)
- **Los ecos se deciden el 3 de enero solo por el guion:** entran si G09–G13, RV1 y RV2 están
  hechas. Si no, se van a la v1.3.

| # | Mejora | Coste | Preparación que ya se hace |
|---|---|---|---|
| 1 | Más ecos de elecciones menores (lo que pidió el 66 % de la encuesta). Texto corto repartido, sin escenas nuevas | ~3-4 h de guion + media sesión de inglés | Las revisiones narrativas ya salen con la lista de dónde faltan. Si entra, se escribe **antes del 8 de enero** para que RV6 lo vea y no se traduzca dos veces |

**Descartado y por qué:** 2 CG por minijuego en vez de 1 (el «antes» ya lo hace el marco del
álbum con su polaroid; serían 3 días de arte que no hay); una 4.ª cita por partida (rompe el
techo de 9 puntos en tres capítulos); más palabras (cada línea se paga cuatro veces: inglés,
ruso, turco y guion de fandub); un 6.º minijuego; empezar el Cap. 3.

---

## 8. Colaboradores y beta

- **Corte: viernes 8 de enero.** Lo que haya llegado para el Cap. 1 (ruso, turco y voces del fandub) entra en la v1.2. Lo que llegue después, en la v1.3. Avisados el 4 de diciembre (X01). **Ruso (23/12):** entrega completa recibida e integrada, oculta; no se publica hasta que el traductor corrija el diálogo (PLAN_TRADUCCION, R4). Entra en la v1.2 solo si la segunda entrega llega antes del corte. **Turco (23/12):** Yekta entrega por archivos; revisados el prólogo, la apertura y las conexiones (T2c, a falta de su corrección). Quedan unas 30.500 palabras de diálogo (13.000 del Evento 6) más la interfaz; las 8.800 de conexiones llevaron unas tres semanas, así que a ese ritmo va a la v1.3. A los traductores y al fandub se les integra en el Discord, con crédito, solo si cumplen el corte.
- **Beta cerrada (P06), del 17 al 19 de enero.** Con los traductores (Yekta e Invogram) y el fandub: ya leen el guion completo, así que no hay spoiler nuevo, y uno de ellos lee el inglés. Build privado, no público, **con el juego completo: hasta 68 CG y el inglés cerrado el día 15**.
  - Qué se les pide: los dos climas del cumpleaños (`invitado` / `amigo`), el final malo (variantes A y B), los 5 minijuegos, una partida cargada de la v1.1 (old-game) y una en inglés.
  - Los reportes se aplican el 19 y el 20, su inglés incluido.
- **Traducciones del Cap. 2** (ruso, turco, francés, italiano y japonés): van en la
  v1.3, con su propio corte (§11).
  - Todas salen del inglés terminado y leído (T07), salvo el italiano (Lye), que sale
    del español congelado.
  - El japonés lo hace Wayk, después del francés.
- **Textos de interfaz nuevos desde la v1.1 (25/12):** lista de 48 textos preparada para francés,
  italiano, ruso y turco (`dist_traductores/textos_interfaz_nuevos_desde_v1.1.txt`, fuera de git).
  La devuelven con su idioma al final de cada línea. Los textos del Cap. 2 van en X04.
- **Fandub del Cap. 2 (21/12/2026, fecha cambiada el 27/12):** los guiones salen todos juntos,
  no antes del 13 de enero, con el español congelado y **solo cuando el grupo haya entregado el
  lote del Cap. 1**. La fecha la avisa Adrian. No se adelanta nada de X03. El corte del 8 de enero
  no cambia: si el lote del Cap. 1 no llega, va a la v1.3.
  - Se entregan en un Drive con una carpeta por personaje, con su Excel para marcar y
    el PDF. Cada fanduber trabaja con sus propios guiones; no hay guiones compartidos.
  - Como no pueden jugar el Cap. 2 antes de que salga, cada línea lleva la emoción que
    hay que interpretar. El primer pase sale automático de la expresión del sprite de
    cada `show` y del contexto de la escena, y Adrian lo revisa.
  - Las voces van en la v1.3.

---

## 8 bis. Sugerencias de Discord (leídas el 25/12)

**PROPUESTA, por decidir por Adrian.** Nada de esto está aprobado ni en el plan.

- **G13, chat del cumpleaños:** sin reclamo de las que no tuvieron cita. Decidido por Adrian (02/01).
- **Más decisiones:** ya cubierto por ECOS+ (§7 bis).
- **Cap. 3 o extras:** festival o excursión, misiones secundarias, escenas tras la boda. La rival
  para las cinco ya está en CAP2_DEFINICION §13.
- **Descartar:** tienda de ropa.
- **«Suena a IA»:** un jugador dijo el 14/12, ya con la v1.1, que hay diálogos que suenan así.
  Pedirle ejemplos antes de RV1 (mié 30).

---

## 8 ter. Propuestas (27/12/2026)

**PROPUESTA, por decidir por Adrian.** Nada de esto está aprobado ni en el plan.

- **A29 · Sprites de Isanari en ChatGPT, sin PixAI.** Sus dos siluetas (`neutral` y `sonrisa`)
  coinciden en un 95 %, y la regla pide que se distingan al 30 % de tamaño (GUIA_ARTE). Cambiar
  «sonriendo» (mano en la nuca) y añadir uno serio (brazos cruzados, mirada baja). La cara no
  cambia. **Se decide el dom 3 de enero, en el PC2.**
- **Logros:** sección en Extras y aviso en pantalla, con el Cap. 3. El final secreto sigue saliendo
  al completar las cinco rutas, no al reunir los logros. **Se deciden al definir el Cap. 3, en la S10 (1-7 de febrero).**

---

## 9. Documentación que cambia con esta fase

| Documento | Cambio | Cuándo |
|---|---|---|
| CAP2_DEFINICION §11 | Tabla de assets: CG 36 → 45 y chibis 5 → 25 | S1 (D04 ✅) |
| GUIA_ARTE §2, §9, §12 | Vestuario de calle, set del Cap. 2, chibis nuevos | S1 (D02 ✅) y S7 |
| PLAN_TRADUCCION_Y_ENCUESTA | **El orden del inglés del Cap. 2: detrás de las revisiones, no de las integraciones (§3 bis)** | S5 (con T-UI) |
| GUIA_UI §1 y §4 | Estilo «Álbum de primavera» y sus recetas | S8 (D03) |
| MINIJUEGOS/MARCO_COMUN + fichas `MJ_<H>_CAP2.md` | Marco del Cap. 2 y los cinco minijuegos | S3–S6 |
| GUIA_AUDIO §3 y §9 | Las pistas nuevas: 6 (5 citas + cumpleaños) + la 7.ª, acuario (hecho en AU01, 19/12); el tema del menú (hecho, 19/12) | S3 (AU01, C05) |
| CHANGELOG | v1.2 | S8 (D03) |
| `16_creditos.rpy` + `CREDITOS.md` | Música nueva y colaboradores, siempre los dos a la vez | S3 y S7 |

---

## 10. Seguimiento

Estados: ⬜ pendiente · 🟨 en curso · ✅ hecho · ⚠️ con problemas (explicar en Notas)

| ID | Tarea | Fase | Depende de | Semana | Estado | Notas |
|---|---|---|---|---|---|---|
| V02 | Arreglo de Android (segundo plano y volumen) | F1 | — | — | ✅ | Hecho antes de empezar el Cap. 2 (confirmado por Adrian el 22/12) |
| P00 | Keystores fuera del repo y `.gitignore` | F0 | — | S1 | ✅ | |
| D01 | Subir cronograma + CAP2_DEFINICION (chibis 25) | F0 | — | S1 | ✅ | |
| C01 | Estructura del Cap. 2 en código | F0 | — | S1 | ✅ | |
| G01 | Apertura | F2 | — | S1 | ✅ | borrador corregido; **pulido final el lun 11 de enero** (decidido el 30/12), tras RV6; las líneas que cambien después de TA-1 se recogen en TB-4. **27/12:** la variante `dormir` abre con el chat (seis mensajes y una línea del narrador nuevos, por corregir; se traducen con el resto de la apertura) |
| A00 | Fichas de vestuario de calle | F0 | — | S1 | ✅ | |
| G02 | Cita de Yotsuba | F2 | G01 | S1 | ✅ | 6 movimientos; ~2.100 palabras sumando ramas; integrada en C02 |
| C02 | Integrar la apertura | F3 | C01, G01 | S1 | ✅ | Verificada con testcases; `miku_c2` y los cinco `c2_radiante` definidos en `00_definiciones.rpy` (subidos el 06/12/2026) |
| X01 | Aviso de corte a traductores y fandub | F0 | — | S1 | ✅ | |
| V01 | Rollback (`fix_rollback` + «Atrás») | F0 | — | S1 | ✅ | Política en GUIA_RENPY §3 |
| A01 | Sprites de calle · Yotsuba | F1 | A00 | S1 | ✅ | Cinco sprites c2 normalizados (commit a1d972c) |
| A02 | Sprites de calle · Ichika | F1 | A00 | S1 | ✅ | Cinco sprites c2, 760×930; halo con `--solo-halo` + `--tenir-borde` |
| D02 | GUIA_ARTE §2 con el vestuario del Cap. 2 | F0 | A00 | S1 | ✅ | |
| G03 | Cita de Ichika | F2 | G01 | S1–S2 | ✅ | Borrador corregido el sáb 5 (adelanto); pulido el lun 7 |
| A18 | CG del acuario, 5 individuales | F3 | A00, G01 | S1–S2 | ✅ | **a** el dom 6 (Yotsuba, Ichika, Miku; el de Miku con corrección de brazos y ojos en ChatGPT pegada con máscara) · **b** el lun 7 (Nino: B3 + edición en ChatGPT de ojos, manos y borde, más corrección a mano; Itsuki: render 1 sin retoque). Estrenan la ropa de calle |
| A18c | Retoque de `cg_miku_acuario` | F3 | A03 | S2 | ✅ | Dom 13. Rehecho en plano americano: rebeca a la cintura, jersey metido, protagonista fuera de cuadro. Render 2 de la segunda tanda + arreglo de la mano derecha con la herramienta de manos de PixAI. Prompts con pesos en FICHAS §2bis |
| D04 | Corregir la tabla de assets de CAP2_DEFINICION §11 | F0 | — | S1 | ✅ | CG 36 → 45 |
| U01 | Base del álbum (papel, washi, estilo por capítulo) | F1 | — | S1–S2 | ✅ | Adelantado al sáb 5: `ui/album/` (papel + washi ×5, ~97 KB), `ui_estilo` y `ui_png()`; GUIA_UI §4 |
| U02 | Cortinillas | F1 | U01 | S2 | ✅ | Hecho el lun 7: `with obturador` (0,68 s, cambio de lugar dentro de una cita o de la apertura) y `with pagina` (0,72 s, hub, minijuego y secciones) en `13b_cortinillas_album.rpy`; solo con `ui_estilo` «album» (si no, dissolve mudo). Sonidos derivados de `camara` y `hoja` (sin material nuevo ni créditos). Prueba: `jump cortinillas_album_prueba`; GUIA_UI §4. Se integran en C03/C04/C05 |
| G02b | Menú de gesto de la cita de Yotsuba | F2 | G02 | S2 | ✅ | Pulido el lun 7; integrado en C03a el mar 8 |
| G04 | Cita de Miku | F2 | G01 | S2 | ✅ | Borrador y corrección el mar 8, pulido el mié 9; integrada en C03b |
| G05 | Cita de Nino | F2 | G01 | S2 | ✅ | Borrador corregido el mié 9; pulido el vie 11 (~2.510 palabras sumando ramas); integrada en C04 (dom 13). En el CG 5, «Así te ves guapo» sustituye al nombre (doblaje) |
| G06 | Cita de Itsuki | F2 | G01 | S2 | ✅ | Pulido el sáb 12 (2.498 palabras sumando ramas, sin contar las opciones de menú), `03_cap2_Itsuki.rpy`; integrada en C04 (dom 13). Cambios del pulido: semillas en el Mov. 2 (la compañera de laboratorio y «Ichika regala»), CG 5 con la mano sobre la libreta y fría con devolución del dinero. Variable `itsuki_disculpa_cap2` y hablante `puestera` en CAP2_DEFINICION §12 |
| C03 | Hubs del Cap. 2 + citas de Yotsuba, Ichika y Miku | F3 | C02, G02–G04 | S2 | ✅ | C03a el mar 8 (hubs con mapa provisional + citas de Yotsuba e Ichika); C03b el mié 9 (cita de Miku) |
| U03 | «Hora de decidir» + tarjetas polaroid + caja «DECISIÓN» | F1 | U01 | S2 | ✅ | Hecho el jue 10 en `choice_peso` (`07_ui.rpy`), elegido por `ui_estilo` como U02: visor que se cierra y enfoca (`blur`), «clic» (`visor.mp3`, derivado de `camara`) y polaroids (`Frame` de un PNG, mismos altos que el Cap. 1). `DEC_RITMOS_ALBUM`, listo a 1,45 s. La caja «DECISIÓN» de arriba no se rehace: papel del álbum teñido de su color, recortado con máscara opaca, sombra leve y dos tiras de washi; las cajas de diálogo no cambian. PNG nuevos en `ui/album/` (`polaroid`, `polaroid_foto`, `visor`, `caja_mascara`). Comprobado en el PC con testcases: las 5 hermanas, alturas de 1/2/3/6 líneas, salida directa en rollback, carga, saltar y Transiciones apagado, `dec_autocomprobar()` y el Cap. 1 idéntico píxel a píxel. **Sin comprobar:** Android real (coste del `blur` y del giro del texto) y el ritmo fino de la animación. Prueba: `jump decision_album_prueba`; GUIA_UI §4 |
| A03 | Sprites de calle · Miku | F1 | A00 | S2 | ✅ | Jue 10: cinco sprites c2, 760×930; `--ojos`/`--eje` a mano, `--tenir-borde`, rebeca igualada en `escondida` y `radiante`, cuerpo estirado en vertical para alinear el bajo de la falda (FICHAS §2). Rebeca corta a la cintura y jersey metido en la falda (FICHAS §1) |
| T01–T05 | Tandas de inglés antiguas | F4 | — | S2–S6 | ❌ | **Anuladas el 12/12.** Sustituidas por T-UI y los bloques TA/TB (§3 bis). T01 (vie 11) no se llegó a hacer |
| A04 | Sprites de calle · Nino | F1 | A00 | S2 | ✅ | Sáb 12: cinco sprites c2, 760×930; `--ojos`/`--eje` a mano, `--ipd` ajustado en `sonrojada` y `arreglandose`, cinturilla alineada en vertical, halo con pelado propio y antenas protegidas con máscara, torera igualada en `arreglandose` (FICHAS §2) |
| A05 | Sprites de calle · Itsuki | F1 | A00 | S2 | ✅ | Dom 13 (13/12/2026): 25/25 sprites de calle del Cap. 2 cerrados; revisión en fila del set completo hecha. Cinco sprites c2 de 760×960 (`--extra-arriba 30`), `--ipd 74,0` en la `neutral`, fajín alineado en vertical (`normalizar_estirado.py`), halo con el pelado de A04 (FICHAS §2) |
| M02 | Marco de minijuegos «Álbum» | F1 | U01 | S2 | ✅ | Hecho el sáb 12, elegido por `ui_estilo` sin tocar la API de `mj_marco`/`mj_ejecutar`: la columna es una página de papel con la polaroid de la hermana (chibi delante), dos washi y dos pegatinas; HUD en tinta, cinta de washi, velo cálido. Entrada con `with pagina` real (2,0 s, empalme píxel a píxel); salidas «ganado» (flash + washi que pega la foto + la página se vuelve) y «saltado». Sin audio nuevo (`pagina`, `visor`). PNG en `ui/album/` (`mj_columna`, `mj_polaroid_<h>`, `mj_destello`, `mj_cinta`). Cap. 1 idéntico píxel a píxel. **Sin comprobar:** Android real y partida guardada a mitad de la animación. Los botones (`cinta_boton`) siguen con el estilo del Cap. 1. MARCO_COMUN §8 ter |
| C04 | Integrar citas de Nino e Itsuki | F3 | C03, G05, G06 | S2 | ✅ | Dom 13: Nino e Itsuki en los hubs (las cinco citas integradas) y `jump cap2_citas_prueba`. Provisional: CG y fondos (A09, A10) y pistas (AU01). Sin comprobar: cortinillas a la vista, Android/táctil y una partida de la build v1.1 publicada |
| G07 | Beat de Yotsuba | F2 | G02–G06 | S3 | ✅ | Borrador corregido el mar 15, pulido el mié 16 (1.554 palabras sumando ramas, sin contar las opciones de menú), `03_cap2_beat_Yotsuba.rpy`. Integrado (C05, mar 22) **1.502 palabras tras RV1.** |
| G08 | Beat de Ichika | F2 | G07 | S3 | ✅ | Borrador corregido el mié 16, pulido el vie 18 (2.001 palabras sumando ramas, sin contar las opciones de menú), `03_cap2_beat_Ichika.rpy`. La función `marca_beat()` (en `17_continuidad.rpy` desde C05) la usa G15 para los celos. Integrado (C05, mar 22). Fondo nuevo `bg_restaurante_familiar` [NUEVO]: A22. Cuenta atrás en cifras («11 días», regla de CAP2_DEFINICION §10) |
| M01a | Diseño de los minijuegos de Yotsuba, Nino e Itsuki | F3 | G02, G05, G06 | S3 | ✅ | Jue 17. Fichas `docs/MINIJUEGOS/MJ_YOTSUBA_CAP2.md` (Y3 tal como está), `MJ_NINO_CAP2.md` (N2 · «Los pasos de la receta», secuencia por turnos con dos fuegos en `bg_cocina`) y `MJ_ITSUKI_CAP2.md` (It2 · «La ruta de los puestos», memoria: repaso de la ruta, libreta cerrada, encargo por puestos). Los tres sin reloj. **Regla de dificultad base (A):** 2–3 beats cálidos del Cap. 2 → media, 0–1 → difícil; tras un fallo, hacia asistida; Extras con pestaña del Cap. 2 y selector siempre visible (CAP2_DEFINICION §9). Texto que necesita G12: §12 de cada ficha |
| M03 | Minijuego de Yotsuba | F3 | M01a, M02 | S3 | ✅ | **M03a hecho el mar 15** (adelantado a M01a): «El juego de las cinco» (`y3`, `10_mj_yotsuba_cap2.rpy`), observación sin reloj. Yotsuba enseña una foto de cerca (recorte de un sprite `c2_` o un objeto de una cita visitada) y se toca de quién es; un fallo quita una oportunidad, descarta la opción y abre la foto. La última siempre es el corazón de la rueda. Difícil: blanco y negro + Raiha de señuelo (el llavero lo lleva Yotsuba, préstamo de A5). Marco: `mj_registrar(..., cap=2)` comprueba `rama_cap(h, 2)`, escribe en `cumple_mj` y usa `persistent.mj_ganado_<juego>` (sin eso, pisaba `e6_mj` y saltaba el I3 con la rama del Cap. 1). **M03b hecho el jue 17** (MJ_YOTSUBA_CAP2 §13): regla A en el marco solo con `cap=2` (base por beats cálidos, caída hasta asistida desde cualquier base, campo `beats`; el Cap. 1 da lo mismo que antes); antetítulo «MINIJUEGO · CUMPLEAÑOS»; Extras → Minijuegos con pestañas «Capítulo 1» / «Capítulo 2» (solo tras jugar uno del cumpleaños; `CUMPLE_MJ_JUEGO`, selector siempre visible); el corazón y el llavero salen recortados de los CG de A06. Comprobado con 12 testcases en el PC (difícil, media y asistida; ganar, perder, reintentar, señuelo, saltar, repetir desde Extras, rollback, guardar y cargar, guardar a mitad; `e6_mj` intacto; Extras sin Cap. 2 idéntico a antes). **[NUEVO]:** iconos de 4 objetos (`images/mj_y3/`: guion, receta, entrada, libreta) y chibi de Raiha (A13), chibis de calle (A11) y fondo decorado. **Texto nuevo para traducir:** «Cumpleaños», «Capítulo 1», «Capítulo 2», «Juégalo en el cumpleaños.», «Los minijuegos del cumpleaños de las cinco.». **Sin comprobar:** Android real y táctil. Prueba: `jump mj_probar_yotsuba_cap2` |
| AU01 | Elegir las pistas con licencia | F3 | G02–G06 | S3 | ✅ | Sáb 19: las 6 pistas (5 citas + cumpleaños) y la 7.ª (acuario), con licencia de OpenTracks leída, y el tema del menú (cover de piano de «Day 1», Marco D. Piano Tutorial, con permiso del autor a cambio de enlazar su vídeo en los créditos). Todas en `audio/bgm/cap2/` con su `define` y `<loop>`; créditos en `16_creditos.rpy` y `CREDITOS.md`; GUIA_AUDIO §1, §3 y §9. Adrian escuchó los bucles de las siete; el del menú está revisado con Earshot y **falta que lo escuche él**. «Hatsukoi» queda para el Cap. 3. Las de las cinco citas y la del acuario ya suenan en sus escenas; la del cumpleaños suena desde C07a (28/12) |
| AU02 | Pase de música y SFX del Cap. 2 con Earshot | F3 | G16 | S7 | 🟨 | **Primera parte hecha el 30/12** (inicio, apertura, hubs, cinco citas, tres beats, víspera y cumpleaños G11 y G12): 46 cambios de música, 62 entradas de SFX, 14 SFX nuevos y el ambiente de la montaña rusa. **Escuchada y aprobada por Adrian el 30/12.** Tabla y medidas: `AU02_TABLA.md`; reglas: GUIA_AUDIO §9. **Queda, el jue 14, detrás de G16:** 03_cap2_conexiones, G13 y su chat, y el final malo. Prompt de Adrian (22/12): «Escucha con Earshot todos los BGM, ambientes y SFX del juego y descríbelos (ánimo, energía, duración, bucle). Luego recorre el Cap. 2 en orden de juego y propón, escena por escena, qué pista y qué SFX van y en qué línea entran. Reglas: GUIA_AUDIO.md y CAP2_DEFINICION §10; evitar tramos sin música (feedback de jugadores); que ninguna pista dé más de 3 vueltas seguidas; no repetir pista en escenas contiguas. Primero dame la tabla con lo actual y lo propuesto. No cambies nada hasta que la apruebe.» Además: identificar qué SFX nuevos se pueden agregar **De G11 (29/12):** ✅ `sfx_silbato` creado, y cubiertos los dos tramos mudos de la cita de Yotsuba. **G13 ya trae música y efectos (2/1), elegidos sin escuchar:** la segunda parte los revisa; no parte de cero. |
| U04 | Mapa de corcho + «Cita completada» | F1 | U01, A01–A05 | S3 | ✅ | **U04a hecho el mié 16:** «Flor de rutas» (`hub_corcho.rpy`, `mapa_corcho`), elegido por `ui_estilo` como U02/U03. Corcho con el plano de la ciudad; cinco polaroids grandes en abanico con la línea de cada plan a mano; rutas desde la casa (la del foco se dibuja en su color, las otras cuatro se apagan); los tres huecos de las tardes con la polaroid en sepia y el sello «TARDE n» según la rama. Entrada `with pagina`. PNG por script (`generar_ui.py mapa`, `ui/album/mapa_*`). Comprobado con testcases en el PC: tardes 1–3, cada estado de visitada (cálida, tibia, fría), rollback fijo, guardar y cargar, saltar y Transiciones apagado; Cap. 1 idéntico píxel a píxel. **[NUEVO]:** las cinco fotos del mapa de PixAI (A21, sáb 19); hasta entonces, sprite `c2_` recortado. El fondo de cada foto es el de su cita (A06–A10). **Sin comprobar:** Android real, táctil y coste en un teléfono. **U04b hecho el sáb 19:** al volver de cada cita, la página del álbum con los tres sitios de las tardes; la polaroid cae en el suyo, su washi se aprieta y entra el sello «TARDE n» con el tono de la rama (`label cita_completada`, `hub_corcho.rpy`). Sin PNG, audio ni texto nuevos. Comprobado en el PC: las 5 hermanas × 3 tardes × 3 ramas, atrás y rehacer, guardar y cargar (también a media animación), saltar con las cinco citas reales, Transiciones apagado y clics; el mapa y «tarde completada» del Cap. 1, idénticos píxel a píxel. **Sin comprobar:** Android real, táctil y coste en un teléfono. Pruebas: `jump mapa_corcho_prueba`, `jump cita_completada_prueba` |
| U05 | Calendario de hojas + menú principal del Cap. 2 | F1 | U01, A01–A05 | S3 | ✅ | Sáb 19. **Calendario** (`calendario_hoja`): 30 → 29 al final del beat de Yotsuba y 12 → 11 en el de Ichika. **Menú** «El álbum abierto» (`06b_menu_cap2.rpy`), propio del capítulo: la lista de invitados escrita a mano y la foto de las cinco, que se revela. Sale con `persistent.cap1_estado` **y** `CAP2_DISPONIBLE` (sigue en False hasta C09), **y desde el 27/12 solo al terminar la apertura**; antes, la cinta «Capítulo 2» en el menú del Cap. 1. **Logo** (`generar_logo.py cap2`) y **tarjeta** «La lista de invitados» · «Primavera» (`cortinilla_cap2_inicio`). Comprobado con testcases en el PC: duración, clic, rollback, guardar y cargar a media animación, saltar, Transiciones apagado, los submenús sin reiniciar la música, terminar el Cap. 1 y volver al menú en la misma sesión, y el menú del Cap. 1 idéntico píxel a píxel. **Easter eggs (19/12):** tocar a una hermana en la foto, y a las cinco en orden de nacimiento. **Provisional:** sprites `c2_neutral` y fondo del parque (A23). **Sin comprobar:** Android real, táctil y coste en teléfono |
| A06 | CG de la cita de Yotsuba + fondo del parque | F3 | G02 | S3 | ✅ | Jue 17. 5 CG en `images/cg/cap2_citas/` (`yotsuba_entradas`, `_montana_rusa`, `_celular`, `_enviar`, `_rueda`) + `images/bg/cap2_citas/parque_diversiones.webp` (el atardecer sale por Transform). Prompts, keepers y lecciones en FICHAS §2bis. Fija la ropa del protagonista en el Cap. 2 (camisa azul marino de manga corta, FICHAS §1) y el llavero colgado del celular desde el CG 3. El minijuego de Yotsuba recorta de estos CG el corazón (`cg_yotsuba_rueda`) y el llavero (`cg_yotsuba_entradas`) desde M03b. Ya escalados a 1920×1080 y con los comentarios de assets de `03_cap2_Yotsuba.rpy` al día (sin cambios de texto). **Falta:** apuntar las seis semillas en FICHAS. El fondo es también el de la polaroid de Yotsuba en el corcho (U04a) |
| U04c | Chibis en el mapa del hub | F1 | U04, A11 y A12 (solo para la ropa) | S4 | ✅ | **Nueva (19/12), idea de Adrian. Hecho el mié 23** (`corcho_chibi_vista`, `hub_corcho.rpy`; GUIA_UI §4). El mapa se cierra a los 0,7 s. **Android: sin comprobar** (táctil probado solo en el PC). Llena el hueco vacío bajo las polaroids de `mapa_corcho`. **Qué hace:** un chibi por plan libre, `neutral`; con el foco (ratón, teclado o primer toque), `esfuerzo`; al elegir, salta con `feliz` y el mapa se cierra algo menos de 1 s después; las no elegidas se quedan quietas en las tardes 1 y 2 y pasan a `triste` **solo en la tarde 3**, cuando ya no hay otra oportunidad. Las ya visitadas, sin chibi. Easter egg opcional: tocar varias veces a un chibi y que reaccione. Sin más relleno. **Arte:** las cinco ya tienen las cuatro expresiones, pero con el uniforme del Cap. 1; se construye con ellas y deben cambiar a la ropa de calle cuando lleguen A11 (dom 10) y A12 (jue 14). **Ruta:** `images/chibis/cap2/<hermana>_<expresión>.png`; el mapa los usa solos, hermana por hermana (`corcho_chibi`), y los minijuegos siguen con los del Cap. 1. Con la palanca 4 (3 expresiones), donde falte `esfuerzo` o `triste` sale su `neutral` de calle. **Sitio:** las cinco al mismo tamaño: Ichika, Nino y Miku a la izquierda de los huecos, Yotsuba e Itsuki a la derecha; «Vuelve a tocar para confirmar», junto a la casa. **Raiha [NUEVO], idea de Adrian:** se asoma en uno de cada cinco mapas y le habla a quien juega (6 líneas nuevas, por traducir con el Cap. 2). Espera a su chibi (A13a): hasta entonces no sale, y falta verla con el PNG real. **Cuidar:** con saltar o Transiciones apagado no hay salto ni espera; rollback fijo igual que hoy; el Cap. 1 no cambia |
| A07 | CG de la cita de Ichika + salón de actos | F3 | G03 | S3 | ✅ | Sáb 19. 5 CG en `images/cg/cap2_citas/` (`ichika_guiones`, `_escena`, `_blanco`, `_esperando`, `_salon_vacio`) + `images/bg/cap2_citas/salon_actos.webp` (la versión de solo foco sale por Transform). Prompts, keepers y lecciones en FICHAS §2bis. El CG 1 obligó a cambiar dos líneas de `03_cap2_Ichika.rpy` (l. 104 «al pie del escenario» y l. 110 «la silla de la izquierda»; el Cap. 2 aún no está traducido); el CG 4 sale de la misma tanda que el CG 3; el CG 5 va sin el protagonista. **Regla nueva:** como mucho 3 tandas por CG; si no hay keeper, se adapta el texto. **Falta:** apuntar las seis semillas en FICHAS. El fondo es también el de la polaroid de Ichika en el corcho (U04a) **Retoque (28/12):** el tirante de `ichika_escena`, apoyado en el hombro (FICHAS §2bis) |
| A21 | Fotos del mapa del hub del Cap. 2 (5) | F1 | A01–A05, U04a | S3 | ✅ | Sáb 19. PixAI, pose y expresión propias del mapa con la ropa de calle; retoques a mano de Adrian. PNG transparente de **720×1.280-1.295** (no 810×1200: el código solo mira el ancho, `zoom = 324/ancho`, y la polaroid enseña las primeras ~1.067 filas, así que el corte recto de la cintura no se ve) en `images/hubs/cap2/<h>_hub.png`. `limpiar_halo.py --solo-halo` en las cinco; Nino, además, filo blanco quitado con las antenas protegidas y la torera igualada a la de `nino_c2_neutral` (#743C57). Revisado en el mapa y en «Cita completada»: ningún corte a la vista, caras de tamaño parecido. **Coronilla de las cinco a la misma altura** (decisión de Adrian): Yotsuba, Nino e Itsuki suben su foto (`subir` 205, 16 y 93 en `CORCHO_PLANES`) y el lazo, las antenas y el ahoge salen del cuadrado, delante del marco (`corcho_pop`, `hub_corcho.rpy`). En el corcho el ahoge de Itsuki queda tras el menú rápido de arriba a la derecha. No hacen falta `_hub_bbox` ni `coronilla` (solo del mapa de bandas del Cap. 1) |
| A08 | CG de la cita de Miku + museo | F3 | G04 | S3 | ✅ | Dom 20. 5 CG y el fondo `bg_museo_sengoku` (`_cierre` por Transform). Tandas: fondo 1, CG 1 1, CG 2 3, CG 3 1, CG 4 1 (semilla del CG 3), CG 5 2. **Cambian 4 líneas** del .rpy (l. 887-893, Mov. 6 cálido): el modelo no dibuja un auricular compartido, así que ella se pone los audífonos y apoya la cabeza en su hombro. Protagonista fuera de cuadro en los CG 1 a 4; en el 5, solo la manga. Retoque: desenfoque del estandarte del CG 2 y del CG 3. Lecciones en FICHAS §2bis. **Falta:** apuntar las seis semillas en FICHAS. El fondo es también el de la polaroid de Miku en el corcho (U04a) |
| U06 | Barra «páginas del álbum» + leyenda; chat y «Continuará» | F1 | U01, A01–A05 | S3 | ✅ | Dom 20 (adelantada al hueco de T02). **Barra** (`progreso_album`, `14_progreso_chicas.rpy`), elegida por `ui_estilo` dentro de `progreso_chicas`: cinco polaroids, barra de washi que se desenrolla, flores a lápiz y leyenda; techo del 60 % (`prog_techo`). Solo lee `puntos_*`. Hasta el 30 el sprite del Cap. 1, 40 `c2_sonriendo`, 60 `c2_radiante` (decisión de Adrian). **«Continuará»** del Cap. 2 (`continuara_album`, `cap2_continuara`) con la polaroid de cierre aún por revelar hasta que existan los CG de la foto del cumpleaños. **Chat** en estilo álbum (misma `chat_grupo`), probado con chats del Cap. 1 de ejemplo: el del Cap. 2 lo escribe G13. Comprobado con testcases en el PC: las 5 hermanas, 0/10/30/60 %, techo, saltar, rollback, guardar y cargar a media animación, Transiciones apagado, `cap2_barra` en el flujo y `cap2_continuara` (rollback bloqueado, sigue a `cap3_inicio`); barra, chat y «Continuará» del Cap. 1 idénticos píxel a píxel. **Sin comprobar:** Android real, táctil, coste en teléfono y ritmo fino de los tres cambios de foto de 30 a 60. Pruebas: `jump progreso_album_prueba`, `jump continuara_album_prueba`, `jump chat_album_prueba`; GUIA_UI §4 |
| U07 | Tarjetas de Finales que crecen con el progreso | F1 | U06 | S3 | ✅ | Dom 20. `final_sprite(h, prog_mejor_pct(h))` en `08_extras.rpy`: mejor % por hermana en `persistent.prog_mejor` (lo escribe `progreso_chicas`), leído como el mayor con `cap1_estado` y `prog_ultimo`; imágenes de `PROG_IMAGEN` y velo 0,85 × (1 − pct/100); sin sombra al 100 %. Sin texto nuevo. Los sprites de boda aún no existen: hasta entonces el 90 enseña `c2_radiante`. Comprobado en el PC: sin progreso, Finales idéntico a antes píxel a píxel; partida de la v1.1 solo con `cap1_estado` (nadie en sombra si tuvo puntos); 0/10/20/30/40/50/60/90/100; rejugar peor no baja el máximo (testcase de U06). Galería y finales malo, temprano y secreto sin cambios. **Sin comprobar:** Android real. Diseño en CAP2_DEFINICION, «Tarjetas de Finales» |
| U08 | **Collages del beat de casa en la Galería (5)** | F1 | U07 | S4 | ✅ | **[NUEVO] (19/12), idea de Adrian. Hecho el jue 24** (`visor_collage` y `galeria_paginas`, `08_extras.rpy`; GUIA_UI §4). La Galería pasa de 56 a 61 cuadros. Probado con y sin collages vistos y con una partida de la v1.1 reconstruida. **Android: sin comprobar.** Sin arte nuevo. **Qué hace:** un cuadro más por hermana con su collage de pensamientos (`07b_collage.rpy`), **entre `cg_<h>_fracaso` y `cg_<h>_examen`** en `GALERIA` (`08_extras.rpy`). **El Cap. 2 empieza página nueva en las cinco** (decisión de Adrian, 19/12): Nino e Itsuki completan la primera (9 de 9); Ichika, Miku y Yotsuba se quedan en 7 y dejan 2 huecos vacíos. Los huecos no cuentan en el total ni en el %. El `cg_<h>_acuario` es del Cap. 2: abre la segunda página. **Desbloqueo:** `renpy.seen_image("collage_fondo_<h>")`; ya se registra desde la v1.1 (comprobado), así que a quien lo vio le sale desbloqueado sin rejugar. **Al abrirlo (decidido):** se repite la animación, unos 4 s; un clic la completa y otro cierra; con Transiciones apagado sale ya compuesto. La miniatura, siempre compuesta y sin pétalos cayendo. El visor propio, `visor_collage`, reutiliza `collage_polaroid` y `COLLAGE_POS`. **Títulos (Adrian, 24/12), al estilo de cada pestaña:** «Medio segundo sin guion», «Yo sí tengo la cabeza fría», «El arroz y la sal», «La vuelta que no cuento» y «Antes de las presentaciones»; su inglés, en T-UI |
| U09 | **Historial del chat de grupo con scroll** | F1 | U06 | S4 | ✅ | **Hecho el jue 24; Adrian pasó los casos en su teléfono el mismo día** (`TFC_U09b_prueba.apk`; CHECKLIST_PRUEBAS_EN, M7e y M7c). **Sin probar en el teléfono:** una partida de la v1.1 (no tenía ninguna; en el PC cargan). `chat_antes` (`15_chat_grupo.rpy`) reconstruye lo anterior con `chat_opcion`, `clima_cap1`, la rama de Miku y `e6_domingo`, sin variable nueva y sin tocar `chat_ver` ni el guion del Cap. 1. Decisiones de Adrian (24/12): estando arriba, el primer toque baja a lo último y el siguiente continúa; «Capítulo 2» va después de «¿Y la próxima foto, cuándo?», que se mandó la noche anterior. **Probado en el PC:** 144 combinaciones de rama, rueda, arrastre, Auto, saltar, teclado, rollback, guardar y cargar con el historial abierto, y 6 partidas hechas con la v1.1 publicada. **Límite:** quien entra al Cap. 2 por la tarjeta de la v1.1, sin cargar partida, ve siempre el primer mensaje del sábado (la foto de la v1.1 no guardó `chat_opcion`). **Para T-UI:** «Capítulo 2» aún no está en ningún `tl/`. **Para C07:** los chats nuevos no necesitan nada: llevan delante todo lo anterior, domingo incluido; si hay dos en el cumpleaños, añadir el primero a `chat_antes`. Lo que se pidió: **[NUEVO] (20/12), idea de Adrian.** Jue 24 (antes dom 27), antes de C07. En todo el juego (Cap. 1 y 2), estilo WhatsApp: el viewport del celular (`chat_grupo`, `15_chat_grupo.rpy`) se puede subir para releer lo anterior; al abrirse queda abajo, en lo último. **Sin fechas:** un separador por capítulo con las cadenas que ya existen («Capítulo 1», «Capítulo 2»), así no hay texto nuevo para T-UI. **El historial se reconstruye** con lo ya visto (debut, semana, sábado según `clima_cap1`, Evento 6 según Miku) en vez de guardarse en una variable nueva: las partidas de la v1.1 lo ven entero sin rejugar. **Cuidado:** la rueda del ratón hacia arriba es rollback en Ren'Py; el scroll solo con el chat delante (no atenuado), y en Android arrastrar no debe contar como el clic de continuar. Una barrita fina a un lado avisa que hay más, sin texto. El Cap. 1 cambia solo en la interfaz (ninguna línea hablada). **Ese mismo día, casos de prueba en Android real** (decisión de Adrian, 20/12): APK de prueba y en el teléfono subir y bajar el historial con el dedo, tocar para continuar sin que se mueva, chat atenuado que no se desplaza, guardar y cargar con el historial abierto, partida de la v1.1 y la cuenta del escondite de la víspera (`vispera_cuenta`; CHECKLIST_PRUEBAS_EN, M7c) |
| U10 | **Fotos de perfil del chat con los chibis del Cap. 2** | F1 | A11, A12 | S7 | ⬜ | **[NUEVO] (20/12), idea de Adrian.** Sáb 16, junto a integrar A23. Solo **desde el final de la apertura del Cap. 2** (Adrian, 24/12): el chat del domingo sigue con las fotos del Cap. 1, porque ninguna sale con ropa de calle antes de su CG del acuario. La señal ya existe, sin variable nueva: `atuendo_cap2` tiene a las cinco al cerrar la apertura. Hasta tener los chibis (A11, A12), provisional: las fotos del Cap. 1. `chat_foto_perfil` usa el chibi de calle si existe y, si no, el del Cap. 1, hermana por hermana. Como en WhatsApp, la foto nueva sale también en los mensajes viejos del historial (U09). Hay que medir otra vez el centro de cada cara (`CHAT_PERFIL`) con los chibis nuevos. Sin texto nuevo. **Ese mismo día, casos de prueba en Android real** (decisión de Adrian, 20/12): las cinco fotos en el teléfono, nitidez del recorte en tamaño pequeño y el chat del Cap. 1 con sus fotos de siempre |
| C05 | Integrar beats de Yotsuba e Ichika + música + créditos | F3 | C04, G07, G08, AU01 | S4 | ✅ | Hecho el mar 22: `marca_beat()` en `17_continuidad.rpy`; los dos beats ya estaban enganchados (interc. 2→Yotsuba→3 y 4→Ichika→5). Probado en una copia: 57 recorridos (marcas, decisiones y celos), flujo, rollback, saltar, guardar/cargar y calendario 30→29 y 12→11. Falta el arte [NUEVO] (4 CG y el fondo del restaurante). Silencios de música cubiertos con el visto bueno de Adrian (GUIA_AUDIO, tabla del Cap. 2) |
| G09 | Beat de Miku | F2 | G08 | S4 | ✅ | Borrador y corrección el mar 22; pulido el mié 23 (1.918 palabras) |
| M01b | Diseño de los minijuegos de Ichika y Miku | F3 | G08, G09 | S4 | ✅ | Mié 23. Fichas `docs/MINIJUEGOS/MJ_ICHIKA_CAP2.md` (I2 · «El horario de la fiesta», `i2`, lógica) y `MJ_MIKU_CAP2.md` (M4 · «¿Qué le pasó al pastel?», `m4`, deducción). Sin reloj, regla A, tres horarios o partidas por nivel, todos comprobados con una sola solución. El de Miku no arregla el pastel de la mesa: hace castellas nuevas, para que valga con los tres beats. **Fondos:** cada minijuego, el de su cita (CAP2_DEFINICION §9). Arte en A26. Texto que necesita G12: §12 de cada ficha |
| M04 | Minijuego de Itsuki | F3 | M01a, M02 | S4 | ✅ | **M04a hecho el mar 22; M04b (pulido), el mié 23.** `MJ_ITSUKI_CAP2.md` (It2 · «La ruta de los puestos», `it2`, `10_mj_itsuki_cap2.rpy`): repaso, encargo, «Cerrar la libreta», seis puestos sin volver atrás y cierre con tres opciones, en los tres niveles, con la regla A y en Extras. Dos pistas de difícil del diseño valían para varios puestos y se cambiaron (ficha §5). Las tres líneas de fallo (`MJ_FALLOS_CAP2`) se cerraron en C07b. Pendiente: chibis de A11–A13 (el fondo llegó con A10). **M04b:** textos revisados por Adrian (tres cambios: «justo después de las bolitas», «Se te pasó.» y «Futaro» en vez de «Él»); al perder, la corrección espera a «Seguir»; botones con guarda también en el cierre; arreglado el chibi en sombra de Extras (MJ_YOTSUBA_CAP2 §9). Prueba: `jump mj_probar_itsuki_cap2`. Sin comprobar: Android real y táctil |
| A09 | CG de la cita de Nino + calle comercial | F3 | G05 | S4 | ✅ | Sáb 26. 5 CG y el fondo bg_calle_comercial (_tarde por Transform). Tandas: fondo 1, CG 1 1, CG 2 1, CG 3 1, CG 4 1, CG 5 3. Cambian 2 líneas del .rpy (l. 113 y 1024). Retoques: regateo, mancha y cuello. Nuevo: bg_entrada_edificio_tarde por Transform. Semillas y lecciones en FICHAS §2bis. **Sin comprobar:** Android ni un teléfono real, y el sonido. |
| A10 | CG de la cita de Itsuki + calle de puestos | F3 | G06 | S4 | ✅ | **Hecho el dom 27/12.** CG: `cg_itsuki_libreta`, `_puestos`, `_tachado`, `_taburete`, `_pincho`. Fondo: `bg_calle_puestos`; la noche es Transform más la capa `calle_puestos_farolillos.webp`. **Tandas:** fondo 1, CG 1 1, CG 2 1, CG 3 2, CG 4 1, CG 5 2. **Retoques:** manos de los cinco CG (Adrian); CG 3, mesa, libreta y manos subidas, líneas de la página y ahoge; CG 4, boca y pincho; CG 5, farolillos a la derecha, ahoge, mancha del codo y lienzo ampliado; el fondo, sin retoque. **Cambian 3 líneas del `.rpy`:** «nuestros hombros» → «nuestras rodillas» (cálida, `cap2_itsuki_m6`), «con los ojos cerrados» → «muy concentrada» (CG 2) y «Todo menos una línea, al final.» → «Todo menos una línea.» (CG 3). **Retoque final (27/12):** CG 2 con el arranque del hombro de él (el brazo parecía una pierna), capa de farolillos con las costillas del papel y noche algo más clara. Comprobado en PC en una copia: las tres ramas, Galería, collage, corcho, cortinilla de fin y el minijuego. **Sin comprobar:** Android, partida con clics reales, guardar y cargar. Con esto, los 25 CG de citas cerrados |
| M05 | Minijuego de Nino | F3 | M01a, M02 | S4 | ✅ | **M05a y M05b hechas el vie 25/12** (adelantadas del sáb 26 y dom 27): `MJ_NINO_CAP2.md` (N2 · «Los pasos de la receta», `n2`, `10_mj_nino_cap2.rpy`), en los tres niveles, con la regla A, `n2_autocomprobar()`, en Extras y con su arte (`images/mj_n2/`, 11 imágenes). Óptimos: 12, 16 y 20 turnos; difícil, óptimo + 2. Intro en la calle comercial y juego en `bg_cocina`. Probado en PC (ficha §15; `jump mj_probar_nino_cap2`). Intro sobre la calle comprobada en A09 (26/12, PC). **Pendiente:** Android real. Su inglés, en TB-4: todas las cadenas de `10_mj_nino_cap2.rpy` |
| G10 | Víspera | F2 | G09 | S4–S5 | ✅ | **Pulido final (28/12). 7.625 palabras sumando ramas.** Cobra `mc_motivo` (por qué gasta su sueldo en regalos). Incluye el texto de los collages: unas líneas por hermana con cita, según su rama, y una línea corta para las otras (CAP2_DEFINICION §3) **7.585 palabras tras RV1.** |
| G11 | Cumpleaños 1 (llegada, mesa, álbum, pastel, regalos y los 18) | F2 | G10 | S5 | ✅ | **Aprobado el lun 28/12.** 7 movimientos, 6.705 palabras sumando ramas (~4.350 por partida). La fiesta empieza a las 3 y G11 acaba casi a las 4. Seis tramos de CG marcados, provisionales hasta el PC2. Siembras cobradas y pendientes: CAP2_DEFINICION §9 **Pulido el mar 29/12** (no tenía paso de pulido en el calendario): 7.465 palabras sumando ramas. Las cinco tienen saludo en cualquier partida, el beat frío de Ichika se nota (no se sienta ni come) y la música cambia en tres puntos. **7.428 palabras tras RV1.** |
| C06 | Integrar beat de Miku + víspera | F3 | C05, G09, G10 | S5 | ✅ | **Hecho el lun 28.** Los cinco collages, enganchados en `vispera_collage_<h>` con su música; orden nuevo de las fotos: acuario → beat → cita (2) → cálida (`COLLAGE_ALBUM_CG`), y `cort2_mural` ajustado para que el fin del capítulo siga enseñando las dos de la cita. `acuario` suena sin cortes en toda la visita de la apertura (**cambió en AU02, 30/12:** cada hermana trae su tema; antes, `main_theme` y los temas de hermana). En la variante `promesa`, `hogar` cubre la charla con Raiha al volver (aprobado por Adrian). El beat de Miku ya tenía su música y no cambia. La cuenta del escondite (`vispera_cuenta`), en un papel del álbum con la washi de Yotsuba. **Cinta de lugar:** hecha el jue 24. Probado en el PC en una copia, con imágenes provisionales: los cuatro finales de la cuenta (tres escondites y agotarla), con y sin `vispera_rapida`, las tres decisiones del beat de Miku, la apertura con `promesa`, el visor de la Galería y la cuenta en la variante táctil; ninguna línea de la víspera sin música. **Android: sin comprobar** (M7n). El fondo `bg_sala` y los 4 CG llegaron en A28 (30/12) |
| G12 | Cumpleaños 2 (momentos de las cinco) | F2 | G11, M01a, M01b | S5 | ✅ | **Escrito el mar 29** (Mov. 8 a 13). **Pulido el mié 30/12: 10.040 palabras sumando ramas**. El CG 46 quedó definido en el Mov. 13 y, en la tibia de su beat, Miku se entera de lo de la sal (Mov. 9). Lo que se pedía: **El pelo de Nino en la cocina (solo cálida):** CAP2_DEFINICION §9 «El pelo de Nino». Cobra los ecos de `atuendo_cap2`, `gesto_cap2` y los tres beats (CAP2_DEFINICION §9 y §12). Texto de minijuego de Yotsuba, Nino e Itsuki: §12 de cada `MJ_<H>_CAP2.md` (incluye tres líneas de fallo nuevas de Itsuki). **También los de Ichika y Miku** (M01b): tres líneas de fallo nuevas de Ichika, la entrada de Miku según su beat y decidir si en la tibia se entera de lo de la sal. Y la llegada de Nino, de la calle comercial a la cocina |
| A14a | CG del beat de Yotsuba (2) | F3 | G07 | S5 | ⬜ | `cg_yotsuba_calendario` (Llegada) y `cg_yotsuba_lista` (Grieta), en `images/cg/cap2_beats/` |
| M06 | Minijuego de Ichika | F3 | M01b, M02 | S5 | ✅ | **M06a hecha el mar 29/12:** `i2` en `10_mj_ichika_cap2.rpy` (`MJ_ICHIKA_CAP2.md`), en los tres niveles, con los nueve horarios, el cambio de difícil, la regla A, `i2_autocomprobar()` y en Extras. Fondo `bg_salon_actos_una_luz` (A07). Cada actividad dura media hora, de 4:00 a 6:00. Probado en PC (ficha §13; `jump mj_probar_ichika_cap2`). **M06b hecha el mié 30/12:** textos revisados por Adrian (Ichika avisa en primera persona de lo suyo), tarjetas en dos filas, sala y cocina, cada una con su papel, nombres enteros en vez de dos letras, frases más altas, pistas de qué tocar en el primer intento y, tras un fallo, en rojo lo que dice el aviso. Los horarios, las soluciones y la dificultad no cambian. Las tres líneas de fallo (`MJ_FALLOS_CAP2`) son definitivas desde C07b. Con sus iconos (A26, 30/12). Enganchado en la fiesta desde C07b. Sin comprobar: Android real. Su inglés (94 cadenas), en TB-4 |
| G13 | Cumpleaños 3 + chat | F2 | G12 | S5 | 🟨 | Cobra `mc_motivo` (la pregunta de Maruo) y `chat_opcion` (el chat): son los dos ecos del Cap. 1 que aún no se leen. **La pregunta de Maruo va en un tramo marcado `[NUEVO]` para `cg_maruo_pregunta`** (unas 40 líneas por partida; por decidir en el PC2): Maruo de espaldas o de perfil lejano, a contraluz, junto a la ventana. El tramo tiene que funcionar sin el CG; si entra, su día se elige en el PC2 (no el dom 17); si no cabe, v1.3. Suma la escena de la madre (~1.000 palabras, solo con 3 de 3 beats cálidos), tras el reencuentro y antes de la foto (CAP2_DEFINICION §9). **`cg_tres_foto`:** en el reencuentro, Isanari saca esa foto en **todas** las rutas. El texto dice «nuestra profesora», para que no parezca la esposa de Isanari, y no revela que es la madre: eso lo descubre quien logra 3 de 3. La escena tiene que funcionar también sin el CG. **Lo que le llega de G12:** ya es de noche, están las cinco, Raiha y él en la sala (`bg_departamento_cumple_noche`), sin sprites y con la música puesta. Él lleva en el bolsillo la cucharita (2 o 3 beats cálidos) o el papel firmado por las cinco (0 o 1) **Leer antes SIEMBRAS_CAP2.md.** **Borrador completo el sáb 2/1, corregido por Adrian movimiento a movimiento; el pulido, dom 3.** Ocho movimientos (14 a 21), 8.975 palabras de diálogo y ~360 del chat, sumando ramas. Son bastantes más que las ~3.600 previstas con la escena de la madre: entraron el plato de Nino, los cinco regalos de Maruo, el abrazo y el recuerdo de los Uesugi. Detalle en CAP2_DEFINICION §9. |
| RV1 | Revisión narrativa · Yotsuba | F4 | G01–G12 | S5 | ✅ | Mié 30, día propio. Hecha el 30/12. 43 cambios. Siembras en SIEMBRAS_CAP2.md |
| C07 | Integrar cumpleaños 3 + chat | F3 | C07a, C07b, G13 | S5 | 🟨 | Lo demás se hizo en C07a (G11) y C07b (G12 y `cumple_mj`). Engancha la tarjeta de U15 que queda aquí: `cortinilla_cap2_fin` antes de `progreso_chicas` en `cap2_barra`. Los cinco minijuegos quedaron enganchados en C07b: el guion de G12 llama a cada uno con `CUMPLE_MJ_JUEGO[h]`, y el de Ichika ya está ahí desde M06a **Sáb 2/1: integrado el borrador de G13 y su chat**, con `cortinilla_cap2_fin` en `cap2_barra`, el cierre del álbum y los regalos de Maruo en la Galería. Probado en el PC (54 partidas de `cap2_cumple_g13` a `cap2_barra`, chat del Cap. 1 y partidas de la v1.1). Se cierra cuando se integre el pulido del dom 3. Falta Android (M7t). |
| C07a | Integrar G11 | F3 | G11 | S5 | ✅ | **Hecho el lun 28.** Adelanto de C07: `clima_cap2`, punto de control, dos cortinillas, álbum y regalos. C07 sigue el sáb 2 con G13 y el chat (G12 y `cumple_mj` se hicieron en C07b). Añadido al enganchar: `play music cumpleanos if_changed` tras `cortinilla_cap2_cumple` (la tarjeta para la música) y `bg_departamento_cumple` en `BG_LUGAR` (sin eso no salía la cinta del lugar). **Probado en el PC, en una copia:** los dos climas y siete combinaciones de ramas (salen las 834 líneas, ninguna pasa de dos renglones), el álbum, las cinco cajas con los cuatro valores de `escondite_cap2`, saltar el álbum, y «Atrás», guardar y cargar en mitad del álbum y de los regalos. **Falta:** Android (M7o) y escuchar la música y los sonidos. |
| C07b | Integrar G12 | F3 | C07a, G12, M03–M05, M07 | S5 | ✅ | **Hecho el mar 29/12.** Los seis momentos de la segunda parte, con `cumple_mj`, seis líneas de fallo nuevas (`MJ_FALLOS_CAP2`), dos fondos con su cinta y un punto de control al empezar. La condición del CG 46 ya va en el guion (Mov. 13). **Probado:** en el PC, en una copia: lint sin avisos nuevos (solo el arte que ya faltaba) y `revisar_continuidad.py` igual que antes; 25 partidas de `cap2_cumple_g12` a `cap2_barra` (las cinco en cálida, tibia, fría y sin cita con los tres beats en cálida, tibia y fría; beats mezclados y tres partidas de tres citas), con las 1.236 líneas de diálogo de G12 vistas y ninguna de más de dos renglones; los cinco minijuegos con su pantalla real, pero con el resultado puesto por el arnés (ganado limpio, con errores, saltado, perdido tres veces y todas las elecciones finales; en Yotsuba, tocando a Raiha); pudín con 2 o 3 beats cálidos y papel con 0 o 1; «Atrás», guardar y cargar antes y después de cada minijuego; el punto de control; capturas de la cocina a oscuras, el fondo negro, las seis en pantalla y la entrada de Nino desde la calle. **Falta:** Android (M7r) y escuchar la música. |
| RV2 | Revisión narrativa · Ichika | F4 | G03, G08, G11–G13 | S5 | ⬜ | Dom 3, día propio. La cita (G03) no se amplía: decidido el 19/12, ya tiene 2.648 palabras (CAP2_DEFINICION §13). Sí se añaden 2-3 líneas en la cálida (Mov. 6) según su rama del Cap. 1; Nino y Yotsuba ya lo tienen. El CG cálido NO se bloquea por el Cap. 1 Sumar sus filas a SIEMBRAS_CAP2.md. |
| T-UI | **Inglés sin diálogo: interfaz, minijuegos construidos y créditos** | F4 | U01–U06, M02–M06 | S5 | 🟨 | **Nuevo (12/12).** **Adelantada el vie 25/12** (232 textos). **M05, M07 y U15, hechos el dom 27** (adelanto de TB-4). **Cadena nueva de C06 (1, 28/12):** «¡[numero]!», la cuenta de Yotsuba (`vispera_cuenta`). **Cadenas nuevas de C07a (9, 28/12), a TB-4:** «El álbum de», «los cumpleaños», «¡¡Otro año juntas!!», «¡¡Pide un deseo!!», «¡Miku brilla!», «Fresas (antes)», «¡¡LAS CINCO!!», «Intento 6 de 6» y «¡Vivan los novios!» (`03_cap2_cumpleanos.rpy`). Los 17 mensajes de los chats del 5 de mayo son diálogo: van con el cumpleaños 1, en TB-2. **Cadenas nuevas de U14 (31, 29/12), a TB-4:** 27 títulos de las secciones de las hermanas (los del acuario de Nino y Yotsuba cambian: «Esta luz le queda bien» y «Hoy vienes porque sí»; sus traducciones viejas sobran en `tl/english/08_extras.rpy`), «Cinco de mayo», «CG», «Escenas animadas» y «El álbum de los cumpleaños». **Cadenas nuevas de A28 (4, 30/12), a TB-4:** los títulos de los CG de la víspera: «Los envolví yo sola», «Invitada especial», «¿Al acuario sin mí?» y «Esa cara no» (`08_extras.rpy`). Salen de líneas de la víspera: que su inglés coincida con el de TB-2. **Falta, todo a TB-4:** M06 (94 cadenas de `10_mj_ichika_cap2.rpy`, revisadas en M06b, 30/12) y las tres líneas de fallo de Itsuki y las tres de Ichika (C07b, ya con `_()`). Era del dom 3. Ninguna revisión lo toca. **Cadenas nuevas de U05 (10):** «5 DE MAYO», «29 días», «11 días», «CAPÍTULO 02», «La lista de invitados», «Primavera», «¿Qué eres tú para ellas?», «Tema del menú del Capítulo 2», «Canción original de Red Velvet» y «Cover de piano: Marco D. Piano Tutorial (YouTube), usado con permiso del autor». **Cadenas nuevas de U06 (3, 20/12):** «Para llegar a su final, ella necesita el 90 %», «Capítulo 2 · La lista de invitados» y «The Fifth Choice sigue en desarrollo: falta el Capítulo 3.» (el resto de U06 reutiliza cadenas que ya existen; U07 no trae texto). **Tarjeta de la v1.1 y easter eggs (14):** las 5 de `MENU2_FRASES`, `MENU2_SECRETO`, «¡Ya completaste el Capítulo 1!», «Tus decisiones siguen aquí. ¿Continuamos?», «Seguir al Capítulo 2», «Ahora no», «Jugar el Capítulo 1», «Para que el Capítulo 2 recuerde tus decisiones…» y las 2 líneas de `cap2_desde_v11` que no son del Evento 6 («¿Por cuál empiezo?» también necesita su entrada: es diálogo de otro label). **Cadenas nuevas de U11 (3, 21/12):** «Continuar», «Punto de control guardado» y «Seguir donde lo dejé» (la tarjeta reutiliza «Cargar» y «Ahora no»). **Del Cap. 1 (visto el 23/12):** «arrastrado», en el cuaderno del minijuego de Itsuki (`10_mj_itsuki.rpy`, `text "arrastrado":`), no lleva `_()` y sale en español en todos los idiomas, también en la v1.1 en inglés. **Minijuego de Itsuki (M04a, 22/12):** las cadenas de `10_mj_itsuki_cap2.rpy`, cuando Adrian revise los textos; las tres líneas de fallo, ya escritas (C07b, con `_()`). **Cadenas nuevas de U08 (5, 24/12):** los títulos de los collages en la Galería: «Medio segundo sin guion», «Yo sí tengo la cabeza fría», «El arroz y la sal», «La vuelta que no cuento» y «Antes de las presentaciones». **Cadenas nuevas de U13 (5, 24/12):** las notas de los collages de la víspera, que son también su título: «Dormir hasta el mediodía», «Un cuchillo que corte», «Quién inventó la lupa», «Se cuentan solos» y «Todo menos una línea». Caben ~22 caracteres por renglón, dos renglones. Salen de líneas de la víspera: que su inglés coincida con el de TB-2. **Cadenas nuevas de la cinta de lugar (6, 24/12):** «Calle comercial · Tarde», «Museo de historia · Al cierre», «Parque de diversiones · Atardecer», «Calle de puestos · Anochecer», «Acuario» y «Restaurante familiar» (los demás nombres reutilizan los del mapa de corcho). **Cadenas nuevas de U15 (3, 27/12):** «Cinco deseos», «5 de mayo» y «Fuera de la lista» (en `13b_cortinillas_album.rpy`; el resto de sus textos reutiliza cadenas que ya existen) |
| G14 | Interconexiones 1–3 | F2 | G02–G13, RV1, RV2 | S6 | ⬜ | Completas: 7.000 palabras **Leer antes SIEMBRAS_CAP2.md.** |
| G15 | Interconexiones 4–6 | F2 | G14 | S6 | ⬜ | Celos de la interc. 4: la misma condición que el beat de Ichika, con `marca_beat("ichika")` (CAP2_DEFINICION §4) **Leer antes SIEMBRAS_CAP2.md.** Los reclamos de las dos no visitadas van en la interconexión 6, una vez cada una. |
| M07 | Minijuego de Miku | F3 | M01b, M02 | S6 | ✅ | **M07a hecha el vie 25/12** (adelantada del mar 5): `m4` en `10_mj_miku_cap2.rpy`, en los tres niveles, con las nueve partidas, la regla A, `m4_autocomprobar()` y en Extras. El título cabe en la cinta. Fondo `bg_museo_sengoku` (A08). Probado en PC (`MJ_MIKU_CAP2.md` §13; prueba: `jump mj_probar_miku_cap2`). **M07b hecha el vie 25/12** (adelantada del mié 6): textos revisados, señales a 26 y motivos a 24, pista propia tras un fallo. Los chibis son los del Cap. 1 hasta A12. Sin comprobar: Android real. Su inglés, en TB-4; **cadenas nuevas o cambiadas (7):** «Abrir el horno para mirar», «Dejarla demasiado tiempo», «Sal en vez de azúcar», «Si fuera la sal, estaría salada. Y no lo está.», «Nino lo dejó así para su comida. Esta va a 160. Sin prisa.», «Nino cambió los frascos de sitio.», «Eso no fue. Cambia tu respuesta.» |
| A19 | `cg_raiha_tanque`, `cg_yotsuba_raiha`, `cg_foto_acuario`, `cg_tren_acuario` + fondo del acuario | F3 | G01 | S6 | ⬜ | Jue 7 (antes sáb 9). Antes, decidir la ropa del protagonista en `cg_foto_acuario` (CAP2_DEFINICION §13); la comparte `cg_tren_acuario`. **`cg_tren_acuario` [NUEVO] (aprobado el 24/12):** Raiha dormida sobre el brazo de él, plano muy cerrado, ventana al atardecer; en su mano, el celular con la foto de las cinco; de él, solo el brazo. Cubre las 10 líneas del tren en `cap2_ap_foto` |
| C08 | Integrar interconexiones + celos + eco de la fría | F3 | G14, G15 | S6 | ⬜ | Jue 7 |
| **RV6** | **Revisión narrativa · MC y secundarios** | F4 | G01–G15 | S6 | ⬜ | **Adelantada al vie 8** (antes mar 12). Es la que toca todo el capítulo: va primera del bloque B para que ninguna tanda de inglés quede expuesta Sumar sus filas a SIEMBRAS_CAP2.md. |
| C09 | Continuidad, `CAP2_DISPONIBLE`, partidas v1.1 (old-game) | F5 | C07, C08 | S6 | ⬜ | **Adelantada al vie 8** (antes mar 12). **Ya hecho (19/12):** la tarjeta «Seguir al Capítulo 2» para quien terminó el Cap. 1 en la v1.1 (CAP1 §9). Falta probarla con la build v1.1 publicada: terminar allí, instalar la nueva encima y seguir (PC y Android). **Añadido el 22/12:** (1) **guardar el estado del Cap. 2 para el Cap. 3** (`persistent.cap2_estado`, como `guardar_estado_cap1`): si la v1.2 sale sin esa copia, quien la termine llegará al Cap. 3 sin sus decisiones, como pasó con la v1.1; (2) el rol de créditos del Cap. 2 (`cap2_creditos`, hoy un marcador; su texto va en `16_creditos.rpy` como `sub`/`linea`/`nota`/`enlace` y la label solo lo muestra, GUIA_UI); (3) el «Continuará» del Cap. 1 dice «Capítulo 2 · En desarrollo» y «faltan el Capítulo 2 y el Capítulo 3»: cambiarlo cuando `CAP2_DISPONIBLE` sea True (texto nuevo para TB-4); (4) cargar una partida de la v1.1 publicada guardada en el menú de la azotea del prólogo (el 1/12 falló una) **Adelanto (§5 bis), mar 29:** solo el punto (4). |
| A22 | Fondo del restaurante familiar (`bg_restaurante_familiar`) | F3 | G08 | S5 | ⬜ | Dom 3, con los CG del beat de Ichika (antes jue 7). `images/bg/cap2_beats/restaurante_familiar.webp`; descripción en la cabecera de `03_cap2_beat_Ichika.rpy` |
| A23 | **Sprites del menú del Cap. 2 (5) + fondo con cerezos** | F3 | U05, A01–A05 | S7 | ⬜ | **[NUEVO] (19/12).** Vie 15, por la tarde. **Los sprites son obligatorios y de cuerpo completo, hasta los zapatos** (decisión de Adrian, 19/12): los `c2_neutral` de hoy, cortados bajo la rodilla, son solo provisionales. Cinco sprites con la ropa de calle, más alegres que los `c2_neutral` (Adrian los ve serios), y un fondo de primavera con cerezos, 1920×1080 (solo el fondo es prescindible: queda el parque). Especificación en GUIA_ARTE §10. Se integra en P01 (sáb 16) |
| A14b | CG de los beats de Ichika y Miku (4) | F3 | G08, G09 | S5 | ⬜ | Miku, sáb 2; Ichika, dom 3, después de RV2 (antes jue 7). Los de Miku van antes de RV3: esa revisión cuenta con lo que se ve en ellos. Completo: ya no se recorta a 2. Ichika: `cg_ichika_mantel` (Llegada) y `cg_ichika_cuadro` (Grieta), en `images/cg/cap2_beats/`. Miku: `cg_miku_quemado` (Llegada) y `cg_miku_tenedor` (Grieta), en `images/cg/cap2_beats/` |
| RV3 | Revisión narrativa · Miku | F4 | G15, RV6 | S6 | ⬜ | Sáb 9, día propio. Ampliar su cita de 2.385 a ~2.500 palabras (~115; CAP2_DEFINICION §10). Decidir también el fondo del Sengoku cuando el texto dice «cerámica» y «en la puerta» (§13). Añadir 2-3 líneas en la cálida (Mov. 6) según su rama del Cap. 1; el CG cálido NO se bloquea por el Cap. 1 Sumar sus filas a SIEMBRAS_CAP2.md. |
| TA-1 | **Inglés: apertura + cita y beat de Yotsuba** (~8.000) | F4 | RV1, RV6 | S6 | ⬜ | **Nuevo (12/12).** Sáb 9 |
| A11 | Chibis de Yotsuba, Itsuki y Nino (15) | F1 | A01, A04, A05 | S6 | ⬜ | Dom 10. 5 expresiones: ya no se recorta a 3. A `images/chibis/cap2/` (GUIA_ARTE §12): el mapa del hub los usa solos |
| RV4 | Revisión narrativa · Nino | F4 | G15, RV6 | S6 | ⬜ | Dom 10, día propio. **DECISIÓN PENDIENTE:** si su cita pasa de 2.472 a ~2.500 palabras (CAP2_DEFINICION §10). Las tres líneas del verdulero sobre su pelo corto ya están puestas (27/12; §9 «El pelo de Nino»); su inglés va con la cita, en TB-1 Sumar sus filas a SIEMBRAS_CAP2.md. |
| TA-2 | **Inglés: cita y beat de Ichika + víspera, Mov. 1-5** (~9.400) | F4 | G10, RV1, RV2, RV6 | S6 | ⬜ | **Nuevo (12/12).** Dom 10. El cuerpo de la víspera (~4.400) entra aquí (decidido el 24/12): solo hablan el MC, Raiha, Yotsuba e Isanari, revisados en RV1 y RV6 |
| RV5 | Revisión narrativa · Itsuki | F4 | G15, RV6 | S7 | ⬜ | Mar 12, día propio. Última revisión. Añadir 2-3 líneas en la cálida (Mov. 6) según su rama del Cap. 1; el CG cálido NO se bloquea por el Cap. 1 Sumar sus filas a SIEMBRAS_CAP2.md. El collage de la víspera dice «Un sábado quedamos» y no vale si su cita es la tercera. |
| TB-1 | **Inglés: citas de Miku y Nino + beat de Miku** (~8.000) | F4 | RV3, RV4 | S7 | ⬜ | **Nuevo (12/12).** Mar 12 |
| G16 | Cierre de las revisiones y congelación del español | F4 | RV1–RV6 | S7 | ⬜ | Mié 13 = PC3 |
| TB-2 | **Inglés: cita de Itsuki + collages de la víspera + cumpleaños 1** (~9.700) | F4 | RV5, G16 | S7 | ⬜ | **Nuevo (12/12).** Mié 13. El cuerpo de la víspera va en TA-2 (24/12); aquí, solo sus collages (~3.000) |
| A12 | Chibis de Ichika y Miku (10) | F1 | A02, A03 | S7 | ⬜ | Jue 14. Misma carpeta que A11 |
| A13 | Maruo, 2 sprites + Raiha `emocionada` + chibi de Raiha + iconos de «El juego de las cinco» | F5 | A17, solo si sale antes | S4 y S7 | 🟨 | **A13a ✅ (jue 24):** Raiha `emocionada`, su chibi y los 4 iconos. **A13b, jue 14:** los 2 sprites de Maruo; su cara es la que usan A17 y A20, salvo que A17 salga antes: entonces la copian de él (§3). |
| TB-3 | **Inglés: cumpleaños 2 y 3 + chat** (~19.400) | F4 | G16 | S7 | ⬜ | **Nuevo (12/12).** Jue 14 **Aviso (2/1):** G12 tiene 10.040 palabras y G13, ~9.340. Al ritmo medido (9-10.000 por sesión) son dos sesiones, no una. Decidir en el PC2. Los mensajes del chat de medianoche (Mov. 21) son diálogo y van aquí. |
| TB-4 | **Inglés: interconexiones + huérfanas + interfaz y minijuegos nuevos + revisor** | F4 | G16, T-UI, M05–M07, U15, G12 | S7 | 🟨 | **Nuevo (12/12).** Vie 15 → **inglés completo (PC4)**. Absorbe lo que era T06. **Adelanto hecho el dom 27 (§5 bis):** la interfaz de M05, M07 y U15 (196 cadenas; sin diálogo). **Falta:** (1) el minijuego de Ichika (M06: 94 cadenas de `10_mj_ichika_cap2.rpy`, revisadas en M06b, ya se pueden traducir; sus frases llevan la hora en `{}` y los avisos de Ichika van en primera persona); (2) las seis líneas de fallo nuevas de Ichika e Itsuki (`MJ_FALLOS_CAP2`, C07b), después de RV2 y RV5, y el lugar «Departamento Nakano · Noche»; (3) interconexiones, final malo y huérfanas; (4) **repasar las frases que dicen Miku y Nino, después de RV3 y RV4.** Miku (`10_mj_miku_cap2.rpy`): «Está salada.», «No sabe a nada.», «De sabor, bien.», «Falta el cartel.» y los 8 motivos. Nino (`10_mj_nino_cap2.rpy`): «Bien. Siguiente.», «Tsk.», «Ya está. Sírvelas.», «¿Para quién es la última?» y su nota «Una cucharada de miel. La que me salga.» **29/12 (pulido de G11):** cambiaron tres avisos de Y3, ya en inglés. **Cadenas nuevas de C07 (2/1), que no son diálogo:** «{} cambió el nombre del grupo a «{}»», los seis nombres del grupo, «6 de mayo», «Luz: papá», «Cámara: Isanari», «¿Qué le regalamos?» (también es el título de la escena del cierre en la Galería), las cinco ideas de regalo, «Él: «Otro como el de hoy»», «15 de abril», «¡¡Faltan 344!!» y el lugar «Calle comercial · Noche». |
| A16 | CG del cumpleaños (mesa + foto ×3: invitado, amigo y final malo) | F3 | G11, G13 | S7 | ⬜ | Sáb 16. `cg_cumple_mesa` ya tiene escena (G11, Mov. 2). La mesa y las dos fotos del cumpleaños, provisionales hasta A33. La foto del final malo, fija: las cinco con Raiha, sin él; solo en la variante B La foto de hoy ya tiene escena (G13, Mov. 19): 26 líneas. Las cuatro esquinas del álbum tapan un 20 % de cada lado: sin caras ahí. |
| A15 | Fondo del acuario (con A19) + departamento decorado | F3 | G01, G11 | S7 | ⬜ | A15b (departamento) el sáb 16, con su versión de noche (`bg_departamento_cumple_noche`, G12; hoy, el departamento al anochecer) |
| T07 | Pase de lectura del inglés | F4 | TB-4 | S7 | ⬜ | Sáb 16. Es la fuente del ruso y del turco |
| P01 | Checklist de rutas + pruebas automáticas | F5 | C09, TB-4 | S7 | ⬜ | Sáb 16. Incluye integrar A23 en el menú y comprobar que se ven los zapatos de las cinco (rutas y medidas de `06b_menu_cap2.rpy`, GUIA_ARTE §10). Pulsar la cinta «Capítulo 2» del menú del Cap. 1 y ver salir el álbum al volver tras la apertura (27/12, solo visto en pantalla). Revisar en el juego los tres fondos por Transform pendientes (`una_luz`, atardecer del parque y `_cierre` del museo; CAP2_DEFINICION §13) **Adelanto (§5 bis), sáb 2:** solo las pruebas automáticas de rutas de lo que ya existe. |
| A20 | CG del reencuentro de Maruo e Isanari + `cg_tres_foto` [NUEVO] | F3 | G13, A25 y la cara de Maruo (A17 o A13b) | S7 | ⬜ | Dom 17. **Los dos, candidatos hasta cerrar la lista (A33, 30/12).** Los CG de la víspera pasan a A28. **`cg_tres_foto`:** foto vieja de Maruo e Isanari de estudiantes, con su profesora (la madre de las quintillizas) en medio. Compuesta por figuras, como `foto_familiar` del Cap. 1. Va la última, con las tres caras ya aprobadas (§3). Si no sale en 3 tandas, v1.3 Escritas las dos escenas (G13, Mov. 15): 22 y 17 líneas. |
| A17 | `cg_maruo_reunion` rehecho | F5 | — (A13 solo si no se adelanta) | S7 | ⬜ | Dom 17. Conservar el encuadre (sale en escenas ya publicadas) y corbata azul lisa. La cara, la de sus sprites; si se adelanta, la fija este CG (§3). **Adelanto el mar 5 de enero, en ChatGPT, con límite el mié 13, antes de A13b**; si no sale, se queda el dom 17 |
| P06 | Beta cerrada (build privado + guía de prueba) | F5 | P01, T07, A16, A20, A28 | S7 | ⬜ | Dom 17 → beta del 17 al 19 (§8). **Sale con el juego completo, sin placeholders** |
| P02 | Reportes de la beta + checklist jugada | F5 | P06 | S8 | ⬜ | 19 y 20 de enero, con su inglés |
| X02 | Integrar ruso, turco y voces del Cap. 1 recibidos | F5 | Corte 08/01 | S8 | ⬜ | **Movido al mar 19** (antes sáb 16). **Ruso (01/01):** segunda entrega integrada y revisada, lista para la build privada (plan de traducción, R4). Antes: primera pasada adelantada al 23/12; queda la segunda entrega y la build privada (PLAN_TRADUCCION, R4). **Turco:** 3 archivos ya integrados según llegan (T2, T2b, T2c); faltan los demás |
| D03 | CHANGELOG v1.2 + GUIA_UI + MARCO_COMUN + CAP2_DEFINICION | F6 | P02 | S8 | ⬜ | |
| P05 | Encuesta del Cap. 2 en ES y EN | F6 | — | S8 | ⬜ | |
| P03 | Builds + prueba en Android real | F6 | P02, X02 | S8 | ⬜ | |
| P04 | Lanzamiento v1.2 (itch.io, devlog) + R08 (reel) | F6 | P03 | S8 | ⬜ | Vie 22 |
| G17 | Final malo del Cap. 2 (A, B y cierre común) | F2 | G13 | S6 | ⬜ | **30/12:** cada variante remata distinto (CAP2_DEFINICION §2): la A, sin foto; la B, con ella. `cg_final_malo_sala`, tramo de unas 11-13 líneas como mínimo. **Nueva (21/12).** Lun 4, pulido el mar 5 (confirmado el 22/12). Sustituye a las interc. 4 y 6, así que no espera a G15. Su inglés, en TB-4. ~1.800 palabras (CAP2_DEFINICION §2). Antes de RV6 (8 ene), para que la vea, y del congelado **Leer antes SIEMBRAS_CAP2.md.** |
| C10 | Integrar el final malo + los premios de los beats + las tarjetas de Finales | F3 | G17, C07, C08 | S6 | ⬜ | **Nueva (21/12).** Vie 8, antes de C09 (confirmado el 22/12). `final_malo_cap2` y saltos tras la cita 2 y la 3; engancha la tarjeta del final malo (`cortinilla_cap2_malo`, U15); condición de la escena de la madre (la del CG 46 ya está en G12, Mov. 13: `mj_beats_calidos() >= 2`). Extras: la tarjeta del Cap. 1 agrupa sus dos despidos (sin perder lo desbloqueado en la v1.1) y la segunda pasa al Cap. 2. Títulos nuevos a TB-4 **Adelanto (§5 bis), mar 29:** solo las tarjetas de Finales. |
| A24 | CG 46, `cg_cumple_pudin` (premio de 2 de 3 beats) | F3 | G12 | S7 | ⬜ | **Candidato hasta cerrar la lista (A33, 30/12).** **Nueva (21/12).** Mar 12 (confirmado el 22/12). **Escena escrita (G12, Mov. 13), 20 líneas; lo que se ve está en su comentario.** Al final de G12, las cinco le tienden un pudín con cucharita de plástico; sin velas y sin volver a contar la historia de los pudines. |
| A25 | `cg_madre_foto` (premio de 3 de 3) | F3 | — | S4 | ✅ | **Nueva (21/12). Hecha el jue 24.** Rena con las cinco de niñas, en una sala de tatami el 5 de mayo. Compuesta: fondo, Rena sola y las cinco en grupo. Tandas: fondo 1, niñas 1, Rena 2; una pasada en ChatGPT para quitarles el flequillo a las niñas. Prompts, keepers y lecciones en FICHAS §2bis; **lo que se ve, en CAP2_DEFINICION §9** (G13 escribe mirando el CG). Composición: `herramientas/componer_madre_foto.py`. **Falta:** apuntar las semillas en FICHAS (están los ID de PixAI del fondo y de Rena). A la Galería la lleva U14 |
| A26 | Arte de los minijuegos de Miku (9) e Ichika (10) | F3 | M01b | S6 | ✅ | **La castella de Miku, hecha el vie 25/12** (13 archivos en `images/mj_m4/`; ficha §11). **Los iconos de Ichika, hechos el mié 30/12** (adelantados del vie 8): 10 en `images/mj_i2/`, elegidos entre 40 renders y vistos en el juego. **[NUEVO] (23/12).** Primero **la castella de Miku** (`images/mj_m4/`, 512×512: 3 por fuera y 6 por dentro; la negra y la pálida salen por código) y después **los iconos de Ichika** (`images/mj_i2/`, 256×256). Listas en la §11 de cada ficha. Los dos minijuegos funcionan sin ellos y los usan al soltar los archivos. **29/12:** el de Ichika ya está programado (M06a) y probado con iconos de mentira; en la tarjeta se ven a 64×64 desde M06b. Prompts en la §11 de la ficha |
| A27 | Fotos de los seis puestos para el minijuego de Itsuki | F3 | M04a | S4 | ✅ | **[NUEVO] (23/12), pedido por Adrian.** Mié 23, junto a M04b. `images/mj_it2/<clave>.webp` (512×512): `bolitas`, `bollos`, `fideos`, `maiz`, `pastelitos`, `pinchos`. En el juego: salen en el repaso y en la tarjeta de cada puesto (si faltara una, solo texto). LoRA de las quintillizas a 0.3. Prompts en `MJ_ITSUKI_CAP2.md` §11 |
| A28 | **Arte de la víspera:** `bg_sala` + 4 CG (`cg_vispera_regalos`, `_invitacion`, `_entrada`, `_camara`) | F3 | G10 | S5 | ✅ | **Hecho el mié 30/12.** 7 tandas (una por pieza) y **37.800 tokens**, sin arreglos de manos; una edición en ChatGPT (Isanari). `images/bg/sala.webp` e `images/cg/cap2_vispera/`; compuestos con `herramientas/componer_vispera/`; prompts, keepers y lecciones en FICHAS §2bis. `bg_sala` sale también en dos escenas del Cap. 1, solo la línea `scene`: `02_cap1_conexiones.rpy` (el sobre del banco) y `02_cap1_final_malo.rpy` (llega a casa tras el despido temprano, con `bg_sala temprano`). El reloj de la sala sigue la hora del texto: 8:54, 9:35 y 9:55 en la víspera (`sala_hora`) y 6:55 en el despido temprano. Títulos puestos en la Galería. Probado en el PC, en una copia: la víspera entera con los tres escondites y con la cuenta agotada, los CG en la Galería, la cinta de lugar en las dos escenas del Cap. 1 y partidas guardadas antes del cambio (dos, hechas con la build v1.1): cargan; las guardadas en la primera línea de esas dos escenas vuelven una línea atrás. **Android: sin comprobar** (CHECKLIST M7s) |
| A30 | CG de G11: `cg_cumple_velas`, `cg_regalos_abiertos`, `cg_cumple_puerta`, `cg_cumple_banquito` y `cg_cumple_llaveros` | F3 | G11 | S6–S7 | ⬜ | **[NUEVO] (28/12).** Candidatos, en ese orden: primero los que salen en todas las partidas. Cuáles entran y qué día, en A33 (dom 3) |
| A31 | CG individuales del cumpleaños (5, `cg_<h>_cumple`) | F3 | G12 | S6–S7 | ⬜ | **[NUEVO] (28/12).** **Las cinco escenas ya están escritas (G12)**, antes del minijuego de cada una y solo con cita cálida: entre 20 y 25 líneas cada CG, con lo que se ve en su comentario. Se deciden en el PC2 |
| A32 | Fotos del álbum (5) | F3 | G11 | S6 | ⬜ | **[NUEVO] (28/12).** PixAI, 960×540, `ui/album/cumple_foto_1..5.webp`. Las cinco con 13, 14, 15, 17 y 16 años. No cuentan como CG |
| A33 | **Lista final de los CG del cumpleaños** (17 sitios, hasta los 27 de la sección) **+ `cg_final_malo_sala`** | F3 | G13, G17 (y G15, si sobran sitios) | S5–S6 | ⬜ | **[NUEVO] (30/12), pedido por Adrian.** Dom 3, con G13 pulido: se repasa el cumpleaños entero (G11, G12 y G13), se apuntan las escenas con peso que piden un CG (unas 17 líneas como mínimo desde G13, antes 11-13; el máximo depende de la escena; nada de relleno) y se cierra su lista. **Si sobran sitios:** opcionales para las interconexiones (G14, G15), con el mismo criterio; se decide el vie 8, tras RV6. Si no lo piden, quedan libres. Los que ya tienen nombre (A16, A20, A24, A30, `cg_maruo_pregunta`) entran como candidatos y pueden caer. `cg_madre_foto`, ya hecho, ocupa uno. Los 5 individuales (A31) no cuentan aquí. Al cerrarla: pasarla a `LISTA_CG.md`, a `GALERIA` (`08_extras.rpy`, con «???», junto con `cg_final_malo_sala`) y a CAP2_DEFINICION §11, y dar día a cada uno. Primera tanda, sáb 9 **Para decidir el dom 3, de G13:** `cg_uesugi_restaurante` entra **fijo** (Adrian, 2/1). Candidatos: `cg_reencuentro`, `cg_tres_foto`, `cg_maruo_abrazo` [NUEVO], `cg_maruo_pregunta` y la foto de hoy en sus dos climas. Desde G13, el mínimo que pide Adrian es de unas 17 líneas por CG; en G11 quedan dos más cortos, `cg_cumple_banquito` (12) y `cg_cumple_llaveros` (11). |
| D05 | Instrucciones del Proyecto en claude.ai | — | — | — | ✅ | **Nueva (21/12).** Manual (Adrian): 9 finales, final malo del Cap. 2 y premios de los beats |
| U11 | **Puntos de control automáticos + «Continuar» en el menú** | F1 | V01, U05 | S4 | ✅ | **Nueva (21/12), petición de un jugador. Hecha el 21/12.** **Arreglo final (21/12, tarde):** al cargar el punto del fin del prólogo o de una tarde, Ren'Py retrocedía «greedy» hasta la última línea y repetía la cortinilla o el sello; esa animación apagaba `after_rollback` y el punto guardaba y avisaba otra vez. Ahora el punto guarda con `_greedy_rollback = False` (con `default`, para que entre en la partida) y la carga vuelve solo al punto; la marca `_PCCargada` se quitó (GUIA_RENPY §3). APK de prueba con el arreglo: `Desktop/TFC_U11_prueba.apk` (sustituye al de la mañana). **Cambio de Adrian:** «Continuar» no es un botón más: con alguna partida, sustituye a «Cargar» y abre una tarjeta con la captura de la más reciente, «Seguir donde lo dejé», «Cargar» y «Ahora no»; sin partidas el menú no cambia. **Probado en PC (testcases, repetidos con el arreglo final):** carga justo después del punto, sin guardar ni avisar otra vez, en los 7 sitios (prólogo, apertura, tarde 1, Evento 6, apertura y cita del Cap. 2, y una partida de la v1.1 a mitad del Cap. 1 que llega a la tarde 1); «Atrás» y volver a avanzar no guarda otra vez; Replay no guarda; saltando guarda sin aviso; Transiciones apagado, aviso fijo; la tarjeta en los dos menús. El punto del cierre, al cargarlo, va directo a «Continuará» (Ren'Py no repite el rol: las pausas con tiempo no se repiten al cargar). **Sin comprobar:** tardes 2 y 3 (mismo código que la 1), el inicio del cumpleaños y el cierre del Cap. 2 (C07/C08). **Android real (APK de prueba, 21/12): las 6 pasan en el móvil de Adrian:** (1) partida nueva → pasar el prólogo, ver el aviso → cerrar la app a la fuerza desde recientes → abrir: el menú dice «Continuar» → «Seguir donde lo dejé» sigue tras el prólogo; (2) lo mismo tras la tarde 1, en mitad de una línea siguiente; (3) guardar a mano después de un punto → «Continuar» carga esa; (4) «Cargar» de la tarjeta abre la página de siempre con «A»; (5) una partida de la v1.1 del móvil carga y llega al siguiente punto; (6) el aviso no tapa nada en pantalla pequeña. **Original:** Guarda solo, sin pregunta, en la página «Auto»: Cap. 1 (fin del prólogo, fin de la apertura, tras cada tarde, inicio de la semana de exámenes, cierre) y Cap. 2 (fin de la apertura, tras cada cita, inicio del cumpleaños, cierre). Aviso en una esquina, «Punto de control guardado», con el estilo de cada capítulo. «Continuar» en los dos menús carga la partida más reciente. Nada en Replay, minijuegos ni animaciones. Lo que aún no existe del Cap. 2 (cumpleaños, cierre) se engancha con una línea en C07/C08. **Antes de T-UI (3 ene)** para que entren sus 2 cadenas; si no, en TB-4. Casos de prueba en Android real el mismo día |
| U12 | **El cuarto del MC de día** | F1 | — | S4 | ✅ | **Hecho el mié 23.** `bg_cuarto_mc_dia` (`images/bg/cuarto_mc_dia.webp`), editado por Adrian en ChatGPT: superpuesto con el de noche, nada se mueve. Lo usan los cinco `scene` del domingo del acuario (`03_cap2_apertura.rpy`: raiha, dormir, grupo ×2 y promesa). Revisados todos los `scene bg_cuarto_mc`: en el Prólogo y el Cap. 1 todas las escenas del cuarto son de noche, también el sábado del chat («Pasé el día…», «Duerman bien»), así que no cambian. **Para C06/C07:** de día, `bg_cuarto_mc_dia`; de noche, `bg_cuarto_mc`. Lo que se pidió: **[NUEVO] (21/12), idea de Adrian.** Hay escenas de día en su cuarto y `bg_cuarto_mc` es de noche (ventana oscura, luces de la ciudad, lámpara y plafón encendidos). **Adrian:** edita el fondo en ChatGPT para que sea igual pero de día (mismo cuarto, mismo encuadre, mismos objetos; luz de mañana, lámparas apagadas), sin rehacerlo. **Code (mié 23, si no el jue 24):** normalizar a 1920×1080 webp y comparar con el de noche (que nada se mueva), `image bg_cuarto_mc_dia`, su entrada en la cinta de lugar de `07_ui.rpy` con el mismo texto (sin cadenas nuevas) y revisar los 33 `scene bg_cuarto_mc` (prólogo, Cap. 1, apertura del Cap. 2, cortinillas, chat) para cambiar los de día. Solo líneas `scene`: el texto congelado del fandub no se toca. Antes de C06/C07, para que las escenas nuevas del Cap. 2 nazcan con el fondo correcto |
| U13 | **Los collages de la víspera (5)** | F1 | U08 | S4 | ✅ | **[NUEVO] (22/12), idea de Adrian. Hecho el jue 24** (`collage_album_*`, `07b_collage.rpy`; `visor_collage` con `album=True`, `08_extras.rpy`; GUIA_UI §4). Salto de prueba: `jump collage_album_prueba`; enganchados en la víspera en C06 (28/12). La Galería pasa de 61 a 66 cuadros. Probado en PC con la víspera enganchada en una copia: las 5 con 4 y 5 fotos, saltar, Transiciones apagado, sin cita, rollback, guardar y cargar, y una provisional que cambia al soltar su CG; los del Cap. 1, idénticos. **Android: sin comprobar.** Un collage por hermana, en estilo álbum. Existen los cinco, pero solo se abre el de una hermana con cita en el Cap. 2: 3 de 5 por partida; sin cita, solo sus líneas. Itsuki, Miku y Yotsuba se saltan con `vispera_rapida`. Cada página: su mundo (escenario, mantel, biombo, parque, puestos), ella como pegatina con la imagen del mapa del corcho (A21), washi de su color, nota a mano y `with pagina`; el primer diseño, papel neutro, lo descartó Adrian. 4 fotos fijas (acuario + cita, y el beat en Yotsuba, Ichika y Miku) y la 5.ª si la cita fue cálida; lista en CAP2_DEFINICION §3. Reutiliza la lógica de `07b_collage.rpy`; los del Cap. 1 no cambian. **Sin arte nuevo**, pero hay fotos que llegan después: Nino e Itsuki el 26 y el 27 (A09, A10), y las de los beats, Yotsuba el sáb 2 (A14a), Ichika y Miku el jue 7 (A14b); hasta entonces, provisionales. Su texto va en el guion de la víspera y se traduce con ella (TB-2). **Galería (decidido el 22/12):** un cuadro más por hermana en su página del Cap. 2, con el mismo visor que U08. **Títulos (Adrian, 24/12):** «Dormir hasta el mediodía», «Un cuchillo que corte», «Quién inventó la lupa», «Se cuentan solos» y «Todo menos una línea»; su inglés, en T-UI. **Desde U14 (29/12)** están en «Capítulo 2 · Escenas animadas», no en la página de cada hermana |
| U14 | **La Galería del Cap. 2** | F1 | U08, U13 | S5 | ✅ | **Hecho el mar 29/12**, a petición de Adrian (estaba el mié 6, tras el PC2). Reparto de `LISTA_CG.md`: Ichika, Miku y Yotsuba, 9 CG del Cap. 2; Nino e Itsuki, 7. Los collages de la víspera salen de sus secciones; los del Cap. 1 se quedan. «Capítulo 2» se despliega en «CG» (22, hasta 27) y «Escenas animadas» (9, no cuentan en el total). Lo no visto o sin dibujo sale como «???» (`galeria_vista`). Títulos elegidos por Adrian para los 31 CG con arte. El álbum y los regalos se reviven con `visor_escena`. **Probado en el PC:** ratón, teclado, toque simulado y una partida hecha con la build publicada de la v1.1 (conserva sus 56 cuadros y carga). **Falta:** Android (M10c, M10d). **Queda para después del PC2:** ajustar las filas del cumpleaños en `GALERIA` y `LISTA_CG.md` si la lista cambia, y poner título a cada CG cuando llegue su dibujo (`$ galeria_autocomprobar()` avisa del que falte) |
| U20 | **Chat individual** | F1 | C07a | S6 | ⬜ | **[NUEVO] (28/12).** Mar 5. El celular de una sola hermana, con el aspecto del chat de grupo. Sustituye a `chat_privado_ver`, provisional. Lo usa la llegada en clima `invitado` |
| U21 | **El álbum de los cumpleaños** | F1 | C07a, A32 | S6 | 🟨 | **[NUEVO] (28/12).** Integrado en C07a (28/12) y probado en el PC con las fotos provisionales; pulido el mar 5. El hueco se llena en G13 (Mov. 19) y el álbum se cierra en el Mov. 21, después de una página nueva: la del 15 de abril (`album_cumple_siguiente.webp`, `album_cumple_final`). Se revive desde la Galería (U14) |
| U22 | **Los regalos se abren** | F1 | C07a | S5 | 🟨 | **[NUEVO] (28/12).** Cinco cajas, con el daño según `escondite_cap2`. Integrado en C07a (28/12) y probado en el PC: las cinco cajas y los cuatro daños. Se reviven desde la Galería (U14). Falta Android. Prueba: `jump regalo_prueba` **Sáb 2/1:** se suman los cinco regalos de Maruo (Mov. 16), que se juntan con los de él (`regalo_papa`, `regalo_mitad`, `regalo_diez`), y un sonido distinto al abrir cada regalo (`REGALO_SFX`). Prueba: `jump regalo_papa_prueba`. |
| U23 | **Ending del Cap. 2** | F1 | G13 pulido | — | ⬜ | **[NUEVO] (2/1).** Idea de Adrian. **Plan aprobado el 2/1; falta ponerle día (PC2).** Dentro del motor, no en vídeo, 65 s. **Música:** `main_theme_2` desde 2:15,9 hasta el final y, por su bucle, ~9,5 s más (de 1:11,5 a 1:21), con 4 s de apagado (`<from 135.9 loop 71.54>`). El archivo acaba a las 3:11,5 sin final propio. Medido con Earshot y elegido por Adrian. Como el tema ya suena en el chat del Mov. 21, se apaga al cerrarlo para que el ending empiece limpio. **Montaje (segundos del ending):** 0-22, parte suave: la foto ya pegada y la página del 15 de abril, renglón a renglón (hoy ~20 s); 22-24, casi silencio: el hueco vacío de la foto que falta; 24, entra el estribillo: el acuario y las tres citas de la partida; 44, el punto más fuerte: la foto de hoy, en grande; desde 55, baja: se cierra la tapa con «Fin del capítulo». **Sustituye** al final de `album_cumple_final` y a la tarjeta suelta `cortinilla_cap2_fin` de `cap2_barra`: así el álbum se cierra una sola vez. **Galería:** ocupa el 9.º cuadro, en lugar de `cap2_album_cierre`; con música, y recordando las citas de la última partida. **Arte:** solo falta la foto de hoy (A16); se puede montar con la provisional |
| U15 | **Las cortinillas que faltan del Cap. 2 (5)** | F1 | U02, U05 | S4 | ✅ | **[NUEVO] (22/12), aprobada por Adrian.** Dom 27, detrás de M05b; antes de C07 (sáb 2) y de T-UI (dom 3), donde entran sus textos. Son las tarjetas del Cap. 1 sin equivalente, en estilo álbum y sin arte nuevo, en `13b_cortinillas_album.rpy` junto a `cortinilla_cap2_inicio`: **Encuentro** (al salir del mapa hacia cada cita: la polaroid del plan, washi y color de la hermana, su nombre y el lugar; una sola para las cinco, corta), **Cumpleaños** («5 de mayo», con las cinco), **Fin del capítulo** (la página del álbum que se cierra, antes de `progreso_chicas` en `cap2_barra`) y **Final malo** (los huecos vacíos, en gris y sin sonido, como la del Cap. 1). Un clic las corta; saltando o con Transiciones apagado no salen. Encuentro se engancha ese día en `cap2_hub`, cuidando que no se pise con el `with pagina` que abre cada cita; Cumpleaños y Fin, en C07; Final malo, en C10. Claude propone los textos y Adrian los corrige. **Hecho el dom 27**, con los diseños y los sonidos aprobados por Adrian. Son **cinco**: a las cuatro se suma **«5 de mayo»** (`cortinilla_cap2_mayo`), la tarjeta del inicio cuya cinta «Primavera» cambia, como «Semana de exámenes» en el Cap. 1. Cumpleaños, Fin y Final malo se rehicieron para llenar la pantalla: las cinco `c2_radiante` con sus velas, un mural con los CG del capítulo y el departamento vacío en gris. La del inicio (U05) se rediseñó a juego, con papeles de primavera de los cinco colores. Encuentro, enganchada en `cap2_hub`. **Por enganchar:** en C07, `cortinilla_cap2_mayo` al abrir el cumpleaños, `cortinilla_cap2_cumple` («Cinco deseos») al sentarse a la mesa y `cortinilla_cap2_fin` antes de `progreso_chicas` en `cap2_barra`; en C10, `cortinilla_cap2_malo`. Receta en GUIA_UI §4. **Ajustes de Adrian, mismo día:** la del inicio pasa al final de la apertura y el menú del álbum no sale hasta terminarla (antes, el del Cap. 1 con la cinta «Capítulo 2», ya traducida), para no adelantar la ropa de calle; los jingles de los dos capítulos van en el volumen de Sonido. Sin comprobar: Android (M7j, M7k). **C07a (28/12):** «5 de mayo» y «Cinco deseos», enganchadas; quedan `cortinilla_cap2_fin` (C07) y `cortinilla_cap2_malo` (C10) |
| U16 | **Escribir en el chat** | F1 | U09, G13 | S4–S5 | 🟨 | **[NUEVO] (24/12), petición de jugadores.** El jugador escribe su mensaje en la barra: sale solo, letra a letra, y cada toque o tecla lo adelanta; al final, enviar. No es texto libre: son los mensajes del menú. **Sábado del Cap. 1: programado el jue 24**, sin texto nuevo y sin tocar líneas habladas (`chat_escribir`, `15_chat_grupo.rpy`; en el guion solo cambia el `$ chat_opcion` de las tres opciones); probado en el PC y en el teléfono de Adrian (24/12, M7f). **Chat del cumpleaños: programado el sáb 2/1** (G13, Mov. 21): `chat_escribir(opcion, mensaje, previos)` recibe el mensaje; sin esos dos argumentos hace lo del sábado del Cap. 1. Falta Android. |
| U17 | **Selector de idioma con banderas** | F1 | T-UI | S4 | ✅ | **[NUEVO] (25/12), fuera del plan.** En los dos menús principales y en Opciones, más la pregunta de idioma la primera vez que se abre el juego (`idioma_primera`, label `splashscreen`). `09b_idioma_y_guia.rpy`; GUIA_UI §4. Probado en PC; **Android real: sin comprobar** (CHECKLIST_PRUEBAS_EN §8 bis) |
| U18 | **Ocultar la interfaz** | F1 | — | S4 | ✅ | **[NUEVO] (25/12), fuera del plan.** Botón del ojo en el menú rápido. Probado en PC; **Android real: sin comprobar** |
| U19 | **Guía** | F1 | — | S4 | ✅ | **[NUEVO] (25/12), fuera del plan.** Sustituye a «Ayuda» y sale también en el celular. Probado en PC; **Android real: sin comprobar** |
| MJ-CG | CG de recompensa de los minijuegos (§7 bis, 5 CG) | F3 | G12 | — | ❌ | **Descartados el 27/12:** no caben en la cuadrícula 3×3 de la Galería (§7 bis). G12 ya no deja el hueco |
| ECOS+ | Más ecos de elecciones menores (§7 bis) | F2 | PC2 | S6 | ⬜ | **Se decide el 3 de enero solo por el guion:** entra si G09–G13, RV1 y RV2 están hechas. Si entra, se escribe antes del 8 de enero (que lo vea RV6) |
| X03 | Guiones del fandub del Cap. 2 | — | G16 + lote del Cap. 1 entregado | S7 o después | ⬜ | Sin fecha fija (27/12): no antes del 13 ene, con el español congelado; la avisa Adrian. Drive con una carpeta por personaje, Excel y PDF; emoción por línea (primer pase automático desde el sprite de cada show, revisado por Adrian). Voces en la v1.3 |
| PT1 | Preparar el portugués de Brasil | — | — | S5 | ⬜ | **Adelanto (§5 bis), dom 3, antes de las 19:00.** PLAN_TRADUCCION §10 |
| X04 | Paquetes de traducción del Cap. 2 (ruso, turco, francés, italiano y japonés) | — | P04 | S10 | ⬜ | v1.3, con corte (§11). Italiano desde el español |
| R01–R09 | Reel + devlog de cada viernes (§6) | — | — | S1–S9 | 🟨 | R01 ✅ · R02 ✅ (primer devlog en reel, con el Discord) · R03 ✅ (las cinco con ropa de calle + álbum de primavera + Llegada de Yotsuba; guion, showcase y textos en `docs/CAPITULO_2/redes/`) · R04 y R05 programados · **R06 (8 ene) va en español y en inglés**, uno en cada cuenta. Pendiente: aprobar el guion, dos voces y ~10 s del minijuego de Yotsuba grabados en cada idioma (su inglés ya está desde el vie 25: se puede grabar ya) |

---

## 11. v1.3 · alcance (decidido el 21/12/2026)

**Fecha:** entre el 15 y el 20 de febrero. **Corte para los colaboradores: dos semanas
antes** (≈ 1–6 de febrero). Lo que no llegue va a la v1.4: la fecha no depende de los
voluntarios. Si la v1.2 tira del plan B (5 de febrero), la v1.3 se corre.

No es una miniactualización: son unas 50.000 palabras de voces y traducción y un
sistema nuevo.

| # | Qué | Notas |
|---|---|---|
| 1 | Voces del Cap. 2 (fandub) | Guiones no antes del 13 ene (X03). Incluye las voces del Cap. 1 que no lleguen al corte del 8 ene. Integración en Code + escucha de Adrian como director |
| 2 | Traducciones del Cap. 2: francés (Wayk), italiano (Lye, desde el español), turco (Yekta), ruso (Invogram) y japonés (Wayk, después del francés) | X04. Incluye las del Cap. 1 que no lleguen al corte del 8 ene |
| 3 | Avatar del MC, versión completa | CAP2_DEFINICION §13: 40 archivos; editar `cg_itsuki_azotea` y el retrato familiar; pantalla de personalización traducida; paso en «Seguir al Capítulo 2» |
| 4 | Correcciones de bugs | De la encuesta del Cap. 2 (P05) y del Discord |
| 5 | Lo que no entre en la v1.2 | Los ecos, si no entran el 3 ene; lo prescindible que se caiga (el fondo con cerezos de A23) |
| 6 | Pruebas en Android real | Todo lo que siga «sin comprobar» |
| 7 | Pase de efectos de sonido (idea de Adrian, 21/12) | Prólogo, Cap. 1 y Cap. 2: poner los SFX que ya existen (62 en `audio/sfx`) donde falten y crear los nuevos que haga falta, eligiendo con earshot (`rank` → `find` → `describe`; nuevos con `make`). Parte de las listas de las revisiones narrativas. Va con las voces del Cap. 2 para mezclar voces y SFX en un solo pase. Solo líneas `play`/`queue`: el texto congelado del fandub no se toca RV1, faltan: sfx_silla (beat de Yotsuba, 128), sfx_hoja (beat, 175). [NUEVO]: trazo de rotulador (cita, 1015; beat, 693; cumpleaños, 7861), tintineo del llavero (víspera, 790 y 1574; cumpleaños, 1736), globo que explota (cumpleaños, 1485), «clac» de la montaña rusa (cita, 309) y ruido del refrigerador (víspera, 682). ✅ Todos los de RV1 puestos en AU02 (30/12) |
| 8 | Sonidos de las cajas de diálogo (idea de Adrian, 21/12) | **Suena solo cuando cambia quien habla**, no en cada caja. Un sonido por hermana (5), uno por secundario (3: Raiha, Isanari, Maruo) y el del protagonista. **Recomendado (se decide en la sesión):** MC, pensamiento y narrador cuentan como un solo hablante con un sonido suave, porque se alternan casi en cada línea; entre ellos no suena. Canal propio con su volumen y opción en Opciones para apagarlo (cadena nueva: entra en la tanda de inglés que toque). No suena en las líneas con voz del fandub: se decide con las voces delante. Los sonidos, una sola familia hecha con earshot (`make_set`). **«Línea clave»** (como el aviso de Danganronpa): `$ linea_clave()` antes de la línea, nunca una etiqueta dentro del texto (cambiaría los identificadores de traducción y del fandub); las líneas salen de la lista de las revisiones narrativas Líneas clave candidatas de Yotsuba: cita, 699 y 1009; beat, 323 y 378; víspera, 1226; cumpleaños, 1439, 4489 y 8003 |
| 9 | El Cap. 2 en Extras → Repetir y Animaciones (visto el 22/12) | Hoy las dos secciones solo tienen el Prólogo y el Cap. 1. Repetir: un tramo del Cap. 2. Animaciones: las del álbum (obturador, página, «Cita completada», calendario, mapa y barra). Aceptado por Adrian el 22/12 |
| 10 | Portugués de Brasil (Prólogo, Cap. 1 y Cap. 2) | PT1–PT5 (PLAN_TRADUCCION §10), desde el español. Oculto hasta la v1.3; solo se publica con la revisión de una persona nativa; si no llega, v1.4 |

**En paralelo:** la definición del Cap. 3.

# Capítulo 1 — resumen del capítulo cerrado

**Terminado y lanzado** en la versión 1.0 (21/11/2026). Este documento resume qué
es el capítulo y qué deja preparado para el Capítulo 2. **No es el guion:** el
guion vive en los `.rpy` y en los borradores de esta carpeta. Si este resumen y el
código no coinciden, manda el código.

Lo transversal (arte, audio, motor, interfaz) está en las guías de `docs/`.

---

## 1. Esqueleto

```
APERTURA → HUB 1 → evento → BEAT Itsuki → HUB 2 → evento
→ BEAT crisis de Nino → HUB 3 → evento → BEAT casa → EVENTO 6
```

Las interconexiones entre bloques viven en `02_cap1_conexiones.rpy`.

| Bloque | Archivo |
|---|---|
| Apertura | `02_cap1_apertura.rpy` |
| Hubs (mapa, evento, control de desaires) | `02_cap1_hubs.rpy` + `hub_mapa.rpy` |
| Eventos de hermana | `02_cap1_Ichika.rpy`, `_Nino`, `_Miku`, `_Yotsuba`, `_Itsuki` |
| Beats fijos | `02_cap1_beat_Itsuki.rpy`, `_beat_Nino`, `_beat_casa` (con `07b_collage.rpy`) |
| Evento 6 | `02_cap1_evento6.rpy` + `10_*.rpy`, `12_e6_boletin.rpy`, `15_chat_grupo.rpy` |
| Despido temprano | `02_cap1_final_malo.rpy` (entrada en `05_finales.rpy`) |
| Cierre | `14_progreso_chicas.rpy`, `16_creditos.rpy` |

---

## 2. Decisiones de diseño cerradas

**Hubs, no calendario.** El capítulo avanza por beats fijos; entre uno y otro se
abre el mapa y el jugador elige a quién buscar. El tiempo lo narra el texto.

**Cinco eventos, tres por partida.** Dos hermanas se quedan sin evento cada vez, y
eso es lo que hace que elegir pese. **Cada evento funciona en cualquiera de los
tres huecos**: ninguno depende de otro ni de que un beat haya pasado.

**Itsuki y Nino empujan el conflicto.** Son las únicas con beat propio. En el
Capítulo 2 conviene invertirlo y darles los beats fijos a Miku y Yotsuba.

**Reparto canónico de materias.** Ichika matemáticas, Nino inglés, Miku sociales,
Yotsuba japonés (Japonés y Literatura son la misma materia), Itsuki ciencias.
Cierra sobre las cinco asignaturas del examen sin sobras ni huecos.

**La tesis:** no son cinco alumnas malas, son un estudiante completo repartido en
cinco personas. El Evento 6 lo vuelve imagen con el boletín.

**Linealidad.** Ninguna hermana conocía antes al protagonista. Nada de la niña de
Kioto.

---

## 3. Los cinco eventos de hermana

Anatomía común: **Llegada → Grieta → Decisión → Cierre.** La decisión usa
`decision_peso` (rótulo «Hora de decidir» y tarjetas) y siempre tiene tres ramas:

| Rama | Efecto | Qué es |
|---|---|---|
| Cálida | `sumar_punto(h, 3)` | Entender lo que la hermana no dijo |
| Tibia | `sumar_punto(h, 1)` | Amable, pero se queda en la superficie |
| Fría | `desaires_cap1 += 1` | El protagonista del día 1. Nunca crueldad |

Cada evento guarda su rama en `<h>_rama_cap1` (se lee con `rama_de(h)`) y marca
`<h>_visitada_cap1`. El sello del mapa, la animación de tarde completada y el
Evento 6 leen esa rama.

| Hermana · lugar | La grieta | Cálida | Tibia | Fría |
|---|---|---|---|---|
| **Ichika** · Sala de ensayo | Se durmió en el suelo del club de puro agotamiento y lo tapa con bromas | No seguirle la broma; esperar a que hable | Seguirle la broma | «Si tienes energía para chistes, tienes energía para estudiar» |
| **Nino** · Centro comercial | No desconfía de él, desconfía del puesto: los tutores anteriores no duraban | Darle la razón: solo el tiempo lo demostrará | Cargarle la cesta sin decir nada | «Yo sí voy a durar» |
| **Miku** · Biblioteca | Habla un minuto entero de lo que ama y después pide perdón | Hacerle una pregunta concreta para que siga | Decirle que se le da bien | «Lo de la sal no entra en el examen» |
| **Yotsuba** · Pista de atletismo | Cree que solo sirve para correr y animar a sus hermanas | No tomar el cronómetro; volver a lo que dijo | Tomar el cronómetro | «Si correr es lo tuyo, concéntrate en eso» |
| **Itsuki** · Aula, después de clases | La única que estudia y aun así va mal; no pedirá ayuda | Señalarle dónde mirar, solo eso | Revisarlo juntos desde el principio | Quitarle el cuaderno y resolverlo |

El romance en este capítulo es solo una reacción ambigua en las ramas cálidas.

---

## 4. Los beats fijos

No dan puntos. Dan presencia a las cinco aunque nadie las busque.

- **Beat Itsuki** (azotea): tregua a medias; Itsuki no admite que la nueva rutina
  también la afecta a ella.
- **Beat crisis de Nino** (cocina): Nino quiere el despido del tutor y Maruo
  decide. Aquí se lee `desaires_cap1` (ver §5). Guarda su propia rama en
  `nino_rama_beat`, que no toca los desaires.
- **Beat casa:** la noche antes del examen con Raiha e Isanari, con el collage de
  pensamientos de las hermanas visitadas.

---

## 5. Desaires, despido y clima

Dos frías en el capítulo son el despido. Lo que cambia es cuándo:

| Situación | Resultado |
|---|---|
| 2 frías en los hubs 1 y 2 | **Variante A:** despido en el beat de Nino (`despido_en_beat`) |
| 1 fría antes del beat | Ultimátum de Maruo (`maruo_ultimatum`) |
| Ultimátum + otra fría en el hub 3 | **Variante B:** despido al cierre del hub 3 (`despido_cap1`) |
| 0 o 1 fría en total | Sigue al Evento 6 |

El **clima** del capítulo (`clima_cap1`) se decide una vez, en las
interconexiones: **buena** sin frías y con al menos dos cálidas, **mala** con
despido, **mixta** en todo lo demás. Colorea las interconexiones finales y, con el
ultimátum, fija el **estado de entrada** del Evento 6:

| Estado de entrada | Cuándo |
|---|---|
| `superado` | Sobrevivió al ultimátum |
| `bueno` | Clima buena |
| `mixto` | Clima mixta sin ultimátum |

---

## 6. Evento 6 — semana de exámenes

El cierre del capítulo. Un solo archivo, doce movimientos; cada uno es un `label`
de nivel superior que termina en `return`.

| Mov. | Contenido |
|---|---|
| 1 | Lunes en el aula, según el estado de entrada |
| 2–6 | Un día por hermana, en orden de examen: Yotsuba (japonés), Ichika (matemáticas), Nino (inglés), Itsuki (ciencias), Miku (sociales) |
| 7 | Después del examen: las cinco cuentan lo que hicieron distinto, sin saber las notas |
| 8 | Resultados y Maruo |
| 9 | Las cinco: ecos de cada hermana, la mesa y la foto del grupo |
| 10 | Casa |
| 11 | Cuarto, chat del grupo y libreta |
| 12 | El retrato: epílogo que responde a la escena 1 del prólogo |

**Cada día de hermana** (`e6_bloque`) se arma con piezas según su estado (cálida,
tibia, fría o no visitada): núcleo común, monólogo, **minijuego solo si fue
cálida**, promesa si no fue visitada y gesto final.

**Notas.** Todas aprueban, siempre. Cada una saca 100 en su materia y entre 60 y
89 en las demás, según su estado y el estado de entrada. El boletín
(`12_e6_boletin.rpy`) solo muestra notas, nunca afinidad.

**Minijuegos** (detalle en `docs/MINIJUEGOS/`):

| Hermana | Minijuego |
|---|---|
| Yotsuba | Relevo de las cinco |
| Ichika | La máscara se cansa |
| Nino | Compras para seis |
| Itsuki | Cadena de conversiones |
| Miku | El compás (sincronizado con `miku_tema`) |

La dificultad base es media si el jugador fue cálido con Nino en su beat y difícil
si no. Se pueden saltar. En Extras se repiten, y el selector de dificultad aparece
solo si alguna vez fue cálido con Nino en su beat.

**Chat del grupo** (`15_chat_grupo.rpy`): debuta cuando Yotsuba crea el grupo,
reaparece con una decisión de qué escribir y cierra completo en el Evento 6. Miku
escribe sin «...» solo si fue cálida.

**Cierre:** cortinilla de fin → barra de progreso de las chicas (% = puntos × 10)
→ rol de créditos → «Continuará» → menú principal. Marca
`persistent.cap1_completado`.

---

## 7. Lo que el Capítulo 1 deja para el 2

Variables que el Capítulo 2 puede leer:

| Variable | Qué guarda |
|---|---|
| `puntos_*`, `primera_conexion` | Afinidad acumulada y desempate |
| `<h>_rama_cap1`, `<h>_visitada_cap1` | Cómo terminó cada evento de hermana |
| `nino_rama_beat` | Cómo terminó el beat de Nino |
| `clima_cap1`, `e6_estado_entrada` | Cómo salió el capítulo en conjunto |
| `e6_promesas` | Hermanas no visitadas a las que el protagonista les prometió algo |
| `e6_disculpa_pendiente` | La disculpa con Itsuki queda pendiente y anotada |
| `e6_domingo`, `e6_domingo_hermana` | El único menú del epílogo: qué hace con su primer domingo libre (`raiha`, `grupo`, `promesa` con una hermana, `dormir`). Sin puntos |

Ganchos narrativos sembrados a propósito:

- La tarjeta de receta de Nino es de su madre (aquí solo se insinúa).
- El vínculo de Raiha con Yotsuba; Raiha conoce a las quintillizas en la apertura del Capítulo 2.
- Maruo empieza a volver a casa.
- La disculpa del protagonista con Itsuki.
- Pendientes de cada hermana para el Capítulo 2: el talento matemático y la obra de Ichika, la moda de Nino, el club de atletismo de Yotsuba y el lado glotón de Itsuki.

**Dirección del Capítulo 2:** vida cotidiana, no exámenes. Los hubs son citas con
las hermanas. El paso del Capítulo 1 al 2 está en el §9.

---

## 8. Arte del capítulo

Cerrado: no se añaden CG. Los CG están en `images/cg/` (`cap1_apertura/`,
`cap1_hubs/`, `cap1_beats/`, `cap1_mov6/`, `cap1_final_malo/`) y la Galería
(`GALERIA` en `08_extras.rpy`) los agrupa por capítulo y por hermana. Desde el
24/12/2026 (v1.2, U08) enseña también el collage del beat casa de cada hermana,
que no es un CG nuevo. Los fondos
nuevos del capítulo están en `bg/cap1_hubs/` y `bg/cap1_beats/`.

---

## 9. Continuidad con el Cap. 2

`cap1_continuara` (`16_creditos.rpy`) terminaba con `renpy.full_restart()`, que
borra el estado de la partida. Ahora, **antes del rol de créditos**, guarda una
copia de lo que lee el Cap. 2 en `persistent.cap1_estado` (`guardar_estado_cap1()`,
`17_continuidad.rpy`). Después de «Continuará»:

- `CAP2_DISPONIBLE = False` (hoy): vuelve al menú como antes.
- `CAP2_DISPONIBLE = True`: `jump cap2_inicio` (`03_cap2_inicio.rpy`) con el
  estado de la partida tal cual.

**Qué se copia** (`CAP1_ESTADO_VARS`): `nombre_jugador`, `puntos_*`,
`primera_conexion`, `primera_decision_hecha`, `<h>_rama_cap1`,
`<h>_visitada_cap1`, `nino_rama_beat`, `clima_cap1`, `desaires_cap1`,
`e6_estado_entrada`, `e6_promesas`, `e6_disculpa_pendiente`, `e6_domingo`,
`e6_domingo_hermana`, `chat_opcion`, `mc_motivo`, `hub_visitadas` y los cinco
`eco_*`. Las listas se copian con `list(...)`. Para una variable nueva: añadirla a
`CAP1_ESTADO_VARS` con su `default`.

**Ecos de nivel 2** (`CAP2_DEFINICION.md` §6): cinco menús del Cap. 1 llevan como
primera línea de cada opción `$ eco_… = "…"`, con `default None` en
`00_definiciones.rpy`. No cambia ningún texto.

| Variable | Menú | Valores |
|---|---|---|
| `eco_rendirse` | «¿Por qué no me rindo?» (`01_prologo.rpy`) | `pagan` / `problemas` / `silencio` |
| `eco_azotea` | «Uno de los dos va a tener que romper esto. O ninguno.» (`01_prologo.rpy`) | `apuntes` / `explicar` |
| `eco_cena` | «¿Cuánto les cuento?» (`02_cap1_apertura.rpy`) | `verdad` / `va_bien` / `otra` |
| `eco_almuerzo` | «¿Qué le pido?» (`02_cap1_conexiones.rpy`) | `curry` / `cafe` / `nada` |
| `eco_fechas` | «Cinco fechas en un papel. Y yo aquí parado.» (`02_cap1_conexiones.rpy`) | `dos_veces` / `dedos` / `fingir` |

En una partida de la v1.1 que ya había pasado uno de esos menús, su eco vale
`None`: el Cap. 2 no lo menciona.

**Replays.** Ningún Repetir de Extras llega a `cap1_continuara` (`evento_6` hace
`end_replay` antes), y además `guardar_estado_cap1()` no hace nada con `_in_replay`:
repetir el Cap. 1 nunca pisa la copia.

**Menú principal.** Con `CAP2_DISPONIBLE` y `persistent.cap1_estado` el menú del Cap. 1 lleva
una sexta cinta, «Capítulo 2»; el del Cap. 2 (`06b_menu_cap2.rpy`), con «Empezar el Capítulo 2»,
sale al terminar la apertura (27/12). El final malo no guarda copia: no desbloquea nada. Los dos entran por `cap2_desde_menu`, que devuelve la copia al
store (`cargar_estado_cap1()`) y salta a `cap2_inicio`. Quien no tenga copia
ve la tarjeta siguiente.

**Quien terminó el Cap. 1 en la v1.1** no tiene `cap1_estado`, pero la v1.1 sí guardaba
`persistent.foto_hub3` (Extras → Repetir → Semana de exámenes). Con `CAP2_DISPONIBLE` y
`persistent.cap1_completado`, sobre el menú del Cap. 1 sale la tarjeta `cap2_aviso`
(`06b_menu_cap2.rpy`): «Seguir al Capítulo 2» o «Ahora no» (vuelve al abrir el juego otra vez).
- `cap1_desde_v11()` (`17_continuidad.rpy`) reconstruye el estado: puntos y ramas salen de la foto
  (no cambian después del hub 3) y clima, entrada a los exámenes y promesas, de las reglas del
  Cap. 1. **Si cambian `cap1_interconexion_6`, `e6_iniciar` o `e6_marcar_ganchos`, cambiar también esta.**
- `cap2_desde_v11` (`03_cap2_inicio.rpy`) pregunta el domingo, lo único que falta, con las opciones del
  Evento 6, y guarda `cap1_estado`: desde ahí el menú lleva la cinta «Capítulo 2» y, terminada la apertura, sale el del Cap. 2. Los `eco_*` quedan en `None`.
- La foto es de la última partida que cerró el hub 3 (también desde Repetir → Días de tutoría), no
  siempre la que se terminó. Si falta o acabó en despido, la tarjeta ofrece rejugar el Cap. 1.

**Ramas por capítulo.** `rama_cap(h, cap)` lee `<h>_rama_cap1` o `<h>_rama_cap2`.
`rama_de(h)` y `contar_ramas()` siguen leyendo solo el Cap. 1.

**Partidas viejas.** `old-game/` guarda los `.rpyc` de la v1.1 publicada para que
las partidas sigan cargando (ver `GUIA_RENPY.md`, «old-game»).

Prueba (consola, al terminar el Cap. 1): `persistent.cap1_estado` y
`cap1_estado_faltan()` (`[]` = están todas).

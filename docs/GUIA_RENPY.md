# Guía de Ren'Py — The Fifth Choice

Trampas del motor ya encontradas y convenciones del proyecto. Todas están pagadas
con horas: leer antes de tocar código.

---

## 1. Convenciones del proyecto

### Dónde vive cada cosa

`00_definiciones.rpy` concentra todo lo que no es narrativa: personajes,
variables, fondos, sprites, transforms, audio, funciones, la pantalla de nombre y
`label start`.

La interfaz vive aparte: `06_main_menu.rpy`, `06b_menu_cap2.rpy`, `07_ui.rpy`, `08_extras.rpy` y
`09_menus_sistema.rpy` (ver `GUIA_UI.md`). El resto de archivos que no son guion:

| Archivo | Qué contiene |
|---|---|
| `07b_collage.rpy` | Collage de pensamientos del beat casa y los de la víspera del Cap. 2 |
| `hub_mapa.rpy` | Mapa de hubs (`mapa_hub`) y la animación de hub completado (`hub_completado`) |
| `10_minijuegos.rpy` | Núcleo del Evento 6 y marco común de los minijuegos (`mj_ejecutar`, `mj_marco`) |
| `10_mj_chibi.rpy` | Chibis y globos de texto que comparten los minijuegos |
| `10_mj_yotsuba.rpy`, `10_mj_ichika.rpy`, `10_mj_nino.rpy`, `10_mj_itsuki.rpy`, `10_mj_miku.rpy` | Un minijuego por hermana (Y2, I1′, N1′, It1, M3) |
| `10_mj_yotsuba_cap2.rpy`, `10_mj_itsuki_cap2.rpy`, `10_mj_miku_cap2.rpy`, `10_mj_nino_cap2.rpy`, `10_mj_ichika_cap2.rpy` | Minijuegos del cumpleaños del Cap. 2 (Y3, It2, M4, N2, I2) |
| `10_mj_miku_pulsos.rpy` | Pulsos de `miku_tema` para M3. Generado por `generar_pulsos_miku.py`: no editar a mano |
| `10_mj_transicion.rpy` | Entrada y salida de los minijuegos |
| `11_e6_debug.rpy` | Menú de depuración del Evento 6 (`jump e6_debug`, solo desarrollo) |
| `prueba_sfx.rpy` | Banco de escucha de los SFX del Cap. 2 (`jump prueba_sfx`, solo desarrollo; fuera de las builds). Lee los `play` de los `03_cap2_*.rpy` al abrirse |
| `12_e6_boletin.rpy` | Evento 6: boletín de notas, tintes del CG de las cinco y su audio |
| `13_transiciones.rpy` | Tarjetas de capítulo y de sección (cortinillas) y su canal de audio |
| `14_progreso_chicas.rpy` | Barra de progreso de las chicas al cerrar un capítulo |
| `15_chat_grupo.rpy` | Chat del grupo y los mensajes de sus tres apariciones |
| `16_creditos.rpy` | Créditos (fuente única), aviso inicial, rol final y «Continuará» |
| `17_continuidad.rpy` | Copia del estado del Cap. 1 para el Cap. 2 (`guardar_estado_cap1`, `cargar_estado_cap1`, `cap1_desde_v11` para quien viene de la v1.1, `rama_cap`, `contar_ramas_cap`, `marca_beat`, `CAP2_DISPONIBLE`) |
| `03_cap2_inicio.rpy` | Entrada del Capítulo 2: `cap2_inicio`, `cap2_desde_menu` y `cap2_desde_v11` |
| `03_cap2_*.rpy` | Capítulo 2: `_apertura`, `_conexiones` (interc. 1–6), `_hubs` (elección con `hub_visitadas_cap2`), `_<Hermana>` (citas, `cap2_cita_<h>`), `_beat_<Hermana>`, `_vispera`, `_cumpleanos` y `_cierre` (barra, créditos, «Continuará», `cap3_inicio` provisional) |

Los archivos de capítulo contienen su label y lo que solo ese evento usa: 
sus CG, sus fondos (con su variante _anochecer) y sus audios propios. Si otro 
archivo lo reutiliza, sube a 00_definiciones.rpy. Hoy pasa con `bg_aula_tarde`, 
`cg_nino_confrontacion_cocina` y `sfx_taza_mesa`, que usan los finales malos. 
También con `bg_sala` (con `sala_hora` y `bg_sala temprano`), declarado en `03_cap2_vispera.rpy`: lo usan
`07b_collage.rpy`, la interconexión 5 y el despido temprano del Cap. 1.
Funciona porque los define son globales, pero es deuda, no bug.

Esto estuvo escrito antes que cumplido: el prólogo llevaba dentro los fondos, los
sprites, los transforms y el audio entero, y funcionaba solo porque los `define`
son globales. El Capítulo 1 habría colgado del archivo del prólogo. Antes de
abrir un capítulo nuevo, comprobar que lo que va a usar está declarado donde
corresponde.

### `label start` es único

Vive en `00_definiciones.rpy` y en ningún otro archivo. Los demás usan
`label prologo`, `label cap1_apertura`, etc. Un `label start` duplicado es un error
de carga.

### Los puntos se suman con el helper

```renpy
$ sumar_punto("nino", 2)
```

En los eventos de hermana: cálida `sumar_punto("x", 3)`, tibia `sumar_punto("x", 1)`, 
fría `$ desaires_cap1 += 1` (sin puntos). Cada evento guarda su rama en `<h>_rama_cap1`
("calida", "tibia", "fria"; se lee con `rama_de("x")`) y marca `<h>_visitada_cap1 = True` 
antes del return. El beat de Nino usa `nino_rama_beat` y no `toca desaires_cap1`.

**Dos frías en el Capítulo 1 son el despido.** Si llegan antes del beat de Nino
(hubs 1 y 2), Maruo despide ahí: variante A (`despido_en_beat`, `final_malo_beat`).
Con una sola fría, Maruo da un ultimátum (`maruo_ultimatum`); si después cae otra
fría en el hub 3, es la variante B (`despido_cap1`, `final_malo_hub3`).

Nunca tocar `puntos_*` a mano. El helper es lo único que garantiza que
`primera_conexion` se escriba una sola vez, y de eso depende el desempate de toda
la partida.

### Las expresiones son atributos, no nombres

```renpy
image miku neutral = "sprites/miku_sprites/miku_neutral.png"   # bien
image miku_animada = "sprites/miku_sprites/miku_animada.png"   # mal
```

Con guion bajo, Ren'Py no ve una expresión de Miku: ve un personaje distinto
llamado `miku_animada`. `hide miku` no lo quita, `show miku` no lo reemplaza y
acabas con dos Mikus en pantalla a la vez — el mismo destrozo que los sprites
encimados, por otra puerta. El `.png` sí lleva guion bajo; la declaración no.

Nombrar por expresión, nunca por rol: la cara en reposo es `neutral` aunque
parezca aburrida. `miku_aburrida` hubo que renombrarlo por eso.

### Nombres de archivo

Sin espacios, sin tildes, en minúsculas. Ren'Py distingue mayúsculas en Linux y
Android: funciona en Windows y revienta al exportar. `Ichika_sonrisa.png` con
mayúscula ya costó una regeneración.

Las imágenes se declaran con ruta explícita: `image bg_aula = "bg/aula.webp"`.

---

## 2. La regla del `show`

**Todo `show` lleva SIEMPRE su posición, aunque solo cambie el tinte.**

```renpy
show nino neutral at pj(X_NINO)
show nino at pj_habla(X_NINO)
show nino at pj_calla(X_NINO)
```

Esto no es estilo. Es lo único que impide que vuelva el bug más caro del proyecto.

### El bug de los sprites encimados

`at` **reemplaza el transform entero, no lo suma.** Cuando se escribía
`show nino at habla`, no se le añadía el tinte a la posición: se la quitaba.
Ren'Py intenta salvarlo heredando el estado del transform anterior, y lo que
hereda es el estado **en ese instante exacto**.

El transform de movimiento usaba `ease t xcenter x` con `t = 1` segundo. Si el
jugador hacía clic a los 200 ms, el sprite iba por el 20 % del recorrido, el
siguiente `show ... at habla` congelaba ese 20 % y ya no se movía nunca más. De
ahí los sprites encimados y las regresiones rotas.

La causa de fondo es una asimetría del motor que conviene tener grabada:

> **Un clic salta una transición a su estado final. Un clic NO adelanta una
> animación ATL.** Por eso el movimiento tiene que ser una transición, nunca un
> `ease` dentro del transform.

Reafirmar la posición absoluta en cada `show` hace que una transición interrumpida
se autocorrija en la línea siguiente.

### Movimientos y entradas

```renpy
show ichika at pj(0.25)
with mover

show nino neutral at pj(0.75)
with dissolve
```

Primero el desplazamiento de quien ya estaba, después la entrada del nuevo con
`dissolve`. Se encadenan solas sin clic de por medio.

**Trampa de `MoveTransition`:** sus parámetros `enter` y `leave` esperan un
**transform con la posición de partida** (`offscreenright` y similares), no una
transición. Pasarles `dissolve` no falla al cargar el juego — revienta en tiempo
de render con `AttributeError: 'NoneType' object has no attribute 'style'`, ya
dentro de la escena, y el error no menciona el parámetro culpable. Por eso `mover`
va pelado y las entradas se resuelven aparte.

Para salidas, `hide <tag>` con `moveoutleft`. Antes se movía el sprite a
`xcenter -0.5` y se quedaba cargado fuera de pantalla.

### Otras transiciones

| Transición | Cuándo |
|---|---|
| `dissolve` | BG↔CG de la misma escena y entrada de un sprite nuevo |
| `disolucion_lenta` (0.4 s)	| Cambio de expresión o de quién habla (`show x at pj_habla`(...)) |
| `fade` | Cambio de lugar dentro del mismo día |
| `fade_dia` (0.7 / 0.4 / 0.7) | Salto de día o noche explícito en el texto |
| `corte_seco` (0.1 s)	| Aparece Maruo o un golpe de guion |

Varios scene seguidos sin texto en medio: el primero con fade, el resto con dissolve.

---

## 3. Trampas ya encontradas

**Borrar el `.rpyc` junto al `.rpy`.** Si eliminas un archivo y dejas su
compilado, Ren'Py lo sigue cargando y el error reaparece idéntico. Es la causa
número uno de «lo borré y sigue fallando».

**Los cambios en un `init python` no entran con recarga rápida.** Hay que cerrar y
volver a abrir el juego entero. Si un cambio de comportamiento «no hace nada»,
este es el primer sospechoso, antes que el código.

**Al reemplazar un sprite hay que borrar `game/cache`** o Ren'Py sigue mostrando
la versión vieja. Es el equivalente del `.rpyc` para las imágenes: pasas media
hora normalizando un sprite y en pantalla no cambia nada.

**Renombrar un `define audio.X` obliga a renombrar todos sus `play`.** Al
reorganizar las carpetas se acortaron tres `play music` sin tocar sus `define`, y
el archivo quedó a medias: cinco pistas con prefijo y tres sin él, apuntando a
nombres inexistentes.

**Después de un CG hay que volver al fondo antes de mostrar un sprite.** `scene
cg_lo_que_sea` deja el CG como escena; si el siguiente `show` no lleva delante su
`scene bg_*`, el personaje aparece pegado encima de la ilustración. Va en la misma
línea de guion:

```renpy
scene bg_biblioteca
with dissolve
show miku neutral at pj(0.5)
```

**Las pantallas se dibujan por encima de los sprites**, así que la caja de diálogo
nunca queda tapada por un personaje.

**El canal `sound` es único.** Dos `play sound` seguidos con poco texto de por
medio se cortan entre sí si el jugador va rápido. O el primero dura menos de un
segundo, o hace falta registrar un segundo canal.

**`volume` multiplica de verdad por encima de 1.0.** No está limitado a 1. Pero
amplificar un archivo ya normalizado lo empuja por encima del techo digital y
puede saturar: si un efecto cruje, es esto.

**Mayúsculas antes de interpolar rompen `[variable]`.** `.upper()` convierte
`[mc]` en `[MC]`, que no existe: sustituir primero con `renpy.substitute()` y
después pasar a mayúsculas. Y en texto visible, `ui_mayus(s)` en vez de `s.upper()`:
en turco la i mayúscula lleva punto (İ) y Python no lo sabe.

**Fuente a la que le faltan letras de un idioma:** se cambia en el bloque
`translate <idioma> python` de `09_menus_sistema.rpy` con `fuentes_idioma({...})`
(`config.font_replacement_map`), que alcanza también a las rutas guardadas en
constantes y `Character`. Cada idioma rehace el mapa: uno nuevo necesita su bloque,
aunque sea `fuentes_idioma({})`. **Que tenga las letras no basta:** Klee One tiene
cirílico, pero lo dibuja a ancho completo («Я  у ч у с ь») y en ruso 345 líneas
de pensamiento no cabían en la caja. En ruso y en turco se cambia por M PLUS Rounded.

**Medir si un texto cabe:** contar caracteres solo orienta. En una copia del
proyecto: `w = Text(texto, style=…, substitute=False)`,
`renpy.render(w, ancho, 2000, 0, 0)` y `len(w.get_layout().lines)`, con `ancho`
igual al `xmaximum` (o `xsize`) del estilo. Con otro ancho, la medida es falsa.

**Ren'Py no corta la línea antes de «...»:** en «Импровизирую! ...Само» las dos
palabras van pegadas y se salen de un globo estrecho.

**`hovered` / `unhovered` con una variable se quedan «pegados»** si la pantalla
cambia con el ratón encima. Usar `tooltip` y `GetTooltip()`, que se limpian solos.

**`window_style` y `window_background` del `Character` pisan** lo que se ponga en
la pantalla `say`: los fondos por personaje van en el `Character`.

**`narrator` (sin la «d») es el narrador interno** de Ren'Py: lo usan las cajas
vacías de las transiciones y las preguntas de los `menu:`.

**Pantallas con el mismo nombre en archivos distintos:** gana la de mayor
prioridad de carga. Los estilos de `screens.rpy` (init −1) no ven variables de
`00_definiciones.rpy` (init 0): lo que usen va en `gui.rpy`.

**Un `default` dentro de una pantalla se evalúa una vez por apertura**, y sirve
para decidir «primera vez» (la entrada animada del menú principal).

**«¿Ya llegó el jugador aquí?», sin variable nueva:** `renpy.seen_label("…")` vale para todas
las partidas y sobrevive al reinicio (`menu_es_cap2`, `06b_menu_cap2.rpy`). Para probarlo como
la primera vez, `renpy.mark_label_unseen("…")`: borrar el nombre de `persistent._seen_ever` no
sirve, porque Ren'Py lo guarda con una huella. Borrar la carpeta de guardado tampoco basta: el
persistente tiene copia en `game/saves`.

**En ATL, las operaciones van entre paréntesis:** `rotate (i * 72)`.

**La música del menú principal se reinicia** si el `Play` va dentro de la
pantalla: usar `define config.main_menu_music`, que suena una sola vez aunque se
entre y salga de los submenús.

**Para que esa música dependa del estado**, cambiar `config.main_menu_music` en un
`config.start_callbacks`: corre al abrir el juego y en cada vuelta al menú, **antes** de que el
motor la ponga. `label before_main_menu` llega tarde: la pista vieja ya ha empezado. Ejemplo:
`menu_elegir_musica` (`06b_menu_cap2.rpy`).

**`config.all_character_callbacks`** se ejecuta en cada línea de diálogo: sirve
para detectar cambios de fondo y enseñar la cinta del lugar con `renpy.show_screen`.

**`size_group`** en un estilo de botón iguala el ancho de todos los del grupo al
del más largo (las cajas de decisión ligeras).

**Un Replay arranca con el estado limpio.** Todas las variables vuelven a su default 
y solo sobrevive persistent. Lo que el label necesite
(nombre, *_rama_cap1, despido_en_beat) se pasa con Replay(label, scope={...}). 
Sin eso, las ramas leen None y se saltan los bloques «fría».
También arranca en negro: todo label revivible abre con su propio scene + with, 
o el Replay empieza sin fondo.

**play sound ... loop ocupa el canal sound hasta el stop sound:** cualquier otro play 
sound en medio lo corta.

**Pantalla + `renpy.pause` nunca con `modal True`**: la pausa no termina y el
juego se cuelga sin error. Ver `GUIA_UI.md` §5. Para capturar una pantalla modal en una prueba
(el visor de la Galería): `renpy.call_screen` y, encima, otra pantalla con un `timer` que haga la captura.

**Ver en pantalla un archivo de `tl/` entero, sin testcases** (T2c, 23/12). En una copia del proyecto:
`config.language` en un `init` temprano y `config.label_overrides` para mandar `splashscreen` a un label
propio y cambiar los hubs y los beats por atajos que solo fijan hermana y rama. Se envuelve
`renpy.character.ADVCharacter.__call__`: el original con `interact=False`, una pausa corta con `hard=True`, medir con
`renpy.get_displayable("say", "what").get_layout().lines` y guardar `renpy.screenshot_to_bytes((1280, 720))`.
`renpy.game.context().translate_identifier` dice qué bloque es, así que se puede contar cuáles no han salido.
Tres procesos a la vez, cada uno con su `--savedir`: con cinco o seis se frenan entre ellos. Desde
`splashscreen`, la cinta del lugar necesita `suppress_overlay = False` y `quick_menu = True`.

**Testcases: el juego no se cierra solo al acabar la suite.** Si el último caso se
queda en una pantalla que espera una elección (un mapa, un menú), la ventana sigue
abierta y parece colgada hasta que salta el `timeout`. Terminar la suite con
`run Quit(confirm=False)` y lanzar las pruebas en ventana (en el arnés, `init`
con `_preferences.fullscreen = False`), en una copia del proyecto con `--savedir`
propio para no tocar los `.rpyc` ni las partidas.

**Testcases: `advance` espera la línea siguiente** (M03b). Cierra la línea, pero no
termina hasta que empieza otra línea de diálogo: si lo que viene es una screen (un
minijuego) se agota a los 5 s. Para cerrar una línea suelta, `click pos (x, y) until
screen "<la screen>" timeout 10`. Además: `click "X" timeout N` no compila (el
timeout solo va con `until`), `pause until screen "say"` ya se cumple bajo un
minijuego (el say sigue en pantalla), y `run Rollback()` se agota cuando el rollback
está bloqueado (comprobarlo con `renpy.can_rollback()`). La copia del proyecto lleva el
`persistent` de `game/saves`: si allí `persistent.mj_modo` vale «saltar» (menú de
depuración), los minijuegos se saltan solos; forzar «normal» en el arnés.

**Testcases: lo que devuelve `run` se pierde** (U04b). `run Return("x")` no cierra una
`call screen` y `run RollForward()` no avanza: pulsar el botón de verdad (`click "Yotsuba"`)
o lanzar el evento (`renpy.queue_event("rollforward")`). Un `click` espera a que acabe la
transición: para probar uno a mitad de un `with`, `renpy.queue_event("dismiss")` desde
`config.periodic_callbacks`.

**Testcases: guardar y cargar a mitad de un minijuego** (M04a). `run Return()` tampoco cierra
el menú de guardar: `keysym "K_ESCAPE"`. Un `e6_mj` inventado tiene que llevar los dicts
de verdad (`{"itsuki": {"juego": "it1", "resultado": "ganado", "intentos": 2, "datos": {}}}`):
al cargar, `extra_tras_cargar` los lee y con un texto da error. El estado vivo de un minijuego
se lee con `renpy.get_screen("mj_it2").scope["vivo"]`. Copiar el proyecto mientras corre otra
suite puede agotar los 5 s de un `pause`: copiar antes de lanzar.

**Testcases: táctil y clics** (M04b). `RENPY_VARIANT="touch large android mobile"` en el entorno
prueba las variantes táctiles en el PC (no sustituye a un Android). Si el texto sale letra a
letra, el primer clic solo lo completa: hace falta otro para cerrar la línea.

**Testcases: clics que fallan a veces en un minijuego** (M07a). Con varias suites en paralelo, un
`click` puede agotar los 5 s que da Ren'Py a cada paso. Se quita con `$ _test.timeout = 60.0` en el
`setup`. Si la suite corre entera pero el proceso no se cierra, `timeout` la corta antes del resumen:
eso no cuenta como aprobada; repetirla en grupos de dos o tres casos.

**Testcases: arrancar con `persistent` limpio y tocar donde haga falta** (M06a). En una copia sin
`game/saves`, el selector de idioma y el aviso inicial paran la suite antes del menú: en el arnés,
`persistent.idioma_preguntado = True` y `persistent.aviso_visto = True`. `click pos` admite una función
que devuelva `(x, y)`: así se toca una tarjeta que cambia de sitio. Repartir la suite en grupos de menos
de un minuto y lanzarlos a la vez, cada uno en su copia.

**Un símbolo suelto («✓») puede no estar en la fuente del estilo** (M06a) y sale un cuadro. El lint no lo
avisa: mirarlo en una captura. Lo tienen M PLUS Rounded y Noto Sans JP; Klee One, Shippori y Noto Serif, no.

**Testcases y arneses: los `menu:` no pasan por `renpy.display_menu`** (A09). Van por `menu` del
store: para contestarlos solos hay que sustituir `menu`; con sustituir solo `renpy.display_menu`, la
prueba se queda parada en el primer menú. Además, `renpy.show_screen("galeria", seccion="nino")` da
error: se muestra la pantalla y se cambia su `scope`. Para capturar el diálogo con su caja, usar una
línea de verdad y un `timer` en una screen de prueba: con `interact=False`, algunas salen sin caja.

**Teñir de atardecer un fondo oscuro** (A09). `BrightnessMatrix` suma lo mismo a los tres canales y
con valores altos deja un velo gris. Para un tono dorado, `Matrix` con ganancia por canal y un poco de
suma (`bg_entrada_edificio_tarde`, `00_definiciones.rpy`). Compararlo con una captura al lado del CG.

**Un Transform que cambia en una screen hereda del anterior** (M04b). Si en el mismo sitio un `add`
pasa de `Transform(x, matrixcolor=..., alpha=...)` a otro Transform sin esas propiedades, el nuevo
copia el tinte y el zoom del viejo: así salían en sombra o encogidos los chibis de Extras. Dar a
las dos variantes la misma forma y las propiedades explícitas (`matrixcolor=None, alpha=1.0`).

**Un `viewport` que se arrastra con `renpy.pause()` debajo** (U09, chat). Un toque sin mover el dedo continúa y
un arrastre de más de 10 px (`config.viewport_drag_radius`) no, sin hacer nada. Lo que sí hay que cuidar: el
toque que frena la inercia cuenta como clic de continuar (en el chat, `chat_clic` lo usa para bajar); después
de arrastrar, el foco se queda en el viewport y espacio o Enter no continúan hasta mover el ratón; y
`ui.adjustment` no se queda abajo cuando la lista crece (`ChatScroll`). `mousewheel True` se come la rueda
también en el tope: dentro no hay rollback.

**Un `define` que usa otro de un archivo posterior** da `NameError`: los archivos cargan por orden de nombre.
`define -1 X = ...` lo adelanta (`CHAT_CAP2`, que usa `03_cap2_apertura.rpy`).

**Un adorno al azar dentro de una pantalla** (U04c): `renpy.random` queda apuntado en el rollback, y
`renpy.random.Random()` sin semilla también, porque la saca de él. Para algo que no toca la partida,
el `random` de Python en una función de `init python` (`corcho_raiha_sale`).

**Animar antes de devolver una elección** (U04c). El botón de una `call screen` solo apunta la elegida
con `SetScreenVariable`, y un `timer` hace `[Function(renpy.fix_rollback), Return(elegida)]`. Mientras
dura, los demás botones van con `sensitive False`. «Atrás» a mitad vuelve antes de elegir.

**Testcases: esperar una línea que ya salió antes** (U04c). Tras `FileLoad`, un `pause until` que busca
un texto en el registro propio se cumple con el de antes de cargar: vaciar el registro primero.

**`at polaroid_giro(...)` pisa el `pos` del mismo `fixed`** (M04a), porque fija `align`: poner
el `pos` en un `fixed` de fuera.

**Comparar capturas entre dos copias** (U04b): fijar `_preferences.physical_size`, usar un
`--savedir` nuevo en cada una y quitar los `SnowBlossom`. Si no, el tamaño de la ventana y los
pétalos al azar dan diferencias falsas. Antes, comparar dos ejecuciones de la misma versión.

**`renpy.in_rollback()` es falso si se vuelve atrás y se avanza con un clic** (U04b): solo
vale durante el «Atrás», al cargar y al rehacer con la rueda. Una animación que lo use se
repite al avanzar con clics.

**Salir de un call sin volver (un final malo desde un beat):** $ renpy.pop_call() y luego 
jump. Sin el pop_call, la pila queda con un return pendiente.

### Rollback: se relee, no se cambia

Política (V01): `config.rollback_enabled = True` y **cada elección queda fija** al
pulsarla. Con «Atrás» (menú rápido, rueda, RePág o el botón atrás de Android) se
vuelve a leer, pero un menú ya contestado se muestra con solo la opción elegida
activa, y al avanzar sigue la misma rama.

- El `renpy.fix_rollback()` vive en **un solo sitio por tipo de elección**: los
  botones de `screen choice` (`choice_ligera` en `screens.rpy`, `choice_peso` en
  `07_ui.rpy`) y la banda de `mapa_hub` (`hub_mapa.rpy`). Cualquier `menu:` o
  `renpy.display_menu` nuevo queda cubierto sin escribir nada. Un `call screen` nuevo
  que sea una elección necesita su `Function(renpy.fix_rollback)` en la acción.
- **Un `sensitive` propio en un botón pisa el de la acción.** Por eso la tarjeta usa
  `sensitive (listo and renpy.is_sensitive(i.action))` y el mapa calcula `fija`. Sin
  eso, en un rollback fijo las otras opciones parecen pulsables (el motor devuelve
  igualmente la elegida).
- **Al cargar** (`config.after_load_callbacks`, en `options.rpy`) también se fija lo
  anterior: una partida guardada, incluida la de la v1.1, no puede volver atrás para
  cambiar una elección. La elección pendiente en la que se guardó sigue libre.
- **Bloqueos** (`renpy.block_rollback()`, «Atrás» se apaga): solo los que ya había,
  minijuegos (al empezar cada intento y al cerrar) y tras los créditos del Cap. 1.
- Ren'Py revierte solo el store (puntos, ramas, ecos, listas con `default`): al
  retroceder no se duplica nada. Lo que **no** vuelve atrás es `persistent`; por eso
  no se debe escribir en `persistent` nada que dependa de una rama si el jugador aún
  puede retroceder hasta antes de ella sin elección de por medio.

### Puntos de control (U11)

`$ punto_control()` (`18_puntos_control.rpy`) guarda en la página «Auto» y avisa
«Punto de control guardado» en una esquina. Sin pregunta y sin pausa.

- **Configuración:** la de serie de Ren'Py, sin tocar nada: `config.has_autosave = True`
  y `config.autosave_slots = 10` (las ranuras `auto-1`… rotan; nunca toca las del
  jugador). Ren'Py además guarda solo al elegir en un menú (`autosave_on_choice`) y al
  salir o volver al menú (`autosave_on_quit`): por eso «Continuar» retoma también donde
  el jugador cerró.
- **Al cargar se sigue justo después del punto**, nunca antes de la última decisión.
  Al cargar, Ren'Py vuelve al último checkpoint del registro, y uno blando cuenta
  (`rollback_core(on_load=True)`). Sin él, la carga volvía a la última interacción:
  si era un menú, el jugador lo veía otra vez y libre. Por eso `punto_control`
  hace `renpy.checkpoint(data="u11", hard=False)` antes de guardar:
  - **blando**, para que «Atrás» no se pare en él (no hay línea que releer);
  - **con datos**, para que al rehacer tras «Atrás» (rollback fijo) cuente como
    rollback y no se guarde ni avise otra vez. Se llama también al rehacer: así
    consume su entrada y `renpy.in_rollback()` no se queda encendido.
- **No guarda** en un Replay ni desde Extras (`_in_replay`), en el menú principal, al
  cargar ni al rehacer (`renpy.in_rollback()` o `renpy.game.after_rollback`). Saltando
  guarda, pero sin aviso. Con Transiciones apagado el aviso sale fijo.
- **Guarda con `_greedy_rollback = False`** (y lo devuelve a `True` justo después). Al
  cargar, Ren'Py retrocede «greedy» hasta la última línea de diálogo (checkpoint duro;
  el blando no lo frena) y repite lo de en medio: la cortinilla del prólogo o el sello
  de la tarde. Esa animación es una interacción, apaga `after_rollback`, y el punto
  guardaba y avisaba otra vez. Ren'Py lee `_greedy_rollback` del store **guardado** al
  cargar (`unfreeze_core`): así vuelve solo al inicio de la sentencia del punto, sin
  ninguna interacción antes, con `after_rollback` aún encendido. El rollback de la
  carga deja la variable como estaba. Lleva `default _greedy_rollback = True`: Ren'Py solo
  mete en la partida las variables que ya cambiaron entre sentencias (`ever_been_changed`);
  sin el `default`, una que aparece y se restaura dentro de la misma sentencia no se
  guardaba y la carga seguía siendo greedy. Las partidas a mano y los autoguardados de Ren'Py
  no cambian. (Una marca en `after_load_callbacks` no sirvió: la primera línea que se
  repetía ya la borraba.)
- Guarda con `renpy.force_autosave(take_screenshot=True, block=True)`: en bloque,
  porque un guardado en hilo a mitad de una sentencia podría pillar el store a medio
  cambiar. Si Ren'Py está terminando su propio autoguardado, espera (hasta 5 s) a
  que acabe: si no, `force_autosave` no haría nada y el aviso mentiría.
- **Dónde va** (solo líneas de código, ninguna de diálogo): fin del prólogo, fin de
  la apertura del Cap. 1, tras cada tarde (después de `hub_completado`), inicio del
  Evento 6 (tras `e6_iniciar`), cierre del Cap. 1 (`cap1_continuara`, antes del rol),
  fin de la apertura del Cap. 2 y tras cada cita (`cap2_hub`, después de
  `cita_completada`, antes de la comprobación del final malo). Desde C07a, también al
  inicio del cumpleaños y, desde C07b, al de su segunda parte (`cap2_cumple_g12`). El cierre del Cap. 2 tiene `## U11: punto_control()` para C08.
  Nunca dentro de un final malo, un minijuego o una animación.
- **El punto del cierre del Cap. 1, al cargarlo, va directo a «Continuará»:** después
  de cargar, Ren'Py no repite las pausas con tiempo (`config.pause_after_rollback`), y el
  rol es una. No se toca: quien cerró en mitad del rol no lo necesita otra vez.
- **«Continuar»:** con alguna partida (`menu_continuar_visible()`, la misma regla que
  `Continue()`: cualquier ranura salvo las internas, con «_»), el renglón «Cargar» de
  los dos menús pasa a «Continuar» y abre `continuar_elegir` (GUIA_UI §4).
- **Pruebas** (testcases, 21/12): ver las trampas de los testcases más arriba, y además:
  `config.auto_choice_delay` elige sin pasar por el botón del juego, así que no
  llama a `renpy.fix_rollback()`: para probar el rollback fijo, ponerlo en la opción.
  Ren'Py también guarda en `game/saves` de la copia, aunque se use `--savedir`: vaciarla
  antes de cada tanda. Para cargar justo el guardado del punto, `config.autosave_on_quit
  = False` en el arnés (si no, `auto-1` es el que se hace al volver al menú).

### Partidas viejas: `old-game/`

Las partidas guardan el nombre interno de la sentencia en la que están, y ese
nombre vive en el `.rpyc`. `The Fifth Choice/old-game/` tiene los `.rpyc` de la
última versión publicada (hoy la v1.1, sacados de `scripts.rpa`), con la misma
estructura que `game/`, y se versiona en git.

1. Al lanzar el juego, cada `.rpy` cambiado se recompila partiendo de su `.rpyc` de
   `old-game/`: lo que no cambió conserva el nombre de la versión publicada.
2. Antes de compilar una versión: en el launcher, «Build Distributions», marcar
   «Force Recompile», pulsar «Update old-game» y después «Build».
3. Eso recompila todo desde `old-game/` y deja en `old-game/` los `.rpyc` nuevos,
   que son la base de la versión siguiente: commitearlos con la versión.

Los `image`, `define`, `default` y `screen` cambian de nombre en cada compilación y
no importa: las partidas solo usan los nombres del guion (diálogo, menús, labels).
Nunca borrar `old-game/` ni recompilar a la fuerza sin él.

**Cambiar un `scene` en un capítulo publicado** (A28, 30/12/2026): las partidas cargan. Una guardada en la primera
línea después de ese `scene` vuelve a la línea anterior y desde ahí entra con el fondo nuevo. Comprobado en PC
con partidas de la build v1.1 en las dos escenas que pasaron de `bg_comedor` a `bg_sala`.

---

### `label hide_windows` (U18)

Ren'Py llama a este label antes de ocultar la interfaz (ojo del menú rápido, tecla H o clic de la
rueda). Devolver `False` deja que siga como siempre. Está en `09b_idioma_y_guia.rpy` y solo saca el
aviso de cómo volver las primeras veces.

## 4. Diagnóstico rápido

Cuando algo «no hace nada», en este orden:

1. ¿Existe el `.rpyc` viejo? Bórralo y relanza.
2. ¿Es un cambio en `init python`? Cierra el juego entero, no recargues.
3. ¿Se está ejecutando la línea? Mete un `$ renpy.notify("aquí")` temporal justo
   antes. Si el aviso no aparece, el problema no es lo que crees que es.
4. ¿Estás saltando la escena con el avance rápido? Muchos efectos duran menos de
   dos segundos y pasan de largo.

Antes de dar por bueno un archivo grande, cruzar defines contra usos:

```python
import re, glob
s = "".join(open(f, encoding="utf-8-sig").read() for f in glob.glob("*.rpy"))
defs  = set(re.findall(r'define audio\.(\w+)\s*=', s))
plays = set(re.findall(r'play (?:sound|music|ambiente) (\w+)', s))
print("audio sin uso:", defs - plays)
print("audio sin define:", plays - defs)

imgs = {m.strip() for m in re.findall(r'^image ([\w ]+?)\s*=', s, re.M)}
tags = {i.split()[0] for i in imgs}
used = set(re.findall(r'^\s*(?:scene|show) ([a-z_]\w*)', s, re.M))
print("sin declarar:", {u for u in used if u not in tags and u not in imgs})

print("audio con punto (error):", re.findall(r'audio\.sfx\.\w+', s))
```


Sobre todos los `.rpy` a la vez, no sobre uno: desde que las declaraciones viven
en definiciones y los usos en los capítulos, mirar un archivo suelto da falsos
positivos en las dos direcciones.

Es diez segundos y pilla justo el fallo que no se ve leyendo.

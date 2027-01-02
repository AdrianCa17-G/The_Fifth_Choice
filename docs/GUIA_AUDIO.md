# Guía de audio — The Fifth Choice

Fuentes, licencias y todo lo aprendido montando el audio del Prólogo y del
Capítulo 1. **Es transversal**: aplica a los capítulos que quedan.

---

## 1. Estructura y nombres

```
game/audio/bgm/    hogar, cena, cotidiano, incomodo,
                   extraneza, caos, contrato, derrota,
                   hub, main_theme, descubrimiento,
                   guardia, tregua                         (.ogg)

game/audio/bgm/bgm_hermanas/   ichika_tema, nino_tema, miku_tema,
                               yotsuba_tema, itsuki_tema   (.ogg)

game/audio/bgm/cap2/           cita_yotsuba, cita_nino, cita_ichika,
                               cita_miku, cita_itsuki,
                               acuario, cumpleanos,
                               main_theme_2                (.ogg)

game/audio/sfx/    papel_mesa, timbre, silla, toque_puerta,
                   manija, puerta_abre, correr, portazo,
                   bolsa, hoja, puerta_cierra, taza_mesa,
                   mochila_suelo, lapiz_mesa, celular,
                   hover, click, hub_hover, hub_click,
                   estomago, camara, acierto, fallo,
                   obturador, pagina, visor                (.mp3)
                   pisadas_pista                           (.ogg, cicla)

                   cortinillas, sintetizadas               (.ogg):
                   cort_capitulo, cort_examen, cort_fin, cort_hub
                   cort_hermana_<h>
                   cort_completado_<h>, cort_completado_<h>_tibia,
                   cort_completado_fria
                   cort_mj_<h>_<entrada|ganado|saltado>
                   cort_album_<encuentro|cumple|fin>       (Cap. 2)

game/audio/        amb_viento.ogg, silencio_exterior.ogg, amb_reloj.ogg, amb_montana_rusa.ogg

```

**Los nombres de archivo no repiten el prefijo de su carpeta. Las variables sí lo
conservan.** `define audio.sfx_timbre = "audio/sfx/timbre.mp3"`. En el guion,
`play sound sfx_timbre` se distingue de un vistazo de `play music cotidiano`, y
eso se pierde si se acortan los dos lados a la vez. Los ocho BGM no lo necesitan
porque `hogar`, `cena` o `contrato` ya son palabras que no se confunden.

**OGG para todo lo que cicle, MP3 para los efectos puntuales.** El MP3 mete un
silencio en el punto de bucle: un golpe de puerta no cicla, un viento sí. 
pisadas_pista es el caso límite: es un efecto, pero cicla (loop), así que 
va en .ogg. Los ambientes llevan prefijo amb_ en la variable 
(amb_viento, amb_silencio_exterior, amb_reloj) y se tocan por el canal ambiente.

Todo en minúsculas, sin espacios ni tildes. Ren'Py distingue mayúsculas en Linux
y Android: un `SFX_Papel.mp3` funciona en Windows y revienta al exportar.

**Renombrar un `define` obliga a renombrar todos sus `play`.** Es la causa de que
el archivo quedara a medias una vez, con cinco pistas con prefijo y tres sin él
apuntando a nombres inexistentes.

---

## 2. Fuentes y licencias

| Sitio | Condición |
|---|---|
| 効果音ラボ (soundeffect-lab.info) | Sin crédito, sin informe, sin enlace. Empaquetar en el juego permitido. Prohibido redistribuir los archivos sueltos y el uso adulto |
| 魔王魂 | CC BY 4.0. Crédito **obligatorio**: `音楽：魔王魂`. Autoriza el cifrado para creación de juegos |
| DOVA-SYNDROME | Uso en juegos permitido. Gestionan su propio Content ID y no reclaman. **Pasó a llamarse OpenTracks el 15/09/2026** |
| Springin' Sound Stock | Crédito opcional. Uso comercial y venta de juegos permitidos |
| PeriTune | Crédito opcional. Prohibido registrar en Content ID |

**効果音ラボ es la fuente por defecto para efectos.** Es la única que no pide
crédito de ninguna clase, y su catálogo es de vida cotidiana japonesa, que es
exactamente lo que pide este juego: campana escolar, silla de aula, bolsa de
conbini.

### Alternativas si algo no aparece

- **Freesound** con el filtro «Creative Commons 0»: más de 730.000 sonidos, cerca
  de la mitad CC0, sin crédito. El filtro se aplica **por búsqueda** y hay que
  volver a marcarlo cada vez.
- **Pixabay**: licencia propia, uso comercial y sin atribución. Catálogo más
  pequeño pero se busca en español.
- **Sonniss GDC bundle**: calidad de estudio, descarga directa sin cuenta. El
  paquete de 2026 son 7,47 GB en WAV.
- **OtoLogic**: CC BY 4.0, crédito «OtoLogic». Japonés, tiene campana escolar.
- **ポケットサウンド**: gratis con crédito; admiten ponerlo en la página de
  presentación si no cabe dentro del juego.

**On-Jin queda descartada:** piden contacto previo si hay actividad comercial.

**YouTube no es una fuente.** Los canales de «sin copyright» no son titulares de
casi nada de lo que reparten y lo que dan es una descripción de vídeo, no una
licencia.

### Cómo buscar en 効果音ラボ

El buscador **no entiende frases**, solo palabras sueltas: `書類を置く` da cero
resultados, `紙` da veinte. La descarga es **un clic izquierdo**, no clic derecho.
Baja el **WAV** si vas a recortar, y exporta a MP3 al final: recortar un MP3 y
volver a exportarlo comprime dos veces.

---

## 3. Las pistas

| Cue | Pista | Fuente |
|---|---|---|
| `amb_viento` | 風 孤独感 | Springin' Sound Stock |
| `amb_reloj` | 振り子時計 | 効果音ラボ |
| `amb_montana_rusa` | Síntesis propia (AU02): viento, rieles y tres curvas, 19 s, con `<loop 3.0>`; −13,8 LUFS a propósito, para ir por delante de `caos` | Sin crédito |
| `caos` | Busy As A Bee (ハモおた) | DOVA |
| `cena` | アコースティック04 | 魔王魂 |
| `contrato` | Night Shade Story (shimtone) | DOVA |
| `cotidiano` | ピアノ25「Cookie Cookie」 | 魔王魂 |
| `descubrimiento` | Dreaming world | DOVA |
| `derrota` | ピアノ09 | 魔王魂 |
| `extraneza` | 日曜の午後 (KK) | DOVA |
| `guardia` | Blue Moon | DOVA |
| `hogar` | ピアノ34「静寂の世界へ」 | 魔王魂 |
| `hub` | Dailyfountain (かずち) | DOVA |
| `incomodo` | Zany Escape (Kobat) | DOVA |
| `main_theme` | Gotoubun no Kimochi piano cover | TheChiporpoise (con permiso) |
| `silencio_exterior` | 風 孤独感 | Springin' Sound Stock  |
| `tregua` | Lonely Town | DOVA |
| `ichika_tema` | Fancy Pop | DOVA |
| `itsuki_tema` | Rippling heartbeat | DOVA |
| `miku_tema` | The calm seaside | DOVA |
| `nino_tema` | Mad Trick (Prod. Khaim) | DOVA |
| `yotsuba_tema` | New Departure | DOVA |
| `acuario` (Cap. 2) | Aqua Blue (FLASH☆BEAT) | OpenTracks |
| `cita_yotsuba` (Cap. 2) | 能天気 (HARU) | OpenTracks |
| `cita_nino` (Cap. 2) | リコーダービート2 (Y8MD) | OpenTracks |
| `cita_ichika` (Cap. 2) | 小さな使者 (Heitaro Ashibe) | OpenTracks |
| `cita_miku` (Cap. 2) | そらいろ自転車 (Noru) | OpenTracks |
| `cita_itsuki` (Cap. 2) | マカロンとマグカップ (Crep) | OpenTracks |
| `cumpleanos` (Cap. 2) | 風のお便り (しんさんわーくす) | OpenTracks |
| `menu_cap2` y `main_theme_2` (Cap. 2, el mismo archivo) | «Day 1» (Red Velvet), cover de piano | Marco D. Piano Tutorial (con permiso) |

**Redes en inglés (22/12/2026):**
- `main_theme` se usa también en un reel en inglés. Falta confirmar que el permiso de
  TheChiporpoise cubre vídeos.
- «main_theme_quintillizas» se usa en otro reel, pero no es una pista del juego: su origen y sus
  derechos están sin confirmar. No añadirla a los créditos ni a `audio/`.


### Pistas del Capítulo 2 (AU01, 19/12/2026)

Las siete salen de **OpenTracks** (antes DOVA-SYNDROME), con licencia leída en su
página: uso comercial y en juegos gratuitos o de pago permitido; crédito **no
obligatorio** (solo lo exigen los juegos de música o ritmo desde 2027) pero pedido con
gusto, con el título y el autor tal como salen en el sitio, sin cambiarlos. Prohibido
redistribuir los archivos sueltos, dejarlos fáciles de copiar y registrarlos en
Content ID. Términos: licencia, artículo de juegos y artículo de uso de
[opentracks.com](https://opentracks.com/en/help/articles/license/).

| Cue (`define`) | Pista · autor · publicación | Página | `<loop>` | Duración del ogg |
|---|---|---|---|---|
| `audio.acuario` | Aqua Blue · FLASH☆BEAT · 2021-06-07 | `bgm/detail/14646` | 60.07 | 132,1 s |
| `audio.cita_yotsuba` | 能天気 · HARU · 2015-12-12 | `bgm/detail/3927` | 27.887 | 93,8 s |
| `audio.cita_nino` | リコーダービート2 · Y8MD · 2015-05-09 | `bgm/detail/3132` | 1.393 | 161,4 s |
| `audio.cita_ichika` | 小さな使者 · Heitaro Ashibe · 2023-11-13 | `bgm/detail/19766` | 1.347 | 124,8 s |
| `audio.cita_miku` | そらいろ自転車 (pista 2, la de bucle) · Noru · 2022-09-20 | `bgm/detail/17320` | entero, sin `<loop>` | 142,0 s |
| `audio.cita_itsuki` | マカロンとマグカップ · Crep · 2026-09-19 | `bgm/detail/23866` | 28.305 | 118,7 s |
| `audio.cumpleanos` | 風のお便り · しんさんわーくす · 2018-12-21 | `bgm/detail/10329` | 33.646 | 187,2 s |

- **Cómo se hicieron.** Cada MP3 se recortó en el final del bucle y se normalizó a
  −15 LUFS (pico real ≤ −1,3 dBTP). Los últimos 20 ms se mezclaron con los 20 ms
  anteriores al inicio del bucle, para que el salto no haga clic. Salida OGG (calidad
  5). Los puntos de bucle salen de comparar acordes y timbre al final contra el
  principio; el usuario los escuchó el 19/12 y los siete se oyen bien.
- **Cómo se tocan.** El `define` lleva el prefijo `<loop X>`: arranca desde el principio
  (la entrada suena una vez) y al llegar al final del ogg vuelve a X segundos. Con
  `play music cita_yotsuba fadein 2.0` basta.
- **Pendiente:** `cita_miku` es la pista 2 de Noru, la pensada para bucle, bajada del vídeo del canal oficial de OpenTracks en YouTube (mp3 de ~99 kbps, más pobre que los demás): se recortaron el silencio del principio y del final y vuelve al principio entero. Si la web deja bajar la pista 2 en mp3 de calidad, conviene cambiarla.
- **Tema del menú (`audio.menu_cap2`, `main_theme_2.ogg`, 19/12/2026; hasta el 02/01/2027, `menu.ogg`).** Cover de piano de «Day 1», de Marco D. Piano Tutorial ([vídeo](https://www.youtube.com/watch?v=I501fqie8DM)). Permiso del autor, textual: «Hi, Adrian. You can use the song with all freedom, just put my video in your credits.» Por eso los créditos llevan el enlace al vídeo: no quitarlo. Sale de un MP3 de 96 kbps. `<loop 71.54>`, 191,5 s, −14,9 LUFS, pico −1,2 dBTP: salta donde la onda de las dos vueltas es idéntica, 120 s justos. Empalme revisado con Earshot (mismos ataques y mismo pulso que sin cortar); falta que lo escuche Adrian.
  El mismo archivo suena también como tema principal del Cap. 2 (`audio.main_theme_2`, mismo `<loop 71.54>`): el pudín (Mov. 13), la sonrisa de Rena (17), la foto de hoy (19) y el final (21). Sustituye a `main_theme`, que queda para el Cap. 1 y el rol de créditos.
- **Antes de publicar:** la licencia pide cifrar o convertir los audios para que no se
  puedan copiar con facilidad; si no, los términos del juego deben prohibir extraerlos.
  Convertimos a OGG y los empaqueta el `.rpa`, pero los términos del juego no lo dicen.

### `descubrimiento` — ya existe

Pista de los cinco eventos de hermana del Capítulo 1: algo tranquilo y 
con curiosidad, sin dulzura. **Regla de uso: entra antes del monólogo de 
Futaro que precede al menú de decisión (cuando repasa lo que acaba de
ver de esa hermana)**. Sigue durante el menú y la rama, y sale en el 
cierre del evento con stop music fadeout 1.5. Antes de ese punto suena
el tema de la hermana, y descubrimiento lo reemplaza.

En el Capítulo 2 no suena en las citas, pero sí en dos beats (C05): la Grieta
de Ichika y, en la rama cálida de Yotsuba, desde que habla Ichika.

**`hogar` suena exactamente dos veces en todo el prólogo**: bajo el retrato
familiar y en «Bien. Que sea difícil». Es el tema de Futaro. Si sonara también
durante la cena dejaría de ser un tema y sería fondo — por eso existe `cena`.
Desde el Capítulo 1, hogar suena siempre que el fondo es bg_cuarto_mc (o bg_cuarto_mc_dia, el de día), sin 
importar la situación: es el cuarto y el tema de Futaro. Entra siempre después
de un stop music, para que lo haga sobre silencio. En el beat casa vuelve al 
final de cada reflexión con `play music hogar` fadein 2.0 volume 0.7. 
La regla de «solo dos veces» vale únicamente para el prólogo.

### Temas por hermana (`ichika_tema`, `nino_tema`, `miku_tema`, `yotsuba_tema`, `itsuki_tema`)

Suenan al llegar al hub de cada una, en su reacción de las interconexiones 
y en su reflexión del beat casa. Cuando llega la decisión, descubrimiento los reemplaza.
En el evento de Ichika su tema se calla cuando despierta sin actuar (`stop music`) y
vuelve en el plano de la sala, cuando vuelve la actuación.

### `guardia` y `tregua`

**guardia:** pista exclusiva de las escenas de tensión intensa (hoy, el beat de Nino). 
Suena de principio a fin de la escena.

**tregua:** beat de Itsuki, a volumen normal. Entra sobre el viento, porque la línea
siguiente dice que sigue soplando; el viento se corta (`stop ambiente`) en el plano
siguiente de la azotea.

**derrota:** además de los finales malos, se usa en la interconexión 4 porque es de
las menos usadas y no suena a fracaso total.

**El viento se alargó a mano en Audacity.** El original dura 4 s y un ciclo tan
corto se reconoce enseguida. Se repitió 7 veces hasta 35 s con fundidos de un
segundo en los extremos. Queda un bajón de volumen cada 35 s, imperceptible
porque va por debajo del diálogo.

---

## 4. Los efectos

Los del prólogo son de 効果音ラボ. Los nuevos del Capítulo 1 
(`pisadas_pista`, `taza_mesa`, `mochila_suelo`, `lapiz_mesa`, `celular`,
`estomago`, `camara`) 
salen de Freesound  porque 効果音ラボ no tenía: confirma la licencia de cada
uno. Los términos de búsqueda de 効果音ラボ son en japonés, que es lo único
que entiende su buscador.

| Variable | Origen | Notas de montaje |
|---|---|---|
| `sfx_papel_mesa` | 紙を広げる1 | Comprimido y normalizado: venía muy bajo |
| `sfx_timbre` | 学校のチャイム | Original 26 s → recortado a 5 s con fundido de salida |
| `sfx_silla` | 教室の机の椅子を引く | Normalizado; el archivo original era muy flojo |
| `sfx_toque_puerta` | 木のドアをノック1 | Dos golpes sobre madera |
| `sfx_manija` | ドアノブをひねる1 | Menos de 1 s a propósito, ver más abajo |
| `sfx_puerta_abre` | ドアを開ける2 (残響少なめ) | Pareja seca con `puerta_cierra` |
| `sfx_correr` | 学校の廊下を走る | 5,7 s → 1 s, últimos 4 pasos, con el último amplificado 3 dB para fabricar la frenada |
| `sfx_portazo` | derivado de `puerta_cierra` | Amplificado y con la entrada recortada |
| `sfx_bolsa` | ビニール袋 | 17 s → 1 s, el tramo del 0:14 al 0:15 |
| `sfx_hoja` | ページをめくる1 | La versión lenta, no la rápida |
| `sfx_puerta_cierra` | ドアを閉める2 (残響なし) | Un solo archivo, cinco reproducciones |
| `sfx_pisadas_pista` | Freesound |	.ogg, cicla con loop; se corta con stop sound |
| `sfx_taza_mesa` | Freesound |	Golpe seco de cerámica, sin rebote |
| `sfx_mochila_suelo` | Freesound |	Tela sobre concreto, un golpe sordo sin eco |
| `sfx_lapiz_mesa` | 	Freesound |	Madera contra madera, pequeño y seco |
| `sfx_celular` | Freesound |	Vibración corta. En el chat del grupo lo lanza `chat_reproducir`: una vez por ráfaga, la primera a 1.5 y las demás a 0.75 |
| `sfx_estomago` | Freesound | Beat de Itsuki, 3,6 s; `play audio`, volumen 1.5. CC0 (sin atribución) |
| `sfx_camara` | Freesound | Evento 6, foto del grupo, 0,6 s; `play audio`, volumen 1.5. También en la cita de Miku (C03b), dos veces a volumen 1.0: gesto «foto» (Mov. 2) y la foto de la cálida (Mov. 5). CC0 (sin atribución) |
| `sfx_silbato` | Síntesis propia (AU02) | Dos pitidos, 1,9 s, a 0.6. Cumpleaños 2: diez sitios, solo donde el texto lo cuenta |
| `sfx_llavero` | Síntesis propia (AU02) | Metal pequeño que tintinea, 1,3 s. El llavero del tiburón ballena en su caja: víspera y cumpleaños |
| `sfx_globo` | Síntesis propia (AU02) | Estallido, 0,8 s, a 1.2. Cumpleaños |
| `sfx_crujido` | Síntesis propia (AU02) | Algo cruje o hace «crac», 0,6 s. Beat de Miku, víspera y cumpleaños. En la 467 del beat de Miku va por `audio`, porque detrás suena la taza |
| `sfx_soplido` | Síntesis propia (AU02) | Soplo largo, 1,5 s. Las velas del cumpleaños |
| `sfx_aplausos` | Earshot (`clap/hands`), montado (AU02) | Siete personas, sin voces, 3,6 s. Cita de Miku y cumpleaños |
| `sfx_interruptor` | Earshot (`switch/wall`), montado (AU02) | Dos clics con cola de sala, 0,9 s. Cita de Ichika y cumpleaños |
| `sfx_lata` | Earshot (`can/open`) más gas (AU02) | 2 s. Cita de Miku, solo con el Cap. 1 cálido |
| `sfx_monedas` | Earshot (`coin/drop`), cuatro seguidas (AU02) | 2,4 s. Cita de Itsuki: el precio de cuatro pinchos |
| `sfx_cinta` | Earshot (`tape/peel`), filtrada (AU02) | Un tirón, 0,9 s. Víspera |
| `sfx_rotulador` | Earshot (`marker/whiteboard`) (AU02) | 2,2 s. Cita y beat de Yotsuba, cumpleaños |
| `sfx_lapiz_raya` | Earshot (`pencil/write`) (AU02) | 3 s. Cita de Itsuki, beat de Ichika y cumpleaños |
| `sfx_clac` | Earshot (`ratchet/wrench`) (AU02) | El trinquete de la montaña rusa, 2,6 s. Cita de Yotsuba |
| `sfx_refrigerador` | Earshot (`fridge/hum`) (AU02) | Zumbido, 5 s. Víspera |
| `sfx_acierto` | Síntesis (`generar_cortinillas.py mj`) | Acierto dentro de los minijuegos. Lo lanza `mj_sfx("acierto")` por el canal `audio`; dos iguales en 0,08 s suenan una vez |
| `sfx_fallo` | Síntesis (`generar_cortinillas.py mj`) | Fallo dentro de los minijuegos, con `mj_sfx("fallo")`. Mismas reglas que el acierto |
| `obturador.mp3` (sin variable) | Derivado de `camara` (`generar_cortinillas.py album`) | Cortinilla `obturador` del Cap. 2. Sin el silencio inicial (0,09 s), paso alto a 250 Hz, 0,42 s con fundido final y pico a −1 dB (+3,5 dB): «clic» a 0,01 s y «clac» a 0,24 s, cuando se cierra el diafragma. Lo toca `album_con_sonido` por `audio` a 1.0 (≈ `camara` a 1.5) |
| `pagina.mp3` (sin variable) | Derivado de `hoja` (`generar_cortinillas.py album`) | Cortinilla `pagina` del Cap. 2. Sin los primeros 0,10 s, paso alto a 120 Hz, 0,77 s con fundido final y pico a −1 dB (+3,9 dB): el golpe del papel cae a ~0,59 s, cuando la hoja acaba de girar. Por `audio` a 1.0 (≈ `hoja` a 1.5). También en la entrada y las dos salidas de los minijuegos del Cap. 2 (M02, `mj_transicion_album`): en la entrada por el `with pagina`; en las salidas, con un `timer` al empezar a volverse la página |
| `visor.mp3` (sin variable) | Derivado de `camara` (`generar_cortinillas.py album`) | «Clic» del visor de «Hora de decidir» en el Cap. 2 (U03, `choice_peso` en `07_ui.rpy`) y el de la washi al pegarse en «Cita completada» (U04b, `hub_corcho.rpy`). Solo el primer «clic» de `camara` (desde 0,09 s, 0,13 s, sin el «clac»), paso alto a 250 Hz, fundido de 0,04 s y pico a −1 dB (+5,0 dB). Suena en `DEC_RITMOS_ALBUM["clic"]` (0,50 s), cuando el visor acaba de cerrarse, por `audio` a 0,8. Sale mudo en rollback, carga, modo saltar y con «Transiciones» apagado. Sin material nuevo. También es la foto de la salida «ganado» de los minijuegos del Cap. 2 (M02), a 0,10 s, por `audio` a 0,8 |

### Cortinillas

Los jingles de las animaciones de interfaz: campanitas tipo celesta en Re mayor
pentatónico, una nota por hermana (Ichika Re, Nino Mi, Miku Fa#, Yotsuba La,
Itsuki Si). **No vienen de ninguna web**: los genera desde cero
`herramientas/generar_cortinillas.py` (numpy, scipy y ffmpeg), que también saca
`acierto` y `fallo`. Sus tiempos están copiados de los `.rpy` que los usan: si
cambia uno, cambia el otro y se regenera.

Suenan por el canal `cortinilla` (ver §7). `cort_sonar(jingle)` reproduce
`audio/sfx/cort_<jingle>.ogg` y, si el archivo falta, la animación sale muda.

| Familia | Pantalla |
|---|---|
| `cort_capitulo`, `cort_examen`, `cort_fin`, `cort_hub`, `cort_hermana_<h>` | Tarjetas de capítulo y de sección, `label cortinilla` (`13_transiciones.rpy`) |
| `cort_completado_<h>[_tibia]`, `cort_completado_fria` | Hub completado, `hub_completado` (`hub_mapa.rpy`) |
| `cort_mj_<h>_<entrada\|ganado\|saltado>` | Entrada y salida de los minijuegos (`10_mj_transicion.rpy`) |
| `cort_mj_<h>_saltado` | Rótulo «Hora de decidir» de las decisiones con peso (`07_ui.rpy`) |
| `cort_completado_<h>[_tibia]` | Barra de progreso de las chicas (`14_progreso_chicas.rpy`, con su propio `prog_sonar`, que funde el sting anterior) |

**Las tarjetas del Cap. 2 (U15) suenan a álbum, no a campanitas.** `cort_album_encuentro`,
`cort_album_cumple` y `cort_album_fin` son cuerda pulsada sintetizada (tipo ukelele, en Do
mayor) con papel de `hoja.mp3`; los saca `python generar_cortinillas.py album` y van por el
canal `cortinilla`. Encuentro es una sola para las cinco y muy corta, para no pisar la
música de la cita. «5 de mayo» usa `cort_examen` (es la tarjeta del inicio, que usa
`cort_capitulo`, con el cambio de cinta) y el final malo no suena. Sus tiempos están en
`CORT2_RITMOS` y copiados en `RITMOS_ALBUM`: si cambia uno, cambia el otro.

**Las cortinillas del Cap. 2 no son jingles.** `obturador` y `pagina`
(`13b_cortinillas_album.rpy`) suenan con un efecto real, no con campanitas: el clic de
una cámara y una hoja de papel, derivados de `camara` y `hoja` (tabla de arriba). Van
por `audio`, no por `cortinilla`, porque son golpes y no un motivo musical. Lo mismo el
«clic» del visor de «Hora de decidir» del Cap. 2 (`visor.mp3`), aunque el rótulo del
Cap. 1 suene por `cortinilla` (es un jingle). Sin
material nuevo: los créditos no cambian.

**`portazo` y `puerta_cierra` son la misma puerta a propósito.** El portazo se
fabricó a partir del cierre: amplificar al máximo sin distorsionar y recortar la
entrada, que es el roce de la hoja moviéndose antes del golpe. Sin esa entrada, el
oído lee el sonido como una puerta abierta de golpe. Si algún día se sustituye
uno, revisar el otro.

**`manija` tiene que quedar por debajo de un segundo.** El siguiente efecto entra
nueve líneas después y ambos caen en el canal `sound`, que es único: si el jugador
va rápido, uno corta al otro.

**Los sonidos secos importan.** `puerta_abre` y `puerta_cierra` se eligieron los
dos sin reverberación y casi seguro de la misma sesión de grabación. Sin cola de
eco, el mismo archivo aguanta bien los distintos volúmenes de la escena 7 sin que
se delate la repetición.

---

**Los de AU02 no piden crédito:** lo que genera Earshot es de quien lo genera, y los demás son síntesis
propia. Para cambiar uno basta con sustituir su `.ogg` con el mismo nombre. En el Cap. 2 también se
reutilizan `manija`, `hoja`, `silla`, `puerta_abre`, `puerta_cierra`, `bolsa`, `lapiz_mesa`,
`papel_mesa`, `mochila_suelo`, `toque_puerta` y `correr`.

## 5. Escala de volumen

**La referencia es 2.5, no 1.0.** Ren'Py multiplica de verdad por encima de 1.0.

| Nivel | Qué |
|---|---|
| 2.5 | Portazo de Itsuki y el lápiz del beat casa |
| 2.0 | Hoja, la puerta de Nino en la escena 7, el lápiz en el evento de Itsuki y el de Yotsuba en el evento 6 |
| 1.75 | Pasos de Yotsuba (pisadas_pista, con loop) |
| 1.5 | Campana, toque de puerta, pomo, puerta que abre Ichika, mochila, celular, papel, bolsa, la silla fuerte, la taza de Nino y el lápiz de Nino en el evento 6 |
| 1.2 | Las tres puertas que se cierran después de la de Nino y la puerta de la azotea del prólogo |
| 1.0 | La puerta de Maruo, su taza, y la puerta de Isanari en el beat casa |

Papel, silla y bolsa estaban a 2.5 porque sus archivos eran flojos. Ya normalizados,
a ese número sonaban casi como el portazo y recortaban: desde v1.1 van a 1.5, igual
que la taza de Nino (antes 2.0). La de Maruo está abajo a propósito: cierra «con la calma de quien ya dio
una orden», y que suene bajísimo comparado con todo lo demás dice exactamente eso.

**Lo que no puede pasar es que un pomo suene como un portazo.** Si hay que subir
algo, subir el archivo, no el número.

### La regla de fondo

**Los volúmenes se calibran contra la música que suena debajo, no en abstracto.**
El papel se puso primero a 0.4 razonando sobre el papel solo, y estaba mal: `cena`
es guitarra acústica y ocupa su mismo rango de frecuencias. No era cuestión de
nivel sino de enmascaramiento. (Desde v1.1 en ese punto entra `extraneza` y el
papel va a 1.5.)

### Nivel global de la mezcla

```renpy
define config.default_music_volume = 0.7
define config.default_sfx_volume = 1.0
```

En `options.rpy`. Con la música al 100 % los efectos suaves quedaban tapados por
completo. Es solo el punto de partida del jugador: el botón **Restablecer** de
Opciones vuelve a estos valores.

**Ojo al depurar:** el control de música de las preferencias es un multiplicador
global. Si el jugador lo pone al máximo y los efectos a la mitad, la proporción la
fija el menú y no el guion. Probar siempre con los dos controles a la par, que es
como va a llegar el juego a la gente.

### Cuando un efecto no se oye

En este orden:

1. **Normalizar** el archivo a −1 dB en Audacity. Si la onda ocupa una franja fina
   en el centro de la pista, viene grabado bajo y ningún número lo va a arreglar.
2. **Comprimir y volver a normalizar.** El compresor sube todo lo que está por
   debajo del pico y hace que el sonido ocupe más aunque el máximo no cambie. Ese
   orden —comprimir, luego normalizar— es el que gana volumen percibido.
3. **Cambiar el archivo.** Si después de todo esto sigue tapado, la respuesta
   honesta no es seguir apretando: hay sonidos intrínsecamente pequeños y hay
   pistas que no les dejan sitio.
   
### Normalización de los archivos

Objetivo de partida: **BGM a −15 LUFS** y **SFX a −23 LUFS**, con pico real máximo
de −1 dBTP. Normalizar el archivo fija cuánto suena al 100 %; el control de Ren'Py
lo multiplica entre 0 y 1 sin poder subirlo, por eso el volumen por defecto de la
música es 0,7 y no 1,0.

- **LUFS mide mal los sonidos de menos de 0,4 s** (un portazo, un clic de
  interfaz): para esos, igualar el pico es más fiable.
- Los multiplicadores `volume 2.5`, `1.5`… de la tabla de arriba se calibraron
  contra los niveles de **antes** de esta normalización. Tras renormalizar hay que
  volver a escuchar cada escena con efecto y ajustarlos.

---

## 6. Ducking: eliminado en v1.1

Existió una `duck()` que hacía dos `renpy.music.set_volume` seguidos (bajar a 0.4
en 0,2 s y volver a 1.0 en 1,5 s), en 15 sitios del prólogo, del Capítulo 1 y del
chat. **Nunca sonó.** El canal tiene una sola rampa de volumen: la segunda llamada
sustituye a la primera y arranca desde el volumen de ese instante, que aún es 1.0.
Como todo el juego se calibró y se probó sin la bajada, se quitó en vez de
arreglarla.

Si algún día hace falta apartar la música, la subida tiene que lanzarse cuando la
bajada ya ha terminado (con un `timer` de pantalla, por ejemplo), nunca en la línea
siguiente. Y al escucharlo, comprobar que la bajada se oye de verdad.

---

## 7. Canales

```renpy
renpy.music.register_channel("ambiente", "music", loop=True)
```

Canal aparte para sonidos de fondo en bucle que deben sonar por debajo de la
música sin cortarla. **Va al mezclador de música, no al de efectos.** Con `sfx` el
viento se comportaba como un golpe puntual: se ponía delante del texto en vez de
quedarse detrás. Además así el jugador lo regula desde el control de música, que
es donde lo va a buscar.

El ambiente lleva volumen explícito y fundido largo:

```renpy
play ambiente amb_viento fadein 3.0 volume 0.35
```

Un ambiente no empieza, ya estaba ahí. Con tres segundos entra sin que se note el
momento exacto. El 0.35 es bajo a propósito: los ambientes funcionan mucho más
bajos de lo que uno cree, y el criterio es que a mitad de escena ya no te acuerdes
de que está sonando, pero que si lo quitaras lo echaras de menos.

sound es único: un play sound ... loop lo ocupa hasta el stop sound, y cualquier 
otro play sound lo corta. ambiente cicla solo (no hace falta loop) y es donde 
van amb_viento, amb_silencio_exterior y amb_reloj: play ambiente amb_reloj fadein
2.0 volume 0.4 y stop ambiente fadeout 1.0. El reloj solo marca cuenta atrás: 
interconexión 5, exámenes del final malo B y examen del evento 6.

```renpy
renpy.music.register_channel("cortinilla", "sfx", loop=False)
```

En el `init python` de `13_transiciones.rpy`. Es para los jingles de las cortinillas de
los dos capítulos (§4). Canal propio, para no pisar ni `sound` ni la pista que esté
sonando. No cicla. Las pantallas lo cierran con `stop cortinilla fadeout …` al terminar.

**Va al mezclador de Sonido** (Adrian, 27/12; en la v1.1 iba al de Música): se callaba al
silenciar la música. `cort_sonar` y `prog_sonar` lo tocan a `CORT_VOLUMEN` (0.6), unos
7 dB por encima de como sonaba con la Música de fábrica (70 %, unos 12 dB menos).

Los efectos que no pueden cortarse entre sí van por `audio`, el canal de efectos
de Ren'Py que admite varios sonidos a la vez: `play audio sfx_estomago`,
`sfx_camara`, los `mj_sfx` de los minijuegos y las cortinillas del Cap. 2.

**`audio` no es un canal, es un reparto:** cada sonido va al primer subcanal libre
(`audio 0`, `audio 1`…). Por eso `renpy.music.get_playing("audio")` devuelve siempre
`None`; para comprobar si algo suena hay que preguntar por `"audio 0"`.

---

## 8. Montaje — lo que se aprendió en el prólogo

### Los silencios rinden más que las pistas

Son la parte que más trabaja y la que más se olvida. En el prólogo hay cinco:

- **El monólogo de apertura.** Hace que la entrada de `hogar` signifique algo.
- **La campana del instituto.** Suena sola, sobre silencio, durante una línea
  entera; `cotidiano` entra después. Antes sonaban a la vez y chocaban: la campana
  es una melodía con notas concretas y la pista está en otra tonalidad. Dos
  melodías en tonalidades distintas disuenan aunque una esté bajita.
- **`cg_manija_edificio`.** Dos segundos de nada antes de la revelación.
- **Antes de que aparezca Maruo**, con `fadeout 0.3`. Corte seco: aquí el juego
  deja de ser una comedia.
- **Desde que sale del edificio hasta «Bien. Que sea difícil».** «Despedido.» cae
  en seco. La música vuelve cuando decide no rendirse, no antes.

### Medir cuántas líneas cubre cada pista

Es la comprobación que descubre errores invisibles leyendo el guion. En el prólogo
aparecieron dos: `caos` sonaba **5 líneas** (una pista de 2:52 desperdiciada) y
había un `cotidiano` de **6 líneas** que no daba tiempo ni a entrar con su propio
fundido.

Tres decisiones de montaje salieron de esa medición:

- **`caos` arranca en el portazo de Itsuki**, a la vez que el golpe, no después de
  «Quintillizas». Antes `extraneza` cargaba con 114 líneas y seis ánimos distintos.
- **La azotea va sin música, solo viento.** Ahí los dos están callados sin saber
  qué decirse: no es la bronca del aula, es lo contrario. Resolvió de paso que
  `incomodo` tuviera que servir a dos escenas opuestas, y sin gastar una pista.
- **`derrota` se corta antes del portazo de Nino.** Las cuatro puertas suenan sobre
  silencio, que pesa más, y la pista deja de dar cinco vueltas.

### El silencio también es el sitio

En el evento de la biblioteca el silencio no hay que fabricarlo, ya está en el
escenario. Eso lo convierte en el mejor lugar del juego para estrenar una pista:
cuando `descubrimiento` entra sobre una sala en la que no sonaba nada, la entrada
se oye entera. La regla general que deja el prólogo se sostiene aquí sin esfuerzo
— **una pista solo significa algo si antes hubo silencio.**

### Un capítulo entero puede no necesitar efectos nuevos

La apertura del Capítulo 1 y el evento de Miku se montan **con los efectos que ya 
existían tras el prólogo**: timbre, hoja, papel, silla y las dos puertas. Antes 
de salir a buscar sonidos nuevos, revisar la tabla de arriba: los archivos ya están
recortados, normalizados y calibrados contra la música, que es la parte cara. Un
efecto nuevo cuesta una tarde; reutilizar uno cuesta escribir su nombre.
El resto del Capítulo 1 sí pidió efectos nuevos, siempre porque la escena los 
narra: `pisadas`, `taza`, `mochila`, `lápiz`, `celular` y el tic-tac del `reloj`.

### La repetición idéntica es un recurso

Las cuatro puertas de la escena 7 usan el mismo archivo sin variar nada más que el
volumen. Que se repita igual es lo que hace que la última suene más sola que la
primera.

## 9. Música por situación (Capítulo 1)

| Situación |	Música |
|---|---|
| Cuarto de Futaro | `hogar` siempre |
| Llegada al hub y reacción de la hermana	| Su tema |
| Mapa de los hubs | `hub` |
| Monólogo previo a la decisión hasta el cierre	| `descubrimiento` |
| Escena de tensión intensa (beat de Nino) | `guardia` |
| Azotea del beat de Itsuki	| Viento, `tregua` encima y en el plano siguiente se corta el viento |
| Maruo	| `contrato` |
| Víspera de exámenes en el aula (interconexión 5) | `extraneza` |
| Beat casa: cena con Raiha | `cena`; silencio desde que llega Isanari |
| Camino al instituto de la interconexión 4 | Silencio |
| Quejas de la interconexión 6	| `derrota`; el cierre de Itsuki, `incomodo` |
| Estudio en el departamento tras las quejas | `cotidiano` en clima buena, `extraneza` en mixta, `derrota` en mala |
| Domingo al salir | `cotidiano` en clima buena, `extraneza` en mixta, silencio en mala |
| Exámenes | Sin música, `amb_reloj` bajo |
| Rol de créditos y «Continuará» (`16_creditos.rpy`) | `main_theme`, sigue sin cortes hasta el menú principal |

### Usos por pista

| Pista | Dónde suena |
|---|---|
| `hogar` | Prólogo (dos veces), cuarto de Futaro en el Capítulo 1, chat de grupo |
| `cena` | Cena del prólogo hasta la oferta, apertura, interconexión 2, beat casa hasta Isanari, vuelta a casa del evento 6 |
| `cotidiano` | Instituto y edificio en el prólogo, apertura, interconexiones 1, 3, 5 y 6, estudio y domingo en clima buena, evento 6 |
| `extraneza` | Oferta de Isanari, revelación de las cinco (prólogo), apertura, interconexiones 4 y 5, rama mixta de la 6 |
| `incomodo` | Aula del prólogo, apertura, interconexiones 1, 2, 5 y 6 |
| `caos` | Prólogo (portazo de Itsuki) y apertura (departamento) |
| `contrato` | Escenas de Maruo |
| `derrota` | Prólogo, interconexiones 4 y 6, evento 6, final malo |
| `descubrimiento` | Decisión de los cinco eventos de hermana y monólogos del evento 6 |
| `guardia` | Beat de Nino |
| `tregua` | Beat de Itsuki |
| `hub` | Mapa de los tres hubs |
| `main_theme` | Menú principal del Cap. 1 (hasta terminar la apertura del Cap. 2), mesa del evento 6, créditos |
| `main_theme_2` | Cap. 2: el pudín (G12), la sonrisa de Rena, la foto de hoy y el final del cumpleaños (G13) |

Una pista de 60-75 s (`cena`, `cotidiano`, `hub`, `ichika_tema`, el viento) no debe
dar más de unas tres vueltas seguidas, a 4 s por línea de diálogo. Quedan apenas por
encima el discurso del evento 6 (3,2) y la azotea de Itsuki (3,3).

### Capítulo 2 (regla de CAP2_DEFINICION, «Música»; beats de Yotsuba e Ichika integrados en C05; el de Miku, la víspera y el acuario, en C06)

| Situación | Música |
|---|---|
| Cita, de la Llegada a la Grieta | Su pista nueva (`cita_<hermana>`) |
| La Grieta (AU02, 30/12) | Se corta la pista de la cita, de 2 a 6 líneas de silencio, y entra `tregua` a 0.5 con `fadein 2.0`, solo hasta el CG 4. Es un puente: no debe quitarle sitio a la pista de la cita |
| CG 4 (la decisión) | El tema de la hermana (`<hermana>_tema`) |
| Mov. 5 y momento cálido, rama cálida | Sigue el tema de la hermana. En Ichika vuelve `cita_ichika` con el salón vacío (914), para no repetir tanto su tema |
| Mov. 5, rama tibia | La música se corta al empezar y vuelve el tema de la hermana cuando ella vuelve. La espera, si es larga, con `amb_silencio_exterior` a 2.0 (Yotsuba y Nino). En Ichika no se corta |
| Mov. 5, rama fría | La música se corta y entra `derrota` (AU02). Las dos últimas líneas pueden quedar mudas |
| Dentro de la cita (AU02) | Yotsuba: `caos` a 0.5 en la montaña rusa, con `sfx_clac` en la subida y `amb_montana_rusa` a 1.0 en la bajada (unos 6 dB por encima de la música). Itsuki: `cena` con las bolitas de pulpo. Después vuelve la pista de la cita |
| Cualquier cita | `descubrimiento` no suena |
| Beat de Yotsuba (C05, 22/12) | `cotidiano`; en la Grieta solo `amb_reloj` a 1.0; `yotsuba_tema` desde la Decisión hasta el fundido a negro (en la cálida, `descubrimiento` cuando habla Ichika); `cotidiano` al día siguiente |
| Beat de Ichika (C05, 22/12; AU02) | `cotidiano`; `extraneza` desde el horario en el mantel; `descubrimiento` a 0.6 en la Grieta; `ichika_tema` desde la Decisión hasta «11 días» |
| Beat de Miku (C06, 28/12) | Sin silencios: `cotidiano`; `caos` desde el humo hasta probarlo; `tregua` en la Grieta; `miku_tema` desde la Decisión; `cotidiano` cuando llega Nino |
| Víspera (C06, 28/12; AU02) | Sin silencios: `cena`; `descubrimiento` a 0.6 al adivinar el primer regalo; `extraneza` al esconder las cajas; `caos` al entrar Yotsuba; `cotidiano` desde el trozo de papel; `cena` en el Mov. 4; `descubrimiento` a 0.6 con la tercera caja; `acuario` con la entrada (guiño, único sitio fuera del acuario); `hogar` al explicar por qué gasta su sueldo; `cotidiano` con Isanari; `hogar` desde que Raiha se duerme. Collage con cita: `cita_<hermana>` al abrir la página y `cena` al cerrarla; tras el de Yotsuba, `hogar` directamente. Sin cita o con `vispera_rapida`, sigue `cena` |
| Apertura, variante `dormir` (27/12) | Abre sin música: el chat a oscuras, solo con `sfx_celular`; `hogar` al despertar |
| Apertura, variante `promesa` (28/12) | `hogar`; el tema de la hermana en su promesa; `hogar` otra vez al volver con Raiha, hasta salir al acuario |
| Apertura en el acuario (AU02) | `acuario` al entrar, en el gran tanque y en la foto. Al aparecer cada hermana, su tema; `yotsuba` otra vez con Raiha y el llavero. En el tren, ya fuera, `hogar` hasta el cuarto |
| Cumpleaños 1 (C07a, 28/12; pulido 29/12) | `cotidiano` en casa; `cumpleanos` al abrirse la puerta; `cena` desde «¡A sentarse!» (AU02); `cumpleanos` tras la tarjeta «Cinco deseos» (con `if_changed`); `hogar` desde la foto de Nino hasta que Miku cierra el álbum; `caos` solo con el pastel tibio; `yotsuba` al abrir su caja; `cumpleanos` desde «¡Falta una cosa!». `extraneza` en «¡Vivan los novios!» y `cumpleanos` al abrir los regalos (AU02) |
| Cumpleaños 2 (C07b) | Sin silencios. Con cita cálida, cada momento lleva `cita_<hermana>`, y su tema (`<hermana>`) solo en el minijuego. **Ichika:** `caos`; sin cálida, `extraneza` (AU02); `tregua` si se duerme (beat cálido). **Miku:** `incomodo` si se entera de lo de la sal (beat tibio); sin cálida, `miku`. **Yotsuba:** `cumpleanos`; `descubrimiento` con el quinto renglón (beat cálido). **Nino:** `hogar` al contar lo del pelo; sin cálida, `nino`; `cena` al comer. **Itsuki:** sin cálida, `itsuki`. **El sexto:** `cumpleanos` y, con el pudín, `main_theme_2` |
| Cumpleaños 3 (C07, 02/01; borrador, sin escuchar) | Sin silencios: `cumpleanos`; `extraneza` al saber quién contrató al fotógrafo. **Mov. 15:** `contrato`, `cotidiano`, `hogar` (el plato de Nino), `tregua` (la foto vieja), `cumpleanos`. **16:** `yotsuba` (su regalo), `hogar` (el abrazo), `cumpleanos`. **17:** `tregua` y `main_theme_2` (la sonrisa). **18:** `contrato`, `descubrimiento` (la pregunta), `cumpleanos`. **19:** `main_theme_2` (la foto y el álbum), `cumpleanos`. **20:** `acuario` (la calle), `hogar` (el recuerdo). **21:** `main_theme_2`, del nombre nuevo hasta que se cierra el álbum |
| Menú principal del Cap. 2 | `menu_cap2` (cover de «Day 1»); lo elige `menu_elegir_musica`. Suena sin cortes en los submenús y para al empezar la partida |

**Volumen (AU02):** `cotidiano` y `hogar` están a −10,3 LUFS y `main_theme` a −12,7, por encima de
los −15 del resto. En el Cap. 2 van a `volume 0.6`, `0.6` y `0.75`; los archivos no se tocan porque
también suenan en el Cap. 1. Al añadir una entrada nueva de esas pistas, ponerle ese volumen.

**Medido (AU02, 30/12):** a 4 s por línea, solo tres entradas pasan de 3 vueltas, todas entre 3,2 y
3,3: `cotidiano` al abrir el beat de Yotsuba, `cena` al abrir la víspera y `yotsuba` en su cita
cálida. Antes, `acuario` daba casi 17. Detalle y medidas de cada pista: `CAPITULO_2/AU02_TABLA.md`.
Falta la segunda parte: conexiones, G13 y su chat (ya llevan música y efectos, sin escuchar), y el final malo.

# Reparto del fandub · Prólogo + Cap. 1

**Reparto confirmado por Adrián el 13 de diciembre de 2026.** No se piden tomas nuevas del casting: lo que
salió en la revisión va en §5 como notas para tener en cuenta al empezar a doblar. Nada del juego (`.rpy`) se
ha tocado. Revisión sobre la carpeta del Drive «Quintillizas Proyecto» (33 archivos) y la ficha de casting del
26 de noviembre.

**Corte que manda:** las voces del Cap. 1 entran en la v1.2 si llegan antes del **viernes 8 de enero**
(CRONOGRAMA_CAP2, X01).

## Reparto

| Personaje | Voz | A grabar | Interiores | Coro | Llamada |
|---|---|---|---|---|---|
| Ichika | **Valchica** | 278 | 44 | 4 | — |
| Nino | **Hikari** | 435 | 84 | 4 | — |
| Miku | **Maruu** | 264 | 43 | 4 | — |
| Yotsuba | **Dudevant** | 296 | 44 | 4 | — |
| Itsuki | **Nyomi** | 335 | 54 | 4 | — |
| Raiha | **Kikkun** | 131 | — | — | — |
| Isanari | **uutavy** (Yuto) | 80 | — | — | — |
| Maruo | **ThunderFD** | 104 | — | — | 8 |
| Profesor | **ThunderFD** | 13 | — | — | — |
| Reserva Cap. 2 y 3 | **Mitsuki** | — | — | — | — |

Totales de los guiones del 14 de diciembre (texto congelado en `6c6d777`). Interiores, coro y llamada ya van
dentro de «A grabar». Los guiones se regeneran con `tools/generar_guiones_fandub.py`.

Cumple las reglas: una voz por personaje, ninguna actriz hace dos hermanas ni hermana + Raiha, y todas salen de
las favoritas. Cómo se llegó a este reparto, en §4.

---

## 1. Seguridad

- `Quintillizas Proyecto/` está en `.gitignore` (comprobado con `git check-ignore`). Los audios no se han copiado
  a `game/` ni a ningún sitio del repo; solo se han leído. La decodificación se hizo en memoria (ffmpeg → array) y
  los resultados intermedios están fuera del repo.
- La transcripción se hizo en local (faster-whisper, modelo large-v3-turbo). Ningún audio salió de la máquina.
  No se usó `llm_critique` de Earshot, que sube el audio a Gemini.

### Qué mide Earshot y qué no

Earshot mide con exactitud el nivel de cada archivo (LUFS, pico real, recorte, suelo de ruido, ancho de banda,
brillo, ceros digitales) y compara sonidos con descripciones o entre sí usando modelos de audio general (CLAP,
AudioSet). **No transcribe, no da el tono (F0) y no reconoce hablantes.** Su similitud de timbre (`compare`) agrupa
por micrófono y sala, no por voz: las tres muestras de Kikkun salen casi idénticas entre sí (0,91–0,92) y las de
Dudevant lejos de todo (0,17–0,26) por su grabación de banda estrecha. Por eso no sirve para decidir qué hermanas se
distinguen. Para eso usé el tono por línea (librosa, pyin), que no depende del micrófono.

---

## 2. Inventario

Todos los archivos se atribuyen sin duda por nombre y carpeta. El único raro es
`Maruo Nakano/Demo_Mario Nakano_ThunderFD.mp3` («Mario» por «Maruo»), que es de ThunderFD para Maruo. **No hay
archivos sin dueño.** Nadie entregó un archivo por línea (`ichika_01.wav`) como pide la ficha: todos mandaron una
toma corrida por personaje. Para el casting da igual, pero en producción sí importa (ver §5).

| Personaje (líneas ficha) | Fanduber | Entregadas | Falta / nota |
|---|---|---|---|
| Ichika (6) | Dudevant | 6/6 | |
| | Kikkun ★ | 6/6 | |
| | Valchica ★ | 6/6 | |
| | Hikari ★ | 6/6 | |
| Nino (7) | Dudevant ★ | 7/7 | |
| | Nyomi ★ | **6/7** | **Falta la 3** («¡Ese es el problema!…»), que es de la Grieta |
| | Kikkun ★ | 7/7 | |
| | Hikari ★ | 7/7 | |
| Miku (6) | Nyomi ★ | 6/6 | |
| | Kikkun | 6/6 | |
| | Maruu ★ | 6/6 | |
| | Valchica | 6/6 | |
| | Dudevant ★ | 6/6 | |
| | Hikari | 6/6 | |
| Yotsuba (8) | Nyomi ★ | 8/8 | |
| | Dudevant ★ | 8/8 | |
| | Kikkun ★ | 8/8 | |
| Itsuki (7) | Nyomi ★ | **6/7** | **Falta la 4** («¡Me llamo Itsuki, para tu información!») |
| | Dudevant | 7/7 | El archivo incluye tomas falsas y comentarios («Otra vez al inicio, ¿ok?») y repite las líneas 1–3 |
| | Kikkun | 7/7 | |
| | Maruu | 7/7 | |
| | Valchica ★ | 7/7 | |
| | Hikari ★ | 7/7 | |
| Raiha (5) | Dudevant | 5/5 | |
| | Kikkun ★ | 5/5 | |
| | Mitsuki ★ | 5/5 | |
| | Valchica | 5/5 | |
| Isanari (5) | uutavy ★ | 5/5 | |
| | ThunderFD | 5/5 | |
| Maruo (5) | ThunderFD ★ | 5/5 | |
| | uutavy | 5/5 | |
| Profesor (5) | ThunderFD | 5/5 | |
| | uutavy | 5/5 | |

★ = favorita tuya / decidido.

---

## 3. Revisión técnica

### 3.1 Por fanduber

La cadena de grabación (micro, sala, exportación) es de cada persona y se repetirá en sus ~250 líneas de
producción. Por eso lo técnico se resume por persona. Nada de esto descarta a nadie, pero dice qué tiene que cuidar cada quien.

| Fanduber | Formato | Problema principal | Qué cuidar |
|---|---|---|---|
| **Kikkun** | AAC 48 kHz | **Ruido de fondo**: suelo de −60 a −70 dBFS en las pausas, el más alto de las chicas. Roza 0 dBTP con 2–4 muestras recortadas (Itsuki, Nino, Yotsuba). Indicio débil de eco | Buscar la fuente del ruido (ventilador, PC), bajar un poco la ganancia (picos hacia −6 dBFS), WAV |
| **Valchica** | WAV 24 bit 48 kHz | Limpia, seca y sin recorte. En Ichika y Miku pasó una **puerta de ruido** (19 % y 36 % de silencio digital), que puede comerse finales de palabra | Exportar sin puerta |
| **Hikari** | MP3 128 kbps | **Puerta de ruido muy agresiva** (31–70 % del archivo es silencio digital). Por lo demás limpia y seca | WAV sin puerta |
| **Nyomi** | WAV 24 bit 44,1 kHz | **Eco de sala** (Earshot: fuerte en Itsuki z 3,2 y Nino z 3,0, plausible en Miku 2,9 y Yotsuba 2,8) y **nivel muy bajo** (−21 a −33 LUFS; Miku con pico de −18 dBFS). El eco no se quita después | Grabar más cerca del micro, en un sitio amortiguado (armario con ropa, mantas) y con más ganancia. |
| **Maruu** | AAC 64 kbps | Nivel bajo en Miku (−25 LUFS). Miku sale casi susurrada (Earshot: «someone whispering», z 3,8) | WAV. Ver §5 |
| **Mitsuki** | WAV 24 bit 48 kHz | Limpia y seca, suelo de −72 dBFS. Sin pegas | Nada técnico |
| **Dudevant** | AAC **16 kHz** | **Banda estrecha**: nada por encima de 6,5–8 kHz, suena apagada, como grabada con el móvil. Muy limitada (−9 a −13 LUFS) | Si entra en el Cap. 2: WAV a 48 kHz desde un micro, sin limitador |
| **uutavy** | MP3 128 kbps | Limpio y seco. El MP3 corta a 12,9 kHz | WAV |
| **ThunderFD** | AAC 32 kHz (con extensión .mp3) | **Nivel muy bajo** (−26 a −32 LUFS; Maruo con pico de −17 dBFS) con suelo de −65 dBFS, solo 34–41 dB de margen. Al normalizar, el ruido sube a −50 dBFS aprox. Además, **eco de sala** (Earshot fuerte, z 3,0–3,2) | Más cerca del micro, más ganancia, sala amortiguada, WAV |

Ruido de fondo: Earshot no detecta siseo en ningún archivo (ninguno pasa de z 1,8). El suelo medido en las pausas
(sin contar el silencio digital de las puertas) es más fiable y es el que va en la tabla.

### 3.2 Texto contra la ficha (transcripción)

Cotejé cada línea contra la transcripción. Ignoré lo que es claramente un error de Whisper: «vas a cenar» por
«baja a cenar», «ser lo genial» por «hacerlo genial», «Miko» por «Miku», y la alucinación «Gracias por ver el
video» sobre el silencio. El resto conviene **confirmarlo de oído**:

| Toma | Lo que se oye | Ficha | Nota |
|---|---|---|---|
| Profesor · ThunderFD ★ | «Nakano, desp**ierta**» | «Desp**ierte**» | El profe trata a las alumnas de usted (§5) |
| Miku · Maruu ★ | «no **podría** guardar… no **existirían**», «Perd**ona**» | «no se **podía**… no **existían**», «Perdón» | Cambia el tiempo verbal (§5) |
| Ichika · Valchica ★ | «**Creo** que existe», «cuánto puedo», «nosotras, **¿no?**» | «**Claro** que existe», «cuánto **más** puedo», «nosotras no.» | La primera puede ser Whisper; la última convierte la broma en pregunta |
| Itsuki · Nyomi ★ | No grabó la línea 4 | «¡Me llamo Itsuki, para tu información!» | Se graba ya en producción |
| Yotsuba · Dudevant ★ | «Bienvenido**s**», «Podría hacer **hasta** cien» | «Bienvenido», «Podría hacer cien» | Menor |
| Raiha · Mitsuki | «Ya me sal**í**» | «Ya me sal**ía**» | Puede ser Whisper (reserva) |
| Ichika · Kikkun | «**La** inventé» | «**Lo** inventé» | Menor (no se usa) |
| Itsuki · Valchica | «Te agradecería», «**Itzuki**» | «Te **lo** agradecería», «Itsuki» | Menor (no se usa) |
| Yotsuba · Nyomi | «así que hago lo mejor» | «así que **lo** hago lo mejor» | Menor (no se usa) |
| Maruo · uutavy | «Es la primera **vez que lo** acepto» | «Es la primera que le acepto» | Cambia el sentido (no se usa) |
| Profesor · uutavy | «**Voltee**», todo exclamado | «Volteen», neutro | Plural; más severo de lo que pide la ficha (no se usa) |
| Nino · Dudevant | «¿Lo que **sobró**?» | «Lo que sobre» | Cambia el sentido (no se usa) |
| Ichika · Dudevant | «Desperté **hace** tres estaciones. Después…» | «Desperté tres estaciones después» | Lectura partida (no se usa) |
| Miku · Dudevant | «cuando habl**as** de esto» | «cuando habl**o**» | Persona cambiada (no se usa) |
| Itsuki · Maruu | «antes **de** recibir», «no tengo excusa» | «antes **que**», «no tengo **esa** excusa» | Menor (no se usa) |

★ = voz confirmada para ese personaje.

**«Saltar el nombre»** (Ichika 6, Miku 6, Yotsuba 8, Itsuki 1, Isanari 1, Maruo 1): **nadie dijo un nombre.**
Whisper no transcribe nada en el hueco de `[mc]` en ninguna toma, y medí si había voz en ese hueco. Donde la había,
Earshot lo clasifica como respiración o silencio. Hay dos dudosos, ambos muy por debajo del nivel de voz:
Ichika · Valchica 36,1–37,6 s (−29 dBFS) y Maruo · ThunderFD 1,3–2,2 s (−51 dBFS, casi seguro la cola del eco).

**Qué no se pudo comprobar:** el «Jaja» de Ichika 6 y el «*Munch…*» de Itsuki 1. Whisper no transcribe risas y
Earshot da resultados contradictorios en esos tramos, así que hay que escucharlos.

### 3.3 Contraste en las líneas de la Grieta

Para cada toma comparé el tono (semitonos) y el nivel (dB) de las líneas emotivas con la mediana de las no emotivas
de la misma toma. No es una nota de actuación: mide si la voz **cambia** donde la ficha pide que cambie. Dudevant
sale aplanada en nivel por el limitador, así que en ella solo cuenta el tono.

| Toma | Línea → cambio |
|---|---|
| Ichika · Kikkun | L4 −3,6 st −5,8 dB · L5 −3,3 st −3,4 dB (las dos bajan) |
| Ichika · Hikari | L4 −2,6 st **−7,6 dB** (la caída más clara) · L5 +1,8 st −2,1 dB |
| Ichika · Valchica ★ | L4 −2,2 st −4,5 dB · L5 +0,7 st −2,2 dB |
| Nino · Hikari ★ | L3 **+7,7 st** +3,3 dB · L4 +6,3 st · L5 +6,6 st (sube en lugar de bajar: ¿voz quebrada o grito?) |
| Nino · Kikkun | L3 +6,3 st +2,4 dB · L4 y L5 **sin cambio** (0 st, 0 dB) |
| Nino · Nyomi | L3 **falta** · L4 −5,6 dB · L5 +8,1 st +9,3 dB |
| Nino · Dudevant | L3 +6,2 st · L4 +10,3 st · L5 +3,4 st |
| Miku · Maruu ★ | L4 +2,0 st −3,3 dB · L5 +0,9 st −3,8 dB |
| Miku · Nyomi | L4 +5,6 st +2,9 dB · L5 +0,6 st −3,1 dB |
| Miku · Dudevant | L4 +2,8 st · L5 −0,2 st |
| Yotsuba · Nyomi | L6 **−10,7 st −10,8 dB** · L7 −9,0 st −7,8 dB · «…¿Verdad?» −18 dB |
| Yotsuba · Kikkun | L6 −9,6 st −5,7 dB · L7 −2,4 st −1,3 dB · «…¿Verdad?» −16 dB |
| Yotsuba · Dudevant ★ | L6 −5,2 st · L7 0 st |
| Itsuki · Valchica | L5 +5,5 st +1,8 dB · L6 **+0,3 st −0,5 dB** (la 6 no cambia) |
| Itsuki · Nyomi ★ | L5 +4,7 st +9,2 dB · L6 −3,8 st −6,0 dB |
| Itsuki · Hikari | L5 +9,3 st +4,3 dB · L6 +3,5 st +0,2 dB |
| Raiha · Mitsuki | L4 −6,0 st −1,4 dB · L5 −5,8 st −5,5 dB |
| Raiha · Kikkun ★ | L4 **−9,8 st −7,7 dB** · L5 −8,0 st −5,5 dB |

### 3.4 Tabla por muestra

LUFS integrados; pico real; suelo = percentil 5 del nivel en las pausas (sin silencio digital); eco = z de Earshot
para «voz grabada en sala con eco» (≥ 3 fuerte, 2,5–3 plausible, 2–2,5 débil, < 2 no); puerta = % de silencio
digital. «—» = por debajo del puesto 24 del ranking (z < 1,1).

| Archivo | LUFS | Pico dBTP | Recorte | Suelo dBFS | Banda | Eco z | Puerta |
|---|---|---|---|---|---|---|---|
| Ichika · Dudevant | −11,8 | −0,5 | 0 | −100 | 6,5 kHz | — | 0 % |
| Ichika · Kikkun | −14,5 | −0,3 | 0 | −60 | 20 kHz | 2,7 | 0 % |
| Ichika · Valchica | −18,0 | −0,6 | 0 | −73 | 20 kHz | 1,7 | 19 % |
| Ichika · Hikari | −19,2 | −5,9 | 0 | −98 | 20 kHz | 1,9 | 31 % |
| Nino · Dudevant | −11,8 | −0,5 | 0 | −101 | 6,5 kHz | — | 0 % |
| Nino · Nyomi | −21,2 | −3,7 | 0 | −93 | 20 kHz | **3,0** | 2 % |
| Nino · Kikkun | −13,3 | **+0,2** | **2** | −65 | 20 kHz | 2,4 | 0 % |
| Nino · Hikari | −17,1 | −4,4 | 0 | −114 | 20 kHz | — | 62 % |
| Miku · Nyomi | −32,7 | −18,4 | 0 | −84 | 20 kHz | 2,9 | 3 % |
| Miku · Kikkun | −16,6 | −3,0 | 0 | −60 | 20 kHz | 2,1 | 0 % |
| Miku · Maruu | −25,2 | −10,7 | 0 | −77 | 16 kHz | 2,0 | 0 % |
| Miku · Valchica | −19,8 | −3,0 | 0 | −77 | 20 kHz | 1,1 | 36 % |
| Miku · Dudevant | −13,5 | −0,6 | 0 | −100 | 6,5 kHz | — | 0 % |
| Miku · Hikari | −22,1 | −6,6 | 0 | −115 | 20 kHz | — | 70 % |
| Yotsuba · Nyomi | −24,2 | −6,3 | 0 | −101 | 20 kHz | 2,8 | 2 % |
| Yotsuba · Dudevant | −9,7 | −0,5 | 0 | −98 | 6,5 kHz | — | 0 % |
| Yotsuba · Kikkun | −11,9 | **0,0** | **2** | −70 | 20 kHz | 2,4 | 0 % |
| Itsuki · Nyomi | −30,1 | −11,5 | 0 | −104 | 20 kHz | **3,2** | 6 % |
| Itsuki · Dudevant | −11,1 | −0,5 | 0 | −98 | 6,5 kHz | — | 0 % |
| Itsuki · Kikkun | −14,0 | **+0,1** | **4** | −60 | 20 kHz | 2,1 | 0 % |
| Itsuki · Maruu | −17,6 | −0,8 | 0 | −78 | 16 kHz | 2,0 | 0 % |
| Itsuki · Valchica | −21,4 | −7,5 | 0 | −78 | 20 kHz | 1,9 | 0 % |
| Itsuki · Hikari | −18,1 | −4,2 | 0 | −103 | 20 kHz | — | 64 % |
| Raiha · Dudevant | −9,2 | −0,5 | 0 | −98 | 8 kHz | — | 0 % |
| Raiha · Kikkun | −12,8 | −0,1 | 0 | −63 | 20 kHz | 1,8 | 0 % |
| Raiha · Mitsuki | −20,6 | −2,5 | 0 | −72 | 20 kHz | 1,9 | 0 % |
| Raiha · Valchica | −20,6 | −8,2 | 0 | −98 | 20 kHz | 2,5 | 4 % |
| Isanari · uutavy | −16,8 | −2,0 | 0 | −85 | 13 kHz | 1,5 | 6 % |
| Isanari · ThunderFD | −26,0 | −8,3 | 0 | −65 | 16 kHz | 2,8 | 1 % |
| Maruo · ThunderFD | −31,8 | −17,2 | 0 | −65 | 16 kHz | **3,2** | 1 % |
| Maruo · uutavy | −21,6 | −3,3 | 0 | −89 | 13 kHz | 1,3 | 10 % |
| Profesor · ThunderFD | −28,9 | −13,5 | 0 | −65 | 16 kHz | **3,0** | 1 % |
| Profesor · uutavy | −11,8 | −0,1 | 0 | −92 | 13 kHz | 2,0 | 6 % |

---

## 4. Cómo se llegó al reparto

### 4.1 Decisiones de Adrián
- **Raiha · Kikkun.** Raiha es una niña pequeña, y Kikkun hizo una voz infantil y tierna. Las otras tres (Mitsuki,
  Dudevant y Valchica) suenan más a chica adolescente. Los datos coinciden: es la Raiha que más baja en la parte
  tierna (L4 −9,8 st −7,7 dB).
- **Nino · Hikari.** Es la explosión más fuerte en la línea 3 (+7,7 st).

### 4.2 Lo que queda determinado
Con Kikkun en Raiha, Mitsuki (que solo audicionó para Raiha) pasa a reserva y quedan cinco actrices para cinco
hermanas. Con esas reglas había cinco combinaciones posibles, y con Nino en Hikari solo sobrevive una:

| Personaje | Voz | Por qué queda así |
|---|---|---|
| Ichika | Valchica | Hikari está en Nino y Kikkun en Raiha |
| Itsuki | Nyomi | Valchica y Hikari ya tienen papel |
| Yotsuba | Dudevant | Nyomi está en Itsuki |
| Miku | Maruu | Era Maruu en las cinco combinaciones |

La propuesta original del informe (Ichika · Kikkun, Yotsuba · Nyomi, Itsuki · Valchica, Raiha · Mitsuki, Dudevant
de reserva) se descartó al fijar Raiha.

### 4.3 Cada voz
- **Ichika · Valchica:** la toma más limpia del casting (WAV de 24 bit, seca, sin recorte), aunque con puerta de
  ruido. Se le cae la máscara en la 4 (−2,2 st −4,5 dB).
- **Nino · Hikari:** limpia y seca, pero con una puerta de ruido muy agresiva. En L4–L5 el tono sube (+6 st) en vez
  de bajar (§5).
- **Miku · Maruu:** bajita, lenta y plana, con el tono más grave del grupo (225 Hz). Earshot la oye casi como
  susurro (§5).
- **Yotsuba · Dudevant:** el apagón de la 6 baja 5,2 st; en nivel sale aplanado por su limitador, no
  necesariamente por cómo actúa. Graba a 16 kHz (§5).
- **Itsuki · Nyomi:** el mejor contraste de las Itsuki (la 5 sube +4,7 st +9,2 dB y la 6 baja −3,8 st −6,0 dB),
  pero tiene eco de sala, nivel muy bajo y le falta la línea 4 en el casting (§5).
- **Raiha · Kikkun:** ver §4.1. Su punto técnico es el ruido de fondo (§5).

### 4.4 Cómo se distinguen
Tono medio de cada voz en sus líneas no emotivas:

| Miku · Maruu | Nino · Hikari | Itsuki · Nyomi | Ichika · Valchica | Yotsuba · Dudevant | Raiha · Kikkun |
|---|---|---|---|---|---|
| 225 Hz | 244 Hz | 280 Hz | 292 Hz | 471 Hz | 493 Hz |

Hay dos parejas cercanas, que se tienen que distinguir por timbre y forma de hablar, no por altura:
- **Ichika e Itsuki** (0,7 semitonos). Hablan mucho juntas.
- **Yotsuba y Raiha** (0,8 semitonos). Coinciden en el prólogo, la apertura y el final malo. Aquí ayuda la voz
  infantil de Kikkun.

Si en las primeras escenas dobladas se confunden, se corrige con dirección (Ichika más suelta y juguetona, Itsuki
más formal y digna; ver la ficha), no cambiando el reparto.

### 4.5 Profesor · ThunderFD
El profesor no comparte escena con ninguno de los dos padres, pero **sí comparte tramo con Isanari**. En el
prólogo, la escena de Isanari en el comedor (`01_prologo.rpy:178–296`) va seguida del examen donde habla el profesor
(`:327–331`), sin Maruo entre medias. En el final malo pasa lo mismo: el profe en el examen
(`02_cap1_final_malo.rpy:635–782`) e Isanari antes que Maruo después. Así que el profesor se lleva la voz de Maruo.
Además, la toma de ThunderFD es neutra, como pide la ficha («firme pero no severo»), y ya suena 3 semitonos por
encima de su Maruo (98 Hz frente a 81 Hz). La de uutavy sale exclamada y dice «Voltee».

### 4.6 Reserva: Mitsuki
Limpia, seca y sin pegas técnicas (WAV de 24 bit, suelo de −72 dBFS). Solo audicionó para Raiha, con una voz de
chica joven (547 Hz). Queda para personajes nuevos del Cap. 2 y 3.

---

## 5. Notas para la grabación

No se rehace nada del casting. Esto es lo que cada quien tiene que tener en cuenta desde el primer archivo de
producción.

**Para todos:** un archivo por línea con el nombre de la columna Archivo del guion (`ichika_0001.wav`, 4 cifras), WAV de 44,1 o 48 kHz, sin puerta
de ruido, sin limitador ni efectos, picos por debajo de −1 dBFS y sin recortar. La normalización la hacemos aquí.
En las líneas con el nombre del protagonista todos lo saltaron bien en el casting; seguir igual.

| Quién | Tener en cuenta |
|---|---|
| **Nyomi** (Itsuki) | Es lo más urgente. Eco de sala y nivel muy bajo (−21 a −33 LUFS): grabar más cerca del micro (15–20 cm), en un sitio amortiguado (armario con ropa, mantas) y con más ganancia. En el casting no grabó la línea 4 («¡Me llamo Itsuki, para tu información!»); entra ya en producción |
| **ThunderFD** (Maruo, Profesor) | El mismo problema que Nyomi: nivel muy bajo (−26 a −32 LUFS), solo 34 dB de margen sobre el ruido y eco. Más cerca, más ganancia, sitio amortiguado. El profesor habla **de usted**: «Nakano. **Despierte**.» |
| **Dudevant** (Yotsuba) | Exporta a **16 kHz** con limitador y suena apagada: grabar y exportar en WAV a 48 kHz, sin limitador. En los apagones de Yotsuba («Mis hermanas son mejores que yo…», «…¿Verdad?») caer de golpe: bajito y sin energía. «¡Veintidós!» es exclamación, no pregunta |
| **Hikari** (Nino) | Quitar la **puerta de ruido** (le corta finales de palabra; hasta un 70 % del archivo en silencio digital) y mandar WAV. En las líneas dolidas («Siempre soy yo», «Y estoy cansada…»), que la voz se quiebre **sin subir el volumen ni gritar** |
| **Valchica** (Ichika) | Quitar la puerta de ruido. «Bueno, al menos la mayoría de nosotras no» es afirmación, no pregunta. En la máscara caída (las líneas cansadas), cortar las frases y bajar la voz, como pide la ficha |
| **Maruu** (Miku) | Voz baja pero con cuerpo, sin llegar al susurro: en 264 líneas un susurro se pierde bajo la música. Leer los tiempos verbales como en el guion («no se **podía**», «no **existían**», «**Perdón**»). WAV en lugar de AAC |
| **Kikkun** (Raiha) | Ruido de fondo de −60 a −70 dBFS: buscar la fuente (ventilador, PC) y bajar un poco la ganancia, que en otras tomas llegó a recortar |
| **uutavy** (Isanari) | Limpio. WAV en lugar de MP3 |

### 5.1 Si dos voces se confunden

Ichika (Valchica) e Itsuki (Nyomi) quedan a 0,7 semitonos de tono medio, y Yotsuba (Dudevant) y Raiha (Kikkun) a
0,8. Eso es solo la altura: pueden distinguirse bien por timbre. **No mandar nada por adelantado.** Escuchar la
primera escena entregada donde salgan juntas (Yotsuba y Raiha: prólogo y apertura del Cap. 1; Ichika e Itsuki:
cualquier escena de grupo) y, solo si se confunden, pasar estas indicaciones, que salen de la ficha:

**Ichika e Itsuki** — Ichika baja y se suelta; Itsuki se vuelve nítida y recta.
- **Valchica (Ichika):** Ichika es la mayor y es actriz. Un pelín más grave y relajada, con sonrisa en la voz:
  estirar las vocales, jugar con las pausas, que suene a que siempre se está burlando un poquito. Nunca correcta
  ni seria, salvo cuando se le cae la máscara.
- **Nyomi (Itsuki):** Itsuki es formal y orgullosa. Dicción muy clara, consonantes marcadas, ritmo parejo y firme,
  como alguien que cuida cada palabra. Enojada mantiene la dignidad: sube la intensidad, no el desorden. Nada de
  tono juguetón.

**Yotsuba y Raiha** — Yotsuba suena a adolescente deportista; Raiha, a niña pequeña. Kikkun ya lo hizo bien, así que
el ajuste va casi todo para Dudevant.
- **Dudevant (Yotsuba):** Yotsuba es atleta y anima a todo el mundo. La energía sale con fuerza, como gritando desde
  la cancha, no aguda ni chillona. Chica de preparatoria llena de pilas, no niña. Cuando se apaga, cae de golpe:
  bajito y sin fuerza.
- **Kikkun (Raiha):** seguir con la voz de niña del casting, que es justo lo que se busca. Mandona y preguntona en
  casa, bajita y tierna en los momentos suaves.

**Truco:** pasarle a cada una el audio de casting de la otra («esta es Itsuki; tu Ichika tiene que sonar distinta
a esto»), para que sepa de qué separarse.

---

## 6. Cómo se hizo

- **Earshot:** `measure` (los 33 archivos), `rank` (eco y ruido sobre toda la carpeta), `match` (huecos del nombre y
  risas) y `compare` (timbre, que se descartó por lo explicado en §1).
- **Tono, nivel y suelo en pausas:** librosa (pyin) en un script local.
- **Transcripción:** faster-whisper large-v3-turbo en español, sin darle el texto de la ficha (para no sesgarlo),
  cotejada con difflib línea a línea.
- **Escenas del profesor:** búsqueda de `profe`, `isanari` y `maruo` por label y `scene` en `01_prologo.rpy`,
  `02_cap1_evento6.rpy` y `02_cap1_final_malo.rpy`.
- **Límites:** el tono por mediana con pyin puede fallar en voces susurradas o con mucho eco (la mediana de la Miku
  de Maruu en el archivo entero sale en 82 Hz, que es ruido; por línea da 225 Hz). Whisper puede oír mal una
  palabra suelta. Por eso cada cambio de texto de §3.2 va marcado «confirmar de oído». Nada aquí juzga la calidad
  de la actuación: eso lo pone tu oído.

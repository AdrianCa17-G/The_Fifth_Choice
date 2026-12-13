# Reparto del fandub · Prólogo + Cap. 1

**Propuesta, no decisión.** Adrián escucha y confirma. Nada del juego (`.rpy`) se ha tocado.
Revisión del 13 de diciembre de 2026 sobre la carpeta del Drive «Quintillizas Proyecto» (33 archivos) y la
ficha de casting del 26 de noviembre.

**Corte que manda:** las voces del Cap. 1 entran en la v1.2 si llegan antes del **viernes 8 de enero**
(CRONOGRAMA_CAP2, X01). Las tomas que se piden abajo tienen que salir con tiempo para eso.

## En una tabla

| Personaje | Elegida | Alternativa | Escuchar para decidir |
|---|---|---|---|
| Ichika | **Kikkun** | Hikari | Ichika Kikkun 16–25 s ↔ Ichika Hikari 17–27 s |
| Nino | **Hikari** | Kikkun | Nino Hikari 12,9–22,6 s ↔ Nino Kikkun 12,8–20,4 s |
| Miku | **Maruu** | Dudevant | `Demo_Miku_Maruu.m4a` ↔ `Demos Miku Nakano_Dudevant.m4a` (enteros) |
| Yotsuba | **Nyomi** | Kikkun | Yotsuba Nyomi 18,8–28,9 s ↔ Yotsuba Kikkun 22,1–30,5 s |
| Itsuki | **Valchica** | Nyomi | Itsuki Valchica 27,7–40,9 s ↔ Itsuki Nyomi 13,6–21,0 s |
| Raiha | **Mitsuki** | Kikkun | Raiha Mitsuki 14–20 s ↔ Raiha Kikkun 15,9–22,1 s |
| Isanari | **uutavy** (decidido) | — | — |
| Maruo | **ThunderFD** (decidido) | — | — |
| Profesor | **ThunderFD** | uutavy | ver §4.7 |
| Reserva Cap. 2 y 3 | **Dudevant** | | |

Cumple las reglas: cada actriz tiene un solo papel, ninguna hace dos hermanas ni hermana + Raiha, y todas
salen de tus favoritas. Con tus favoritas hay **41 repartos válidos**; ningún personaje se queda sin salida.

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
producción. Por eso lo técnico se resume por persona. Nada de esto descarta a nadie, pero dice qué pedirle.

| Fanduber | Formato | Problema principal | Qué pedir |
|---|---|---|---|
| **Kikkun** | AAC 48 kHz | **Ruido de fondo**: suelo de −60 a −70 dBFS en las pausas, el más alto de las chicas. Roza 0 dBTP con 2–4 muestras recortadas (Itsuki, Nino, Yotsuba). Indicio débil de eco | Buscar la fuente del ruido (ventilador, PC), bajar un poco la ganancia (picos hacia −6 dBFS), WAV |
| **Valchica** | WAV 24 bit 48 kHz | Limpia, seca y sin recorte. En Ichika y Miku pasó una **puerta de ruido** (19 % y 36 % de silencio digital), que puede comerse finales de palabra | Exportar sin puerta |
| **Hikari** | MP3 128 kbps | **Puerta de ruido muy agresiva** (31–70 % del archivo es silencio digital). Por lo demás limpia y seca | WAV sin puerta |
| **Nyomi** | WAV 24 bit 44,1 kHz | **Eco de sala** (Earshot: fuerte en Itsuki z 3,2 y Nino z 3,0, plausible en Miku 2,9 y Yotsuba 2,8) y **nivel muy bajo** (−21 a −33 LUFS; Miku con pico de −18 dBFS). El eco no se quita después | Grabar más cerca del micro, en un sitio amortiguado (armario con ropa, mantas) y con más ganancia. Pedir una línea de prueba antes del lote |
| **Maruu** | AAC 64 kbps | Nivel bajo en Miku (−25 LUFS). Miku sale casi susurrada (Earshot: «someone whispering», z 3,8) | WAV. Ver §4.3 |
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

| Toma | Lo que se oye | Ficha | Importa porque |
|---|---|---|---|
| Profesor · ThunderFD (elegido) | «Nakano, desp**ierta**» | «Desp**ierte**» | El profe trata a las alumnas de usted. **Pedir otra toma** |
| Miku · Maruu (elegida) | «no **podría** guardar… no **existirían**», «Perd**ona**» | «no se **podía**… no **existían**», «Perdón» | Cambia el tiempo verbal. Si se confirma, **pedir otra toma** de la 3 y la 4 |
| Raiha · Mitsuki (elegida) | «Ya me sal**í**» | «Ya me sal**ía**» | Puede ser Whisper. Escuchar 14–16 s |
| Ichika · Kikkun (elegida) | «**La** inventé» | «**Lo** inventé» | Menor |
| Itsuki · Valchica (elegida) | «Te agradecería», «**Itzuki**» | «Te **lo** agradecería», «Itsuki» | Menor; revisa la pronunciación de «Itsuki» |
| Yotsuba · Nyomi (elegida) | «así que hago lo mejor» | «así que **lo** hago lo mejor» | Menor |
| Maruo · uutavy | «Es la primera **vez que lo** acepto» | «Es la primera que le acepto» | Cambia el sentido (no se usa) |
| Profesor · uutavy | «**Voltee**», todo exclamado | «Volteen», neutro | Plural; tono más severo de lo que pide la ficha |
| Nino · Dudevant | «¿Lo que **sobró**?» | «Lo que sobre» | Cambia el sentido (reserva) |
| Ichika · Dudevant | «Desperté **hace** tres estaciones. Después…» | «Desperté tres estaciones después» | Lectura partida (reserva) |
| Miku · Dudevant | «cuando habl**as** de esto» | «cuando habl**o**» | Persona cambiada (reserva) |
| Itsuki · Maruu | «antes **de** recibir», «no tengo excusa» | «antes **que**», «no tengo **esa** excusa» | Menor (no se usa) |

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
| Ichika · Kikkun ★ | L4 −3,6 st −5,8 dB · L5 −3,3 st −3,4 dB (las dos bajan) |
| Ichika · Hikari | L4 −2,6 st **−7,6 dB** (la caída más clara) · L5 +1,8 st −2,1 dB |
| Ichika · Valchica | L4 −2,2 st −4,5 dB · L5 +0,7 st −2,2 dB |
| Nino · Hikari ★ | L3 **+7,7 st** +3,3 dB · L4 +6,3 st · L5 +6,6 st (sube en lugar de bajar: ¿voz quebrada o grito?) |
| Nino · Kikkun | L3 +6,3 st +2,4 dB · L4 y L5 **sin cambio** (0 st, 0 dB) |
| Nino · Nyomi | L3 **falta** · L4 −5,6 dB · L5 +8,1 st +9,3 dB |
| Nino · Dudevant | L3 +6,2 st · L4 +10,3 st · L5 +3,4 st |
| Miku · Maruu ★ | L4 +2,0 st −3,3 dB · L5 +0,9 st −3,8 dB |
| Miku · Nyomi | L4 +5,6 st +2,9 dB · L5 +0,6 st −3,1 dB |
| Miku · Dudevant | L4 +2,8 st · L5 −0,2 st |
| Yotsuba · Nyomi ★ | L6 **−10,7 st −10,8 dB** · L7 −9,0 st −7,8 dB · «…¿Verdad?» −18 dB |
| Yotsuba · Kikkun | L6 −9,6 st −5,7 dB · L7 −2,4 st −1,3 dB · «…¿Verdad?» −16 dB |
| Yotsuba · Dudevant | L6 −5,2 st · L7 0 st |
| Itsuki · Valchica ★ | L5 +5,5 st +1,8 dB · L6 **+0,3 st −0,5 dB** (la 6 no cambia) |
| Itsuki · Nyomi | L5 +4,7 st +9,2 dB · L6 −3,8 st −6,0 dB |
| Itsuki · Hikari | L5 +9,3 st +4,3 dB · L6 +3,5 st +0,2 dB |
| Raiha · Mitsuki ★ | L4 −6,0 st −1,4 dB · L5 −5,8 st −5,5 dB |
| Raiha · Kikkun | L4 **−9,8 st −7,7 dB** · L5 −8,0 st −5,5 dB |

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

## 4. Propuesta de reparto

### Cómo se distinguen las cinco

Tono medio de cada elegida en sus líneas no emotivas:

| Miku · Maruu | Nino · Hikari | Ichika · Kikkun | Itsuki · Valchica | Yotsuba · Nyomi | (Raiha · Mitsuki) |
|---|---|---|---|---|---|
| 225 Hz | 244 Hz | 272 Hz | 322 Hz | 496 Hz | 547 Hz |

Quedan escalonadas: +1,4, +1,9, +2,9 y +7,5 semitonos entre una y la siguiente. La combinación inversa, con
Ichika · Hikari (234 Hz) y Nino · Kikkun (250 Hz), juntaría a Miku, Ichika y Nino en menos de 2 semitonos
(225–250 Hz). Por eso Ichika va a Kikkun y Nino a Hikari, aunque Hikari tenga la caída más clara en Ichika 4. El
tono es solo una dimensión: el ritmo (Miku lenta, Nino cortante) también separa, y eso hay que oírlo.

### 4.1 Ichika · **Kikkun** (alternativa: Hikari)
- **Técnico:** ruido de fondo de −60 dBFS (el peor punto de Kikkun), sin recorte en esta toma. Arreglable.
- **Ficha:** es la única Ichika en la que **las dos** líneas de la Grieta bajan (L4 −3,6 st −5,8 dB, L5 −3,3 st
  −3,4 dB): se le cae la máscara y sigue abajo en la confesión. Texto completo.
- **Encaje:** 272 Hz, justo entre Nino y Itsuki. Libera a Hikari para Nino.
- **Escuchar:** `Demo_Ichika_Kikkun.m4a` 16–25 s ↔ `Ichika - Hikari.mp3` 17–27 s. Si prefieres a Hikari, Nino
  pasa a Kikkun (ver 4.2).

### 4.2 Nino · **Hikari** (alternativa: Kikkun)
- **Técnico:** limpia y seca; la puerta de ruido hay que quitarla (62 % de silencio digital).
- **Ficha:** la explosión más grande de las cuatro (L3 +7,7 st). En L4–L5 el tono **sube** (+6 st) en vez de
  bajar. Puede ser la voz quebrándose (lo que pide la ficha) o seguir gritando (lo que no). **Eso lo decide tu oído.**
  Kikkun, la alternativa, deja L4–L5 completamente planas (0 st, 0 dB): ni seca ni dolida.
- **Encaje:** 244 Hz, separada de Miku y de Ichika.
- **Escuchar:** `Nino - Hikari.mp3` 12,9–22,6 s ↔ `Demo_Nino_Kikkun.m4a` 12,8–20,4 s.
- Nyomi queda fuera por la línea que falta (la 3, la de la Grieta), y además está en Yotsuba. Dudevant queda como
  reserva por la banda estrecha.

### 4.3 Miku · **Maruu** (alternativa: Dudevant)
- **Técnico:** nivel bajo (−25 LUFS) y AAC de 64 kbps; suelo aceptable (−77 dBFS).
- **Ficha:** «bajito, lento, plano» es justo lo que tiene, con el tono más grave de las Miku favoritas (225 Hz) y la
  5 baja de nivel (−3,8 dB). **Riesgo:** Earshot la oye como susurro. En 227 líneas, un susurro puede cansar o
  perderse bajo la música. Además, la 3 parece leída en condicional («no podría… no existirían»).
- **Encaje:** es la voz más grave del grupo, lo que la separa bien de Yotsuba e Itsuki.
- **Alternativa:** Dudevant está a 345 Hz, aguda para Miku, y suena apagada por la banda estrecha. Nyomi, la tercera
  favorita, va en Yotsuba.
- **Escuchar:** `Demo_Miku_Maruu.m4a` ↔ `Demos Miku Nakano_Dudevant.m4a`, enteros (los dos ~34 s).

### 4.4 Yotsuba · **Nyomi** (alternativa: Kikkun)
- **Técnico:** es la peor parte de la propuesta. Eco de sala (z 2,8) y nivel bajo (−24 LUFS). Hay que pedirle que
  cambie de sitio o de distancia al micro **antes** de grabar 240 líneas.
- **Ficha:** la ficha dice que el apagón «es lo más importante de su voz», y Nyomi es la que más se apaga de las
  tres: L6 −10,7 st −10,8 dB, «…¿Verdad?» −18 dB. Kikkun está cerca en L6 (−9,6 st). En L7 («intenta sonreír») Kikkun apenas baja y Nyomi sigue abajo; las dos lecturas valen.
- **Encaje:** 496 Hz, muy por encima de las otras cuatro.
- **Escuchar:** `Demo Yotsuba Nyomi.wav` 18,8–28,9 s ↔ `Demo_Yotsuba_Kikkun.m4a` 22,1–30,5 s. Si gana Kikkun,
  Ichika pasa a Hikari y Nino a Kikkun o Dudevant, y se pierde la separación de tonos de arriba.

### 4.5 Itsuki · **Valchica** (alternativa: Nyomi)
- **Técnico:** la toma más limpia de las Itsuki: WAV de 24 bit, seca, sin puerta y sin recorte.
- **Ficha:** la 5 sube bien (+5,5 st, orgullo herido), pero **la 6 no cambia** (+0,3 st, −0,5 dB), y la ficha la
  pide «seca, con presión por dentro». Se arregla pidiendo otra toma (§5).
- **Encaje:** 322 Hz, el hueco entre Ichika (272) e Yotsuba (496). Con Nyomi (280 Hz) quedaría pegada a Ichika.
- **Alternativa:** Nyomi tiene el mejor contraste en la 5 y la 6, pero eco fuerte (z 3,2), le falta la línea 4 y ya
  está en Yotsuba.
- **Escuchar:** `Demo_Itsuki_Valchica.wav` 27,7–40,9 s ↔ `Demo Itsuki Nyomi.wav` 13,6–21,0 s.

### 4.6 Raiha · **Mitsuki** (alternativa: Kikkun)
- **Técnico:** limpia, seca, WAV de 24 bit. Sin pegas.
- **Ficha:** la más aguda e infantil de las dos (547 Hz), con bajada clara en la parte tierna (−6 st). Kikkun baja
  más (−9,8 st −7,7 dB), pero está en Ichika.
- **Encaje:** Raiha e Yotsuba son las dos voces agudas y hablan en las mismas labels del prólogo, la apertura y el
  final malo. **Escuchar juntas** `Demo Yotsuba Nyomi.wav` 0–5 s y `Demo_Raiha_Mitsuki.wav` 1–9 s para confirmar
  que no se confunden.
- **Escuchar (alternativa):** `Demo_Raiha_Mitsuki.wav` 14–20 s ↔ `Demo_Raiha_Kikkun.m4a` 15,9–22,1 s.

### 4.7 Profesor · **ThunderFD**
El profesor no comparte escena con ninguno de los dos padres, pero **sí comparte tramo con Isanari**. En el
prólogo, la escena de Isanari en el comedor (`01_prologo.rpy:178–296`) va seguida del examen donde habla el profesor
(`:327–331`), sin Maruo entre medias. En el final malo pasa lo mismo: el profe en el examen
(`02_cap1_final_malo.rpy:635–782`) e Isanari antes que Maruo después. Así que el profesor se lleva la voz de Maruo.
Además, la toma de ThunderFD es neutra, como pide la ficha («firme pero no severo»), y ya suena 3 semitonos por
encima de su Maruo (98 Hz frente a 81 Hz). La de uutavy sale exclamada y dice «Voltee». **Falta pedir** «Despierte»
(dijo «despierta»).

### 4.8 Isanari · uutavy y Maruo · ThunderFD (decididos)
- **uutavy:** limpio; solo hay que pedirle WAV.
- **ThunderFD:** el problema técnico más serio del reparto: nivel muy bajo, solo 34 dB de margen sobre el ruido y
  eco de sala. Con 105 + 16 líneas tiene que arreglar su forma de grabar antes de empezar.

### 4.9 Reserva: Dudevant
Es la que más rango mostró (Itsuki a 191 Hz, Miku a 345 Hz, Raiha a 439 Hz), útil para personajes nuevos del
Cap. 2 y 3. Antes de grabar nada tiene que cambiar la exportación: hoy entrega a 16 kHz, con banda estrecha y
limitada.

### 4.10 Casos especiales
- **Ningún personaje se queda sin opción clara.** El más ajustado es Miku: la elegida depende de si el susurro de
  Maruu te convence, y la alternativa tiene pegas técnicas y de tono.
- **Voz para un papel que no audicionó:** con estos datos no hay un caso claro que proponer. Lo más cercano es
  Valchica en Raiha: la más infantil de todas (604 Hz) y limpia, pero no está entre tus favoritas, así que solo lo
  dejo apuntado como dato.
- **Tomas que pedir de nuevo:** en la §5.

---

## 5. Tomas a pedir (si confirmas el reparto)

**A todos, para producción:** un archivo por línea con el nombre de la ficha (`ichika_01.wav`), WAV de 44,1 o
48 kHz, sin puerta de ruido, sin limitador ni efectos, picos por debajo de −1 dBFS y sin recortar. La normalización
la hacemos aquí. Pedirles **una línea de prueba** antes del lote.

| Quién | Qué pedir | Indicación |
|---|---|---|
| Nyomi (Yotsuba) | Prueba técnica | Más cerca del micro (15–20 cm), más ganancia y un sitio sin eco (armario con ropa o mantas) |
| ThunderFD (Maruo, Profe) | Prueba técnica + Profe L4 | Igual que Nyomi. En el Profe: «Nakano. Despierte.» de usted, seco y sin enojo |
| Kikkun (Ichika) | Prueba técnica | Buscar la fuente del ruido de fondo y bajar un poco la ganancia |
| Hikari (Nino) | WAV sin puerta. Si tu oído lo pide, L4–L5 | «Siempre soy yo» seca y dolida; en la 5, que la voz se quiebre **sin subir el volumen ni gritar** |
| Valchica (Itsuki) | L6, y sin puerta en adelante | «Yo no tengo esa excusa»: más grave, cortante, con la presión contenida, no neutra |
| Maruu (Miku) | L3–L4 si se confirma la lectura | «no se **podía** guardar… no **existían**», «**Perdón**». Voz baja pero con cuerpo, sin susurrar del todo |
| Mitsuki (Raiha) | Solo si al oírla dice «salí» | «Ya me sal**ía**, hermanito» |
| uutavy (Isanari) | Formato | WAV en lugar de MP3 |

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

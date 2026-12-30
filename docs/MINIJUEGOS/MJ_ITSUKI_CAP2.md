# It2 · La ruta de los puestos (Itsuki, Cap. 2)

Diseño de M01a (17/12/2026). Programado en M04a (22/12/2026, `game/10_mj_itsuki_cap2.rpy`);
pulido en M04b (23/12/2026). Marco: `MARCO_COMUN.md`. **Si este documento y el código no
coinciden, manda el código.**

## 1. En una línea

Itsuki repasa la ruta de la cita, cierra la libreta y el jugador recorre la calle armando
el encargo de memoria. **Verbo: memoria.** Sin reloj.

## 2. De dónde sale

- La cálida de «La deuda» acaba con «¿Y lo vas a apuntar?» — «No. Esta vez me lo voy a acordar.»
- **Propuesta para G12:** a media fiesta se acaba la comida (Itsuki), y ella sale con él a
  por la **segunda ronda** a la calle de puestos, **sin libreta**. Fondo:
  `bg_calle_puestos_noche` (A10, ya en el juego: Transform de `calle_puestos.webp` más la capa
  `calle_puestos_farolillos.webp`; si faltara el fondo, el código pone `bg_departamento`).
- Solo se juega si la cita del Cap. 2 fue cálida. Clave: `it2`.

## 3. Qué ve y qué hace el jugador

1. **El repaso.** Itsuki recorre la ruta de la cita en una tira de seis polaroids, en
   orden, cada una con su pie de contable:
   - bolitas de pulpo, «quemaba: no cuenta»;
   - bollos al vapor, «compartido: sí cuenta»;
   - fideos chinos, «demasiada salsa»;
   - maíz asado, «poca salsa»;
   - pastelitos con forma de pez, «postre: va aparte»;
   - pinchos de pollo, «el final».

   Se mira lo que se quiera y se toca «Seguir».
2. **El encargo.** Una página de la libreta con lo que pide cada uno. Se lee sin prisa y se
   toca **«Cerrar la libreta»**. Ya no vuelve a abrirse.
3. **La calle.** Los seis puestos, en el orden de la cita. En cada uno, las fichas de quién
   puede pedir (las cinco, Futaro y Raiha, con sus chibis; él, sin cara: su inicial y su nombre). Se tocan los
   que piden ahí (un toque, uno; dos toques, dos, en media y difícil) y se pulsa «Siguiente
   puesto». **No se puede volver atrás:** es la ruta. Puede haber puestos donde nadie pide.

Sin panel de reglas aparte: cada pantalla dice lo suyo en una línea. El repaso sale en todos
los intentos. Los botones salen apagados durante 0,5 s tras cambiar de pantalla
(`IT2_T_GUARDA`): un doble clic en «Seguir» cerraría la libreta sin leerla, y un toque en las
fichas elegiría la respuesta del cierre.

HUD: PUESTOS n / 6 y OPORTUNIDADES (estrellas). Sin recurso.

## 4. Acierto y fallo

- **Fallo:** al dejar un puesto, si falta o sobra alguien (o la cantidad no es esa), se
  pierde una oportunidad. El aviso corrige uno de los errores («Miku: maíz asado. Se te pasó.»), las fichas los enseñan todos (en rojo lo que pedía cada uno, tachado
  quien no pedía) y la ronda sigue al tocar «Seguir», sin prisa.
- Sin oportunidades se pierde el intento. La corrección se queda a la vista hasta «Seguir»; el siguiente trae otro encargo (al azar de los seis
  de `IT2_PEDIDOS`, nunca el que se acaba de perder). Sin puntos de control.
- **Acierto:** llegar al final de la calle con la bandeja completa.

## 5. Niveles

| | Asistida | Media | Difícil |
|---|---|---|---|
| Pedidos | 4 | 6 | 7 (las cinco, él y Raiha) |
| Cómo los dice | directo («Miku: maíz asado») | directo, con cantidades | **por lo que pasó en la cita**, con cantidades |
| La libreta | se le escapa una ojeada: queda a la vista la mitad de los pedidos | cerrada | cerrada |
| Oportunidades | 5 | 4 | 3 |

**Cantidades (M04a):** el diseño las ponía en difícil (§3) y en media (§5); están en las dos, de
una o dos raciones y con dos «×2» por encargo. Se quitan de un nivel con `"cantidades"` en
`MJ_PARAMS["it2"]`.

**En difícil la dificultad es de pensar, no de memoria pura.** Itsuki habla como contable y
cada pista vale para **un solo puesto**, con lo que enseña el repaso (pie y orden) y lo que pasa
en la cita. Revisadas una a una en M04a:

| Puesto | Pista | Por qué solo ese |
|---|---|---|
| Bolitas | «lo que me comí sin soplar» · «lo que quemaba» | Pie «quemaba»; la única que se come sin soplar |
| | «donde empezó la ruta» | Es el puesto 1 |
| Bollos | «lo que compartimos, como en la azotea» | Pie «compartido»; la azotea solo se nombra ahí |
| | «lo que apunté como compartido» | Pie «compartido»; el último pincho no se apuntó |
| | «lo que vino justo después de las bolitas» | Es el puesto 2 |
| Fideos | «el que llevaba demasiada salsa» · «el que se quedó con toda la salsa» | Pie «demasiada salsa» |
| | «lo que hubo entre los bollos y el maíz» | Es el puesto 3 |
| Maíz | «el que no tenía suficiente salsa» · «el que se quedó corto de salsa» | Pie «poca salsa» |
| | «lo que vino justo antes del postre» | Es el puesto 4; el postre es el 5 |
| Pastelitos | «lo que va aparte» · «el postre» | Pie «postre: va aparte» |
| | «el dulce, el mejor de la calle» | El único dulce; lo dice ella en la cita |
| Pinchos | «el final» · «lo que está al fondo de la calle» | Pie «el final»; es el puesto 6 |
| | «donde quedó saldada la deuda» | «Los pinchos son el final. Ahí se salda.» |

**Cambiadas respecto al diseño, porque valían para varios puestos:**
- «lo que no cuenta»: en la cita tampoco cuentan las bolitas, los fideos ni el maíz («Ninguno
  contó»), y el pie de las bolitas también lo dice. No usar «cuenta» en ninguna pista.
- «lo que compartimos», a secas: en los pinchos también comparten la bandeja y, en la cálida, el
  último. Lleva «como en la azotea».
- «lo que vino después de las bolitas» (M04b): todos los demás vienen después. Lleva «justo».

**«Nino: nada.»** Ella cocinó. Ponerle algo es fallo. Sale en la libreta solo con los siete pedidos.

Nivel base y caída tras un fallo: regla A del Cap. 2 (`MJ_YOTSUBA_CAP2.md` §6, CAP2_DEFINICION §9).

## 6. Cierre (sin respuesta mala)

De vuelta, con la libreta en la mano y la página nueva en blanco: «¿Esto lo apunto?»
- «No lo apuntes.»
- «Apúntalo como un plan, no como una deuda.»
- «Apúntalo a mi nombre: la próxima invito yo.»

`datos["libreta"]` = `nada` / `plan` / `mia`. Saltado: vale `None`; **leerlo con
`datos.get("libreta")`**, porque si se salta sin jugar `datos` queda vacío (igual que en el de
Yotsuba). Lo cobran G12 y el Cap. 3, al lado de `itsuki_disculpa_cap2`.

## 7. Qué lee

- `rama_cap("itsuki", 2)`: cálida.
- Los tres `*_beat_cap2`: el nivel base (regla A).
- `gesto_cap2["itsuki"]`, **solo si vale `bebida`:** el repaso añade un pie, «Té frío:
  líquido, no cuenta». Una línea y cero reglas.

## 8. Qué escribe

`cumple_mj["itsuki"]`, con `datos = {errores, pedidos, libreta, encargo}`: puestos fallados en
el último intento, cuántos pedidos tenía, la respuesta del cierre y qué encargo de `IT2_PEDIDOS`
salió (para no repetirlo en el reintento).

## 9. Extras

Hecho: su tarjeta en la pestaña «Capítulo 2», con el selector (`MJ_YOTSUBA_CAP2.md` §9), por
`"itsuki": "it2"` en `CUMPLE_MJ_JUEGO`. El Replay pasa `ui_estilo = "album"` e
`itsuki_rama_cap2 = "calida"`.

## 10. Lo que no repite de Cadena de conversiones (It1)

- Sin cuentas ni unidades: aquí no se calcula, se recuerda y se interpreta.
- Sin reloj, sin «Levantar la mano» y sin el cuaderno de ciencias.

## 11. Assets [NUEVO]

- **Chibis** de calle (A11–A12). El de Raiha ya está (A13a, 24/12/2026).
- **Fotos de los seis puestos (A27, hechas el 23/12/2026):** `game/images/mj_it2/<clave>.webp`, 512×512, la
  comida llenando el cuadro y con su fondo (van dentro de una polaroid: no se recortan). Salen en el
  repaso y en la tarjeta de cada puesto. **Van las seis o ninguna** (`IT2_FOTOS`): mientras falte
  una, el juego usa solo texto. En la ruta se ven a unos 176 px: que se reconozcan por la forma. La
  esquina de arriba a la izquierda la tapa el número.
- **Prompts (PixAI, Tsubaki.2, 1:1, con el LoRA de las quintillizas a 0.3:** sin él salen más
  realistas y se leen peor en pequeño**).** Es `[COMIDA]` + el bloque común, igual en las seis:

  ```
  masterpiece, best quality, absurdres, no humans, food focus, still life, [COMIDA],
  close-up, centered, filling the frame, three-quarter view from above, dark wooden stall counter,
  blurred warm paper lantern lights in the background, warm evening light, steam,
  clean lineart, soft shading, bright appetizing colors, anime food illustration,
  go-toubun no hanayome style
  ```

  | Clave | `[COMIDA]` |
  |---|---|
  | `bolitas` | `takoyaki, six round octopus balls in a paper boat tray, brown sauce, bonito flakes, green seaweed powder, thick rising steam` |
  | `bollos` | `nikuman, two large white steamed buns side by side in a round bamboo steamer, one bun torn open showing meat filling` |
  | `fideos` | `yakisoba, tall pile of brown stir-fried noodles in an open takeout box, glossy, drenched in dark dripping sauce, chopsticks` |
  | `maiz` | `yakitoumorokoshi, one whole grilled corn on the cob on a wooden stick, bright yellow kernels, light char marks, dry surface` |
  | `pastelitos` | `taiyaki, two golden fish-shaped cakes side by side, clear fish scales and tail, sweet red bean filling` |
  | `pinchos` | `yakitori, four grilled chicken skewers in a row on a small tray, wooden sticks, glossy brown glaze` |

- **Texto nuevo** (para traducir): el repaso (6 pies), la tabla de pedidos con sus variantes
  de difícil (~20 líneas), los avisos y el cierre.

## 12. Ecos y texto que necesita G12

**Hecho el 29/12/2026 (G12, Mov. 12).** El texto definitivo es el del .rpy.

- **Antes:** la comida se acaba y Itsuki se levanta con dignidad: «Esto es una emergencia.»
- **Después, según `cumple_mj["itsuki"]`:**
  - ganado: vuelven con todo;
  - con errores: Nino, que pidió «nada», recibe algo igual y se queja;
  - saltado: ella se acordó de todo y él cargó.
- **`libreta`:** una línea en la mesa.
- **Líneas de fallo:** las de `MJ_FALLOS["itsuki"]` («Revisaré desde el principio») son del
  examen. Las tres nuevas están en `MJ_FALLOS_CAP2["itsuki"]` (`10_minijuegos.rpy`, C07b), que
  solo se usan con `cap=2`.

## 13. Cómo probar

`jump mj_probar_itsuki_cap2` (consola, Shift+O): `it2_autocomprobar()` y después el minijuego con
el álbum y la cita cálida. Se elige el nivel (por la regla A o forzado) y si él le llevó el té; al
acabar, la partida queda como estaba, menos `cumple_mj["itsuki"]`.

**Comprobado en M04a** con testcases en el PC, con clics: los tres niveles; perder seis veces (caída
hasta asistida, sin repetir encargo) y «Que lo haga ella»; reintentar y ganar; «Saltarlo» y el modo
«saltar»; Extras; rollback cerrado durante el minijuego y al acabar; guardar y cargar a mitad (el
intento vuelve al repaso) y después; el de Yotsuba y la línea de fallo de Itsuki del Cap. 1, igual que antes.

**Comprobado en M04b** (23/12/2026) con testcases en el PC, con clics: los tres niveles completos y
el paso intermedio de la asistencia; fallar por alguien de más, de menos y por cantidad; perder y
reintentar; doble clic en «Seguir» y toque durante la guarda del cierre; la asistida, con el modo
táctil simulado; Extras en las dos pestañas; una partida de Yotsuba.
**Sin comprobar:** Android real, y otros idiomas.

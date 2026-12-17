# It2 · La ruta de los puestos (Itsuki, Cap. 2)

Diseño de M01a (17/12/2026). Se programa en M04a (mar 22) y se pule en M04b (mié 23).
Marco: `MARCO_COMUN.md`. Cuando exista el código, **si este documento y el código no
coinciden, manda el código.**

## 1. En una línea

Itsuki repasa la ruta de la cita, cierra la libreta y el jugador recorre la calle armando
el encargo de memoria. **Verbo: memoria.** Sin reloj.

## 2. De dónde sale

- La cálida de «La deuda» acaba con «¿Y lo vas a apuntar?» — «No. Esta vez me lo voy a acordar.»
- **Propuesta para G12:** a media fiesta se acaba la comida (Itsuki), y ella sale con él a
  por la **segunda ronda** a la calle de puestos, **sin libreta**. Fondo:
  `bg_calle_puestos_noche` (Transform de A10).
- Solo se juega si la cita del Cap. 2 fue cálida. Clave propuesta: `it2`.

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
   puede pedir (las cinco, él y Raiha, con sus chibis). Se tocan los que piden ahí (y
   cuántos, en difícil) y se pulsa «Siguiente puesto». **No se puede volver atrás:** es la ruta.

HUD: PUESTOS n / 6 y OPORTUNIDADES (estrellas). Sin recurso.

## 4. Acierto y fallo

- **Fallo:** al dejar un puesto, si falta o sobra alguien (o la cantidad no es esa), se
  pierde una oportunidad. Itsuki lo corrige y la ronda sigue («Miku era el maíz. Lo tenías
  en la cabeza, no aquí.»).
- Sin oportunidades se pierde el intento; el siguiente trae otro encargo (al azar de
  `IT2_PEDIDOS`).
- **Acierto:** llegar al final de la calle con la bandeja completa.

## 5. Niveles

| | Asistida | Media | Difícil |
|---|---|---|---|
| Pedidos | 4 | 6 | 7 (las cinco, él y Raiha) |
| Cómo los dice | directo («Miku: maíz asado») | directo, con cantidades | **por lo que pasó en la cita** |
| La libreta | se le escapa una ojeada: una esquina sigue abierta | cerrada | cerrada |
| Oportunidades | 5 | 4 | 3 |

**En difícil la dificultad es de pensar, no de memoria pura.** Itsuki habla como contable y
cada pedido se resuelve con el repaso:
- «Yotsuba: lo que me comí sin soplar» → bolitas de pulpo.
- «Ichika: lo que compartimos» → bollos al vapor.
- «Miku: el que no tenía suficiente salsa» → maíz asado.
- «Raiha: lo que no cuenta» → pastelitos.
- «Él: el final» → pinchos.
- **«Nino: nada.»** Ella cocinó. Ponerle algo es fallo.

Nivel base y caída tras un fallo: regla A del Cap. 2 (`MJ_YOTSUBA_CAP2.md` §6, CAP2_DEFINICION §9).

## 6. Cierre (sin respuesta mala)

De vuelta, con la libreta en la mano y la página nueva en blanco: «¿Esto lo apunto?»
- «No lo apuntes.»
- «Apúntalo como un plan, no como una deuda.»
- «Apúntalo a mi nombre: la próxima invito yo.»

`datos["libreta"]` = `nada` / `plan` / `mia`. Saltado: vale `None`. Lo cobran G12 y el
Cap. 3, al lado de `itsuki_disculpa_cap2`.

## 7. Qué lee

- `rama_cap("itsuki", 2)`: cálida.
- Los tres `*_beat_cap2`: el nivel base (regla A).
- `gesto_cap2["itsuki"]`, **solo si vale `bebida`:** el repaso añade un pie, «Té frío:
  líquido, no cuenta». Una línea y cero reglas.

## 8. Qué escribe

`cumple_mj["itsuki"]`, con `datos = {errores, pedidos, libreta}`.

## 9. Extras

Su tarjeta en la pestaña «Capítulo 2», con el selector (`MJ_YOTSUBA_CAP2.md` §9): basta con añadir `"itsuki": "it2"` a `CUMPLE_MJ_JUEGO`. El Replay pasa
`ui_estilo = "album"` e `itsuki_rama_cap2 = "calida"`.

## 10. Lo que no repite de Cadena de conversiones (It1)

- Sin cuentas ni unidades: aquí no se calcula, se recuerda y se interpreta.
- Sin reloj, sin «Levantar la mano» y sin el cuaderno de ciencias.

## 11. Assets [NUEVO]

- **Arte:** ninguno obligatorio. Los puestos son tarjetas de texto en papel; chibis de
  calle (A11–A12) y de Raiha (A13).
- **Opcional:** un icono por puesto (6).
- **Texto nuevo** (para traducir): el repaso (6 pies), la tabla de pedidos con sus variantes
  de difícil (~20 líneas), los avisos y el cierre.

## 12. Ecos y texto que necesita G12

- **Antes:** la comida se acaba y Itsuki se levanta con dignidad: «Esto es una emergencia.»
- **Después, según `cumple_mj["itsuki"]`:**
  - ganado: vuelven con todo;
  - con errores: Nino, que pidió «nada», recibe algo igual y se queja;
  - saltado: ella se acordó de todo y él cargó.
- **`libreta`:** una línea en la mesa.
- **Líneas de fallo:** las de `MJ_FALLOS["itsuki"]` («Revisaré desde el principio») son del
  examen. **G12 escribe tres nuevas** y M04a las usa solo con `cap=2`.

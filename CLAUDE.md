# The Fifth Choice

Visual novel de fans (Ren'Py 8.5.3) sobre Quintessential Quintuplets. La v1.1 (Prólogo + Cap. 1)
está publicada; el Cap. 2 está en producción. El proyecto de Ren'Py está en `The Fifth Choice/`.

**Si un documento y el código no coinciden, manda el código.**

## Qué leer según la tarea

| Tarea | Documento |
|---|---|
| Visión general, archivos y puntos | `README.md` |
| Cualquier tarea del Cap. 2 | `docs/CAPITULO_2/CRONOGRAMA_CAP2.md` |
| Guion y diseño del Cap. 2 | `docs/CAPITULO_2/CAP2_DEFINICION.md` |
| Código y trampas del motor | `docs/GUIA_RENPY.md` |
| Interfaz | `docs/GUIA_UI.md` |
| Arte / audio | `docs/GUIA_ARTE.md` / `docs/GUIA_AUDIO.md` |
| Minijuegos | `docs/MINIJUEGOS/` |
| Traducciones | `docs/PLAN_TRADUCCION_Y_ENCUESTA.md`, `docs/GLOSARIO_EN.md` |
| Pruebas | `docs/CHECKLIST_PRUEBAS_EN.md` |

## Reglas fijas

- Todo en español: respuestas, documentos, comentarios y commits.
- Sin operadores ternarios: usar `if` / `else`.
- Todo `show` lleva posición.
- No tocar el diálogo del Prólogo ni del Cap. 1 sin avisar antes: está congelado (voces del fandub).
- No borrar archivos `.rpyc`: guardan la compatibilidad de partidas. Única excepción: si se elimina un
  `.rpy` a propósito, se borra también su `.rpyc` de `game/` (GUIA_RENPY §3). Los de `old-game/` no se
  tocan nunca.
- Textos nuevos visibles con `_()` y como frases enteras, sin armarlas por trozos.
- Ningún diálogo del Cap. 2 se traduce antes de la revisión de su personaje.

## Cierre obligatorio de cada sesión

1. Fila de la tarea en el CRONOGRAMA.
2. Ficha o guía afectada.
3. `docs/CHANGELOG.md`, si lo nota el jugador.
4. `docs/CHECKLIST_PRUEBAS_EN.md`, si falta probarlo en Android.
5. Textos nuevos apuntados para TB-4.
6. Lint.
7. Commit y push.

## Al terminar, responder con

- Qué se hizo.
- Qué no se comprobó.
- Qué contradicción se encontró entre documentos y código.

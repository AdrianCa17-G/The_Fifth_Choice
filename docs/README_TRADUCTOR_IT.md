# The Fifth Choice: traducción al italiano

¡Gracias por traducir The Fifth Choice! En este zip tienes todo lo necesario:

- `tl/italian/`: los archivos que hay que traducir (34 archivos, unas 6.300 líneas y 48.000 palabras en español).
- `GLOSARIO.md`: nombres, términos y cómo habla cada personaje. Léelo antes de empezar.
- Este README.

Traduces **desde el español**. Para ver cada escena en su contexto, descarga el juego de su página de itch.io y
juégalo en español (es el idioma con el que arranca).

## Fecha límite

**8 de enero de 2027** para entrar en la versión 1.2. Si no llega a tiempo, no pasa nada: sale en la
versión 1.3. No hay prisa, tómate el tiempo que necesites.

## Cómo editar un bloque

Las líneas que empiezan por `#` son comentarios: el juego las ignora. Cada bloque trae **la línea original en
español en el comentario de encima** y debajo **tu línea**, que por ahora contiene el mismo texto en español.
Cambia solo el texto entre comillas por tu italiano.

Antes:

```renpy
# game/01_prologo.rpy:63
translate italian prologo_13fe8e7a:

    # narrador "Hay dos clases de personas en este mundo."
    narrador "Hay dos clases de personas en este mundo."
```

Después:

```renpy
# game/01_prologo.rpy:63
translate italian prologo_13fe8e7a:

    # narrador "Hay dos clases de personas en este mundo."
    narrador "Ci sono due tipi di persone a questo mondo."
```

Deja igual la palabra que va antes de las comillas (`narrador`, `mc`, `nino`…): es quien habla.

Los textos de la interfaz (botones, placas de nombre, opciones de menú) están al final de casi todos los
archivos. El español está en la línea `old`; cambia **solo la línea `new`**:

```renpy
    old "Galería"
    new "Galleria"
```

## Reglas

1. **Rellena solo los bloques `translate italian`** (y las líneas `new`). No cambies nada más.
2. **`[mc]` y todas las etiquetas entre llaves `{…}` quedan exactamente igual**: misma forma, mismo orden.
   `[mc]` es el nombre del jugador: nunca escribas «Futaro» tú. Traduce solo las palabras de alrededor.
3. **Unos 100 caracteres por línea como máximo** (dos líneas de la caja de texto). Si una idea no cabe,
   divídela o dila más corta.
4. **Las opciones de menú tienen que caber en su botón.** Que no sean más largas que el español. Si una no se
   puede acortar, dímelo y la compruebo en pantalla.
5. **No toques** las líneas `translate italian …`, las líneas `old`, los comentarios (`#`), la sangría ni nada
   fuera de las comillas.
6. Quita los signos **¿ ¡** del español: en italiano no se usan.
7. Una comilla recta dentro de una línea se escribe `\"`. Las comillas « » no necesitan barra.
8. **Guarda en UTF-8** con un editor de texto plano (VS Code, Notepad++, Sublime Text…). Nunca con Word.
9. La versión italiana se publica solo en la página oficial del juego en itch.io, gratis como el resto del juego.

## Entrega

**Una sola entrega: la traducción completa del Prólogo y del Capítulo 1**, todos los archivos a la vez. Sin
entregas parciales ni prueba previa: cuando lo tengas todo, me lo mandas. Al integrarla en el juego paso una
revisión automática (etiquetas, largos, líneas sin traducir) y te aviso si hay algo que arreglar.

Orden recomendado para traducir (orden de la historia, con los menús pronto):

1. `01_prologo` (435 líneas, unas 3.800 palabras) y `02_cap1_apertura` (el primer día de clase)
2. Interfaz: `00_definiciones` (placas de nombre), `06_main_menu`, `09_menus_sistema`, `screens`, `07_ui`,
   `13_transiciones`, `hub_mapa`, `02_cap1_hubs`, `14_progreso_chicas`, `options`, `08_extras`
3. Los cinco eventos de la tarde: `02_cap1_Ichika`, `02_cap1_Nino`, `02_cap1_Miku`, `02_cap1_Yotsuba`, `02_cap1_Itsuki`
4. `02_cap1_conexiones` (las escenas entre tardes; el archivo más grande después de los exámenes)
5. `02_cap1_beat_Nino`, `02_cap1_beat_Itsuki`, `02_cap1_beat_casa`, `02_cap1_final_malo`
6. Semana de exámenes: `02_cap1_evento6` (el archivo más grande, unas 12.600 palabras), los minijuegos
   (`10_minijuegos`, `10_mj_chibi`, `10_mj_ichika`, `10_mj_nino`, `10_mj_miku`, `10_mj_yotsuba`,
   `10_mj_itsuki`), `15_chat_grupo` (chat de grupo) y `12_e6_boletin` (boletín)
7. `16_creditos` (créditos)

Los mensajes del propio motor (`common.rpy`) ya están en italiano, así que ese archivo no va incluido.
Para enviarlo, comprime toda la carpeta `tl/italian/` en un zip.

## Crédito

Aparecerás en los créditos del juego y en el archivo de créditos como **@RealistikLye**. Si prefieres otro
nombre, dímelo.

¿Dudas sobre una línea o un chiste? Pregúntame por Discord cuando quieras.

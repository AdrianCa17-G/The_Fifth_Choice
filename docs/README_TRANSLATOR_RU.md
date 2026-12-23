# The Fifth Choice: Russian translation

Thank you for translating The Fifth Choice! This zip has everything you need:

- `tl/russian/`: the files to translate (34 files, about 6,300 lines and 51,000 English words).
- `GLOSSARY_EN.md`: names, terms and how each character talks. Please read it before you start.
- This README.

You translate **from English**. To see each scene in context, download the game from its itch.io page and
play it in English (Options → Language → English).

## How to edit a block

Lines that start with `#` are comments: the game ignores them. Every block shows the Spanish original, then
the English line (`# english:`), then **your line**, which already contains the English text. Replace only the
text inside the quotes with your Russian.

Before:

```renpy
# game/01_prologo.rpy:63
translate russian prologo_13fe8e7a:

    # narrador "Hay dos clases de personas en este mundo."
    # english: narrador "There are two kinds of people in this world."
    narrador "There are two kinds of people in this world."
```

After:

```renpy
# game/01_prologo.rpy:63
translate russian prologo_13fe8e7a:

    # narrador "Hay dos clases de personas en este mundo."
    # english: narrador "There are two kinds of people in this world."
    narrador "В этом мире есть два типа людей."
```

**Always translate the `# english:` line, not the Spanish one.** Spanish usually leaves out the pronoun
("Se levantó"), so it does not tell you if it is he or she. The English line does ("She stood up" → «Она встала»).
The five sisters and Raiha are always **она**; Futaro speaks about himself as a man (я сделал).

Keep the word before the quotes (`narrador`, `mc`, `nino`…) exactly as it is: it is the speaker.

Interface texts (buttons, name tags, menu choices) are at the end of most files. Change **only the `new` line**:

```renpy
    old "Galería"
    # english: "Gallery"
    new "Галерея"
```

## Rules

1. **`[mc]` and every tag in curly braces `{…}` stay exactly the same**: same spelling, same order.
   `[mc]` is the player's name: never write "Futaro" yourself, and never replace it with another word (братишка…). Translate only the words around the tags.
2. **About 100 characters per line at most** (two lines of the text box). Russian runs longer than English,
   so split long ideas or say them shorter. A third line does not fit in the box.
3. **Menu choices must fit their button.** Keep them about as long as the English. If one cannot be shorter,
   tell me and I will check it on screen.
4. **Do not touch** the `translate russian …` lines, the `old` lines, the comments (`#` lines), the
   indentation or anything outside the quotes.
5. A quote mark inside a line is written `\"`. Russian « » quotes need no backslash.
6. **Save as UTF-8** in a plain text editor (VS Code, Notepad++, Sublime Text…). Never use Word.
7. The Russian version is published only on the game's official itch.io page, free like the rest of the game.

## Order

**One single delivery: the complete translation of the Prologue and Chapter 1**, all files at once. No partial
deliveries and no test file first: when everything is done, send it to me. When I add it to the game I run an
automatic check (tags, lengths, untranslated lines) and tell you if anything needs fixing.

Suggested order (story order, with the menus early):

1. `01_prologo` (435 lines, about 3,800 words) and `02_cap1_apertura` (the first school day)
2. Interface: `00_definiciones` (name tags), `06_main_menu`, `09_menus_sistema`, `screens`, `07_ui`,
   `13_transiciones`, `hub_mapa`, `02_cap1_hubs`, `14_progreso_chicas`, `options`, `08_extras`
3. The five afternoon events: `02_cap1_Ichika`, `02_cap1_Nino`, `02_cap1_Miku`, `02_cap1_Yotsuba`, `02_cap1_Itsuki`
4. `02_cap1_conexiones` (the scenes between afternoons; the largest file after the exams)
5. `02_cap1_beat_Nino`, `02_cap1_beat_Itsuki`, `02_cap1_beat_casa`, `02_cap1_final_malo`
6. Exam week: `02_cap1_evento6` (the largest file, about 13,800 words), the minigames (`10_minijuegos`,
   `10_mj_chibi`, `10_mj_ichika`, `10_mj_nino`, `10_mj_miku`, `10_mj_yotsuba`, `10_mj_itsuki`),
   `15_chat_grupo` (group chat) and `12_e6_boletin` (report card)
7. `16_creditos` (credits)

The engine's own messages (`common.rpy`) are already in Russian, so that file is not included.
When you send files back, zip the whole `tl/russian/` folder.

## Credit

You will be credited in the game's credits and in the credits file, **with the name you choose**. Tell me how
you want to appear.

Questions about a line or a joke? Ask me on Discord, any time.

# The Fifth Choice: French translation

Thank you for translating The Fifth Choice! This zip has everything you need:

- `tl/french/`: the files to translate (34 files, about 6,300 lines and 51,000 English words).
- `GLOSSARY_EN.md`: names, terms and how each character talks. Please read it before you start.
- This README.

You translate **from English**. To see each scene in context, download the game from its itch.io page and
play it in English (Options → Language → English).

## Deadline

**January 8, 2027** to be included in version 1.2. If it is not ready by then, no problem: it goes out in
version 1.3. There is no rush, take the time you need.

## How to edit a block

Lines that start with `#` are comments: the game ignores them. Every block shows the Spanish original, then
the English line (`# english:`), then **your line**, which already contains the English text. Replace only the
text inside the quotes with your French.

Before:

```renpy
# game/01_prologo.rpy:63
translate french prologo_13fe8e7a:

    # narrador "Hay dos clases de personas en este mundo."
    # english: narrador "There are two kinds of people in this world."
    narrador "There are two kinds of people in this world."
```

After:

```renpy
# game/01_prologo.rpy:63
translate french prologo_13fe8e7a:

    # narrador "Hay dos clases de personas en este mundo."
    # english: narrador "There are two kinds of people in this world."
    narrador "Il y a deux sortes de personnes dans ce monde."
```

Keep the word before the quotes (`narrador`, `mc`, `nino`…) exactly as it is: it is the speaker.

Interface texts (buttons, name tags, menu choices) are at the end of most files. Change **only the `new` line**:

```renpy
    old "Galería"
    # english: "Gallery"
    new "Galerie"
```

## Rules

1. **Fill in only the `translate french` blocks** (and the `new` lines). `[mc]` and every tag in curly braces
   `{…}` stay exactly the same: same spelling, same order. `[mc]` is the player's name: never write "Futaro"
   yourself. Translate only the words around the tags.
2. **About 100 characters per line at most** (two lines of the text box). French runs longer than English,
   so split long ideas or say them shorter.
3. **Menu choices must fit their button.** Keep them about as long as the English. If one cannot be shorter,
   tell me and I will check it on screen.
4. **French punctuation:** use « » for quotes, and put a **no-break space (U+00A0)** before `? ! : ;` and inside
   « » (`« Bonjour »`, `Vraiment ?`). Never a normal space there, so the sign never ends up alone at the start
   of the next line. Do **not** use the narrow no-break space (U+202F):
   the game's fonts do not have it and it shows as an empty box.
   To type U+00A0: Option+Space on a Mac, Alt+0160 (numeric keypad) on Windows, or AltGr+Space on many
   Linux layouts. You can also type a normal space and replace it at the end with search and replace.
   I check all of this automatically when I add your files to the game.
5. **Do not touch** the `translate french …` lines, the `old` lines, the comments (`#` lines), the
   indentation or anything outside the quotes.
6. A quote mark inside a line is written `\"`. French « » quotes need no backslash.
7. **Save as UTF-8** in a plain text editor (VS Code, Notepad++, Sublime Text…). Never use Word.
8. The French version is published only on the game's official itch.io page, free like the rest of the game.

## Order

**One single delivery: the complete translation of the Prologue and Chapter 1**, all files at once. No partial
deliveries and no test file first: when everything is done, send it to me. When I add it to the game I run an
automatic check (tags, lengths, untranslated lines) and tell you if anything needs fixing.
Send with it your choices for *tu* / *vous* (see the glossary, 2.3).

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

The engine's own messages (`common.rpy`) are already in French, so that file is not included.
When you send files back, zip the whole `tl/french/` folder.

## Credit

You will be credited in the game's credits and in the credits file as **Wayk**. If you would rather appear
with another name, tell me.

Questions about a line or a joke? Ask me on Discord, any time.

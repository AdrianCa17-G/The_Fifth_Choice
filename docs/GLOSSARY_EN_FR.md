# The Fifth Choice: Glossary (for the French translation)

Names, terms and how each character talks, taken from the English version. Use one translation for each
term and keep it everywhere. If something is not here, decide it, write it down and tell me.

---

## 1. Tags and variables

Copy these exactly. Translate only the words around them.

| In the text | What it is |
|---|---|
| `[mc]` | The player's name (Futaro by default; players can change it). Never write "Futaro" yourself. |
| `[nombre_jugador]` | Also the player's name, used on places and labels ("[nombre_jugador]'s Room"). |
| `[tiempo_restante!t]`, `[nombre_h!t]`, `[e6_p1!t]`, `[e6_p2!t]` | A value that is translated in its own string. Keep the `!t`. `[nombre_h!t]` can be any of the five sisters: avoid "de" or "que" right before it ("de Nino", but "d'Ichika"). |
| `[n]`, `[config.version!t]` and any other `[…]` | Values filled in by the game. |
| `{}` in an interface string | A slot the game fills in (`"Ending: {}"`). Keep the same number of `{}`. They may move inside the sentence. |
| `{i}…{/i}`, `{b}…{/b}` | Italic, bold. Keep both the opening and the closing tag. |
| `{w}`, `{w=0.5}`, `{nw}` | Pauses inside a line. Keep them in the same position in the sentence. |
| `{color=…}…{/color}`, `{size=…}…{/size}`, `{font=…}…{/font}` | Formatting. Keep them, around the matching words. |
| `{#…}` | A note for translators, never shown. Keep it as it is. |
| `{{` and `[[` | A literal `{` or `[` on screen. Keep them doubled. |
| `—` | A cut-off line ("I didn't mean—"). Keep the dash. |

## 2. Glossary

### 2.1 General style

- Natural French, not a literal translation. Adapt jokes so they work in French instead of translating them word for word.
- Numbers in dialogue: in words when short ("a hundred"); in digits in the interface.
- Sound effects between asterisks (`*Munch...*`): use a French equivalent between asterisks.
- Some short labels (place names, section titles, school subjects) are shown in capitals by the game itself
  (accents included: "Réglages" → "RÉGLAGES"): write them normally, in sentence case.
- English uses “ ” for quotes inside the text; in French use « » with a **no-break space** inside
  (`« Bonjour »`). A straight quote inside a line is written `\"`.
- French punctuation: a **no-break space (U+00A0)** before `? ! : ;` and inside « ». Never a normal space, and
  never the narrow no-break space (U+202F): the game's fonts do not have it and it would show as an empty box.
  See the README for how to type it.
- The apostrophe can be ' or ’; pick one and keep it everywhere.

### 2.2 Names

First name + family name (Western order). Almost everyone uses first names only.

**Keep the names exactly as in English** (Ichika, Nino, Miku, Yotsuba, Itsuki, Raiha, Isanari, Maruo), with no
added accents or long-vowel marks, in dialogue and on the name tags. Only the descriptive name tags
(Teacher, New Student, The Quintuplets) are translated.

| Name | Notes |
|---|---|
| **Futaro Uesugi** | The main character. Always `[mc]` in the text, never written out. |
| **Ichika, Nino, Miku, Yotsuba, Itsuki Nakano** | The quintuplets, from oldest to youngest. |
| **Raiha** | Futaro's little sister. |
| **Isanari** | Futaro's father. |
| **Maruo** | The quintuplets' father. Nobody calls him by name out loud; the name appears on his name tag. |
| **Teacher** | Name tag of the class teacher. The students call him "sir". |
| **New Student** | Itsuki's name tag before she introduces herself. |
| **The Quintuplets** | Name tag when all five speak at once. |
| **???** | Unknown speaker. Keep as is. |
| **Asaba High** | The school. Invented for the game; do not replace it with another school name. |
| **"Nakano."** | The teacher calls any of the five sisters just "Nakano." That is the joke: keep only the surname. |

### 2.3 No honorifics

The game uses **no honorifics at all**: never -kun, -san, -chan, -sama, senpai or sensei. The player can pick any name,
and "[mc]-kun" would look strange with many of them.

| Term | Who says it | How |
|---|---|---|
| `[mc]` / **big brother** | Raiha | `[mc]` when she calls him or gives orders ("[mc]! Dinner!"); "big brother" when she is tender, worried or teasing. Never "Onii-chan". |
| **tutor** | Nino, Yotsuba, Itsuki | How the sisters address Futaro ("Thirty days, tutor."). |
| **sir** | Futaro, the students | To the teacher and to Maruo. |
| **Dad / my father** | Several | "Dad" when talking to or about one's own father casually; "my father" when formal. |

**Tu or vous:** English does not show it, so it is your call. Decide it for each pair of characters (for
example Futaro ↔ each sister, Futaro ↔ Maruo, the teacher ↔ the class), send me the list with the translation,
and keep it everywhere. If a pair changes from *vous* to *tu* later in the story, tell me where.

### 2.4 School subjects and exams

Five subjects, one per sister (exam week, Monday to Friday):

| English | Sister | Notes |
|---|---|---|
| **Japanese** | Yotsuba | Japanese language and literature: one single subject. Includes reading comprehension. |
| **Math** | Ichika | |
| **English** | Nino | Her minigame is an English exam: see 2.6. |
| **Science** | Itsuki | |
| **Social Studies** | Miku | History is part of it ("History's your thing."). |

Other terms: subject · syllabus / the material · practice exam · finals / the exams · pass / fail ·
grade / score · top of the class · **report card** (the sheet with the grades; its header is **THE TALLY**).

### 2.5 Recurring terms

Use one translation for each of these and keep it everywhere.

| English | Notes |
|---|---|
| **"Contract"** | Ichika's dragon. A proper name, capitalized. |
| **"Team Quintuplets + Tutor!"** | The group chat's name. Identical in every string. |
| sixth member · free afternoon · tutor's **contract** / **rate** ("five times the going rate") | |
| **AFTERNOON {} OF 3** · **"[tiempo_restante!t] left"** | Map and notebook labels. |
| **ENCOUNTER** · **KEY SCENE** · **DECISION** · **TIME TO DECIDE** | On-screen labels. |
| **ending** · **BAD ENDING** · **Early Dismissal** | "Ichika's Ending". "early dismissal" in lower case inside narration. |
| **warm / lukewarm / cold** | The three ways each sister's event can go (Extras menu). |
| **Rehearsal Room** · **Shopping Mall** · **Library** · **Track** · **Empty Classroom** · **Rooftop** | The five afternoon locations and the rooftop. |
| **Apartment** / **Nakano Apartment** · **The Nakanos' Building** · **Uesugi House** · **[nombre_jugador]'s Room** / **[nombre_jugador]'s House** | Places. Never write "Futaro's House": the player's name can change. |
| curry · aquarium · matcha soda · headphones (Miku) · stopwatch (Yotsuba) | |
| **"hahaha"** | Laughter in the chat. Adapt it to who writes it (dry "haha", or "HAHAHA" when Yotsuba is excited). |
| **Perfect / Good / Early / Late / Miss** | Hit ratings in Miku's rhythm minigame. |
| **Quintuplet Relay** · **The Mask Grows Tired** · **Shopping for Six** · **Conversion Chain** · **The Beat** | Minigame titles. |
| **Try again** · **Skip it** · **Let her do it** | Options after failing a minigame. |

### 2.6 Nino's minigame (English exam)

The products on the shopping list stay **in English** ("honey", "maple syrup"…): they are not in the translation
files. Next to each product the game shows a note with its meaning. In the original that note is in Spanish, so a
Spanish player has to match the English word to its meaning.

In the English version those notes are written in Japanese romaji ("hachimitsu"), because English = English would
leave nothing to match. **In French, write the notes in French** (`old "té verde"` → `new "thé vert"`). Ignore the romaji
`# english:` reference in that file (`10_mj_nino.rpy`).

### 2.7 Lines that repeat

Some lines are quoted again later (Futaro's notebook, callbacks between scenes). Translate each one **the same way
every time** it appears. For example: "Head-on, all five at once, I always lose." · "It links together, you don't
chop it up." · "You won't last a week." · "Battles are won by whoever moves the rice." · "I run and cheer." ·
"As long as it takes." · "Forget what I said." · "I don't have to handle everything." · "Sure, hand it over." ·
"Only time will prove it." The three group-chat messages that Futaro can choose on Saturday are also shown as
chat bubbles: same text in both places.


## 3. Character voices

### Futaro: `mc`, `mc_pensamiento` (thoughts, shown on a notebook page) and `narrador` (narration)
- **All three are Futaro.** The narration is first person, past tense ("That's when I saw her.").
- Dry, short, logical. Sentences of 2 to 8 words. No decoration, no jokes out loud, but his irony shows in his
  thoughts ("The details are what ruin the math.").
- Thoughts are notes to himself, sometimes without a verb ("Five notebooks, a syllabus split by subject, and zero expectations.").
- Narration: clean, young-adult novel rhythm, no flourishes.
- No slang, no swearing. Futaro is correct even when he is rude. "I didn't say to do it." · "Fine. Noted."

### Ichika (the oldest)
- An actress. Playful, teases Futaro, always ready with a joke or a theater metaphor (script, role, audition, scene).
- Underneath: tiredness and fear. When the mask slips, her sentences break off and get quieter.
- Light, teasing, stage rhythm. "Well, well…" · "Exclusive offer, just for you, [mc]." · "Actress multitasking!" · "And that's off-script."

### Nino (the second)
- The most hostile to the tutor at first. Sharp, defensive, orders and reproaches. Fiercely protective of her sisters.
  Exclamations and capitals when she explodes.
- Tsundere: she denies what she feels ("Don't think it bothers me."). Calls him **idiot**.
- Sarcastic and cutting, short sentences, no vulgarity. "Thirty days, tutor. Let's see how many of us you find."

### Miku (the third)
- Quiet, flat, and almost every line **starts with "..."**. Very few exclamations.
- Loves history (battles, trade, salt): when she talks about it she opens up and speaks in longer sentences.
- Keep the leading "...": "...Hi." · "...It's my favorite." · "...Correct. ...I checked." Plain words, flat tone.

### Yotsuba (the fourth)
- Pure energy: **double exclamations**, "Tutor!", sports metaphors (race, laps, relay, warming up).
- Optimistic even when it hurts. When she runs out of energy, her sentences get short and lose the "!", and it shows.
- Cheerful and enthusiastic. "Let's go!" · "Full team! Legs and brains!" Capitals only where the English has them.

### Itsuki (the fifth): `itsuki` and `itsuki_inicio` (their first meeting)
- Formal, proud, very proper, with a slightly elevated vocabulary. Loves food (*Munch...*). Argues with Futaro as an equal.
- In `itsuki_inicio` she is more haughty and offended.
- Proper and slightly stiff, no contractions when she gets dignified ("I do not accept food from my tutor."),
  softer when she lowers her guard. "Hardly a dignified look for a tutor."

### Inner voices during the exams (`ichika_int`, `nino_int`, `miku_int`, `yotsuba_int`, `itsuki_int`)
- Each sister's thoughts while taking her exam. Same voice, but barer: present tense, very short sentences, lists
  ("Question four. Trains. Four thirty-five.").
- Miku's inner voice also starts with "...". Itsuki's stays formal.

### Raiha (Futaro's little sister)
- Cheerful, bossy at home, affectionate. Exclamations, questions one after another. Quotes her teacher ("Teacher said so!").
- "[mc]! I made curry." · "Big brother... are you okay?" (see 2.3).

### Isanari (Futaro's father)
- Relaxed, a joker, a bit irresponsible; talks about money with no shame. When he gets serious: short, sincere dad lines.
- Casual, dad-joke energy. "Don't sound so dramatic." · "Five times the rate doesn't fall from the sky twice." · "Pop quiz passed."

### Maruo (the quintuplets' father)
- Cold, precise, very short sentences. Never raises his voice, never jokes. Speaks to Futaro like an employer.
- Clipped and formal, almost never contractions. "Very well." · "I have seen enough." · "I did not ask you to be kind to my daughters."

### The teacher
- Neutral classroom tone, polite with the students. "Nakano. Wake up." · "You may begin."

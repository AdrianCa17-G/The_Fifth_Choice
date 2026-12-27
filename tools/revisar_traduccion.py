"""Revisor automático de las traducciones de The Fifth Choice (solo biblioteca estándar).

Recorre game/tl/<idioma>/ y reporta:
  vacia       la traducción está vacía
  identica    la traducción es igual al español (salvo «...», nombres y palabras que no cambian)
  larga       diálogo u opción de menú de más de 100 caracteres visibles ([mc] cuenta como «Futaro»)
  menu        opción de menú más larga que la española (debe caber en su botón)
  etiquetas   [interpolaciones] o {etiquetas} distintas del original (cantidad u orden)
  sentencia   cambió el personaje o lo que va fuera de las comillas (with, id, etc.)
  glosario    término escrito distinto de docs/GLOSARIO_EN.md
  nombre      nombre propio mal escrito o «Futaro» fijo donde el español usa [mc]
  codificacion  letras rotas por guardar con otra codificación que no es UTF-8 (Ã¼, Ä±, Ý, Þ…)
  pendiente   (no es error) sin traducir todavía: igual al español o a la referencia «# english:».
              En inglés se sigue llamando «identica» y sí es error.

Uso:
  python tools/revisar_traduccion.py            # english
  python tools/revisar_traduccion.py turkish 01_prologo.rpy   # solo esos archivos de tl/turkish
  python tools/revisar_traduccion.py russian    # glosario y nombres solo si hay reglas para ese idioma
  python tools/revisar_traduccion.py italian    # desde el español: lo igual al español queda pendiente
  python tools/revisar_traduccion.py --autotest
Sale con código 1 si hay avisos (los «pendiente» no cuentan).
"""

import re
import sys
from collections import defaultdict
from pathlib import Path

GAME = Path(__file__).resolve().parent.parent / "The Fifth Choice" / "game"
MAX_CARACTERES = 100

RE_BLOQUE = re.compile(r'^translate (\w+) (\w+):\s*$')
RE_CADENA = re.compile(r'"((?:[^"\\]|\\.)*)"')
RE_OPCION = re.compile(r'^\s*"(?:[^"\\]|\\.)*"(\s+if\s+.+)?:\s*$')
# Etiquetas {…} e interpolaciones […]; {{ y [[ son llaves literales y {#…} son notas del traductor.
RE_ETIQUETA = re.compile(r'\{(?!\{)[^{}]*\}|\[(?!\[)[^\[\]]*\]')

# Palabras que se escriben igual en español y en el idioma destino: una línea hecha solo de ellas
# puede quedar idéntica sin ser un olvido.
IGUALES = {"no", "ok", "extras", "futaro", "uesugi", "ichika", "nino", "miku", "yotsuba", "itsuki",
           "nakano", "raiha", "isanari", "maruo", "asaba", "tsk", "combo", "auto", "escape", "ctrl", "d",
           "pad", "sticks", "a", "the", "fifth", "choice", "h", "min", "s", "m", "cm", "mm", "l", "dl", "castellas"}

# Reglas por idioma: (expresión regular, forma correcta según el glosario).
GLOSARIO = {
    "english": [
        (r"-(kun|san|chan|sama)\b|\b(senpai|sensei|onii)\b", "sin honoríficos (§3)"),
        (r"\bprotagonist\b", "«main character» (§14.4)"),
        (r"\b(Mr\.?|Mister) Maruo\b", "nadie dice «Mr. Maruo»: «sir» (§15.1)"),
        (r"\b(Miss|Ms\.?|Mrs\.?) Nakano\b", "«Nakano.» a secas (§2)"),
        (r"\bAsaba (Academy|Institute|High School)\b", "«Asaba High» (§2)"),
        (r"\b(headset|earphones|earbuds)\b", "«headphones» (§5)"),
        (r"\bchronometer\b", "«stopwatch» (§5)"),
        (r"\b(report sheet|grade report|grade sheet|bulletin)\b", "«report card» (§4, §15.2)"),
        (r"\bShopping (Center|Centre)\b|\bthe mall\b(?=.*Shopping)", "«Shopping Mall» (§5)"),
        (r"\bRehearsal (Hall|Studio)\b", "«Rehearsal Room» (§5)"),
        (r"\bQuintuplets?\S*\+|\+Tutor|(?<!Team )Quintuplets \+ Tutor|Quintuplet \+",
         "«Team Quintuplets + Tutor!» (§5)"),
        (r"\b(colour\w*|favourite\w*|favour\w*|flavour\w*|honour\w*|behaviour\w*|neighbour\w*|centre\w*"
         r"|theatre\w*|(real|recogn|apolog|organ|memor|critic)is(e|ed|es|ing)|practis(e|ed|es|ing)"
         r"|mum|mums|grey|travell\w*|cancell(ed|ing)|programme\w*|learnt|spelt|whilst|maths)\b",
         "inglés americano (§7)"),
    ],
    # Glosario de TRANSLATOR_GUIDE_EN.md §5 (el turco se traduce desde el inglés).
    "turkish": [
        (r"-(kun|san|chan|sama)\b|\b(senpai|sensei|onii)\w*", "sin honoríficos (guía §5.3)"),
        (r"\b(Maruo|Nakano|Uesugi|Isanari)\s+(Bey|Hanım|Efendi)\w*",
         "sin «Bey/Hanım»: a Maruo y al profesor, «efendim» (guía §5.3)"),
        (r"\bNakano\s+(Hanım|Kız|Kardeş)\w*", "el profesor dice «Nakano.» a secas (guía §5.2)"),
        (r"[¿¡]", "¿ ¡ son del español; en turco no se usan"),
    ],
    # Glosario de GLOSARIO_TRADUCTOR_ES.md (el italiano se traduce desde el español).
    "italian": [
        (r"-(kun|san|chan|sama)\b|\b(senpai|sensei|onii)\w*", "sin honoríficos (glosario §2.3)"),
        (r"[¿¡]", "¿ ¡ son del español; en italiano no se usan"),
    ],
}
_NOMBRES = ["Futaro", "Uesugi", "Ichika", "Nino", "Miku", "Yotsuba", "Itsuki", "Nakano", "Raiha",
            "Isanari", "Maruo", "Asaba"]
NOMBRES = {"english": _NOMBRES, "turkish": _NOMBRES}
# Palabras reales parecidas a un nombre (distancia de edición pequeña) que no son erratas.
NO_SON_NOMBRES = {"english": {"nine", "mike", "maru", "nina", "mika", "milk", "mine", "nano", "mind",
                              "kind", "find", "wind", "mile", "marco"},
                  "turkish": {"nine", "nina", "mini", "miko", "rahat"}}
# Turco guardado como Windows-1254/Latin-1 y releído como UTF-8 (o al revés): Ã¼ Ä± Å Ý Þ Ð ý þ ð, o «�».
RE_MOJIBAKE = re.compile("[ÃÄÅÝÞÐýþð�]")
CODIFICACION = {"turkish"}
NO_LATINOS = {"russian"}
# [mc]/[nombre_jugador] puede aparecer sin estar en el español cuando allí va «hermanito» o «Futaro» fijo
# (glosario §3, §12.2 y §13.7).
RE_MC_SIN_ORIGINAL = re.compile(r"hermanit|futaro", re.I)


def etiquetas(texto):
    """Etiquetas e interpolaciones en orden; !tc cuenta como !t (glosario §16.2)."""
    salida = []
    for e in RE_ETIQUETA.findall(texto.replace("{{", "").replace("[[", "")):
        if e.startswith("{#"):
            continue
        if e.startswith("[") and "!" in e:
            nombre, flags = e[1:-1].split("!", 1)
            e = "[%s!%s]" % (nombre, flags.replace("c", ""))
        salida.append(e)
    return salida


def visible(texto):
    """Texto tal como sale en pantalla, para medir y comparar."""
    t = texto.replace('\\"', '"').replace("{{", "\0").replace("[[", "\1")
    t = re.sub(r"\{[^{}]*\}", "", t)
    t = re.sub(r"\[[^\[\]]*\]", "Futaro", t)
    return t.replace("\0", "{").replace("\1", "[")


def distancia(a, b):
    previa = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        fila = [i]
        for j, cb in enumerate(b, 1):
            fila.append(min(previa[j] + 1, fila[j - 1] + 1, previa[j - 1] + (ca != cb)))
        previa = fila
    return previa[-1]


def leer(ruta, idioma):
    """Devuelve las entradas de un archivo tl: diálogo (bloques) y cadenas (old/new)."""
    entradas, bloque, es, ref = [], None, None, None
    for n, linea in enumerate(ruta.read_text(encoding="utf-8-sig").splitlines(), 1):
        m = RE_BLOQUE.match(linea)
        if m:
            # Las etiquetas *_prueba solo se abren desde la consola y no se traducen (plan, tarea B).
            bloque = None if m.group(1) != idioma or "prueba" in m.group(2) else m.group(2)
            es = ref = None
            continue
        s = linea.strip()
        if not s or bloque is None or bloque in ("python", "style"):
            continue
        if s.startswith("# english:"):  # referencia de tools/referencia_traduccion.py, no es el original
            mr = RE_CADENA.search(s)
            ref = mr.group(1) if mr else None
            continue
        if bloque == "strings":
            if s.startswith("old "):
                es, ref = RE_CADENA.search(s).group(1), None
            elif s.startswith("new ") and es is not None:
                entradas.append(dict(tipo="cadena", ruta=ruta, linea=n, es=es, ref=ref,
                                     en=RE_CADENA.search(s).group(1), sent_es="", sent_en=""))
                es = ref = None
        elif s.startswith("#"):
            es, ref = s[1:].strip(), None
        elif es is not None:
            me, mi = RE_CADENA.search(es), RE_CADENA.search(s)
            if me and mi:
                entradas.append(dict(tipo="dialogo", ruta=ruta, linea=n, es=me.group(1), ref=ref,
                                     en=mi.group(1), sent_es=RE_CADENA.sub('""', es),
                                     sent_en=RE_CADENA.sub('""', s)))
            es = ref = None
    return entradas


_opciones = None


def es_opcion_de_menu(texto):
    """Por texto y no por línea: los «# game/…:N» de tl/ se desfasan cuando cambia el .rpy."""
    global _opciones
    if _opciones is None:
        _opciones = {RE_CADENA.search(l).group(1)
                     for ruta in GAME.glob("*.rpy")
                     for l in ruta.read_text(encoding="utf-8-sig").splitlines() if RE_OPCION.match(l)}
    return texto in _opciones


def revisar(e, idioma):
    """Lista de (tipo, detalle) para una entrada."""
    avisos = []
    es, en = e["es"], e["en"]
    vis_es, vis_en = visible(es), visible(en)
    motor = e["ruta"].name == "common.rpy"  # cadenas del motor: el original ya está en inglés

    if es.strip() and not en.strip():
        return [("vacia", "")]
    iguales = IGUALES - {"no"} if idioma == "turkish" else IGUALES  # en turco «No.» es «Hayır.»
    if idioma in NO_LATINOS:  # en cirílico hasta los nombres cambian: «Nino.» → «Нино.»
        iguales = {"the", "fifth", "choice", "ok", "ctrl", "escape", "pad"}

    def sin_traducir(original):
        palabras = re.findall(r"[^\W\d_]+", visible(original).lower().replace("futaro", " "))
        # «¿No?» o «¿¿Nino??» idénticos siguen en español: ¿ ¡ no existen en los otros idiomas.
        return en == original and (any(p not in iguales for p in palabras) or bool(re.search("[¿¡]", original)))

    if idioma == "english":
        if sin_traducir(es) and not motor:
            avisos.append(("identica", ""))
    elif sin_traducir(es) or (e.get("ref") and sin_traducir(e["ref"])):
        # Traducción parcial: queda para más tarde y el resto de reglas no tiene sentido sobre el original.
        return [("pendiente", "igual al español" if en == es else "igual al inglés")]

    if idioma in CODIFICACION:
        m = RE_MOJIBAKE.search(en)
        if m:
            avisos.append(("codificacion", "«%s» en «…%s…»" % (m.group(0), en[max(0, m.start() - 8):m.end() + 8])))

    opcion = e["tipo"] == "cadena" and es_opcion_de_menu(es)
    if (e["tipo"] == "dialogo" or opcion) and len(vis_en) > MAX_CARACTERES:
        avisos.append(("larga", "%d caracteres" % len(vis_en)))
    if opcion and len(vis_en) > len(vis_es):
        avisos.append(("menu", "%d > %d caracteres" % (len(vis_en), len(vis_es))))

    t_es, t_en = etiquetas(es), etiquetas(en)
    if e["tipo"] == "cadena":  # en las cadenas de interfaz los huecos pueden cambiar de sitio (glosario §1)
        t_es, t_en = sorted(t_es), sorted(t_en)
    if t_es != t_en:
        sobra_mc = [t for t in t_en if t in ("[mc]", "[nombre_jugador]")]
        sin_mc = [t for t in t_en if t not in ("[mc]", "[nombre_jugador]")]
        if not (sobra_mc and sin_mc == t_es and RE_MC_SIN_ORIGINAL.search(es)):
            avisos.append(("etiquetas", "%s → %s" % (" ".join(t_es) or "—", " ".join(t_en) or "—")))
    if e["sent_es"] != e["sent_en"]:
        avisos.append(("sentencia", "%s → %s" % (e["sent_es"], e["sent_en"])))

    for patron, correcto in ([] if motor else GLOSARIO.get(idioma, [])):
        m = re.search(patron, vis_en, re.I)
        if m:
            avisos.append(("glosario", "«%s»: %s" % (m.group(0), correcto)))

    nombres = NOMBRES.get(idioma, [])
    sin_vars = lambda t: re.sub(r"\[[^\[\]]*\]", "", t)
    if "Futaro" in nombres and "Futaro" in sin_vars(en) and "Futaro" not in sin_vars(es):
        avisos.append(("nombre", "«Futaro» fijo: usa [mc] (§2)"))
    for palabra in set(re.findall(r"[^\W\d_]+", vis_en)):
        bajo = palabra.replace("İ", "I").lower()  # «İTSUKİ» en mayúsculas turcas cuenta como «ITSUKI»
        if bajo in NO_SON_NOMBRES.get(idioma, ()):
            continue
        for nombre in nombres:
            nb = nombre.lower()
            if bajo == nb:
                if palabra.replace("İ", "I") not in (nombre, nombre.upper()):
                    avisos.append(("nombre", "«%s» → «%s»" % (palabra, nombre)))
            elif bajo != nb + "s" and palabra[0].isupper() and \
                    distancia(bajo, nb) <= (1 if len(nb) <= 5 else 2):
                avisos.append(("nombre", "«%s» → ¿«%s»?" % (palabra, nombre)))
    return avisos


def main(idioma, archivos=()):
    carpeta = GAME / "tl" / idioma
    if not carpeta.is_dir():
        print("No existe %s" % carpeta)
        return 2
    if idioma not in GLOSARIO:
        print("Aviso: no hay reglas de glosario ni de nombres para «%s»; solo se revisa la estructura.\n" % idioma)
    rutas = [carpeta / a for a in archivos] or sorted(carpeta.glob("*.rpy"))
    total, por_tipo, entradas, pendientes = 0, defaultdict(int), 0, []
    for ruta in rutas:
        try:
            lista = leer(ruta, idioma)
        except UnicodeDecodeError as err:  # guardado en Windows-1254 u otra codificación
            total += 1
            por_tipo["codificacion"] += 1
            print("%s  [codificacion] no es UTF-8: %s" % (ruta.relative_to(GAME.parent), err))
            continue
        for e in lista:
            entradas += 1
            for tipo, detalle in revisar(e, idioma):
                if tipo == "pendiente":
                    pendientes.append(e)
                    continue
                total += 1
                por_tipo[tipo] += 1
                print("%s:%d  [%s] %s" % (ruta.relative_to(GAME.parent), e["linea"], tipo, detalle))
                print("    ES: %s\n    %s: %s" % (e["es"], idioma[:2].upper(), e["en"]))
    if pendientes:  # una línea por rango para no tapar los avisos
        print("\nPendientes (sin traducir, no cuentan como aviso): %d" % len(pendientes))
        por_archivo = defaultdict(list)
        for e in pendientes:
            por_archivo[e["ruta"]].append(e["linea"])
        for ruta, lineas in por_archivo.items():
            print("    %s: líneas %d a %d" % (ruta.relative_to(GAME.parent), lineas[0], lineas[-1]))
    print("\n%d entradas revisadas, %d traducidas, %d pendientes, %d avisos"
          % (entradas, entradas - len(pendientes), len(pendientes), total) +
          (": " + ", ".join("%s %d" % kv for kv in sorted(por_tipo.items())) if total else "."))
    return 1 if total else 0


def autotest():
    def e(es, en, tipo="dialogo", sent_es='mc ""', sent_en='mc ""'):
        return dict(tipo=tipo, ruta=Path("x.rpy"), linea=1, es=es, en=en,
                    sent_es=sent_es, sent_en=sent_en)

    def tipos(es, en, **kw):
        return [t for t, _ in revisar(e(es, en, **kw), "english")]

    assert tipos("Hola, [mc].", "Hi, [mc].") == []
    assert tipos("Hola, [mc].", "Hi.") == ["etiquetas"]
    assert tipos("{i}Sí{/i}", "Yes{/i}") == ["etiquetas"]
    assert tipos("Quedan [t!t]", "[t!tc] left") == []
    assert tipos("{} de [x]", "[x]'s {}", tipo="cadena", sent_es="", sent_en="") == []
    assert tipos("{} de [x]", "[x]'s {}") == ["etiquetas"]
    assert tipos("¡Hermanito!", "[mc]!") == []
    assert tipos("Casa de Futaro", "[nombre_jugador]'s House") == []
    assert tipos("Hola.", "Hola.") == ["identica"]
    assert tipos("...", "...") == [] and tipos("Itsuki.", "Itsuki.") == []
    assert tipos("Hola.", "") == ["vacia"]
    assert tipos("Hola.", "x" * 101) == ["larga"]
    assert tipos("Hola.", "Hi.", sent_en='miku ""') == ["sentencia"]
    assert tipos("Gracias.", "Thanks, Yotsuba-chan.") == ["glosario"]
    assert tipos("Mi color.", "My favourite colour.") == ["glosario"]
    assert tipos("Hola.", "Hi, Yotsubba.") == ["nombre"]
    assert tipos("Hola.", "Hi, itsuki.") == ["nombre"]
    assert tipos("Hola.", "Hi, Futaro.") == ["nombre"]
    assert tipos("Hola.", "Nine days, Nakanos.") == []
    assert tipos("Cien {{llaves}}", "Hundred {{braces}}") == []
    assert visible("{b}[mc]{/b} {{x}") == "Futaro {x}"

    def tr(es, en, ref=None, **kw):
        d = e(es, en, **kw)
        d["ref"] = ref
        return [t for t, _ in revisar(d, "turkish")]

    assert tr("Hola, [mc].", "Merhaba, [mc].", "Hi, [mc].") == []
    assert tr("Hola, [mc].", "Hola, [mc].", "Hi, [mc].") == ["pendiente"]
    assert tr("Hola.", "Hi.", "Hi.") == ["pendiente"]
    assert tr("...", "...", "...") == [] and tr("Nino.", "Nino.", "Nino.") == []
    assert tr("Hola.", "Merhaba Maruo Bey.") == ["glosario"]
    assert tr("¿Sí?", "¿Evet mi?") == ["glosario"]
    assert tr("Hola.", "GÃ¼naydÄ±n.") == ["codificacion"]
    assert tr("Hola.", "Merhaba, Yotsubba.") == ["nombre"]
    assert tr("Hola.", "Maruo'ya söyledim. İTSUKİ!") == []
    assert tr("Hola.", "Merhaba, Futaro.") == ["nombre"]

    def ru(es, en, ref=None):
        d = e(es, en)
        d["ref"] = ref
        return [t for t, _ in revisar(d, "russian")]

    assert ru("Hola.", "Hi.", "Hi.") == ["pendiente"]  # relleno con el inglés: sigue pendiente
    assert ru("Nino.", "Nino.", "Nino.") == ["pendiente"] and ru("Nino.", "Нино.", "Nino.") == []
    assert ru("...", "...", "...") == [] and ru("Hola, [mc].", "Привет, [mc].", "Hi, [mc].") == []

    def it(es, en):  # sin referencia «# english:»: el hueco trae el español
        return [t for t, _ in revisar(e(es, en), "italian")]

    assert it("Hola.", "Hola.") == ["pendiente"] and it("Hola.", "Ciao.") == []
    assert it("¿No?", "¿No?") == ["pendiente"] and it("¿No?", "No?") == []
    assert it("No.", "No.") == [] and it("Nino...", "Nino...") == []
    assert it("¿En serio?", "¿Davvero?") == ["glosario"]
    assert tipos("¿No?", "¿No?") == ["identica"]

    import tempfile
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "x.rpy"
        p.write_text('translate turkish a_1:\n\n    # mc "Hola."\n    # english: mc "Hi."\n    mc "Merhaba."\n\n'
                     'translate turkish strings:\n\n    old "Sí"\n    # english: "Yes"\n    new "Sí"\n',
                     encoding="utf-8")
        l = leer(p, "turkish")
        assert [(x["es"], x["ref"], x["en"], x["sent_es"]) for x in l] == \
            [("Hola.", "Hi.", "Merhaba.", 'mc ""'), ("Sí", "Yes", "Sí", "")]
    print("autotest OK")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if "--autotest" in sys.argv:
        autotest()
    else:
        sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "english", sys.argv[2:]))

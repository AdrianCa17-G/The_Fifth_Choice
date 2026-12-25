"""Revisor de continuidad de The Fifth Choice (solo biblioteca estándar).

Compara el código con sus propias reglas y con los documentos, y reporta:

  PUNTO-MANUAL      se toca puntos_<hermana> a mano, sin sumar_punto()
  PUNTO-PESO        sumar_punto() con un peso que no es 3 (cálida) ni 1 (tibia)
  PUNTO-FRIA        una cita reparte puntos pero no sube desaires_cap<n>
  PUNTO-VISITADA    una cita reparte puntos pero no marca visitada_cap<n> / rama_cap<n>
  CLIMA-VALOR       clima_cap2 recibe algo que no es invitado / amigo
  DESPIDO-CAP2      lógica de despido en archivos del Cap. 2 (solo existe en el Cap. 1)
  ASSET-FALTA       image/define audio apunta a un archivo que no está en disco
  ASSET-NUEVO       (no es error) el asset falta y está marcado [NUEVO]
  IMG-SIN-DECLARAR  scene/show de una imagen que nadie declara
  IMG-HUERFANA      imagen declarada que ningún .rpy usa
  AUDIO-SIN-DEFINIR play/queue de un audio.<x> que nadie define
  LINEA-LARGA       diálogo de más de 100 caracteres visibles ([mc] cuenta como «Futaro»)
  OPCION-LARGA      opción de menú de más de 100 caracteres visibles
  SHOW-SIN-POSICION show con atributos y sin «at» (la regla pide posición)
  LABEL-FALTA       jump/call a un label que no existe
  LABEL-HUERFANO    label que ningún jump, call ni pantalla alcanza
  DOC-ARCHIVO       un .md nombra un .rpy que no existe
  DOC-LABEL         un .md nombra un label que no existe
  COLOR-DOC         un .md le da a una hermana el color canónico de otra
  CREDITOS-DERIVA   16_creditos.rpy y CREDITOS.md no cambiaron juntos

Uso:
  python tools/revisar_continuidad.py                  # todo
  python tools/revisar_continuidad.py --cap 2          # solo archivos del Cap. 2
  python tools/revisar_continuidad.py 03_cap2_Miku.rpy # solo esos archivos
  python tools/revisar_continuidad.py --solo PUNTO-MANUAL,LABEL-FALTA
  python tools/revisar_continuidad.py --autotest
  python ruta/revisar_continuidad.py --raiz /ruta/al/repo   # desde fuera del repo

Sale con código 1 si hay algún aviso que no sea ASSET-NUEVO.
No toca ningún archivo. No revisa game/tl/: de eso se encarga
tools/revisar_traduccion.py.
"""

import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

def buscar_raiz(pistas):
    """La raíz del repo es la carpeta que contiene «The Fifth Choice/game»."""
    for pista in pistas:
        for carpeta in [pista] + list(pista.parents):
            if (carpeta / "The Fifth Choice" / "game").is_dir():
                return carpeta
    return pistas[0]


def fijar_raiz(raiz):
    global RAIZ, GAME, DOCS
    RAIZ = Path(raiz).resolve()
    GAME = RAIZ / "The Fifth Choice" / "game"
    DOCS = RAIZ / "docs"


RAIZ = GAME = DOCS = None
fijar_raiz(buscar_raiz([Path.cwd().resolve(), Path(__file__).resolve().parent]))

MAX_CARACTERES = 100
HERMANAS = ["ichika", "nino", "miku", "yotsuba", "itsuki"]
PESOS_VALIDOS = {1, 3}
CLIMAS_CAP2 = {"invitado", "amigo"}

# Archivos cuyos labels pueden no estar referenciados (herramientas de desarrollo).
LABELS_SUELTOS_OK = {"11_e6_debug.rpy", "showcase_v11.rpy"}

# Labels que existen para probar una pieza a mano; nadie los alcanza a propósito.
RE_PRUEBA = re.compile(r"^(?:mj_probar.*|.*_prueba|.*_probar)$")

# Entradas que Ren'Py llama por su cuenta.
LABELS_DEL_MOTOR = {
    "start", "quit", "main_menu", "before_main_menu", "after_load",
    "splashscreen", "after_warp", "hide_windows", "_",
}

# Palabras que cortan la lista de atributos de un show/scene.
CORTES_SHOW = {"at", "with", "as", "behind", "onlayer", "zorder", "if"}

# Imágenes que Ren'Py trae de serie o que se construyen al vuelo.
IMAGENES_LIBRES = {"black", "white", "text", "expression", "screen", "layer", "solid"}

RE_COLOR_DEF = re.compile(r'^define\s+C_(\w+)\s*=\s*"(#[0-9A-Fa-f]{6})"')
RE_IMAGE = re.compile(r'^\s*image\s+([a-z0-9_ ]+?)\s*=\s*(.*)$')
RE_AUDIO = re.compile(r'^\s*define\s+audio\.(\w+)\s*=\s*"([^"]+)"')
RE_RUTA = re.compile(r'"([^"]+\.(?:png|webp|jpg|jpeg|ogg|opus|mp3|wav))"')
RE_LABEL = re.compile(r'^\s*label\s+([A-Za-z_]\w*)\s*(?:\(.*\))?\s*:')
RE_SALTO = re.compile(r'\b(?:jump|call)\s+([A-Za-z_]\w*)')
# Un destino entero: Replay("extra_mj", ...). Si la cadena se concatena
# (Replay("final_" + h)) el destino se arma en marcha y va a RE_CONCAT.
RE_SALTO_SCREEN = re.compile(r'(?:Jump|Start|Call|Replay)\s*\(\s*"([A-Za-z_]\w*)"\s*(?=[,)])')
RE_CONCAT = re.compile(r'"([A-Za-z_]\w*)"\s*\+')
RE_CADENA_ID = re.compile(r'"([A-Za-z_]\w*)"')
RE_DINAMICO = re.compile(r'\b(?:jump|call)\s+expression\b|renpy\.(?:jump|call)\s*\(')
RE_PANTALLA = re.compile(r'\b(?:call|show|hide)\s+screen\b')
RE_SHOW = re.compile(r'^\s*(show|scene)\s+(.+?)\s*$')
RE_SUMAR = re.compile(r'sumar_punto\s*\(\s*"(\w+)"\s*(?:,\s*(-?\d+)\s*)?\)')
RE_PUNTOS_MANO = re.compile(r'\bpuntos_(\w+)\s*(?:\+=|-=|=(?!=))')
RE_DECLARA = re.compile(r'^\s*(?:default|define)\s')
RE_CLIMA = re.compile(r'clima_cap2\s*=\s*"([^"]*)"')
RE_PLAY = re.compile(r'^\s*(?:play|queue)\s+\w+\s+(.+?)\s*$')
RE_AUDIO_USO = re.compile(r'\baudio\.(\w+)\b')
RE_DIALOGO = re.compile(r'^(\s*)(?:([A-Za-z_]\w*(?:\s+[a-z0-9_]+)*)\s+)?"((?:[^"\\]|\\.)*)"\s*(:?)\s*$')
RE_PYTHON = re.compile(r'^\s*(?:init\s+-?\d*\s*)?python\s*(?:early\s*)?:')

TRIPLE = ('"' * 3, "'" * 3)

# Sentencias que empiezan por palabra + cadena y NO son diálogo.
NO_DIALOGO = {
    "image", "define", "default", "scene", "show", "hide", "play", "queue", "stop",
    "window", "label", "jump", "call", "init", "screen", "transform", "style",
    "text", "textbutton", "add", "use", "tooltip", "action", "alt", "old", "new",
    "translate", "python", "return", "voice", "say", "nvl", "input", "value",
    "pause", "with", "menu", "if", "elif", "else", "while", "for",
}


def visible(texto):
    """Texto tal como sale en pantalla. Igual que en tools/revisar_traduccion.py."""
    t = texto.replace('\\"', '"').replace("{{", "\0").replace("[[", "\1")
    t = re.sub(r"\{[^{}]*\}", "", t)
    t = re.sub(r"\[[^\[\]]*\]", "Futaro", t)
    return t.replace("\0", "{").replace("\1", "[")


def sin_comentario(linea):
    """Quita el comentario final, respetando el # que va dentro de comillas."""
    fuera = True
    for i, c in enumerate(linea):
        if c == '"' and (i == 0 or linea[i - 1] != "\\"):
            fuera = not fuera
        elif c == "#" and fuera:
            return linea[:i]
    return linea


def archivos_fuente():
    """Los .rpy del juego, sin game/tl/."""
    return sorted(p for p in GAME.rglob("*.rpy") if "tl" not in p.relative_to(GAME).parts)


def leer(ruta):
    return ruta.read_text(encoding="utf-8-sig").splitlines()


def capitulo_de(nombre):
    m = re.match(r"^0\d_cap(\d)_", nombre)
    if m:
        return int(m.group(1))
    if nombre.startswith("01_prologo"):
        return 0
    return None


def asset_existe(ruta):
    """Ren'Py busca tanto en game/ como en game/images/ y game/audio/."""
    ruta = re.sub(r"^<[^>]*>", "", ruta).lstrip("/")
    for base in (GAME, GAME / "images", GAME / "audio"):
        if (base / ruta).exists():
            return True
    return False


def cuenta_triples(linea):
    return sum(linea.count(t) for t in TRIPLE)


class Aviso:
    def __init__(self, codigo, archivo, linea, detalle):
        self.codigo = codigo
        self.archivo = archivo
        self.linea = linea
        self.detalle = detalle

    def __str__(self):
        sitio = "%s:%s" % (self.archivo, self.linea) if self.linea else self.archivo
        return "%-17s %-34s %s" % (self.codigo, sitio, self.detalle)


class Proyecto:
    def __init__(self, rutas):
        self.rutas = rutas
        self.declaradas = {}
        self.tags = defaultdict(list)
        self.rutas_imagen = []
        self.audios = {}
        self.usos_imagen = []
        self.usos_audio = []
        self.labels = {}
        self.saltos = []
        self.dialogos = []
        self.por_archivo = defaultdict(lambda: defaultdict(list))
        self.prefijos_dinamicos = set()
        self.nombres_citados = set()
        self.cadenas = set()
        self.en_docstring = False

    def cargar(self):
        for ruta in self.rutas:
            nombre = ruta.name
            dentro_python = False
            sangria_python = 0
            self.en_docstring = False
            for n, cruda in enumerate(leer(ruta), 1):
                linea = sin_comentario(cruda)
                if not linea.strip():
                    continue
                sangria = len(linea) - len(linea.lstrip())

                if dentro_python and sangria > sangria_python:
                    self.nombres_citados.update(re.findall(r'"([a-z][a-z0-9_ ]*)"', linea))
                    self.cadenas.update(RE_CADENA_ID.findall(linea))
                    self._python(nombre, n, linea)
                    continue
                dentro_python = False
                self.en_docstring = False
                if RE_PYTHON.match(linea):
                    dentro_python = True
                    sangria_python = sangria
                    continue

                self.nombres_citados.update(re.findall(r'"([a-z][a-z0-9_ ]*)"', linea))
                self.cadenas.update(RE_CADENA_ID.findall(linea))
                self._declaraciones(nombre, n, linea)
                self._flujo(nombre, n, linea)
                self._puntos(nombre, n, linea)
                self._texto(nombre, n, linea)

    def _python(self, nombre, n, linea):
        # Dentro de python solo miramos puntos y clima, y nunca dentro de un
        # docstring: ahí viven los ejemplos de uso del propio helper.
        triples = cuenta_triples(linea)
        if self.en_docstring:
            if triples:
                self.en_docstring = False
            return
        if triples == 1:
            self.en_docstring = True
            return
        if triples:
            return
        self._puntos(nombre, n, linea)

    def _declaraciones(self, nombre, n, linea):
        m = RE_IMAGE.match(linea)
        if m:
            partes = m.group(1).split()
            valor = m.group(2)
            tag, attrs = partes[0], frozenset(partes[1:])
            self.declaradas[(tag, attrs)] = (nombre, n)
            self.tags[tag].append((attrs, nombre, n))
            ruta = RE_RUTA.search(valor)
            if ruta:
                nuevo = "[NUEVO]" in linea.upper()
                self.rutas_imagen.append((nombre, n, m.group(1).strip(), ruta.group(1), nuevo))
            return

        m = RE_AUDIO.match(linea)
        if m:
            self.audios[m.group(1)] = (nombre, n, m.group(2))
            return

        m = RE_SHOW.match(linea)
        if m:
            palabra = m.group(1)
            if RE_PANTALLA.search(linea):
                return
            resto = m.group(2).split()
            if not resto or resto[0] in IMAGENES_LIBRES:
                return
            attrs = []
            for pal in resto[1:]:
                if pal in CORTES_SHOW:
                    break
                attrs.append(pal)
            tiene_at = " at " in " " + m.group(2) + " "
            self.usos_imagen.append((nombre, n, resto[0], frozenset(attrs), tiene_at, palabra))
            return

        m = RE_PLAY.match(linea)
        if m:
            for a in RE_AUDIO_USO.findall(m.group(1)):
                self.usos_audio.append((nombre, n, a))

    def _flujo(self, nombre, n, linea):
        m = RE_LABEL.match(linea)
        if m:
            self.labels[m.group(1)] = (nombre, n)
            return
        # «jump/call expression (...)» arma el destino en marcha: de ahí solo
        # guardamos los trozos literales, para no dar por huérfano un label al
        # que únicamente se llega así.
        if RE_DINAMICO.search(linea):
            for trozo in re.findall(r'"([A-Za-z_]\w*)"', linea):
                self.prefijos_dinamicos.add(trozo)
            return
        if RE_PANTALLA.search(linea):
            return
        for trozo in RE_CONCAT.findall(linea):
            self.prefijos_dinamicos.add(trozo)
        for d in RE_SALTO.findall(linea):
            self.saltos.append((nombre, n, d))
        for d in RE_SALTO_SCREEN.findall(linea):
            self.saltos.append((nombre, n, d))

    def _puntos(self, nombre, n, linea):
        for h, peso in RE_SUMAR.findall(linea):
            self.por_archivo[nombre]["sumar"].append((n, h, int(peso) if peso else 1))
        if not RE_DECLARA.match(linea):
            for h in RE_PUNTOS_MANO.findall(linea):
                self.por_archivo[nombre]["mano"].append((n, h))
        if re.search(r"\bdesaires_cap\d\s*\+=", linea):
            self.por_archivo[nombre]["desaires"].append(n)
        for h in HERMANAS:
            if re.search(r"\b%s_visitada_cap\d\s*=(?!=)" % h, linea):
                self.por_archivo[nombre]["visitada"].append((n, h))
            if re.search(r"\b%s_rama_cap\d\s*=(?!=)" % h, linea):
                self.por_archivo[nombre]["rama"].append((n, h))
        for v in RE_CLIMA.findall(linea):
            self.por_archivo[nombre]["clima"].append((n, v))
        if re.search(r"\bdespido\w*\b", linea):
            self.por_archivo[nombre]["despido"].append(n)

    def _texto(self, nombre, n, linea):
        m = RE_DIALOGO.match(linea)
        if not m:
            return
        quien = (m.group(2) or "").split()[0] if m.group(2) else ""
        if quien in NO_DIALOGO:
            return
        self.dialogos.append((nombre, n, m.group(3), m.group(4) == ":"))


def revisar_puntos(p, avisos):
    for nombre in sorted(p.por_archivo):
        datos = p.por_archivo[nombre]
        cap = capitulo_de(nombre)
        cap_txt = str(cap) if cap else "<n>"

        for n, h in datos["mano"]:
            avisos.append(Aviso("PUNTO-MANUAL", nombre, n,
                                'puntos_%s se toca a mano; usa sumar_punto("%s", n)' % (h, h)))

        for n, h, peso in datos["sumar"]:
            if peso not in PESOS_VALIDOS:
                avisos.append(Aviso("PUNTO-PESO", nombre, n,
                                    'sumar_punto("%s", %d): la cálida es 3 y la tibia 1' % (h, peso)))

        m = re.match(r"^0\d_cap\d_(Ichika|Nino|Miku|Yotsuba|Itsuki)\.rpy$", nombre)
        if m and datos["sumar"]:
            h = m.group(1).lower()
            donde = datos["sumar"][0][0]
            if not datos["desaires"]:
                avisos.append(Aviso("PUNTO-FRIA", nombre, donde,
                                    "reparte puntos y no sube desaires_cap%s: ¿falta la rama fría?" % cap_txt))
            if not any(x[1] == h for x in datos["visitada"]):
                avisos.append(Aviso("PUNTO-VISITADA", nombre, donde,
                                    "reparte puntos y nunca marca %s_visitada_cap%s" % (h, cap_txt)))
            if not any(x[1] == h for x in datos["rama"]):
                avisos.append(Aviso("PUNTO-VISITADA", nombre, donde,
                                    "reparte puntos y nunca guarda %s_rama_cap%s" % (h, cap_txt)))

        for n, v in datos["clima"]:
            if v not in CLIMAS_CAP2:
                avisos.append(Aviso("CLIMA-VALOR", nombre, n,
                                    'clima_cap2 = "%s"; los valores son invitado / amigo' % v))

        if cap == 2 and datos["despido"]:
            avisos.append(Aviso("DESPIDO-CAP2", nombre, datos["despido"][0],
                                "despido en un archivo del Cap. 2; el despido temprano es solo del Cap. 1"))


def revisar_assets(p, avisos):
    for nombre, n, img, ruta, nuevo in p.rutas_imagen:
        if asset_existe(ruta):
            continue
        avisos.append(Aviso("ASSET-NUEVO" if nuevo else "ASSET-FALTA", nombre, n,
                            "%s -> %s" % (img, ruta)))

    for a, (nombre, n, ruta) in sorted(p.audios.items()):
        if not asset_existe(ruta):
            avisos.append(Aviso("ASSET-FALTA", nombre, n, "audio.%s -> %s" % (a, ruta)))

    usadas = set()
    for nombre, n, tag, attrs, tiene_at, palabra in p.usos_imagen:
        if tag not in p.tags:
            avisos.append(Aviso("IMG-SIN-DECLARAR", nombre, n,
                                "%s %s: nadie declara esa imagen" % (palabra, tag)))
            continue
        if attrs:
            if attrs in [c for c, _, _ in p.tags[tag]]:
                usadas.add((tag, attrs))
            else:
                avisos.append(Aviso("IMG-SIN-DECLARAR", nombre, n,
                                    "%s %s %s: ese juego de atributos no está declarado"
                                    % (palabra, tag, " ".join(sorted(attrs)))))
            if palabra == "show" and not tiene_at:
                avisos.append(Aviso("SHOW-SIN-POSICION", nombre, n,
                                    "show %s sin «at»: todo show lleva su posición" % tag))
        else:
            # «show ichika at pj(0.25)» re-coloca el sprite que ya está puesto.
            for c, _, _ in p.tags[tag]:
                usadas.add((tag, c))

    for (tag, attrs), (nombre, n) in sorted(p.declaradas.items()):
        if (tag, attrs) in usadas:
            continue
        etiqueta = ("%s %s" % (tag, " ".join(sorted(attrs)))).strip()
        # Las pantallas y los diccionarios nombran la imagen como cadena:
        # add "main_menu_bg", fondo="ph_bg_aula".
        if etiqueta in p.nombres_citados or tag in p.nombres_citados:
            continue
        avisos.append(Aviso("IMG-HUERFANA", nombre, n, "«%s» declarada y sin usar" % etiqueta))

    for nombre, n, a in p.usos_audio:
        if a not in p.audios:
            avisos.append(Aviso("AUDIO-SIN-DEFINIR", nombre, n, "audio.%s no está definido" % a))


def revisar_flujo(p, avisos):
    alcanzados = set()
    for nombre, n, destino in p.saltos:
        if destino in p.labels:
            alcanzados.add(destino)
        elif destino not in LABELS_DEL_MOTOR:
            avisos.append(Aviso("LABEL-FALTA", nombre, n, "jump/call a «%s», que no existe" % destino))

    for destino, (nombre, n) in sorted(p.labels.items()):
        if destino in alcanzados or nombre in LABELS_SUELTOS_OK:
            continue
        if destino in LABELS_DEL_MOTOR or RE_PRUEBA.match(destino):
            continue
        if any(destino.startswith(x) for x in p.prefijos_dinamicos):
            continue
        # Un label al que se llega por su nombre en una tabla o una pantalla:
        # {"ichika": "hub_Ichika"}, Replay("extra_mj", ...).
        if destino in p.cadenas:
            continue
        avisos.append(Aviso("LABEL-HUERFANO", nombre, n,
                            "label «%s»: ningún jump, call ni pantalla lo alcanza" % destino))


def revisar_texto(p, avisos):
    for nombre, n, texto, opcion in p.dialogos:
        largo = len(visible(texto))
        if largo > MAX_CARACTERES:
            avisos.append(Aviso("OPCION-LARGA" if opcion else "LINEA-LARGA", nombre, n,
                                "%d caracteres visibles (máximo %d)" % (largo, MAX_CARACTERES)))


def revisar_docs(p, avisos):
    if not DOCS.exists():
        return
    colores = {}
    def_rpy = GAME / "00_definiciones.rpy"
    if def_rpy.exists():
        for linea in leer(def_rpy):
            m = RE_COLOR_DEF.match(linea)
            if m:
                colores[m.group(1).lower()] = m.group(2).upper()
    canonicos = {v: k for k, v in colores.items()}

    rpys = {r.name for r in p.rutas} | {q.name for q in GAME.rglob("tl/*/*.rpy")}
    mds = sorted(DOCS.rglob("*.md"))
    for extra in (RAIZ / "CREDITOS.md", RAIZ / "README.md"):
        if extra.exists():
            mds.append(extra)

    for md in mds:
        rel = md.relative_to(RAIZ).as_posix()
        for n, linea in enumerate(leer(md), 1):
            for nom in re.findall(r"`([0-9a-zA-Z_]+\.rpy)`", linea):
                if nom not in rpys:
                    avisos.append(Aviso("DOC-ARCHIVO", rel, n, "nombra %s, que no existe" % nom))
            for lab in re.findall(r"`label\s+([A-Za-z_]\w*)`", linea):
                if lab not in p.labels:
                    avisos.append(Aviso("DOC-LABEL", rel, n, "nombra label %s, que no existe" % lab))
            # Solo el cruce claro: la línea nombra a UNA hermana y trae el color
            # canónico de OTRA. Las paletas de UI traen hex que no son de nadie.
            nombradas = [h for h in HERMANAS if h in linea.lower()]
            if len(nombradas) != 1:
                continue
            h = nombradas[0]
            for hexa in re.findall(r"#[0-9A-Fa-f]{6}", linea):
                dueno = canonicos.get(hexa.upper())
                if dueno and dueno != h:
                    avisos.append(Aviso("COLOR-DOC", rel, n,
                                        "nombra a %s pero usa %s, el color de %s"
                                        % (h.capitalize(), hexa.upper(), dueno.capitalize())))

    revisar_creditos(avisos)


def revisar_creditos(avisos):
    rpy = GAME / "16_creditos.rpy"
    md = RAIZ / "CREDITOS.md"
    if not (rpy.exists() and md.exists()):
        return
    fechas = {}
    for etiqueta, ruta in (("rpy", rpy), ("md", md)):
        # Del .rpy solo cuentan los commits que tocan el texto, no la maquetación.
        filtro = ["--extended-regexp", "-G", r'^    _\("|\("(sub|linea|nota|enlace)", '] if etiqueta == "rpy" else []
        try:
            salida = subprocess.run(
                ["git", "log", "-1", "--format=%ct", *filtro, "--", str(ruta.relative_to(RAIZ))],
                cwd=RAIZ, capture_output=True, text=True, timeout=20)
        except (OSError, subprocess.SubprocessError):
            return
        if salida.returncode != 0 or not salida.stdout.strip():
            return
        fechas[etiqueta] = int(salida.stdout.strip())
    if fechas["rpy"] > fechas["md"]:
        avisos.append(Aviso("CREDITOS-DERIVA", "CREDITOS.md", None,
                            "16_creditos.rpy cambió después; revisa que digan lo mismo"))
    elif fechas["md"] > fechas["rpy"]:
        avisos.append(Aviso("CREDITOS-DERIVA", "game/16_creditos.rpy", None,
                            "CREDITOS.md cambió después; revisa que digan lo mismo"))


def autotest():
    assert len(visible("Hola [mc], {b}qué tal{/b}.")) == len("Hola Futaro, qué tal.")
    assert visible("{{b} literal") == "{b} literal"
    assert sin_comentario('miku "un # dentro"  # nota') == 'miku "un # dentro"  '
    assert capitulo_de("03_cap2_Miku.rpy") == 2
    assert capitulo_de("02_cap1_hubs.rpy") == 1
    assert capitulo_de("01_prologo.rpy") == 0
    assert capitulo_de("07_ui.rpy") is None
    assert RE_SUMAR.findall('$ sumar_punto("nino", 3)') == [("nino", "3")]
    assert RE_PUNTOS_MANO.findall("$ puntos_miku += 3") == ["miku"]
    assert RE_PUNTOS_MANO.findall("if puntos_miku == 9:") == []
    assert RE_DECLARA.match("default puntos_miku = 0")
    assert not RE_DECLARA.match("$ puntos_miku += 1")
    m = RE_DIALOGO.match('    yotsuba "¡Vamos!"')
    assert m and m.group(2) == "yotsuba" and m.group(4) == ""
    m = RE_DIALOGO.match('        "Quedarse callado.":')
    assert m and m.group(4) == ":"
    assert RE_DIALOGO.match('image cg_x = "cg/x.webp"') is None
    assert RE_DIALOGO.match('    play sound "audio/x.ogg"').group(2).split()[0] == "play"
    assert RE_IMAGE.match('image ichika c2_neutral = "a/b.png"').group(1) == "ichika c2_neutral"
    assert RE_LABEL.match("label cap2_inicio:").group(1) == "cap2_inicio"
    assert RE_LABEL.match('label cortinilla(a="", hermanas=()):').group(1) == "cortinilla"
    assert RE_SALTO.findall("jump cap2_vispera") == ["cap2_vispera"]
    assert RE_SALTO_SCREEN.findall('action Jump("cap2_inicio")') == ["cap2_inicio"]
    assert RE_SALTO_SCREEN.findall('action Replay("extra_mj", scope=x)') == ["extra_mj"]
    assert RE_SALTO_SCREEN.findall('action Replay("final_" + h, scope=x)') == []
    assert RE_CONCAT.findall('Replay("final_" + h)') == ["final_"]
    assert RE_CADENA_ID.findall('"ichika": "hub_Ichika"') == ["ichika", "hub_Ichika"]
    assert RE_DINAMICO.search('call expression ("e6_" + h)')
    assert RE_PANTALLA.search("call screen progreso_chicas")
    assert RE_CLIMA.findall('$ clima_cap2 = "tutor"') == ["tutor"]
    assert CLIMAS_CAP2 == {"invitado", "amigo"}
    assert RE_PRUEBA.match("mj_probar_i1") and RE_PRUEBA.match("cortinilla_prueba")
    assert not RE_PRUEBA.match("cap2_vispera")
    musica = next((GAME / "audio").rglob("*.ogg"), None)
    if musica:
        assert asset_existe("<loop 1.347>" + musica.relative_to(GAME).as_posix())
    assert cuenta_triples('"' * 3 + "doc") == 1
    print("autotest: bien")
    return 0


def main(argv):
    if "--autotest" in argv:
        return autotest()
    solo = None
    cap = None
    nombres = []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--raiz" and i + 1 < len(argv):
            fijar_raiz(argv[i + 1])
            i += 2
        elif a == "--solo" and i + 1 < len(argv):
            solo = {x.strip().upper() for x in argv[i + 1].split(",")}
            i += 2
        elif a == "--cap" and i + 1 < len(argv):
            cap = int(argv[i + 1])
            i += 2
        else:
            nombres.append(a)
            i += 1

    if not GAME.exists():
        print("No encuentro «The Fifth Choice/game». Corre el script desde el repo,\n"
              "o pásale la raíz:  python revisar_continuidad.py --raiz /ruta/al/repo",
              file=sys.stderr)
        return 2

    rutas = archivos_fuente()
    p = Proyecto(rutas)
    p.cargar()   # el contexto global se carga siempre entero

    avisos = []
    revisar_puntos(p, avisos)
    revisar_assets(p, avisos)
    revisar_flujo(p, avisos)
    revisar_texto(p, avisos)
    revisar_docs(p, avisos)

    if cap is not None:
        avisos = [a for a in avisos if capitulo_de(a.archivo) == cap or a.archivo.endswith(".md")]
    if nombres:
        avisos = [a for a in avisos if any(a.archivo.endswith(x) for x in nombres)]
    if solo:
        avisos = [a for a in avisos if a.codigo in solo]

    avisos.sort(key=lambda a: (a.codigo, a.archivo, a.linea or 0))
    for a in avisos:
        print(a)

    cuenta = defaultdict(int)
    for a in avisos:
        cuenta[a.codigo] += 1
    print("\n%d avisos en %d archivos revisados" % (len(avisos), len(rutas)))
    for c in sorted(cuenta):
        print("  %-17s %d" % (c, cuenta[c]))

    return 1 if [a for a in avisos if a.codigo != "ASSET-NUEVO"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

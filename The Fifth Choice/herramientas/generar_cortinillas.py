"""
generar_cortinillas.py — Assets de las tarjetas de capitulo (13_transiciones.rpy)

Genera, desde cero y sin material ajeno:
  game/ui/cort_cinta.png                 cinta blanca (se tiñe en Ren'Py)
  game/audio/sfx/cort_capitulo.ogg       inicio de capitulo (una nota por hermana)
  game/audio/sfx/cort_examen.ogg         igual, con el cambio a "Semana de examenes"
  game/audio/sfx/cort_fin.ogg            fin de prologo / fin de capitulo
  game/audio/sfx/cort_hub.ogg            entrada al hub
  game/audio/sfx/cort_hermana_<h>.ogg    salida del hub hacia cada hermana
  game/audio/sfx/cort_completado_<h>.ogg        hub completado, rama cálida
  game/audio/sfx/cort_completado_<h>_tibia.ogg  hub completado, rama tibia
  game/audio/sfx/cort_completado_fria.ogg       hub completado, rama fría (toc seco)
  game/audio/sfx/cort_mj_<h>_entrada.ogg   entrada de un minijuego (10_mj_transicion.rpy)
  game/audio/sfx/cort_mj_<h>_ganado.ogg    salida, minijuego ganado
  game/audio/sfx/cort_mj_<h>_saltado.ogg   salida, «Que lo haga ella» (una nota suave)
  game/audio/sfx/cort_album_<encuentro|cumple|fin>.ogg   tarjetas del Cap. 2 (U15)
                                           (con el obturador, la pagina y el visor:
                                           «python generar_cortinillas.py album»)
  game/audio/sfx/acierto.mp3 / fallo.mp3   acierto y fallo dentro de los minijuegos
                                           (solo estos dos: «python generar_cortinillas.py mj»)

Los sonidos son campanitas sintetizadas (tipo celesta) en Re mayor pentatonico.
Cada hermana tiene SU nota: Ichika Re, Nino Mi, Miku Fa#, Yotsuba La, Itsuki Si.

IMPORTANTE: los tiempos de RITMOS son los mismos que CORT_RITMOS en
13_transiciones.rpy. Si cambias uno, cambia el otro y vuelve a generar.

Uso:   python herramientas/generar_cortinillas.py
Necesita: numpy, scipy, Pillow y ffmpeg en el PATH (para pasar a .ogg).
"""

import os
import shutil
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw
from scipy.io import wavfile
from scipy.signal import butter, fftconvolve, lfilter, sosfilt

AQUI = os.path.dirname(os.path.abspath(__file__))
GAME = os.path.join(AQUI, "..", "game")
SR = 44100

RITMOS = {
    "largo": dict(numero=0.55, hermanas=1.30, paso=0.25, titulo=2.90,
                  cinta=3.50, flores=3.75, paso_flor=0.09, cambio=4.70),
    "medio": dict(numero=0.50, titulo=1.50, cinta=2.20, flores=2.50, paso_flor=0.18),
    "corto": dict(numero=0.30, hermanas=0.70, paso=0.0, titulo=1.10,
                  cinta=1.50, flores=1.70, paso_flor=0.07),
}

## Hub completado (hub_mapa.rpy, HUBC_RITMOS): segundo del estampado y de la flor.
## Si cambias uno, cambia el otro y vuelve a generar.
RITMOS_HUBC = {
    "calida": dict(motivo=0.40, sello=1.20, flor=1.55),
    "tibia":  dict(motivo=0.25, sello=0.70, flor=0.95),
    "fria":   dict(sello=0.15),
}

## Entrada y salida de los minijuegos (10_mj_transicion.rpy, MJTR_CUES): segundo
## de cada golpe. Si cambias uno, cambia el otro y vuelve a generar.
RITMOS_MJTR = {
    "entrada": {
        "yotsuba": dict(pasos=(0.30, 0.50, 0.70), titulo=0.76),
        "ichika":  dict(telon=0.20, luz=0.80, chispas=(0.90, 0.98, 1.06)),
        "nino":    dict(vuelo=0.50, titulo=0.65),
        "itsuki":  dict(caida=0.15, impacto=0.60, regla=1.20),
        "miku":    dict(tiempos=(0.35, 0.65, 0.95, 1.25)),
    },
    "ganado": {
        "yotsuba": dict(aterriza=0.42, corre=0.62),
        "ichika":  dict(chispas=(0.30, 0.38, 0.46), destello=0.50, cierre=0.75),
        "nino":    dict(mariposas=(0.30, 0.42)),
        "itsuki":  dict(sube=0.12, brilla=0.47),
        "miku":    dict(tiempos=(0.10, 0.40, 0.70), corte=1.00),
    },
    "saltado": {"asiente": 0.25},
}

RE3, LA3, FAS4 = 146.83, 220.00, 369.99
RE4, LA4 = 293.66, 440.00
RE5, MI5, FAS5, LA5, SI5 = 587.33, 659.25, 739.99, 880.00, 987.77
RE6, MI6, FAS6, LA6, SI6 = 1174.66, 1318.51, 1479.98, 1760.00, 1975.53
DOS6 = 1108.73

HERMANAS = ["ichika", "nino", "miku", "yotsuba", "itsuki"]
NOTA = dict(zip(HERMANAS, [RE5, MI5, FAS5, LA5, SI5]))
BRILLO = [RE6, MI6, FAS6, LA6, SI6]


# ------------------------------------------------------------------ audio ---

class Pista:
    def __init__(self, dur):
        self.n = int(dur * SR)
        self.x = np.zeros((self.n, 2))
        self.seco = False     # True = sin la sala (reverberación)
        self.nivel = -3.0     # pico final en dB
        self.fundido = 0.35   # segundos del fundido de salida
        self.apretar = 0.0    # > 0 = compresión suave (golpes con mucho pico y poco cuerpo)

    def _suma(self, t0, onda, pan):
        i = int(t0 * SR)
        onda = onda[: max(0, self.n - i)]
        self.x[i:i + len(onda), 0] += onda * (1.0 - pan) ** 0.5
        self.x[i:i + len(onda), 1] += onda * pan ** 0.5

    def campana(self, f, t0, amp=0.5, cola=1.6, pan=0.5, ataque_s=0.004, brillo=1.0):
        """Campanita tipo celesta: parciales que se apagan a distinto ritmo.
        brillo < 1 apaga los parciales altos (más redonda); ataque_s más largo = más suave."""
        t = np.arange(int(cola * 3 * SR)) / SR
        onda = np.zeros_like(t)
        for mult, peso, vida in [(1.0, 1.0, 1.0), (2.0, 0.32, 0.55),
                                 (3.0, 0.10, 0.30), (4.02, 0.05, 0.18)]:
            if mult > 1.0:
                peso = peso * brillo
            onda += peso * np.sin(2 * np.pi * f * mult * t) * np.exp(-t / (cola * vida / 3.0))
        ataque = np.minimum(1.0, t / ataque_s)
        self._suma(t0, onda * ataque * amp, pan)

    def colchon(self, notas, t0, dur, amp=0.10):
        """Acorde sostenido muy suave, con entrada y salida lentas."""
        t = np.arange(int(dur * SR)) / SR
        onda = np.zeros_like(t)
        for f in notas:
            onda += np.sin(2 * np.pi * f * t) + 0.6 * np.sin(2 * np.pi * f * 1.004 * t + 1.0)
        env = np.minimum(1.0, t / 0.9) * np.minimum(1.0, (dur - t) / 1.4)
        self._suma(t0, onda / len(notas) * env * amp, 0.5)

    def escalera(self, t0, paso, amp=0.16):
        """Cinco notas agudas: las cinco flores encendiendose."""
        for i, f in enumerate(BRILLO):
            self.campana(f, t0 + i * paso, amp, cola=0.9, pan=0.25 + 0.125 * i)

    def golpe(self, f, t0, amp=0.6):
        """Toc grave y seco: seno que muere en milisegundos y un chasquido."""
        t = np.arange(int(0.25 * SR)) / SR
        rng = np.random.default_rng(9)
        onda = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.035)
        onda += 0.25 * rng.standard_normal(len(t)) * np.exp(-t / 0.004)
        self._suma(t0, onda * amp, 0.5)

    def render(self):
        y = self.x / (np.abs(self.x).max() + 1e-9)
        if not self.seco:
            rng = np.random.default_rng(5)
            t = np.arange(int(1.8 * SR)) / SR
            sala = rng.standard_normal((len(t), 2)) * np.exp(-t / 0.42)[:, None]
            sala[: int(0.012 * SR)] = 0
            humedo = np.stack([fftconvolve(self.x[:, c], sala[:, c])[: self.n] for c in (0, 1)], axis=1)
            humedo /= (np.abs(humedo).max() + 1e-9)
            y = y * 0.80 + humedo * 0.22
        if self.apretar > 0.0:
            y = np.tanh(y / np.abs(y).max() * self.apretar)
        fin = np.minimum(1.0, (self.n - np.arange(self.n)) / (self.fundido * SR))
        y *= fin[:, None]
        return y / np.abs(y).max() * 10 ** (self.nivel / 20.0)


def j_capitulo(examen=False):
    r = RITMOS["largo"]
    p = Pista(8.2 if examen else 6.8)
    p.colchon([RE3, LA3, FAS4], 0.0, 5.6)
    p.campana(RE4, r["numero"], 0.45, cola=2.2)
    for i, h in enumerate(HERMANAS):
        p.campana(NOTA[h], r["hermanas"] + i * r["paso"], 0.50, pan=0.2 + 0.15 * i)
    for i, f in enumerate([RE5, FAS5, LA5]):
        p.campana(f, r["titulo"] + i * 0.06, 0.42, cola=2.0)
    p.campana(RE4, r["titulo"], 0.30, cola=2.4)
    p.campana(RE6, r["cinta"], 0.36, cola=1.4)
    if not examen:
        p.escalera(r["flores"], r["paso_flor"])
        return p
    c = r["cambio"]
    p.colchon([LA3, MI5 / 2, LA4], c - 0.2, 3.4, 0.09)
    for i, f in enumerate([LA4, RE5, MI5]):          # suspension: algo empieza
        p.campana(f, c + i * 0.05, 0.46, cola=1.6)
    for i, f in enumerate([RE5, FAS5, LA5, RE6]):    # y resuelve, mas brillante
        p.campana(f, c + 0.45 + i * 0.05, 0.50, cola=2.2)
    p.escalera(c + 0.45, r["paso_flor"])
    return p


def j_fin():
    r = RITMOS["medio"]
    p = Pista(6.2)
    p.colchon([RE3, LA3, FAS4], 0.0, 5.4, 0.09)
    p.campana(LA4, r["numero"], 0.40, cola=2.4)
    p.campana(RE5, r["titulo"], 0.42, cola=2.2)
    p.campana(FAS5, r["titulo"] + 0.07, 0.42, cola=2.2)
    p.campana(LA5, r["cinta"], 0.38, cola=1.8)
    for i, f in enumerate([SI5, LA5, FAS5, MI5, RE5]):   # baja y descansa: nana
        p.campana(f, r["flores"] + i * r["paso_flor"], 0.44, cola=2.0, pan=0.8 - 0.15 * i)
    for f in [RE4, LA4, RE5]:
        p.campana(f, r["flores"] + 5 * r["paso_flor"] + 0.25, 0.34, cola=2.8)
    return p


def j_hub():
    r = RITMOS["corto"]
    p = Pista(3.8)
    p.colchon([RE3, LA3, FAS4], 0.0, 3.0, 0.08)
    p.campana(LA4, r["numero"], 0.40, cola=1.6)
    p.campana(RE5, r["titulo"], 0.44)
    p.campana(LA5, r["titulo"] + 0.06, 0.44)
    p.campana(RE6, r["cinta"], 0.34, cola=1.2)
    p.escalera(r["flores"], r["paso_flor"], 0.14)
    return p


def j_hermana(h):
    r = RITMOS["corto"]
    f = NOTA[h]
    p = Pista(3.8)
    p.colchon([RE3, LA3], 0.0, 3.0, 0.07)
    p.campana(RE4, r["numero"], 0.36, cola=1.8)
    p.campana(f, r["hermanas"], 0.52, cola=1.8)          # su nota
    p.campana(f * 2, r["hermanas"] + 0.05, 0.20, cola=1.2)
    p.campana(f, r["titulo"], 0.40)
    p.campana(f * 1.5, r["titulo"] + 0.06, 0.40)         # su nota + la quinta
    p.campana(RE6, r["cinta"], 0.30, cola=1.2)
    i = HERMANAS.index(h)
    p.campana(BRILLO[i], r["flores"] + i * r["paso_flor"], 0.20, cola=0.9)
    return p


## Detalles del motivo de cada hermana (solo cálida): (segundo, nota, volumen).
## Siguen los gestos de hub_completado: destellos, barras, botes, estrella.
MOTIVO_HUBC = {
    "ichika":  [(0.45, RE6, 0.12), (0.53, FAS6, 0.12), (0.61, LA6, 0.12)],
    "nino":    [],
    "miku":    [(0.56, RE5, 0.14), (0.84, FAS5, 0.14), (1.12, LA5, 0.14)],
    "yotsuba": [(0.62, LA5, 0.18), (0.88, LA5, 0.13), (1.06, LA5, 0.09)],
    "itsuki":  [(0.75, SI6, 0.08), (0.85, LA6, 0.08), (0.95, FAS6, 0.08)],
}


def j_completado(h, rama):
    """Hub completado: la nota de la hermana al estamparse el sello y la
    nota aguda de su flor al teñirse. Tibia: corta y suave. Fría: un toc seco."""
    r = RITMOS_HUBC[rama]
    if rama == "fria":
        p = Pista(0.8)
        p.seco = True
        p.nivel = -12.0
        p.golpe(110.0, r["sello"])
        return p
    f = NOTA[h]
    i = HERMANAS.index(h)
    if rama == "tibia":
        p = Pista(1.9)
        p.nivel = -6.0
        p.campana(f, r["sello"], 0.40, cola=1.0)
        p.campana(BRILLO[i], r["flor"], 0.12, cola=0.6)
        return p
    p = Pista(3.2)
    p.colchon([RE3, LA3], 0.0, 2.6, 0.06)
    for t0, nota, amp in MOTIVO_HUBC[h]:
        p.campana(nota, t0, amp, cola=0.5)
    p.campana(RE4, r["sello"], 0.30, cola=2.0)
    p.campana(f, r["sello"], 0.50, cola=1.8)
    p.campana(f * 1.5, r["sello"] + 0.03, 0.36, cola=1.6)
    p.campana(BRILLO[i], r["flor"], 0.26, cola=1.2)
    return p


def trino(p, a, b, t0, t1, amp=0.07, pan0=0.2, pan1=0.8):
    """Dos notas alternadas muy cortas (el aleteo de Nino); el pan sigue a la mariposa."""
    n = max(2, int((t1 - t0) / 0.07))
    for k in range(n):
        f = a
        if k % 2 == 1:
            f = b
        p.campana(f, t0 + k * 0.07, amp, cola=0.25, pan=pan0 + (pan1 - pan0) * k / (n - 1))


def j_mj_entrada(h):
    """Entrada de minijuego: el gesto de la hermana y su nota con la quinta."""
    r = RITMOS_MJTR["entrada"][h]
    p = Pista(2.6)
    p.nivel = -6.0
    p.colchon([RE3, LA3], 0.0, 2.0, 0.05)
    if h == "yotsuba":
        for t0, amp in zip(r["pasos"], (0.14, 0.18, 0.22)):        # pisadas
            p.campana(LA5, t0, amp, cola=0.4, pan=0.25)
        p.campana(RE4, r["titulo"], 0.25, cola=1.8)
        p.campana(LA5, r["titulo"], 0.42)
        p.campana(RE6, r["titulo"] + 0.05, 0.34, cola=1.4)
    elif h == "ichika":
        p.campana(RE4, r["telon"], 0.40, cola=2.2)                 # el telón
        p.campana(RE5, r["luz"], 0.30)
        p.campana(LA5, r["luz"] + 0.06, 0.30)
        for t0, f in zip(r["chispas"], (RE6, FAS6, LA6)):
            p.campana(f, t0, 0.16, cola=0.6, pan=0.7)
    elif h == "nino":
        trino(p, MI5, FAS5, r["vuelo"], r["titulo"] + 0.6)          # la mariposa cruza
        p.campana(MI5, r["titulo"] + 0.6, 0.40)
        p.campana(SI5, r["titulo"] + 0.63, 0.32)
    elif h == "itsuki":
        for k, f in enumerate((SI6, LA6, FAS6)):                    # la estrella cae
            p.campana(f, r["caida"] + k * 0.15, 0.14, cola=0.5)
        p.campana(SI5, r["impacto"], 0.45)
        p.campana(FAS6, r["impacto"] + 0.02, 0.20)
        p.campana(RE6, r["regla"], 0.20, cola=1.0)                  # el subrayado
    elif h == "miku":
        for t0 in r["tiempos"][:3]:                                 # uno, dos, tres...
            p.campana(FAS5, t0, 0.32, cola=0.5)
        t4 = r["tiempos"][3]
        p.campana(RE4, t4, 0.25, cola=1.6)
        p.campana(FAS5, t4, 0.40)
        p.campana(DOS6, t4 + 0.02, 0.30)
    return p


def j_mj_ganado(h):
    """Salida de minijuego ganado: la figura de la entrada, resuelta hacia arriba."""
    r = RITMOS_MJTR["ganado"][h]
    p = Pista(2.2)
    p.nivel = -6.0
    if h == "yotsuba":
        p.campana(LA5, r["aterriza"], 0.30, cola=0.5)
        for k, f in enumerate((RE5, FAS5, LA5, RE6)):
            p.campana(f, r["aterriza"] + k * 0.06, 0.36, cola=1.4)
        for k, amp in enumerate((0.12, 0.10, 0.08)):                # se va corriendo
            p.campana(LA5, r["corre"] + 0.15 * (k + 1), amp, cola=0.3, pan=0.6 + 0.15 * k)
    elif h == "ichika":
        for t0, f in zip(r["chispas"], (RE6, FAS6, LA6)):
            p.campana(f, t0, 0.14, cola=0.6)
        p.campana(RE5, r["destello"], 0.36, cola=1.8)
        p.campana(LA5, r["destello"] + 0.04, 0.30, cola=1.6)
        p.campana(RE6, r["destello"] + 0.08, 0.26, cola=1.4)
        p.campana(RE4, r["cierre"], 0.25, cola=1.6)                 # se cierra el foco
    elif h == "nino":
        m0, m1 = r["mariposas"]
        trino(p, MI5, FAS5, m0, m0 + 0.28, 0.08, 0.3, 0.6)
        trino(p, LA5, SI5, m1, m1 + 0.28, 0.08, 0.4, 0.8)
        p.campana(MI5, m1 + 0.3, 0.38)
        p.campana(SI5, m1 + 0.33, 0.30)
        p.campana(RE6, m1 + 0.36, 0.24, cola=1.4)
    elif h == "itsuki":
        for k, f in enumerate((FAS6, LA6, SI6)):                    # la estrella sube
            p.campana(f, r["sube"] + k * 0.1, 0.14, cola=0.5)
        p.campana(SI5, r["brilla"], 0.42)
        p.campana(FAS6, r["brilla"] + 0.03, 0.26)
        p.campana(RE6, r["brilla"] + 0.06, 0.22, cola=1.4)
    elif h == "miku":
        p = Pista(r["corte"] + 0.25)                                # termina en seco
        p.nivel = -6.0
        p.seco = True
        for t0 in r["tiempos"]:
            p.campana(FAS5, t0, 0.32, cola=0.5)
        for f in (RE5, FAS5, LA5, DOS6):
            p.campana(f, r["corte"] - 0.06, 0.30, cola=0.2)
    return p


def j_mj_saltado(h):
    """Salida de «Que lo haga ella»: solo su nota, suave, cuando asiente."""
    t0 = RITMOS_MJTR["saltado"]["asiente"]
    p = Pista(1.6)
    p.nivel = -10.0
    p.campana(NOTA[h], t0, 0.40, cola=1.0)
    p.campana(NOTA[h] * 2, t0 + 0.02, 0.10, cola=0.6)
    return p


def j_mj_acierto():
    """Acierto de minijuego: Re6 → La6 (quinta hacia arriba) y un destello en Re7. Seco, 0,36 s."""
    p = Pista(0.36)
    p.seco = True
    p.nivel = -0.9
    p.fundido = 0.12
    p.campana(RE6, 0.00, 0.42, cola=0.35, pan=0.42)
    p.campana(LA6, 0.06, 0.50, cola=0.40, pan=0.58)
    p.campana(RE6 * 2, 0.07, 0.08, cola=0.20, pan=0.60)
    return p


def j_mj_fallo():
    """Fallo de minijuego: La5 → Fa#5 (tercera menor hacia abajo), ataque blando y
    sin parciales altos. Un «oh» con gracia, no un castigo. Seco, 0,38 s."""
    p = Pista(0.38)
    p.seco = True
    p.nivel = -0.9
    p.fundido = 0.15
    p.campana(LA5, 0.00, 0.45, cola=0.35, pan=0.45, ataque_s=0.012, brillo=0.35)
    p.campana(FAS5, 0.09, 0.40, cola=0.40, pan=0.55, ataque_s=0.015, brillo=0.30)
    return p


def guardar_mp3(pista, nombre, ffmpeg):
    """Efecto puntual de interfaz: .mp3 (GUIA_AUDIO §1), sin prefijo en el archivo."""
    carpeta = os.path.join(GAME, "audio", "sfx")
    wav = os.path.join(carpeta, nombre + ".wav")
    mp3 = os.path.join(carpeta, nombre + ".mp3")
    wavfile.write(wav, SR, (pista.render() * 32767).astype(np.int16))
    if ffmpeg is None:
        print("  (sin ffmpeg: queda en .wav)", wav)
        return
    subprocess.run([ffmpeg, "-v", "error", "-y", "-i", wav, "-c:a", "libmp3lame", "-b:a", "192k", mp3],
                   check=True)
    os.remove(wav)
    print("  ", os.path.relpath(mp3, GAME))


def guardar(pista, nombre, ffmpeg):
    carpeta = os.path.join(GAME, "audio", "sfx")
    wav = os.path.join(carpeta, nombre + ".wav")
    ogg = os.path.join(carpeta, nombre + ".ogg")
    wavfile.write(wav, SR, (pista.render() * 32767).astype(np.int16))
    if ffmpeg is None:
        print("  (sin ffmpeg: queda en .wav)", wav)
        return
    subprocess.run([ffmpeg, "-v", "error", "-y", "-i", wav, "-c:a", "libvorbis", "-q:a", "5", ogg],
                   check=True)
    os.remove(wav)
    print("  ", os.path.relpath(ogg, GAME))


# ------------------------------------------------------------------ cinta ---

def cinta():
    """Cinta blanca de 600x72 con el extremo derecho en cola de golondrina."""
    W, H, S = 600, 72, 4
    im = Image.new("RGBA", (W * S, H * S), (255, 255, 255, 0))
    d = ImageDraw.Draw(im)
    w, h, r, cola = W * S, H * S, 20 * S, 34 * S
    d.rounded_rectangle([0, 0, w - cola, h - 1], radius=r, fill=(255, 255, 255, 255))
    d.rectangle([r, 0, w - cola, h - 1], fill=(255, 255, 255, 255))
    d.polygon([(w - cola, 0), (w - 1, 0), (w - cola // 2 - 2 * S, h // 2), (w - 1, h - 1),
               (w - cola, h - 1)], fill=(255, 255, 255, 255))
    # dos pespuntes finos: al teñir quedan un punto mas oscuros que la cinta
    for y in (9 * S, h - 10 * S):
        d.line([(r, y), (w - cola - 6 * S, y)], fill=(255, 255, 255, 150), width=2 * S)
    im = im.resize((W, H), Image.LANCZOS)
    ruta = os.path.join(GAME, "ui", "cort_cinta.png")
    im.save(ruta)
    print("  ", os.path.relpath(ruta, GAME))


# ------------------------------------------------- cortinillas del álbum ---
# No son síntesis: se derivan de efectos que ya están en el juego (como el portazo
# salió de puerta_cierra). Los tiempos casan con 13b_cortinillas_album.rpy:
#   obturador.mp3: «clic» a 0,01 s y «clac» a 0,24 s (cuando el diafragma acaba de
#                  cerrar, OBT_CIERRE). Sale de camara.mp3 (Freesound, CC0).
#   pagina.mp3:    el golpe de la hoja al caer a ~0,59 s (la página acaba de girar,
#                  PAGINA_GIRO). Sale de hoja.mp3 (効果音ラボ, ページをめくる1).
#   visor.mp3:     solo el primer «clic» de camara.mp3 (0,13 s, sin el «clac»), para
#                  el visor que enfoca de «Hora de decidir» (U03, 07_ui.rpy): suena
#                  en DEC_RITMOS_ALBUM["clic"], cuando el visor acaba de cerrarse.
ALBUM_SFX = [
    # (origen, destino, inicio s, duración s, fundido de salida s, paso alto Hz)
    ("camara.mp3", "obturador", 0.09, 0.42, 0.12, 250),
    ("hoja.mp3", "pagina", 0.10, 0.77, 0.14, 120),
    ("camara.mp3", "visor", 0.09, 0.13, 0.04, 250),
]
ALBUM_PICO_DB = -1.0   # efectos cortos: se iguala el pico, no los LUFS (GUIA_AUDIO §5)


def derivar_album(ffmpeg):
    carpeta = os.path.join(GAME, "audio", "sfx")
    for origen, destino, inicio, dur, fundido, paso_alto in ALBUM_SFX:
        entrada = os.path.join(carpeta, origen)
        filtro = "highpass=f={},afade=t=out:st={:.3f}:d={:.3f}".format(paso_alto, dur - fundido, fundido)
        corte = ["-ss", str(inicio), "-t", str(dur), "-i", entrada]
        medida = subprocess.run([ffmpeg, "-hide_banner"] + corte + ["-af", filtro + ",volumedetect", "-f", "null", "-"],
                                capture_output=True, text=True, check=True).stderr
        pico = float(medida.split("max_volume:")[1].split("dB")[0])
        filtro = filtro + ",volume={:.2f}dB".format(ALBUM_PICO_DB - pico)
        salida = os.path.join(carpeta, destino + ".mp3")
        subprocess.run([ffmpeg, "-v", "error", "-y"] + corte + ["-af", filtro, "-c:a", "libmp3lame", "-b:a", "192k", salida],
                       check=True)
        print("  ", os.path.relpath(salida, GAME), "(pico {:+.1f} dB)".format(ALBUM_PICO_DB - pico))


# Tarjetas de U15 (13b_cortinillas_album.rpy, CORT2_RITMOS). A propósito, sin las
# campanitas del Cap. 1: cuerda pulsada (como un ukelele) en Do mayor, y papel. El papel
# es el de hoja.mp3; lo demás, síntesis. El final malo no suena.
# Si cambias un tiempo aquí, cámbialo en CORT2_RITMOS y vuelve a generar.
RITMOS_ALBUM = {
    "encuentro": dict(vuelo=0.34, washi=0.52),
    "cumple": dict(fotos=0.75, paso_foto=0.10, velas=1.45, paso=0.26, titulo=2.95, soplo=4.55),
    "fin": dict(tapa=1.10, golpe=1.65, titulo=2.30, cinta=3.10),
}
DO3, SOL3, DO4, MI4, SOL4 = 130.81, 196.00, 261.63, 329.63, 392.00
LA4_, DO5, RE5_, MI5_, SOL5, DO6 = 440.00, 523.25, 587.33, 659.25, 783.99, 1046.50


def banda(x, bajo, alto):
    return sosfilt(butter(2, [bajo, alto], "bandpass", fs=SR, output="sos"), x)


def cuerda(p, f, t0, amp=0.5, cola=1.0, pan=0.5):
    """Cuerda pulsada (Karplus-Strong): un soplo de ruido que da vueltas y se apaga."""
    n = int(cola * 1.6 * SR)
    # el filtro de dos muestras retrasa media: con f altas la parte entera desafina
    # poco, y se corrige remuestreando.
    vuelta = int(SR / f - 0.5)
    real = SR / (vuelta + 0.5)
    rng = np.random.default_rng(int(f))
    x = np.zeros(int(n * real / f) + SR // 100 + 2 if real > f else n + SR // 100)
    pulso = rng.uniform(-1, 1, vuelta)
    pulso = np.convolve(np.r_[pulso, pulso], np.ones(3) / 3, "same")[:vuelta]
    x[:vuelta] = pulso - pulso.mean()
    g = 0.5 * 10 ** (-3.0 / (f * cola))             # -60 dB en `cola` segundos
    a = np.zeros(vuelta + 2)
    a[0], a[vuelta], a[vuelta + 1] = 1.0, -g, -g
    onda = lfilter([1.0], a, x)
    pos = np.arange(0, len(onda) - 1, f / real)
    onda = np.interp(pos, np.arange(len(onda)), onda)
    onda = onda / (np.abs(onda).max() + 1e-9)
    # la caja del instrumento: un poco de cuerpo grave
    onda = onda + 0.5 * banda(onda, 180, 700)
    onda *= np.minimum(1.0, (len(onda) - np.arange(len(onda))) / (0.05 * SR))
    p._suma(t0, onda * amp, pan)


def rasgueo(p, notas, t0, amp=0.3, cola=1.6, paso=0.028):
    for i, f in enumerate(notas):
        cuerda(p, f, t0 + i * paso, amp, cola, 0.35 + 0.3 * i / max(1, len(notas) - 1))


def aire(p, t0, dur, bajo, alto, amp, pico=0.4, pan=0.5, semilla=3):
    """Soplo de aire: ruido en una banda que sube hasta `pico` (0-1) y se va."""
    n = int(dur * SR)
    t = np.arange(n) / float(n)
    onda = banda(np.random.default_rng(semilla).standard_normal(n), bajo, alto)
    env = np.where(t < pico, t / pico, (1 - t) / (1 - pico)) ** 1.6
    p._suma(t0, onda / np.abs(onda).max() * env * amp, pan)


def toque(p, t0, f=190.0, amp=0.4, chasquido=2200, pan=0.5, semilla=4):
    """La yema del dedo sobre papel: golpe corto y mate con un poco de roce."""
    t = np.arange(int(0.12 * SR)) / SR
    ruido = banda(np.random.default_rng(semilla).standard_normal(len(t)), 500, chasquido)
    onda = 0.8 * np.sin(2 * np.pi * f * t) * np.exp(-t / 0.018)
    onda += 0.9 * ruido / np.abs(ruido).max() * np.exp(-t / 0.012)
    p._suma(t0, onda * amp, pan)


def recorte(p, origen, desde, dur, t0, amp, ffmpeg, bajo=150, pan=0.5):
    """Un trozo de un efecto que ya está en el juego, con entrada y salida suaves."""
    ruta = os.path.join(GAME, "audio", "sfx", origen)
    crudo = subprocess.run([ffmpeg, "-v", "error", "-ss", str(desde), "-t", str(dur), "-i", ruta,
                            "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = banda(np.frombuffer(crudo, dtype=np.float32).astype(float), bajo, 12000)
    n = np.arange(len(x))
    x = x * np.minimum(1.0, n / (0.02 * SR)) * np.minimum(1.0, (len(x) - n) / (0.08 * SR))
    p._suma(t0, x / (np.abs(x).max() + 1e-9) * amp, pan)


def j_album_encuentro(ffmpeg):
    """La foto se despega, vuela, se posa y la washi la sujeta. Dos notas: «ahí vamos»."""
    r = RITMOS_ALBUM["encuentro"]
    p = Pista(1.45)
    p.seco = True
    p.nivel = -3.0
    p.apretar = 2.2
    p.fundido = 0.25
    toque(p, 0.0, 620.0, 0.22, 5000, 0.4)                       # salta la chincheta
    recorte(p, "hoja.mp3", 0.12, 0.34, 0.02, 0.30, ffmpeg)      # el papel en el aire
    toque(p, r["vuelo"], 170.0, 0.50, 1800, 0.42)               # se posa
    cuerda(p, SOL4, r["vuelo"], 0.42, 0.9, 0.45)
    aire(p, r["washi"] - 0.09, 0.10, 2500, 7000, 0.16, 0.8)     # la cinta
    toque(p, r["washi"], 240.0, 0.30, 3500, 0.55)
    cuerda(p, DO5, r["washi"], 0.46, 1.0, 0.55)
    cuerda(p, MI5_, r["washi"] + 0.03, 0.30, 0.9, 0.6)
    return p


def j_album_cumple(ffmpeg):
    """Caen las cinco fotos, se encienden las cinco velas (una nota cada una), el acorde
    del título y, al final, el soplo que las apaga."""
    r = RITMOS_ALBUM["cumple"]
    p = Pista(6.4)
    p.nivel = -3.0
    p.apretar = 2.0
    for i in range(5):
        toque(p, r["fotos"] + 0.2 + i * r["paso_foto"], 180.0 + 12 * i, 0.20, 1800, 0.25 + 0.125 * i, 20 + i)
    for i, f in enumerate([DO5, RE5_, MI5_, SOL5, DO6]):
        t0 = r["velas"] + i * r["paso"]
        aire(p, t0 - 0.05, 0.22, 1800, 6000, 0.09, 0.25, 0.2 + 0.15 * i, 30 + i)   # prende
        cuerda(p, f, t0, 0.42, 1.3, 0.2 + 0.15 * i)
        cuerda(p, f / 2, t0, 0.16, 1.3, 0.2 + 0.15 * i)
    rasgueo(p, [DO4, MI4, SOL4, DO5, MI5_], r["titulo"], 0.34, 2.2)
    rasgueo(p, [SOL4, DO5, MI5_], r["titulo"] + 0.45, 0.20, 1.8)
    aire(p, r["soplo"] - 0.30, 0.95, 350, 2600, 0.42, 0.35, 0.5, 41)               # fuuu
    cuerda(p, SOL5, r["soplo"] + 0.55, 0.20, 1.4, 0.45)
    cuerda(p, DO6, r["soplo"] + 0.67, 0.18, 1.4, 0.55)
    return p


def j_album_fin(ffmpeg):
    """La tapa cae (aire y papel), el golpe del álbum al cerrarse, tres notas que bajan
    y la cinta que lo sella."""
    r = RITMOS_ALBUM["fin"]
    p = Pista(6.2)
    p.nivel = -3.0
    p.apretar = 2.6
    aire(p, r["tapa"], r["golpe"] - r["tapa"] + 0.05, 200, 1600, 0.22, 0.85, 0.4, 51)
    recorte(p, "hoja.mp3", 0.12, 0.55, r["tapa"], 0.20, ffmpeg)
    t = np.arange(int(0.5 * SR)) / SR                            # el golpe: grave y mate
    grave = np.sin(2 * np.pi * (62 * t + 1.6 * (1 - np.exp(-t / 0.03)))) * np.exp(-t / 0.085)
    p._suma(r["golpe"], grave * 0.75, 0.5)
    toque(p, r["golpe"], 130.0, 0.55, 1400, 0.5, 52)
    aire(p, r["golpe"], 0.30, 250, 1500, 0.20, 0.05, 0.5, 53)    # el aire que sale
    for i, f in enumerate([SOL4, MI4, DO4]):
        cuerda(p, f, r["titulo"] + i * 0.24, 0.36, 1.8, 0.6 - 0.1 * i)
    aire(p, r["cinta"] - 0.16, 0.17, 2500, 7000, 0.13, 0.85)
    toque(p, r["cinta"], 220.0, 0.28, 3000, 0.5, 54)
    rasgueo(p, [DO3, SOL3, DO4, MI4, SOL4], r["cinta"] + 0.12, 0.28, 2.6, 0.05)
    return p


if __name__ == "__main__":
    ffmpeg = shutil.which("ffmpeg")
    ## «python generar_cortinillas.py album»: solo lo del Cap. 2, las cortinillas y las
    ## tarjetas de U15 (no reescribe nada del Cap. 1).
    if "album" in sys.argv[1:]:
        if ffmpeg is None:
            sys.exit("ffmpeg no esta en el PATH.")
        print("Album:")
        derivar_album(ffmpeg)
        guardar(j_album_encuentro(ffmpeg), "cort_album_encuentro", ffmpeg)
        guardar(j_album_cumple(ffmpeg), "cort_album_cumple", ffmpeg)
        guardar(j_album_fin(ffmpeg), "cort_album_fin", ffmpeg)
        sys.exit(0)
    ## «python generar_cortinillas.py mj»: solo los dos efectos de minijuego
    ## (así no se reescriben los .ogg de las cortinillas).
    if "mj" in sys.argv[1:]:
        print("Minijuegos:")
        guardar_mp3(j_mj_acierto(), "acierto", ffmpeg)
        guardar_mp3(j_mj_fallo(), "fallo", ffmpeg)
        sys.exit(0)
    print("Cinta:")
    cinta()
    print("Sonidos:")
    guardar(j_capitulo(), "cort_capitulo", ffmpeg)
    guardar(j_capitulo(examen=True), "cort_examen", ffmpeg)
    guardar(j_fin(), "cort_fin", ffmpeg)
    guardar(j_hub(), "cort_hub", ffmpeg)
    for h in HERMANAS:
        guardar(j_hermana(h), "cort_hermana_" + h, ffmpeg)
    for h in HERMANAS:
        guardar(j_completado(h, "calida"), "cort_completado_" + h, ffmpeg)
        guardar(j_completado(h, "tibia"), "cort_completado_" + h + "_tibia", ffmpeg)
    guardar(j_completado("ichika", "fria"), "cort_completado_fria", ffmpeg)
    for h in HERMANAS:
        guardar(j_mj_entrada(h), "cort_mj_" + h + "_entrada", ffmpeg)
        guardar(j_mj_ganado(h), "cort_mj_" + h + "_ganado", ffmpeg)
        guardar(j_mj_saltado(h), "cort_mj_" + h + "_saltado", ffmpeg)
    if ffmpeg is None:
        sys.exit("ffmpeg no esta en el PATH: convierte los .wav a .ogg a mano.")

################################################################################
##  prueba_sfx.rpy — Banco de escucha de los SFX del Cap. 2 (solo desarrollo)
##
##  Consola (Shift+O), en una partida de prueba: jump prueba_sfx
##  Lee los `play sound/audio/ambiente` de los 03_cap2_*.rpy al abrirse: si cambia un
##  volumen o entra un efecto nuevo, sale solo. No va en las builds (options.rpy).
################################################################################

init python:

    import re as psfx_re

    PSFX_NUEVOS = ["silbato", "llavero", "globo", "crujido", "soplido", "aplausos", "interruptor", "lata", "monedas", "cinta", "rotulador", "lapiz_raya", "clac", "refrigerador", "montana_rusa"]

    def psfx_ramas(lineas, j):
        ## Ramas que pasan por el bloque de la línea j, según su cabecera. Un «else» son
        ## las que no nombró el resto de la cadena. None: la cabecera no va de ramas.
        s = len(lineas[j]) - len(lineas[j].lstrip())
        k = j - 1
        while k >= 0 and (not lineas[k].strip() or len(lineas[k]) - len(lineas[k].lstrip()) >= s):
            k -= 1
        t = lineas[k].strip()
        m = psfx_re.search(r'_rama_cap2 == "(\w+)"', t)
        if m:
            return {m.group(1)}
        if t != "else:":
            return None
        s = len(lineas[k]) - len(lineas[k].lstrip())
        r = {"calida", "tibia", "fria"}
        for x in reversed(lineas[:k]):
            if not x.strip() or len(x) - len(x.lstrip()) > s:
                continue
            m = psfx_re.search(r'_rama_cap2 == "(\w+)"', x)
            if m:
                r.discard(m.group(1))
            if not x.strip().startswith("elif "):
                break
        if len(r) == 3:
            return None
        return r

    def psfx_musica(lineas, i):
        ## La última orden de música por encima, saltando las ramas hermanas (los otros
        ## if/elif/else u opciones de menú del bloque en el que está el efecto).
        sangria = len(lineas[i]) - len(lineas[i].lstrip())
        hermana = None
        ramas = psfx_ramas(lineas, i)
        for j in range(i - 1, -1, -1):
            t = lineas[j].strip()
            if not t or t.startswith("#"):
                continue
            s = len(lineas[j]) - len(lineas[j].lstrip())
            if hermana is not None:
                if s > hermana or (s == hermana and not t.startswith("if ")):
                    continue
                hermana = None
                sangria = min(sangria, s)
                continue
            if t.startswith("label "):
                sangria = 4
                continue
            if s < sangria:
                sangria = s
                ramas = ramas or psfx_ramas(lineas, j)
                if t.startswith(("elif ", "else:", '"')) and t.endswith(":"):
                    hermana = s
                    continue
            if ramas and s > sangria and t.startswith(("play music", "stop music")) and not ramas & (psfx_ramas(lineas, j) or ramas):
                continue
            if t.startswith("stop music"):
                return None
            m = psfx_re.match(r"play music (?:audio\.)?(\w+)(?:.*? volume ([\d.]+))?", t)
            if m:
                return (m.group(1), float(m.group(2) or 1.0))
        return None

    def psfx_leer():
        ## {efecto: [un dict por cada sitio donde suena]}
        d = {}
        for f in sorted(renpy.list_files()):
            if not psfx_re.match(r"03_cap2_\w+\.rpy$", f):
                continue
            with renpy.open_file(f, encoding="utf-8") as a:
                lineas = a.read().splitlines()
            for i, l in enumerate(lineas):
                m = psfx_re.match(r"\s*play (sound|audio|ambiente) (?:audio\.)?(\w+)(?:.*? volume ([\d.]+))?", l)
                if not m:
                    continue
                frase = ""
                for x in lineas[i + 1:i + 40]:
                    q = psfx_re.match(r'\s*\w+ "(.+)"', x)
                    if q:
                        frase = psfx_re.sub(r"\{[^}]*\}", "", q.group(1))
                        break
                nombre = psfx_re.sub(r"^(sfx|amb)_", "", m.group(2))
                d.setdefault(nombre, []).append(dict(cue=m.group(2), canal=m.group(1), vol=float(m.group(3) or 1.0), musica=psfx_musica(lineas, i), frase=frase, sitio="%s %d" % (f[8:-4], i + 1)))
        return d

    def psfx_orden(d):
        return [n for n in PSFX_NUEVOS if n in d] + sorted(n for n in d if n not in PSFX_NUEVOS)

    def psfx_parar():
        for c in ("music", "ambiente", "sound", "audio"):
            renpy.music.stop(channel=c, fadeout=0.3)

    def psfx_tocar(e, vol, con_musica):
        archivo = getattr(store.audio, e["cue"])
        espera = False
        renpy.music.stop(channel="ambiente", fadeout=0.2)
        if con_musica and e["musica"]:
            pista = getattr(store.audio, e["musica"][0])
            ## Si la pista acaba de entrar, el efecto espera a que se asiente.
            espera = renpy.music.get_playing("music") != pista
            renpy.music.play(pista, channel="music", if_changed=True, fadein=0.5, relative_volume=e["musica"][1])
        else:
            renpy.music.stop(channel="music", fadeout=0.2)
        if e["canal"] == "ambiente":
            renpy.music.play(archivo, channel="ambiente", loop=True, relative_volume=vol)
        elif espera:
            renpy.music.play(["<silence 2.0>", archivo], channel="sound", loop=False, relative_volume=vol)
        else:
            renpy.music.play(archivo, channel="sound", loop=False, relative_volume=vol)

    def psfx_cambios(d, vols):
        r = []
        for n in psfx_orden(d):
            for e in d[n]:
                v = vols.get(e["sitio"], e["vol"])
                if abs(v - e["vol"]) > 0.01:
                    r.append("%s (%s) %.1f" % (n, e["sitio"], v))
        return "   ·   ".join(r)


style psfx_button is default:
    background Solid("#3a2f3d")
    hover_background Solid("#6b4a62")
    selected_background Solid("#b0557f")
    padding (16, 8)

style psfx_button_text is default:
    size 24
    color "#fff"

style psfx_text is default:
    size 24
    color "#fff"


screen prueba_sfx(d):

    modal True
    zorder 300

    default elegido = psfx_orden(d)[0]
    default vols = {}

    style_prefix "psfx"

    add Solid("#1d171f")

    text "Efectos del Cap. 2" size 36 pos (40, 24)
    hbox:
        pos (1500, 24)
        spacing 16
        textbutton "Parar todo" action Function(psfx_parar)
        textbutton "Salir" action Return()

    viewport:
        pos (40, 100)
        xysize (380, 860)
        mousewheel True
        draggable True
        scrollbars "vertical"
        vbox:
            spacing 6
            for n in psfx_orden(d):
                textbutton "%s · %d" % (n, len(d[n])) xsize 350 action SetScreenVariable("elegido", n) selected elegido == n:
                    if n in PSFX_NUEVOS:
                        text_color "#ffc4dd"

    viewport id "sitios":
        pos (450, 100)
        xysize (1430, 860)
        mousewheel True
        draggable True
        scrollbars "vertical"
        vbox:
            spacing 14
            for e in d[elegido]:
                $ v = vols.get(e["sitio"], e["vol"])
                frame:
                    background Solid("#2a222d")
                    padding (20, 14)
                    xsize 1395
                    vbox:
                        spacing 10
                        text e["frase"] size 26 substitute False
                        hbox:
                            spacing 12
                            textbutton "Solo" action Function(psfx_tocar, e, v, False)
                            textbutton "Con su música" action Function(psfx_tocar, e, v, True)
                            textbutton "−" action SetDict(vols, e["sitio"], max(0.1, round(v - 0.1, 1)))
                            text "%.1f" % v yalign 0.5
                            textbutton "+" action SetDict(vols, e["sitio"], round(v + 0.1, 1))
                            if e["musica"]:
                                text "%s   ·   música: %s a %.2f" % (e["sitio"], e["musica"][0], e["musica"][1]) size 20 color "#c9b6c4" yalign 0.5
                            else:
                                text "%s   ·   sin música" % e["sitio"] size 20 color "#c9b6c4" yalign 0.5

    text ("Cambios para pasarme:   " + (psfx_cambios(d, vols) or "ninguno")) size 20 pos (40, 985) xmaximum 1840 substitute False


label prueba_sfx:

    $ psfx_parar()

    call screen prueba_sfx(psfx_leer())

    $ psfx_parar()

    return

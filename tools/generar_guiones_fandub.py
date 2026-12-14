"""Guiones de grabación del fandub (Prólogo + Cap. 1).

Genera dist_fandub/guiones_cap1/ (xlsx y PDF por personaje) y
docs/FANDUB/mapa_voces_cap1.csv (audio → identificador de Ren'Py).

    pip install openpyxl reportlab
    python tools/generar_guiones_fandub.py

El SDK se toma de RENPY_SDK (por defecto, ~/Desktop/renpy-8.5.3-sdk).
"""
import os, re, csv, collections, pathlib, shutil, subprocess, tempfile
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from reportlab.lib.pagesizes import A4, landscape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors

REPO = pathlib.Path(__file__).resolve().parent.parent
PROYECTO = REPO / 'The Fifth Choice'
GAME = PROYECTO / 'game'
OUT = REPO / 'dist_fandub' / 'guiones_cap1'
OUT.mkdir(parents=True, exist_ok=True)
SDK = pathlib.Path(os.environ.get('RENPY_SDK', pathlib.Path.home() / 'Desktop' / 'renpy-8.5.3-sdk'))
CONGELADO = '6c6d777'  # commit del texto que se graba
HERMANAS = ['ichika', 'nino', 'miku', 'yotsuba', 'itsuki']
SPRITES = HERMANAS + ['raiha', 'isanari']
PERSONAJES = HERMANAS + ['raiha', 'isanari', 'maruo', 'profesor']
FILES = ['01_prologo', '02_cap1_apertura', '02_cap1_conexiones'] + ['02_cap1_' + h.title() for h in HERMANAS] + \
        ['02_cap1_beat_Itsuki', '02_cap1_beat_Nino', '02_cap1_beat_casa', '02_cap1_evento6', '02_cap1_final_malo']
assert not subprocess.run(['git', '-C', str(REPO), 'diff', '--quiet', CONGELADO, '--'] +
                          [f'The Fifth Choice/game/{f}.rpy' for f in FILES]).returncode, \
    f'El texto del Cap. 1 ya no coincide con {CONGELADO}: cambiarían identificadores de audios grabados'

def persona(c):
    if c == 'profe': return 'profesor'
    if c == 'itsuki_inicio': return 'itsuki'
    return c[:-4] if c.endswith('_int') else c

def limpio(t):
    return re.sub(r'\{[^}]*\}', '', t).replace('\\n', ' ').replace('[mc]', '[nombre]').replace('[nombre_h!t]', '(hermana visitada)').strip()

def quien(c):
    return {'mc': 'MC', 'mc_pensamiento': 'MC (piensa)', 'narrador': 'Narrador', 'itsuki_inicio': 'Itsuki',
            'quintillizas': 'Las cinco', 'voz': '???', 'profe': 'Profesor'}.get(c, persona(c).title() + (' (interior)' if c.endswith('_int') else ''))

# ── identificadores del SDK ─────────────────────────────────────────────────
def volcado():
    """Comando `dialogue` del SDK sobre una copia, para no escribir nada en el proyecto."""
    with tempfile.TemporaryDirectory() as tmp:
        copia = pathlib.Path(tmp) / 'proj'
        shutil.copytree(PROYECTO, copia, ignore=shutil.ignore_patterns('saves', 'cache', 'images', 'audio', '*.rpyc'))
        py = SDK / 'lib' / 'py3-windows-x86_64' / 'python.exe'
        subprocess.run([str(py), str(SDK / 'renpy.py'), str(copia), 'dialogue', 'None'], check=True)
        with open(copia / 'dialogue.tab', encoding='utf-8') as fh:
            return list(csv.DictReader(fh, delimiter='\t', quoting=csv.QUOTE_NONE))

filas = {}
for x in volcado():
    f = pathlib.Path(x['Filename']).stem
    if f in FILES:
        filas[(f, int(x['Line Number']))] = x
# ── contexto por línea: sprite, línea anterior, label, condiciones ──────────
def contexto(nombre):
    src = (GAME / (nombre + '.rpy')).read_text(encoding='utf-8-sig').splitlines()
    st = {'spr': {}, 'bg': '', 'prev': ''}
    copia = lambda s: {'spr': dict(s['spr']), 'bg': s['bg'], 'prev': s['prev']}
    saltos, si, menus, conds, label, info = {}, {}, {}, [], '', {}
    for n, raw in enumerate(src, 1):
        l = raw.strip()
        if not l or l.startswith('#'): continue
        ind = len(raw) - len(raw.lstrip())
        conds = [c for c in conds if c[0] < ind]
        if m := re.match(r'label (\w+)', l):
            label, conds = m[1], []
            if label in saltos: st = copia(saltos[label])
            elif re.match(r'(reaccion|queja|beat|final_malo|hub)_', label): st = {'spr': {}, 'bg': '', 'prev': ''}
        elif m := re.match(r'jump (\w+)', l): saltos.setdefault(m[1], copia(st))
        elif m := re.match(r'if (.+):$', l): si[ind] = (copia(st), m[1]); conds.append((ind, 'si ' + m[1]))
        elif m := re.match(r'(elif (.+)|else):$', l):
            st = copia(si[ind][0]); conds.append((ind, 'si ' + m[2] if m[2] else 'si no (' + si[ind][1] + ')'))
        elif l.startswith('menu'): menus[ind + 4] = copia(st)
        elif (m := re.match(r'"(.*)"(?: if .+)?:$', l)) and ind in menus:
            st = copia(menus[ind]); st['prev'] = f'[El jugador elige] {limpio(m[1])}'; conds.append((ind, f'opción «{limpio(m[1])[:60]}»'))
        elif m := re.match(r'scene (\w+)', l): st['spr'] = {}; st['bg'] = m[1]
        elif m := re.match(r'show (\w+)(?: (\w+))?', l):
            h, e = m[1], m[2]
            if h in SPRITES:
                if e in (None, 'at', 'with'): e = st['spr'].get(h, 'neutral')
                st['spr'][h] = e
        elif m := re.match(r'hide (\w+)', l): st['spr'].pop(m[1], None)
        elif m := re.match(r'call e6_foco\("(\w*)", "(\w*)"\)', l):
            if m[1]: st['spr'][m[1]] = m[2] or st['spr'].get(m[1], 'neutral')
        elif m := re.match(r'call e6_entrar\("?(\w+)', l):
            if m[1] in HERMANAS: st['spr'][m[1]] = 'neutral'
        elif l.startswith('call e6_formacion_neutral'): st['spr'].update({h: 'neutral' for h in HERMANAS})
        elif (nombre, n) in filas:
            info[n] = (copia(st), label, [c[1] for c in conds])
            x = filas[(nombre, n)]; st['prev'] = f'{quien(x["Character"])}: {limpio(x["Dialogue"])}'
    return src, info

CTX = {f: contexto(f) for f in FILES}

def escena(f, label, conds):
    rama = ''
    if m := re.search(r'_m4([abc])$', label): rama = {'a': 'cálida', 'b': 'tibia', 'c': 'fría'}[m[1]]
    elif m := re.search(r'_(calida|tibia|fria|no_visitada)\b', label):
        rama = {'calida': 'cálida', 'tibia': 'tibia', 'fria': 'fría', 'no_visitada': 'no visitada'}[m[1]]
    partes = [f, label] + ([f'rama {rama}'] if rama else []) + conds
    return ' · '.join(partes)

def expresion(st, c):
    h = persona(c)
    if h in st['spr']: return st['spr'][h]
    b = st['bg']
    return (f'sin sprite · CG {b[3:]}' if b.startswith('cg_') else f'sin sprite · fondo {b[3:]}' if b.startswith('bg_') else 'sin sprite')

# control: cada línea de voz del código está en el volcado del SDK
VOCES = set(HERMANAS + [h + '_int' for h in HERMANAS] + ['itsuki_inicio', 'raiha', 'isanari', 'maruo', 'profe',
                                                      'voz', 'quintillizas'])
for f, (src, info) in CTX.items():
    for n in info:
        c = src[n - 1].split()[0]
        if c in VOCES: assert filas[(f, n)]['Character'] == c, (f, n)
assert all(n in CTX[f][1] for (f, n), x in filas.items() if x['Character'] in VOCES)

# ── orden de historia ───────────────────────────────────────────────────────
def linea(f, patron):
    return next(n for n, l in enumerate(CTX[f][0], 1) if re.match(patron, l.strip()))
C, M = '02_cap1_conexiones', '02_cap1_final_malo'
L = lambda p: linea(C, p)
todo = lambda t, f: (t, f, 1, 10**6)
reac, q1, ic1 = L('label reaccion_hermana'), L('label queja_ichika'), L('label cap1_interconexion_1')
c_reac = L('call reaccion_hermana_visitada'); c_it = L('call beat_Itsuki'); c_ni = L('call beat_Nino')
c_q = L('call queja_ichika'); c_casa = L('call beat_casa'); hub3 = linea(M, 'label final_malo_hub3')
E6 = '02_cap1_evento6'
e6_mitad = linea(E6, 'label e6_despues')
TANDAS = ['Prólogo', 'Apertura del Cap. 1', 'Interconexión 1', 'Eventos con las hermanas', 'Interconexiones 2 y 3',
          'Interconexión 4 y escena de Nino', 'Final malo (en la cocina)', 'Interconexiones 5 y 6', 'Noche en casa',
          'Final malo (tras los exámenes)', 'Evento 6: exámenes', 'Evento 6: resultados y final']
ORDEN = [todo(1, '01_prologo'), todo(2, '02_cap1_apertura'), (3, C, ic1, L('label cap1_interconexion_2'))] + \
    [todo(4, '02_cap1_' + h.title()) for h in HERMANAS] + \
    [(5, C, L('label cap1_interconexion_2'), c_reac), (5, C, reac, q1), (5, C, c_reac, c_it),
     todo(5, '02_cap1_beat_Itsuki'), (5, C, c_it, L('label cap1_interconexion_4')),
     (6, C, L('label cap1_interconexion_4'), c_ni), todo(6, '02_cap1_beat_Nino'), (7, M, 1, hub3),
     (8, C, c_ni, c_q), (8, C, q1, ic1), (8, C, c_q, c_casa), todo(9, '02_cap1_beat_casa'), (9, C, c_casa, 10**6),
     (10, M, hub3, 10**6), (11, E6, 1, e6_mitad), (12, E6, e6_mitad, 10**6)]
claves = [(t, *k) for t, f, a, b in ORDEN for k in sorted(filas) if k[0] == f and a <= k[1] < b]
assert len(claves) == len({c[1:] for c in claves}) == len(filas), (len(claves), len(filas))

# ── guiones ─────────────────────────────────────────────────────────────────
llamada = (L('narrador "Pasadas las 11'), L('narrador "Colgó antes de que pudiera'))
guion = {p: [] for p in PERSONAJES}
mapa, vistos, vistos_texto, cambiadas, mudas = [], {}, set(), [], []
coros = 0
for tanda, f, n in claves:
    x = filas[(f, n)]; c = x['Character']
    if c not in VOCES: continue
    st, label, conds = CTX[f][1][n]
    t = x['Dialogue']
    ruta = f'The Fifth Choice/game/{f}.rpy'
    if not re.search(r'\w', limpio(t)):
        mapa.append(['sin voz', x['Identifier'], ruta, n, c, '', '']); mudas.append(limpio(t)); continue
    coro = c == 'quintillizas'
    mezcla = ''
    if coro:
        coros += 1
        mezcla = f'coro_{coros:04d}.wav'
    variables = [v for v in re.findall(r'\[([^\]]+)\]', t) if v != 'mc']
    variantes = [('', t)]
    if variables:
        assert variables == ['nombre_h!t'], (f, n, variables)
        posibles = list(HERMANAS)
        for cd in conds:
            if cd.startswith('si no') : continue
            for h in re.findall(r'destino != "(\w+)"', cd): posibles.remove(h) if h in posibles else None
            for h in re.findall(r'destino == "(\w+)"', cd): posibles = [h]
        variantes = [(h, t.replace('[nombre_h!t]', h.title())) for h in posibles]
    for p, var, texto in [(p, v, tx) for p in (HERMANAS if coro else ['ichika' if c == 'voz' else persona(c)]) for v, tx in variantes]:
        num = len(guion[p]) + 1
        archivo = f'{p}_{num:04d}.wav'
        marcas = []
        if c == 'voz': marcas.append('FUERA DE CUADRO (detrás de la puerta)')
        if coro: marcas.append('CORO')
        if '[mc]' in t: marcas.append('SALTAR NOMBRE')
        if var: marcas.append(f'VARIABLE (visitada: {var.title()})')
        if c.endswith('_int'): marcas.append('VOZ INTERIOR')
        if f == C and llamada[0] < n < llamada[1] and c == 'maruo': marcas.append('LLAMADA')
        expr = expresion(st, p)
        igual = (p, c.endswith('_int'), coro, limpio(texto))
        clave = igual + (expr,)  # mismo texto con otra expresión = otra toma
        rep = clave in vistos
        if rep:
            orig_num, archivo = vistos[clave]
            marcas.append(f'REPETIDA: igual que nº {orig_num}')
        else:
            vistos[clave] = (num, archivo)
            if igual in vistos_texto: cambiadas.append((p, num, limpio(texto), expr))
        vistos_texto.add(igual)
        guion[p].append(dict(num=num, archivo=archivo, escena=escena(f, label, conds), prev=st['prev'] or '—',
                             expr=expr, tanda=tanda, texto=limpio(texto), marca=' · '.join(marcas), rep=rep, c=c))
        mapa.append([archivo, x['Identifier'], ruta, n, c, var, mezcla])

# ── notas de §5 ─────────────────────────────────────────────────────────────
md = (REPO / 'docs/FANDUB/REPARTO_CAP1.md').read_text(encoding='utf-8')
s5 = md.split('## 5. Notas para la grabación')[1].split('### 5.1')[0]
plano = lambda t: t.replace('**', '').replace('`', '')
todos = plano(' '.join(s5.split('**Para todos:**')[1].split('| Quién')[0].split()))
ACTOR = dict(ichika='Valchica', nino='Hikari', miku='Maruu', yotsuba='Dudevant', itsuki='Nyomi', raiha='Kikkun',
             isanari='uutavy (Yuto)', maruo='ThunderFD', profesor='ThunderFD')
def nota(a):
    fila = next(l for l in s5.splitlines() if l.startswith(f'| **{a.split()[0]}**'))
    return plano(fila.split('|')[2].strip())

for fn, ff in (('Ar', 'arial'), ('ArB', 'arialbd')):
    pdfmetrics.registerFont(TTFont(fn, rf'C:\Windows\Fonts\{ff}.ttf'))
faltan = {ch for g in guion.values() for r in g for ch in r['texto'] + r['prev'] + r['escena']
          if ord(ch) not in pdfmetrics.getFont('Ar').face.charToGlyph}
assert not faltan, faltan

COLS = ['Nº', 'Tanda', 'Archivo', 'Escena', 'Línea anterior', 'Expresión', 'Texto', 'Marca', 'Grabada']
resumen = []
for p in PERSONAJES:
    g = guion[p]; grabar = sum(not r['rep'] for r in g)
    cab = [f'Fandub The Fifth Choice · Prólogo + Cap. 1 · {p.title()}',
           f'Voz: {ACTOR[p]}    ·    Líneas a grabar: {grabar} (de {len(g)} filas)    ·    Texto congelado en el commit {CONGELADO}',
           'Graben y entreguen por tandas, en orden.',
           'Tandas: ' + ' · '.join(f'{t} = {TANDAS[t - 1]}' for t in sorted({r['tanda'] for r in g})),
           f"Para todos: {todos.replace('ichika_0001', p + '_0001')}", f'Para ti: {nota(ACTOR[p])}',
           'Marcas: SALTAR NOMBRE = di la línea sin el nombre. VARIABLE = un archivo por variante. VOZ INTERIOR, LLAMADA y '
           'FUERA DE CUADRO = grábalas secas, el efecto lo ponemos nosotros. CORO = la dicen las cinco: grábala sola, la '
           'mezcla la hacemos nosotros. REPETIDA = no se graba.']
    filas_t = [[r['num'], r['tanda'], r['archivo'], r['escena'], r['prev'], r['expr'], r['texto'], r['marca'], ''] for r in g]

    wb = Workbook(); ws = wb.active; ws.title = p.title()
    for i, t in enumerate(cab, 1):
        ws.append([t]); ws.merge_cells(start_row=i, start_column=1, end_row=i, end_column=len(COLS))
        a = ws.cell(i, 1); a.alignment = Alignment(wrap_text=True, vertical='top'); a.font = Font(bold=i == 1, size=14 if i == 1 else 11)
        ws.row_dimensions[i].height = 22 if i == 1 else 16 * (1 + len(t) // 190)
    h = len(cab) + 1
    ws.append(COLS)
    borde = Border(bottom=Side(style='thin', color='BBBBBB'))
    for c in ws[h]: c.font = Font(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor='2F2A44')
    for r, fila in zip(g, filas_t):
        ws.append(fila)
        for c in ws[ws.max_row]:
            c.alignment = Alignment(wrap_text=True, vertical='top'); c.border = borde; c.data_type = 's' if isinstance(c.value, str) else c.data_type
            if r['rep']: c.font = Font(color='888888')
    for col, w in zip('ABCDEFGHI', (6, 7, 19, 30, 40, 15, 55, 20, 10)): ws.column_dimensions[col].width = w
    ws.freeze_panes = f'A{h + 1}'; ws.auto_filter.ref = f'A{h}:I{ws.max_row}'
    ws.print_title_rows = f'{h}:{h}'; ws.page_setup.orientation = 'landscape'; ws.page_setup.paperSize = 9
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    wb.save(OUT / f'guion_{p}.xlsx')

    esc = lambda t: str(t).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    st_ = ParagraphStyle('c', fontName='Ar', fontSize=7.5, leading=9)
    stg = ParagraphStyle('g', parent=st_, textColor=colors.grey)
    sth = ParagraphStyle('h', parent=st_, fontName='ArB', textColor=colors.white)
    stc = ParagraphStyle('k', parent=st_, fontSize=9, leading=12, spaceAfter=4)
    story = [Paragraph(esc(cab[0]), ParagraphStyle('t', fontName='ArB', fontSize=14, leading=18, spaceAfter=6))]
    story += [Paragraph(esc(t), stc) for t in cab[1:]] + [Spacer(1, 6)]
    data = [[Paragraph(c, sth) for c in COLS]] + [[Paragraph(esc(v), stg if r['rep'] else st_) for v in fila] for r, fila in zip(g, filas_t)]
    tabla = Table(data, colWidths=[24, 30, 82, 104, 140, 68, 178, 74, 44], repeatRows=1)
    tabla.setStyle(TableStyle([('GRID', (0, 0), (-1, -1), .4, colors.lightgrey), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                               ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2F2A44')),
                               ('LEFTPADDING', (0, 0), (-1, -1), 3), ('RIGHTPADDING', (0, 0), (-1, -1), 3)]))
    pie = lambda cv, d, p=p: (cv.setFont('Ar', 7), cv.drawRightString(landscape(A4)[0] - 24, 14, f'{p.title()} · pág. {d.page}'))
    SimpleDocTemplate(str(OUT / f'guion_{p}.pdf'), pagesize=landscape(A4), leftMargin=24, rightMargin=24,
                      topMargin=24, bottomMargin=26).build(story + [tabla], onFirstPage=pie, onLaterPages=pie)
    resumen.append((p, len(g), grabar, len(g) - grabar, sum(r['c'].endswith('_int') and not r['rep'] for r in g),
                    sum('CORO' in r['marca'] for r in g), sum('LLAMADA' in r['marca'] and not r['rep'] for r in g)))

with open(REPO / 'docs/FANDUB/mapa_voces_cap1.csv', 'w', encoding='utf-8', newline='') as fh:
    w = csv.writer(fh, lineterminator='\n')
    w.writerow(['archivo_audio', 'identificador', 'archivo_rpy', 'linea', 'personaje', 'variante_visitada', 'mezcla'])
    w.writerows(mapa)
# control: sin filas duplicadas en el mapa, y todo audio citado se graba en algún guion
assert len({(m[0], m[1], m[5]) for m in mapa}) == len(mapa)
assert {m[0] for m in mapa} - {'sin voz'} == {r['archivo'] for g in guion.values() for r in g if not r['rep']}

print('personaje filas grabar repetidas interiores coro llamada')
for fila in resumen: print(*fila)
print('mapa', len(mapa), '· sin voz', len(mudas), collections.Counter(mudas))
print('repetidas que ahora se graban:', len(cambiadas))
for c in cambiadas: print('  ', *c)

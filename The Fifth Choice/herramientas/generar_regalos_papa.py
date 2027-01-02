#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generar_regalos_papa.py — Los cinco regalos de Maruo (Cap. 2, Mov. 16 del cumpleaños).

Mismo estilo y mismos lienzos que generar_regalos_cumple.py:
  regalo_papa_frente.png, regalo_papa_tapa.png y regalo_papa_dentro.png   la caja de papel gris (1000x800)
  regalo_papa_sobre_frente.png y regalo_papa_sobre_tapa.png               el sobre de Ichika (1000x800)
  regalo_papa_<hermana>.png                                                los objetos (520x520)
Sin letras: el nombre de la etiqueta lo escribe Ren'Py.

Uso:  python generar_regalos_papa.py <carpeta de salida>
Necesita generar_regalos_cumple.py y generar_album_cumple.py en la misma carpeta, playwright y pillow.
"""
import io, os, sys
SALIDA = sys.argv[1] if len(sys.argv) > 1 else "."
sys.argv = sys.argv[:1]
from PIL import Image
from playwright.sync_api import sync_playwright
from generar_regalos_cumple import D, g, pieza, BL, SOMBRA

D2 = D + '''
<linearGradient id="gp" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#AEB5C0"/><stop offset="1" stop-color="#868E9C"/></linearGradient>
<linearGradient id="gpT" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C2C8D1"/><stop offset="1" stop-color="#A4ABB7"/></linearGradient>
<linearGradient id="gpD" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4E5563"/><stop offset="1" stop-color="#7C8493"/></linearGradient>
<linearGradient id="crema" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFDF6"/><stop offset="1" stop-color="#F3DFC4"/></linearGradient>
<linearGradient id="bizc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6CF8E"/><stop offset="1" stop-color="#E0A95E"/></linearGradient>
<radialGradient id="fresa" cx=".38" cy=".3" r=".85"><stop offset="0" stop-color="#FF8A8F"/><stop offset=".5" stop-color="#E8394C"/><stop offset="1" stop-color="#B01C33"/></radialGradient>
<linearGradient id="acero" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8996A6"/><stop offset=".45" stop-color="#C8D2DC"/><stop offset=".62" stop-color="#F4F8FB"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>
<linearGradient id="anil" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3F5688"/><stop offset="1" stop-color="#1E2C50"/></linearGradient>
<linearGradient id="verdeB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#63DB97"/><stop offset="1" stop-color="#2F9E63"/></linearGradient>
'''

# --- la caja de papel gris: dobleces perfectos, sin cinta a la vista, y una etiqueta ------------
def dentro():
    return BL + SOMBRA + '<path d="M268 432H732L760 480V660H240V480z" fill="url(#gpD)" stroke="#4A5160" stroke-width="2"/><path d="M262 482L300 452H700L738 482z" fill="#F4F2EC"/><path d="M300 452H700L690 466H310z" fill="#DAD7CE"/>'

def frente():
    f = 'M240 478H760V688Q760 702 746 702H254Q240 702 240 688z'
    o = f'<path d="{f}" fill="url(#gp)" stroke="#5E6675" stroke-width="3"/><rect x="242" y="478" width="516" height="16" fill="#2c3240" opacity=".22"/>'
    o += '<path d="M240 702L300 640M760 702L700 640" stroke="#6C7484" stroke-width="2.5" opacity=".7"/><path d="M252 500V690" stroke="#C9CFD8" stroke-width="3" opacity=".6"/>'
    o += '<g filter="url(#s1)"><rect x="352" y="544" width="296" height="92" rx="5" fill="#FBFAF5"/></g><rect x="362" y="554" width="276" height="72" rx="2" fill="none" stroke="#9AA2AF" stroke-width="2"/>'
    return o

def tapa():
    return '<path d="M258 360H742L778 402H222z" fill="#CDD2DA"/><path d="M222 402H778V476Q778 484 770 484H230Q222 484 222 476z" fill="url(#gpT)"/><g fill="none" stroke="#5E6675" stroke-width="3" stroke-linejoin="round"><path d="M258 360H742L778 402H222z"/><path d="M222 402H778V476Q778 484 770 484H230Q222 484 222 476z"/></g><path d="M236 412H764" stroke="#E6EAEF" stroke-width="4" opacity=".8"/>'

def sobre_frente():
    return BL + SOMBRA + '<path d="M220 440H780V688Q780 700 768 700H232Q220 700 220 688z" fill="#4E5563"/><path d="M220 440L500 610L780 440V688Q780 700 768 700H232Q220 700 220 688z" fill="url(#gp)" stroke="#5E6675" stroke-width="3" stroke-linejoin="round"/><path d="M226 696L440 574M774 696L560 574" stroke="#6C7484" stroke-width="3" opacity=".7"/>'

def sobre_tapa():
    return '<g filter="url(#s1)"><path d="M220 440H780L516 602Q500 611 484 602z" fill="url(#gpT)" stroke="#5E6675" stroke-width="3" stroke-linejoin="round"/></g><circle cx="500" cy="560" r="26" fill="#B5303A" stroke="#7E1F28" stroke-width="3"/><path d="M500 545v30M485 560h30" stroke="#F7D9D9" stroke-width="7" stroke-linecap="round"/>'

# --- los objetos -----------------------------------------------------------------------------------
def fresa(x, y, z, giro=0):
    s = "".join(f'<ellipse cx="{a}" cy="{b}" rx="2" ry="3.2" fill="#FFE7A8"/>' for a, b in ((-15,-2),(0,-4),(15,-2),(-8,12),(8,12),(0,26)))
    return g(x, y, giro, z, f'<path d="M0 40C-34 18-40-12-22-22C-12-28-4-22 0-18C4-22 12-28 22-22C40-12 34 18 0 40z" fill="url(#fresa)" stroke="#8E1429" stroke-width="3"/><path d="M-24-6q0 16 10 28" stroke="#FFC0C2" stroke-width="5" fill="none" stroke-linecap="round" opacity=".9"/>{s}<path d="M0-18l-20-8 10-2-6-12 12 6 4-12 4 12 12-6-6 12 10 2z" fill="#4DB56A" stroke="#2C7D45" stroke-width="2.5" stroke-linejoin="round"/>')

def pastel():
    s = '<ellipse cx="260" cy="410" rx="226" ry="46"/><path d="M84 236V372C84 436 436 436 436 372V236z"/><ellipse cx="260" cy="226" rx="178" ry="92"/><path d="M110 200Q260 60 410 200z"/>'
    gota = "M84 232C84 262 84 290 100 290S114 268 124 272S134 312 154 312S172 286 184 288S196 326 220 326S238 294 252 294S268 330 290 330S308 296 322 292S336 318 356 314S370 276 384 274S396 294 412 290S436 262 436 232z"
    d = '<ellipse cx="260" cy="410" rx="222" ry="42" fill="#EEF2F7" stroke="#9AA6B6" stroke-width="4"/><ellipse cx="260" cy="400" rx="196" ry="32" fill="none" stroke="#C6CFDB" stroke-width="3"/>'
    d += '<path d="M84 236V372C84 430 436 430 436 372V236z" fill="url(#bizc)" stroke="#9C6B34" stroke-width="4"/><path d="M84 316C84 372 436 372 436 316V342C436 398 84 398 84 342z" fill="#FFF6E6"/>'
    d += "".join(f'<ellipse cx="{x}" cy="{y}" rx="17" ry="9" fill="#E8485A"/>' for x, y in ((120,350),(168,366),(216,374),(264,376),(312,374),(360,364),(404,346)))
    d += f'<path d="{gota}" fill="url(#crema)" stroke="#D9BE97" stroke-width="3"/><ellipse cx="260" cy="230" rx="176" ry="68" fill="#FFFDF7" stroke="#E2CBA8" stroke-width="3"/><path d="M110 214Q150 178 220 172" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/>'
    for x, y, z, r in ((174,182,.82,-8),(260,168,.86,4),(346,182,.82,10),(122,218,.9,-12),(398,218,.9,12),(212,214,1.0,-4),(308,214,1.0,6),(166,250,1.02,-8),(354,250,1.02,8),(260,258,1.12,0)): d += fresa(x, y, z, r)
    return pieza(s, d)

def cuchillo():
    filo = '<path d="M48 190C62 158 92 134 132 132H330V218H150C104 218 70 210 48 190z"/>'
    mango = '<path d="M352 138H474Q486 138 486 150V186Q486 198 474 198H352z"/>'
    s = '<path d="M36 300L70 270H450L484 300V424Q484 436 472 436H48Q36 436 36 424z"/><g transform="rotate(-9 260 180)">' + filo + mango + '<rect x="326" y="132" width="30" height="72"/></g>'
    caja = '<path d="M36 300L70 270H450L484 300z" fill="#7A4526"/><path d="M36 300H484V424Q484 436 472 436H48Q36 436 36 424z" fill="url(#bambu)" stroke="#7A5526" stroke-width="4"/><path d="M52 320H468M52 346H440M70 372H468M52 400H430" stroke="#A67E3E" stroke-width="3" opacity=".55"/><path d="M66 292L84 278H436L454 292z" fill="#5B2230"/>'
    sello = '<circle cx="260" cy="372" r="34" fill="#B5303A"/>' + "".join(f'<ellipse cx="260" cy="356" rx="9" ry="13" fill="#FBE9E4" transform="rotate({r} 260 372)"/>' for r in (0,72,144,216,288)) + '<circle cx="260" cy="372" r="6" fill="#F2C94C"/>'
    hoja = '<g transform="rotate(-9 260 180)"><g fill="url(#acero)" stroke="#5F6D7E" stroke-width="4" stroke-linejoin="round">' + filo + '</g><path d="M78 196C104 184 116 200 142 190S188 202 214 190S266 200 324 188" stroke="#9FB0C0" stroke-width="4" fill="none"/><path d="M134 146H318" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/><g fill="url(#madera)" stroke="#5E3219" stroke-width="4">' + mango + '</g><rect x="328" y="134" width="26" height="68" rx="4" fill="#2C2F3A"/><path d="M366 150H468" stroke="#EDB98A" stroke-width="6" stroke-linecap="round" opacity=".8"/></g>'
    br = '<path d="M150 70l9 27 27 9-27 9-9 27-9-27-27-9 27-9z" fill="#FFF6CF" stroke="#F2C94C" stroke-width="3"/>'
    return pieza(s, caja + sello + hoja + br)

def libro():
    s = '<g transform="rotate(-7 260 260)"><path d="M84 66H400Q424 66 424 90V420Q424 452 396 452H100Q72 452 72 424V82Q72 66 84 66z"/></g>'
    patas = "".join(f'<path d="M{x-16} {y}l-15 -7M{x+16} {y}l15 -7" stroke="#22315A" stroke-width="5" stroke-linecap="round"/>' for x, y in ((250,178),(244,200),(250,222),(258,244),(254,266),(246,288)))
    cien = patas + "".join(f'<ellipse cx="{x}" cy="{y}" rx="18" ry="13" fill="#22315A"/>' for x, y in ((250,178),(244,200),(250,222),(258,244),(254,266),(246,288))) + '<circle cx="250" cy="154" r="17" fill="#C43D3D"/><path d="M242 140q-10-16-22-18M258 140q10-16 22-18" stroke="#C43D3D" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="244" cy="152" r="3.5" fill="#fff"/><circle cx="256" cy="152" r="3.5" fill="#fff"/>'
    d = '<g transform="rotate(-7 260 260)"><path d="M92 410H412V440Q412 450 402 450H100Q78 448 78 428z" fill="#FBF3E1" stroke="#B9A07C" stroke-width="3"/><path d="M96 422H408M98 432H408M100 441H406" stroke="#D9C6A4" stroke-width="2.5"/><path d="M84 66H400Q420 66 420 86V400Q420 414 406 414H98Q78 414 78 434V82Q78 66 84 66z" fill="url(#anil)" stroke="#131D38" stroke-width="4"/><path d="M112 68V414" stroke="#131D38" stroke-width="5" opacity=".6"/><rect x="134" y="90" width="264" height="300" rx="6" fill="none" stroke="url(#oro)" stroke-width="6"/>'
    d += f'<path d="M176 112H326V330L251 306L176 330z" fill="#FFFDF6" stroke="#C9B58C" stroke-width="3"/><path d="M164 112H340" stroke="url(#oro)" stroke-width="10" stroke-linecap="round"/>{cien}<path d="M360 66V130L374 118L388 130V66z" fill="#E8485A" stroke="#A3273A" stroke-width="3"/></g>'
    return pieza(s, d)

def receta():
    s = '<g transform="rotate(5 260 260)"><path d="M98 50H372L424 102V456Q424 468 412 468H98Q86 468 86 456V62Q86 50 98 50z"/></g>'
    lin = "".join(f'<path d="M122 {y}H{x}" stroke="#AEB9C8" stroke-width="8" stroke-linecap="round"/>' for y, x in ((186,378),(212,352),(238,370)))
    d = '<g transform="rotate(5 260 260)"><path d="M98 50H372L424 102V456Q424 468 412 468H98Q86 468 86 456V62Q86 50 98 50z" fill="#FFFEFA" stroke="#A9B4C4" stroke-width="4"/><path d="M372 50V90Q372 102 384 102H424z" fill="#DDE4EE" stroke="#A9B4C4" stroke-width="4" stroke-linejoin="round"/><rect x="116" y="78" width="60" height="60" rx="12" fill="#4F9AD8"/><path d="M146 92v32M130 108h32" stroke="#fff" stroke-width="11" stroke-linecap="round"/><path d="M196 94H330M196 120H290" stroke="#4F9AD8" stroke-width="9" stroke-linecap="round"/><path d="M112 158H398" stroke="#C9D3E0" stroke-width="4"/>' + lin
    d += '<g><circle cx="196" cy="346" r="72" fill="#FFF1F5" stroke="#FFB7C5" stroke-width="6"/><path d="M214 296A52 52 0 1 0 246 372A42 42 0 1 1 214 296z" fill="#F7C948" stroke="#C9912B" stroke-width="4" stroke-linejoin="round"/><path d="M178 352q8 7 17 0" stroke="#8A5A14" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M236 318l4 11 11 4-11 4-4 11-4-11-11-4 11-4z" fill="#FFB7C5"/></g>'
    d += '<g transform="rotate(-14 340 384)" fill="none" stroke="#C7323F" opacity=".9"><circle cx="340" cy="384" r="48" stroke-width="7"/><circle cx="340" cy="384" r="36" stroke-width="3"/><path d="M340 364v40M320 384h40" stroke-width="10" stroke-linecap="round"/></g><path d="M286 446C300 424 308 450 322 434S346 446 372 430" stroke="#22315A" stroke-width="5" fill="none" stroke-linecap="round"/></g>'
    return pieza(s, d)

def llave():
    s = '<circle cx="168" cy="182" r="98"/><path d="M226 226L410 410L388 446L354 440L350 410L320 408L318 376L190 256z"/><path d="M168 96L300 52H446Q462 52 462 68V168Q462 184 446 184H300L214 130z"/>'
    bici = '<g fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"><circle cx="338" cy="136" r="22"/><circle cx="420" cy="136" r="22"/><path d="M338 136L360 100H402L420 136M360 100L376 136H338M376 136L402 100M402 100L396 84H410M352 92H368"/></g>'
    d = '<path d="M188 104L300 58H444Q456 58 456 70V166Q456 178 444 178H300L206 128z" fill="url(#verdeB)" stroke="#1F6B42" stroke-width="5" stroke-linejoin="round"/><circle cx="288" cy="118" r="11" fill="#FDFBF4" stroke="#1F6B42" stroke-width="4"/>' + bici
    d += '<path d="M222 236L398 412L386 438L360 434L356 404L326 402L322 370L198 260z" fill="url(#plata)" stroke="#6D7C8A" stroke-width="5" stroke-linejoin="round"/><path d="M232 256L378 402" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".85"/><circle cx="168" cy="182" r="90" fill="url(#plata)" stroke="#6D7C8A" stroke-width="5"/><circle cx="168" cy="182" r="44" fill="#47314F" stroke="#6D7C8A" stroke-width="5"/><path d="M98 170A74 74 0 0 1 152 112" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round" opacity=".9"/><path d="M190 146Q240 100 288 118" stroke="#8C98A8" stroke-width="7" fill="none" stroke-linecap="round"/>'
    return pieza(s, d)

LISTA = [("dentro",1000,800,dentro),("frente",1000,800,frente),("tapa",1000,800,tapa),("sobre_frente",1000,800,sobre_frente),("sobre_tapa",1000,800,sobre_tapa),
    ("itsuki",520,520,pastel),("nino",520,520,cuchillo),("miku",520,520,libro),("ichika",520,520,receta),("yotsuba",520,520,llave)]

def main():
    os.makedirs(SALIDA, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROMIUM") or None)
        for n, w, h, f in LISTA:
            pg = b.new_page(viewport={"width": w, "height": h})
            pg.set_content(f'<style>*{{margin:0}}body{{background:transparent}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><defs>{D2}</defs>{f()}</svg>')
            Image.open(io.BytesIO(pg.screenshot(omit_background=True))).save(os.path.join(SALIDA, "regalo_papa_" + n + ".png"), optimize=True); pg.close()
        b.close()

if __name__ == "__main__":
    main()

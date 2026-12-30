#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
componer.py - Rehace bg_sala y los 4 CG de la vispera (A28) a partir de los renders.

Renders que espera en herramientas/renders_crudos/a28/ (no estan en el repo):
  sala.png, regalos_raiha.png, entrada_raiha.png, invitacion_yotsuba.png,
  invitacion_raiha.png, camara_isanari.png (el de ChatGPT) y camara_raiha.png
Salida: herramientas/renders_crudos/a28/salida/ (los "prueba_*" llevan la caja de texto encima).

comun.py dibuja la mesa y las cajas en perspectiva: caja() y mesa() sirven para otros CG
con los mismos regalos.

Requisitos: pip install opencv-python numpy pillow scipy cairosvg
Uso: python componer.py
"""
import glob, os, subprocess, sys
aqui = os.path.dirname(os.path.abspath(__file__))
for f in sorted(glob.glob(os.path.join(aqui, "[1-6]_*.py"))):
    print(os.path.basename(f))
    subprocess.run([sys.executable, f], check=True, cwd=aqui)

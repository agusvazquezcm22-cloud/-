"""Video 47 («Demostrar que tiene razon», David Protein) · sonidos. Receta 2 (sin el sonido "angelical", efectos bajos), final con la voz.
Uso: python3 sonido47_v01.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v47')
SON = os.environ.get('GAB_SONIDOS', os.path.join(A, '..', 'sonidos'))
DUR = 81.42
EVENTOS = [
    foto(0.72, 'hook: Times Square'), foto(1.42, 'soplete'), foto(2.34, 'filete'),
    tr(3.10, SLOW, AIRE_BOT, 'capitulo: quien es'),
    foto(4.50, 'RXBAR'), bop(5.14, O1, "Kellogg's"),
    plano(5.54, 'Entrepreneur: US$600 M'), clic(5.72, MG13, 'recuadro: $600 Million'), bop(5.84, CUENTA, 'contador'), bop(6.74, MONEDA, 'llega a 600'),
    plano(7.10, 'grafico: retirado'), bop(7.80, L2, 'isla'), bop(8.30, O2, 'retirado'),
    plano(9.08, 'fundadores'), bop(10.48, L1, 'volver a empezar'),
    tr(11.34, MOMO, AIRE_DEEP, 'capitulo: la barra'),
    plano(12.62, 'anuncio: 150 calorias'), clic(13.04, MG7, 'recuadro: 150'),
    plano(14.56, 'grafico: ventas'), bop(14.82, CUENTA, 'contador'), bop(15.80, MONEDA, '+US$100 M'),
    plano(16.80, 'creador'), glitch(18.86, 'las quejas'),
    plano(19.18, 'barra vs comida'),
    tr(21.80, SLOW, AIRE_BOT, 'capitulo: la encuesta'), bop(24.42, CUENTA, 'se llenan las barras'),
    plano(24.94, 'la gente'),
    plano(26.70, 'galletas con crema'), bop(27.42, MONEDA, '36,6 %'),
    plano(29.10, 'grafico: ultimo lugar'), clic(29.40, GR6, 'flecha: bacalao'), bop(30.20, L2, 'pez'),
    golpe(31.72, 'golpe clave 1 de 2: hizo todo lo contrario'), plano(32.02, 'grafico: la flecha salta'), glitch(32.32, 'se tacha la ganadora'), bop(33.42, O1, 'lo lanzo'),
    foto(34.18, 'el bacalao en su empaque'),
    plano(35.24, 'filete'), bop(35.30, L1, '4 filetes'), bop(36.36, MONEDA, 'US$55'),
    tr(37.64, MOMO, AIRE_DEEP, 'capitulo: las vallas'),
    plano(39.20, 'Fortune'), clic(39.45, MG10, 'recuadro: la frase de las vallas'), clic(41.10, CUR, 'subrayado: Nueva York'),
    plano(43.06, 'Times Square'), bop(43.30, O2, 'peces'), bop(43.80, L2, 'peces'), bop(44.40, O1, 'peces'),
    plano(45.56, 'grafico: pez vs barra'), bop(46.56, L1, '?'),
    plano(47.12, 'creador'),
    plano(48.60, 'filete'), bop(49.50, MONEDA, '92 %'),
    plano(50.94, 'grafico: proteina por caloria'), bop(51.10, CUENTA, 'barras'), clic(52.24, GR1, 'por muy poquito'),
    tr(52.88, SLOW, AIRE_BOT, 'capitulo: la reaccion'), clic(53.18, MG13, 'subrayado: Raw Fish'),
    plano(54.70, 'Fortune'),
    plano(56.16, 'grafico: me gusta y comentarios'), bop(56.26, CUENTA, 'contadores'),
    golpe(57.64, 'golpe clave 2 de 2: la marca se llama David'),
    foto(58.06, 'la barra de David'),
    plano(59.40, 'grafico: conversion'), bop(60.50, O2, 'cohete'),
    tr(61.54, MOMO, AIRE_DEEP, 'capitulo: donde quedo el bacalao'),
    plano(63.10, 'Entrepreneur: something bold'), clic(63.25, MG7, 'recuadro: something bold'),
    plano(64.44, 'creador con las cajas'),
    plano(66.10, 'otras barras'), bop(66.20, L1, 'b1'), bop(66.32, O1, 'b2'), bop(66.44, L2, 'b3'), bop(66.56, O2, 'b4'), bop(66.68, L1, 'b5'), bop(66.80, O1, 'b6'),
    tr(68.02, SLOW, AIRE_BOT, 'capitulo: la leccion'), clic(68.62, GR6, 'subrayado: la mejor formula'),
    foto(69.84, 'otro anuncio'), clic(70.44, MG10, 'recuadro: la mejor formula'),
    plano(71.12, 'grafico: como lo se'), bop(71.72, O2, 'como lo se'),
    plano(72.44, 'creador con las cajas'),
    plano(74.62, 'abre la caja'), foto(76.10, 'batidos'),
    plano(77.44, 'cierre'), clic(77.64, MG7, 'aparece compartelo'), foto(78.74, 'cierre 2'), foto(80.04, 'cierre 3'),
]
if __name__ == '__main__':
    print('\n'.join(montar(f'{A}/dl/crudo47.mp4', sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12)[-6:]))

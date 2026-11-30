"""Video 48 («Lo apostaron todo a una relacion», Arrae) · sonidos. Receta 2 (sin el sonido "angelical", efectos bajos), final con la voz.
Uso: python3 sonido48_v02.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v48')
SON = os.environ.get('GAB_SONIDOS', os.path.join(A, '..', 'sonidos'))
DUR = 72.53
EVENTOS = [
    foto(1.16, 'pandemia: cartel 2020'),
    plano(2.08, 'grafico: sobre de la boda'), bop(2.66, MONEDA, 'salen los billetes'),
    foto(3.90, 'un suplemento'),
    plano(4.82, 'grafico: 37 m2'), bop(6.14, CUENTA, 'contador 37'), bop(6.90, O1, '37 m2'),
    foto(7.54, 'Toronto'),
    tr(8.26, SLOW, AIRE_BOT, 'capitulo: la fundadora'),
    plano(10.60, 'hombre tosiendo'), bop(10.92, L2, '20 anos'), foto(12.50, 'radiografia: costilla rota'), glitch(12.58, 'se fractura la costilla'),
    plano(13.68, 'Siff hablando'),
    plano(16.10, 'grafico: quejas'), bop(16.46, O1, 'queja 1'), bop(16.94, L1, 'queja 2'), bop(17.46, O2, 'queja 3'),
    tr(18.16, MOMO, AIRE_DEEP, 'capitulo: lo que hicieron'),
    plano(19.86, 'grafico: anuncio'), glitch(20.41, 'se tacha el anuncio'),
    golpe(20.96, 'golpe clave 1 de 2: hicieron lo que casi nadie hace'),
    foto(22.36, 'amigos'), foto(23.38, 'influencers'),
    plano(24.42, 'nota escrita a mano'), foto(25.52, 'la foto de los dos'),
    plano(26.76, 'abre el paquete'), plano(28.30, 'no tienes que hacer nada a cambio'),
    plano(29.82, 'grafico: publicacion'), bop(30.30, L2, 'me gusta'), clic(31.30, MG7, 'muchos seguidores'),
    tr(32.44, SLOW, AIRE_BOT, 'capitulo: el crecimiento'),
    plano(33.54, 'grafico: barras'), bop(33.54, CUENTA, 'US$4.000'), bop(34.19, MONEDA, '4.000'),
    bop(35.52, MONEDA, '8.000'), bop(36.32, MONEDA, '40.000'), bop(37.98, CUENTA, 'el millon'), bop(38.53, MONEDA, 'US$1.000.000'),
    golpe(39.36, 'golpe clave 2 de 2: la marca se llama Arrae'),
    plano(39.92, 'Forbes'), clic(40.17, MG13, 'recuadro: US$ 100 millones'), bop(40.74, CUENTA, 'contador 100'), bop(41.56, MONEDA, '100 millones'),
    foto(41.68, 'sin inversionistas'),
    tr(42.84, MOMO, AIRE_DEEP, 'capitulo: TikTok Shop'), bop(43.76, O1, 'TikTok Shop'),
    plano(44.46, 'grafico: #1'), clic(45.01, GR1, '#1'),
    plano(47.12, 'un millon en una semana'), bop(47.12, CUENTA, 'contador'), bop(47.62, MONEDA, 'US$1.000.000'), foto(48.26, 'en 1 semana'),
    plano(49.38, 'grafico: canal principal'), bop(50.00, L1, 'marcas'), clic(51.90, MG10, 'canal principal'), glitch(52.88, 'pero ellos no'),
    tr(53.74, SLOW, AIRE_BOT, 'el porque'), bop(53.84, L2, 'ticket bajo'), bop(54.54, O2, 'margen bajo'), bop(55.62, L1, 'casi nadie vuelve'),
    plano(56.88, 'tu marca'),
    plano(59.16, 'logos'), bop(59.32, O1, 'Instagram'), bop(59.82, L2, 'TikTok'), bop(60.30, L1, 'Mercado Libre'),
    bop(60.90, O2, 'rafaga de logos'), bop(61.17, L2, 'logo'), bop(61.44, O1, 'logo'),
    tr(61.82, MOMO, AIRE_DEEP, 'la leccion'), clic(62.92, GR6, 'vende una vez'),
    plano(63.82, 'clienta'), plano(65.62, 'grafico: el cliente vuelve'), clic(66.52, MG7, 'el cliente vuelve'),
    tr(67.44, SLOW, AIRE_BOT, 'cierre: rafaga de clientas'), bop(67.54, O1, 'entra la tarjeta Seguir'), clic(68.64, CUR, 'toque: Seguir -> Siguiendo'),
    foto(67.94, 'clienta 2'), foto(68.44, 'clienta 3'), foto(68.94, 'clienta 4'), foto(69.44, 'clienta 5'), foto(69.94, 'clienta 6'),
    plano(70.44, 'vuelven los fundadores'), 
]
if __name__ == '__main__':
    print('\n'.join(montar(f'{A}/dl/crudo48.mp4', sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12)[-6:]))

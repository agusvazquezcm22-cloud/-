"""Vista rapida de tomas SIN la pasada de caras (los subtitulos quedan en su lugar de siempre). Solo para mirar mientras corre el control.
Uso: python3 prev_rapida.py config.py t1,t2,... salida.jpg [cols] [ancho]"""
import sys, os
sys.path.insert(0, '/home/user/-/gabriel/_kit')
import render_verde as RV
RV.preparar = lambda *a, **k: 0
cfg, ts, out = sys.argv[1:4]; cols = sys.argv[4] if len(sys.argv) > 4 else '4'; an = sys.argv[5] if len(sys.argv) > 5 else '400'
sys.argv = ['render_verde.py', cfg, '--prev', ts, '--cols', cols, '--ancho', an, '--out', out]
RV.main()

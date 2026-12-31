#!/usr/bin/env python3
"""Genera flyer/index.html desde flyer/plantilla.html con las cifras del banco y del temario, y el QR de la app.
Uso: python3 scripts/flyer_build.py   (necesita el paquete qrcode). La imagen y el PDF se hacen con scripts/flyer_render.py."""
import json, pathlib, re, qrcode, qrcode.image.svg
from temario_build import prediccion
R = pathlib.Path(__file__).resolve().parent.parent
URL = 'https://fborrasumh.github.io/oraculorfir/'
mil = lambda n: f'{n:,}'.replace(',', '.')
m = json.loads((R / 'temario' / 'temas.json').read_text(encoding='utf-8'))
d = json.loads((R / 'data' / 'rfir.json').read_text(encoding='utf-8'))
corto = {'Matemáticas y Métodos numéricos': 'Matemáticas', 'Mecánica y Física general': 'Mecánica', 'Electromagnetismo y Electrónica': 'Electromagnetismo', 'Termodinámica y Física estadística': 'Termodinámica', 'Física cuántica, atómica y molecular': 'Física cuántica', 'Física nuclear y de partículas': 'Física nuclear', 'Interacción de la radiación con la materia': 'Interacción radiación-materia', 'Dosimetría e Instrumentación': 'Dosimetría'}
nombre = {a['id']: a['nombre'] for a in d['asignaturas']}; pred = prediccion()   # todas las asignaturas, tengan temario o no
top = sorted(({'nombre': nombre[k], 'prevision': v['n']} for k, v in pred.items()), key=lambda a: -a['prevision'])[:6]; mx = top[0]['prevision']
barras = '\n        '.join(f'<div class="bar"><span>{corto.get(a["nombre"], a["nombre"])}<em>{round(a["prevision"])}</em></span><i style="width:{a["prevision"] / mx * 100:.0f}%"></i></div>' for a in top)
qr = qrcode.make(URL, image_factory=qrcode.image.svg.SvgPathImage, border=0).to_string().decode()
qr = re.sub(r'width="[^"]*" height="[^"]*" ', '', qr, count=1)
s = (R / 'flyer' / 'plantilla.html').read_text(encoding='utf-8')
for k, v in {'BARRAS': barras, 'QR': qr, 'NPREG': mil(sum(1 for q in d['preguntas'] if q.get('correcta') and not q.get('anulada'))), 'NASIG': str(len(pred)), 'NTEMAS': str(m['total_temas']),
             'NTARJ': mil(sum(len(t['tarjetas']) for a in m['asignaturas'] for t in a['temas']))}.items():
    s = s.replace('{{' + k + '}}', v)
(R / 'flyer' / 'index.html').write_text(s, encoding='utf-8')
print('flyer/index.html')

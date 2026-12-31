#!/usr/bin/env python3
"""Hace infografias/infografias_oraculorfir.pdf (índice + una página A4 apaisada por tema) con Chromium sin ventana.
Uso: python3 scripts/infografias_pdf.py [--orig]     (necesita red la primera vez para las fuentes, pdftotext de poppler y, para comprimir, pikepdf)
Pasos: numera las páginas, regenera _imprimir.html, comprueba que nada se corta, imprime y comprueba página a página."""
import glob, json, os, pathlib, re, subprocess, sys, tempfile, urllib.request
import infografias_build
R = pathlib.Path(__file__).resolve().parent.parent; I = R / 'infografias'; SAL = I / 'infografias_oraculorfir.pdf'
GC = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'   # Chrome reciente: PDF mucho más ligero
CH =  GC if os.path.exists(GC) else next(iter(sorted(glob.glob(os.path.expanduser('~/Library/Caches/ms-playwright/chromium_headless_shell-*/*/chrome-headless-shell')), reverse=True)), 'chromium')
# Sin cabecera de navegador, Google sirve un TTF fijo por peso: con las fuentes variables el PDF pasa de 5 a 41 MB
FU = 'https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@700;800&family=Instrument+Sans:wght@400;500;600;700&display=block'
TEMAS = [t for _, t in infografias_build.TEMAS]
MIDE = """<script>addEventListener('load',()=>document.fonts.ready.then(()=>{const r=[];document.querySelectorAll('.hoja').forEach(h=>{const b=h.getBoundingClientRect(),m=h.querySelector('.mapa').getBoundingClientRect(),v=h.querySelector('.mapa').viewBox.baseVal;let f=0;h.querySelectorAll('*').forEach(e=>{const c=e.getBoundingClientRect();if(c.height&&c.bottom>f)f=c.bottom});r.push([h.id,Math.round(f-b.bottom),+(Math.min(m.width/v.width,m.height/v.height)).toFixed(2)])});document.body.innerHTML='<pre id="res">'+JSON.stringify(r)+'</pre>'}))</script>"""

PERFIL = tempfile.mkdtemp()   # perfil vacío, nunca el del usuario

def genera(): subprocess.run([sys.executable, str(R / 'scripts' / 'infografias_build.py')], check=True, stdout=subprocess.DEVNULL)
def chrome(*a): return subprocess.run([CH, '--headless=new', f'--user-data-dir={PERFIL}', '--no-first-run', '--allow-file-access-from-files', '--virtual-time-budget=90000', *a], capture_output=True, text=True, check=True).stdout

NUM = re.compile(rb'-?\d*\.\d{3,}')
def anchos(f):
    """{glifo: ancho} de una fuente Type0 (None si no lo es)."""
    if str(f.get('/Subtype')) != '/Type0': return None
    h = f.DescendantFonts[0]; w = {}; W = list(h.get('/W', [])); i = 0
    while i < len(W):
        c = int(W[i])
        if hasattr(W[i + 1], '__len__'):
            w.update({c + k: float(x) for k, x in enumerate(W[i + 1])}); i += 2
        else: w.update({g: float(W[i + 2]) for g in range(c, int(W[i + 1]) + 1)}); i += 3
    dw = float(h.get('/DW', 1000)); return lambda g: w.get(g, dw)

def aligera(d):
    """Dibujo más ligero sin cambio visible: dos decimales; las esquinas (arcos partidos en tramos de menos de 3 px), con rectas;
    y cada línea de texto en una sola orden TJ, con ajustes solo donde la posición difiere del ancho de la letra."""
    corto = lambda m: (b'%.2f' % float(m[0])).rstrip(b'0').rstrip(b'.')
    cache = {}
    for pg in d.pages:
        fs = {str(k).encode(): cache.setdefault(f.objgen, anchos(f)) for k, f in pg.Resources.get('/Font', {}).items()}
        sal = []; ant = None; w = tam = None; run = None   # run: [inicio de línea, trozos, avance en x del último trozo, posición natural]
        def cierra():
            nonlocal run
            if run: sal.append(b'[' + b''.join(run[0]).replace(b'><', b'') + b'] TJ')
            run = None
        L = pg.Contents.read_bytes().replace(b' Td <', b' Td\n<').split(b'\n'); i = 0
        while i < len(L):
            l = L[i]; i += 1
            if l.endswith(b' Tf'): v = l.split(); w = fs.get(v[0]); tam = float(v[1])
            if w and l.endswith(b'> Tj'):
                h = l[1:-4]; av = sum(w(int(h[k:k + 4], 16)) for k in range(0, len(h), 4)) * tam / 1000
                if not run: run = [[], 0.0, 0.0]        # trozos, x real desde el inicio, x alcanzada al pintar
                run[0].append(l[:-3]); run[2] += av; continue
            if run and l.endswith(b' 0 Td') and i < len(L) and L[i].endswith(b'> Tj'):
                run[1] += float(l.split()[0]); dif = run[1] - run[2]
                if abs(dif) > 0.03: run[0].append(b'%d' % round(-dif * 1000 / tam)); run[2] -= round(-dif * 1000 / tam) * tam / 1000
                continue
            if run:
                x = run[1]; cierra()
                if l.endswith(b' Td'): v = l.split(); l = b'%.2f ' % (float(v[0]) + x) + v[1] + b' Td'
            if l.endswith(b' c'):
                v = l.split(); fin = (float(v[4]), float(v[5]))
                if ant and abs(fin[0] - ant[0]) + abs(fin[1] - ant[1]) < 3: l = v[4] + b' ' + v[5] + b' l'
                ant = fin
            elif l.endswith((b' m', b' l')): v = l.split(); ant = (float(v[-3]), float(v[-2]))
            sal.append(l if l.endswith((b' cm', b' Tm')) else NUM.sub(corto, l))   # las matrices no se redondean
        cierra(); pg.Contents.write(b'\n'.join(sal))

def main():
    tmp = pathlib.Path(tempfile.mkdtemp()); css = urllib.request.urlopen(urllib.request.Request(FU, headers={'User-Agent': 'curl/8'})).read().decode()
    for n, u in enumerate(re.findall(r'url\((https:[^)]+)\)', css)):
        (tmp / f'f{n}.ttf').write_bytes(urllib.request.urlopen(u).read()); css = css.replace(u, f'f{n}.ttf')
    def hoja():
        h = (I / '_imprimir.html').read_text(encoding='utf-8')
        return re.sub(r'<link href="https://fonts\.googleapis[^>]+>', lambda _: f'<style>{css}</style>', h).replace('</head>', '<style>@media print{.mapa .ar,.foco .ar{opacity:1!important;stroke-opacity:.62}.mapa rect[opacity]{opacity:1!important;fill-opacity:.07}}</style></head>').replace('system-ui', 'Arial')
    def pdf():
        (tmp / 'p.html').write_text(hoja(), encoding='utf-8'); chrome('--no-pdf-header-footer', f'--print-to-pdf={SAL}', f'file://{tmp}/p.html')
        return subprocess.run(['pdftotext', '-layout', str(SAL), '-'], capture_output=True, text=True, check=True).stdout.split('\f')[:-1]
    genera()
    # 1. Nada se corta: se mide con las reglas de impresión a tamaño de página
    m = hoja().replace('@media print', '@media all').replace('</head>', '<style>body{width:283mm!important;margin:0}</style></head>').replace('</body>', MIDE + '</body>')
    (tmp / 'm.html').write_text(m, encoding='utf-8'); r = json.loads(re.search(r'id="res">(.*?)</pre>', chrome('--window-size=1200,900', '--dump-dom', f'file://{tmp}/m.html'), re.S)[1])
    malos = [x for x in r if x[1] > 1]; print('Mapas más pequeños:', sorted(((x[2], x[0]) for x in r))[:8])
    if malos: print('Se cortan (px):', malos)
    # 2. Números de página del índice
    n = len(pdf()) - len(TEMAS); (I / '_paginas.json').write_text(json.dumps({t['id']: n + i for i, t in enumerate(TEMAS, 1)})); genera(); pg = pdf()
    if len(pg) != n + len(TEMAS): sys.exit(f'{len(pg)} páginas; se esperaban {n + len(TEMAS)}')
    try:   # objetos comprimidos: de 33 a unos 9 MB (pip install pikepdf)
        import pikepdf; pikepdf.settings.set_flate_compression_level(9)
        with pikepdf.open(SAL, allow_overwriting_input=True) as d:
            aligera(d); d.save(SAL, object_stream_mode=pikepdf.ObjectStreamMode.generate, compress_streams=True, recompress_flate=True)
    except ImportError: print('Sin pikepdf: el PDF queda sin comprimir')
    q = lambda s: re.sub(r'\W+', '', s).lower()
    mal = [t['id'] for i, t in enumerate(TEMAS) if q(t['nombre'])[:22] not in q(pg[n + i])]
    print(f'{len(pg)} páginas ({n} de índice) · {SAL.stat().st_size / 1e6:.1f} MB' + (f' · título no encontrado: {mal}' if mal else ''))

if __name__ == '__main__': main()

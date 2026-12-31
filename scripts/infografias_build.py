#!/usr/bin/env python3
"""Genera las infografías de relaciones: infografias/temas/*.html, infografias/index.html e infografias/_imprimir.html (para el PDF).
Contenido: temario/temas.json (fichas) + infografias/fuente/<asignatura>.txt (mapas).
Uso: python3 scripts/infografias_build.py [--parcial]      --frases <asignatura o tema> lista las frases numeradas de cada ficha
Formato de la fuente (los números citan frases de la ficha: primero «Lo que pregunta el RFIR» y luego «Desarrollo»):
  @tema|Columna A|Columna B|Columna C|Columna D
  a1=Nodo; a2=Nodo            (la letra es la columna)
  a1>b1 verbo 3,12; b1>c1 verbo 4
  T Título de la tabla|Cabecera 1|Cabecera 2
  r Fila|celda|celda|5,6"""
import json, re, sys, html, math, random, unicodedata, pathlib
from collections import Counter, defaultdict
R = pathlib.Path(__file__).resolve().parent.parent
I = R / 'infografias'
WEB = 'https://fborrasumh.github.io/oraculorfir/'
GH = 'https://github.com/fborrasumh/oraculorfir/blob/main/'
PAL = ['#E4572E', '#0E8C7A', '#1F6FB2', '#C98200']
TXT = ['#C2431D', '#0B7365', '#1F6FB2', '#8F5D00']
D = json.loads((R / 'temario' / 'temas.json').read_text(encoding='utf-8'))
TEMAS = [(a, t) for a in D['asignaturas'] for t in a['temas']]
POR = {t['id']: (a, t) for a, t in TEMAS}

def E(s): return html.escape(s, quote=True)
def cita(q): return f"{q[:4]}·{int(q[5:])}"
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')
def sin_miles(s): return re.sub(r'(?<=\d)[.\s](?=\d{3})', '', s)
def num(v): return f'{v:.1f}'.replace('.', ',')
def frases(t):
    return [(h['texto'], [cita(q) for q in h['preguntas']]) for h in t['hechos']] + [(p, []) for s in t['desarrollo'] for p in s['puntos']]

# ---------- lectura y comprobación de la fuente ----------
def lee(asig):
    f = I / 'fuente' / f'{asig}.txt'
    out, err, cur = {}, [], None
    if not f.exists(): return out, err
    for ln in f.read_text(encoding='utf-8').splitlines():
        ln = ln.strip()
        if not ln: continue
        try:
            if ln[0] == '@':
                p = ln[1:].split('|')
                cur = {'id': p[0].strip(), 'cols': [x.strip() for x in p[1:]], 'n': {}, 'e': [], 'T': None}
                if cur['id'] not in POR: err.append(f'{cur["id"]}: no existe'); cur = None; continue
                if cur['id'] in out: err.append(f'{cur["id"]}: repetido')
                out[cur['id']] = cur
                fr = frases(POR[cur['id']][1]); nh = len(POR[cur['id']][1]['hechos'])
            elif cur is None: continue
            elif ln.startswith('T '):
                p = ln[2:].split('|'); cur['T'] = {'t': p[0].strip(), 'h': [x.strip() for x in p[1:]], 'r': []}
            elif ln.startswith('r '):
                p = [x.strip() for x in ln[2:].split('|')]; k = len(cur['T']['h'])
                if len(p) != k + 2: err.append(f'{cur["id"]}: fila con {len(p)} campos, se esperaban {k + 2}: {ln}'); continue
                refs = [int(x) for x in p[-1].split(',')]
                if max(refs) > len(fr) or min(refs) < 1: err.append(f'{cur["id"]}: cita fuera de rango en «{ln}» (hay {len(fr)})'); continue
                cur['T']['r'].append((p[0], p[1:-1], refs))
            elif re.match(r'[a-d]\d+=', ln):
                for x in ln.split(';'):
                    if x.strip(): k, v = x.split('=', 1); cur['n'][k.strip()] = v.strip()
            else:
                for x in ln.split(';'):
                    if not x.strip(): continue
                    m = re.fullmatch(r'\s*([a-d]\d+)>([a-d]\d+)\s+(.*?)\s+([\d,]+)\s*', x)
                    if not m: err.append(f'{cur["id"]}: no entiendo «{x}»'); continue
                    refs = [int(y) for y in m[4].split(',') if y]
                    if not refs or max(refs) > len(fr) or min(refs) < 1: err.append(f'{cur["id"]}: cita fuera de rango en «{x}» (hay {len(fr)})'); continue
                    q = sorted({c for r in refs for c in fr[r - 1][1]})
                    pts = [fr[r - 1][0] for r in refs if r > nh] or [fr[r - 1][0] for r in refs]
                    cur['e'].append({'a': m[1], 'b': m[2], 'v': m[3], 'c': 'abcd'.index(m[1][0]), 'f': pts, 'q': q, 'refs': refs})
        except Exception as ex: err.append(f'{cur and cur["id"]}: {ex} en «{ln[:90]}»')
    for k, g in out.items(): err += revisa(k, g)
    return out, err

def revisa(k, g):
    err = []; usados = {x for r in g['e'] for x in (r['a'], r['b'])}; nc = len(g['cols'])
    for x in sorted(usados - set(g['n'])): err.append(f'{k}: nodo sin definir {x}')
    for x in sorted(set(g['n']) - usados): err.append(f'{k}: nodo suelto {x} ({g["n"][x]})')
    if nc not in (3, 4): err.append(f'{k}: {nc} columnas')
    if {x[0] for x in g['n']} != set('abcd'[:nc]): err.append(f'{k}: las columnas no casan con los nodos')
    for r in g['e']:
        if r['a'][0] > r['b'][0] or r['a'] == r['b']: err.append(f'{k}: arista hacia atrás {r["a"]}>{r["b"]}')
    if len({(r['a'], r['b']) for r in g['e']}) < len(g['e']): err.append(f'{k}: arista repetida')
    if len(g['e']) < 8: err.append(f'{k}: solo {len(g["e"])} aristas')
    if not g['T'] or len(g['T']['r']) < 2: err.append(f'{k}: sin tabla')
    # cifras que no están en la ficha
    t = POR[k][1]; base = sin_miles(norm(' '.join(f for f, _ in frases(t)) + ' ' + t['nombre'] + ' ' + t['resumen']))
    filas = g['T']['r'] if g['T'] else []
    for s in list(g['n'].values()) + [r['v'] for r in g['e']] + [c for r in filas for c in [r[0]] + r[1]]:
        for n in re.findall(r'\d+(?:,\d+)?', sin_miles(s)):
            if not re.search(rf'(?<!\d){n}(?!\d)', base): err.append(f'{k}: la cifra {n} de «{s}» no está en la ficha')
    return err

# ---------- dibujo del mapa ----------
def parte(s, w):
    out = ['']
    for p in s.split():
        if out[-1] and len(out[-1]) + 1 + len(p) > w: out.append(p)
        else: out[-1] = (out[-1] + ' ' + p).strip()
    return out

def coloca(items, gap, lo, hi):
    """items: [(centro deseado, alto)] en orden. Devuelve centros sin solapes, lo más cerca posible de lo deseado."""
    if not items: return []
    blo, off, ac = [], [], 0
    for d, h in items: off.append(ac + h / 2); ac += h + gap
    for i, (d, h) in enumerate(items):
        blo.append([d - off[i], 1])
        while len(blo) > 1 and blo[-2][0] > blo[-1][0]:
            b = blo.pop(); a = blo[-1]; blo[-1] = [(a[0] * a[1] + b[0] * b[1]) / (a[1] + b[1]), a[1] + b[1]]
    base = [v for v, n in blo for _ in range(n)]; tot = ac - gap
    return [min(max(b, lo), max(lo, hi - tot)) + o for b, o in zip(base, off)]

def mapa(g, pref=''):
    nc = len(g['cols'])
    if nc == 4: W, X, LW, LX, NC, LC = 196, [10, 351, 693, 1034], 119, [219, 560, 902], 23, 17
    else: W, X, LW, LX, NC, LC = 250, [10, 495, 980], 190, [282, 767], 30, 27
    nodos = {k: parte(v, NC) for k, v in g['n'].items()}
    col = {k: 'abcd'.index(k[0]) for k in nodos}; alto = {k: 20 + 18 * len(v) for k, v in nodos.items()}
    ar = g['e']; seg = []   # tramos entre columnas contiguas; las relaciones largas pasan por puntos invisibles
    for i, r in enumerate(ar):
        a, b = r['a'], r['b']
        if col[a] == col[b]: continue
        cad = [a]
        for c in range(col[a] + 1, col[b]):
            d = f'_{i}_{c}'; col[d] = c; alto[d] = 12; cad.append(d)
        cad.append(b); seg += [(cad[j], cad[j + 1], i) for j in range(len(cad) - 1)]
    vec = defaultdict(list)
    for a, b, _ in seg: vec[a].append(b); vec[b].append(a)
    mismo = [(r['a'], r['b']) for r in ar if col[r['a']] == col[r['b']]]
    def cruces(cs):
        pos = {k: i for c in cs for i, k in enumerate(c)}; n = 0
        for c in range(nc - 1):
            s = [(pos[a], pos[b]) for a, b, _ in seg if col[a] == c]
            n += sum((s[i][0] - s[j][0]) * (s[i][1] - s[j][1]) < 0 for i in range(len(s)) for j in range(i))
        return n + sum(1.5 * (abs(pos[a] - pos[b]) - 1) for a, b in mismo)
    rnd = random.Random(7); base = [[k for k in col if col[k] == c] for c in range(nc)]; mejor = None
    for it in range(24):
        cs = [c[:] for c in base]
        if it:
            for c in cs: rnd.shuffle(c)
        for v in range(8):
            for c in (range(nc) if v % 2 == 0 else range(nc - 1, -1, -1)):
                pos = {k: i / max(1, len(cc) - 1) for cc in cs for i, k in enumerate(cc)}; ady = c - 1 if v % 2 == 0 else c + 1
                def bar(k):
                    l = [pos[x] for x in vec[k] if col[x] == ady] or [pos[x] for x in vec[k]] or [pos[k]]
                    return sum(l) / len(l)
                cs[c] = sorted(cs[c], key=bar)
        for _ in range(3):
            for c in cs:
                for i in range(len(c) - 1):
                    a = cruces(cs); c[i], c[i + 1] = c[i + 1], c[i]
                    if cruces(cs) >= a: c[i], c[i + 1] = c[i + 1], c[i]
        k = cruces(cs)
        if mejor is None or k < mejor[0]: mejor = (k, cs)
        if k == 0: break
    cs = mejor[1]
    et = [parte(r['v'], LC) for r in ar]; ah = [8 + 15 * len(x) for x in et]
    hueco = [min(col[r['a']], nc - 2) for r in ar]
    H = max([sum(alto[k] for k in c) + 13 * (len(c) - 1) for c in cs] + [sum(ah[i] + 6 for i in range(len(ar)) if hueco[i] == c) for c in range(nc - 1)] + [230]) + 14
    y0, y1 = 48, 48 + H; Y = {}
    for c in cs:
        s = (H - sum(alto[k] for k in c)) / (len(c) + 1); y = y0
        for k in c: y += s; Y[k] = y + alto[k] / 2; y += alto[k]
    for v in range(30):
        for c in (cs if v % 2 == 0 else cs[::-1]):
            des = [(sum(Y[x] for x in vec[k]) / len(vec[k]) if vec[k] else Y[k], alto[k]) for k in c]
            for k, y in zip(c, coloca(des, 13, y0, y1)): Y[k] = y
    sal, ent, P = defaultdict(list), defaultdict(list), {}   # puntos de salida y entrada de cada nodo
    for a, b, i in seg: sal[a].append((Y[b], i, 's')); ent[b].append((Y[a], i, 'e'))
    for i, r in enumerate(ar):
        if col[r['a']] == col[r['b']]:
            lado = sal if col[r['a']] < nc - 1 else ent
            lado[r['a']].append((Y[r['b']], i, 's')); lado[r['b']].append((Y[r['a']], i, 'm'))
    for d in (sal, ent):
        for k, l in d.items():
            l.sort(); p = min(13, (alto[k] - 14) / (len(l) - 1)) if len(l) > 1 else 0
            for j, (_, i, t) in enumerate(l): P[k, i, t] = Y[k] + (j - (len(l) - 1) / 2) * p
    LY = {}
    for c in range(nc - 1):
        ids = [i for i in range(len(ar)) if hueco[i] == c]; ini = {}
        for i in ids:
            r = ar[i]; s = [b for a, b, j in seg if j == i and col[a] == c]
            ini[i] = (P[r['a'], i, 's'] + (P[s[0], i, 'e'] if s else P[r['b'], i, 'm'])) / 2
        ids.sort(key=lambda i: ini[i])
        for i, y in zip(ids, coloca([(ini[i], ah[i]) for i in ids], 6, y0 - 6, y1 + 4)): LY[i] = y
    def f(v): return f'{v:.0f}'
    def curva(x0, a, x1, b): return f'C{f((x0 + x1) / 2)} {f(a)} {f((x0 + x1) / 2)} {f(b)} {f(x1)} {f(b)}'
    o = [f'<svg class="mapa" viewBox="0 0 1240 {f(y1 + 14)}" role="group" aria-label="Mapa de relaciones"><defs>']
    for c in range(nc): o.append(f'<marker id="{pref}f{c}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7.5" markerHeight="7.5" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L8 4L0 8z" fill="{PAL[c]}"/></marker>')
    o.append('</defs>')
    for c, n in enumerate(g['cols']): o.append(f'<rect x="{X[c] - 4}" y="4" width="{W + 8}" height="{f(y1 + 6)}" rx="14" fill="{PAL[c]}" opacity=".07"/><text x="{X[c] + W // 2}" y="30" text-anchor="middle" class="cb" font-size="15" fill="{TXT[c]}">{E(n)}</text>')
    for i, r in enumerate(ar):
        a, b, c, ly = r['a'], r['b'], hueco[i], LY[i]
        if col[a] == col[b]:
            ya, yb = P[a, i, 's'], P[b, i, 'm']; dd = 5 if yb > ya else -5
            xs, xl = (X[c] + W, LX[c]) if col[a] < nc - 1 else (X[nc - 1], LX[c] + LW)
            d = f'M{xs} {f(ya)}{curva(xs, ya, xl, ly - dd)}M{xl} {f(ly + dd)}{curva(xl, ly + dd, xs, yb)}'
        else:
            sg = [(p, q) for p, q, j in seg if j == i]; ys = P[a, i, 's']; ye = P[sg[0][1], i, 'e']; xs = X[c] + W
            d = f'M{xs} {f(ys)}{curva(xs, ys, LX[c], ly)}M{LX[c] + LW} {f(ly)}{curva(LX[c] + LW, ly, X[c + 1], ye)}'
            for p, q in sg[1:]: k = col[p]; d += f'L{X[k] + W} {f(Y[p])}{curva(X[k] + W, Y[p], X[k + 1], P[q, i, "e"])}'
        o.append(f'<path class="ar" data-e="{i}" d="{d}" stroke="{PAL[r["c"]]}" marker-end="url(#{pref}f{r["c"]})"/>')
    for k, l in nodos.items():
        c, y, x = col[k], Y[k], X[col[k]]
        ts = ''.join(f'<tspan x="{x + W // 2}" y="{y - 9 * (len(l) - 1) + 18 * j + 5:.1f}">{E(s)}</tspan>' for j, s in enumerate(l))
        o.append(f'<g class="nd" data-n="{k}" tabindex="0" role="button" aria-label="{E(g["n"][k])}"><rect x="{x}" y="{f(y - alto[k] / 2)}" width="{W}" height="{alto[k]}" rx="11" stroke="{PAL[c]}"/><text text-anchor="middle" font-size="14.5">{ts}</text></g>')
    for i, r in enumerate(ar):
        x, t = LX[hueco[i]], LY[i] - ah[i] / 2
        ts = ''.join(f'<tspan x="{x + LW // 2}" y="{f(t + 15.5 + 15 * j)}">{E(s)}</tspan>' for j, s in enumerate(et[i]))
        punto = f'<circle cx="{x + LW - 2}" cy="{f(t + 2)}" r="4.5" class="mir"/>' if r['q'] else ''
        o.append(f'<g class="et" data-e="{i}" tabindex="0" role="button" aria-label="{E(g["n"][r["a"]])} {E(r["v"])} {E(g["n"][r["b"]])}"><rect x="{x}" y="{f(t)}" width="{LW}" height="{ah[i]}" rx="8" stroke="{PAL[r["c"]]}"/><text text-anchor="middle" font-size="12.5">{ts}</text>{punto}</g>')
    return ''.join(o) + '</svg>', mejor[0]

# ---------- conexiones entre temas: conceptos poco frecuentes que comparten ----------
GEN = set('''fuera dentro lejos lejano cercano cercana cuarto cuatro principio producto fraccion serie series paralelo natural simetrico correccion cambian limites cargas crece bajan limita evita manda entero impar extremo caliente calienta
circulo lados cuadrados gramo palabras vectores ecuacion ecuaciones funciones parametros constantes dimension dimensiones distinto distintos cualquier cualquier_punto pesado ligero ligado uniforme clasico optico aparente estrecha recibida
aplicada reales real complejo compleja totales relativa eficaz seleccion entrada salida deposito cadena cadenas interna doble triplica superficie distancia alturas curvas barra cinetica recorrido caida combinaciones temporal elemento integra bloque
efectiva transferida depositada imagen imagenes producción produccion medio intensidad espacio conmuta sistemas reparto tamano cristalina invertida
paciente pacientes enfermera enfermeras enfermero enfermeria enfermedad enfermedades cuidado cuidados tratamiento diagnostico diagnosticos valoracion valorar riesgo riesgos salud persona personas intervencion intervenciones
prevencion control tecnica tecnicas tipo tipos fase fases grado grados nivel niveles menos mayor menor mayores antes despues durante sobre entre desde hasta cuando datos objetivo objetivos actividad actividades general edad horas
semanas meses minutos signos signo sintomas sintoma grave graves leve moderada moderado aumento aumenta aumentar disminuye disminucion alteracion alteraciones perdida normal primera primer primero segunda segundo tercera principal
principales forma formas causa causas factores factor posible medidas medida evitar vigilar administrar administracion dosis segun decreto articulo derecho derechos modelo teoria proceso procesos clinica clinico familia tiene tienen
familiar atencion servicio servicios profesional profesionales equipo grupo grupos resultado resultados funcion sistema necesidad necesidades problema problemas respuesta informacion educacion programa planificacion estado hacer
adulto adultos mujer mujeres hombre hombres ninos aguda agudo cronica cronico elevada mejor mejorar presion nunca siempre dolor cambio cambios evaluacion evalua escala escalas indice cuestionario puede pueden deben otras otros
sangre posicion centro minima maximo minimo maxima primaria secundaria terciaria inicial precoz tardia tardio completa completo total parcial conducta conductas social sociales mental fisica fisico cuerpo donde estos estas todos
ausencia presencia capacidad cantidad numero tiempo valor valores escaso continua continuo diaria diario temprana progresiva calidad relacion comunicacion trabajo ambiente entorno elementos conocimiento contacto sirve incluir
simple multiple directa directo indirecta propio propia espanola espana nacional autonoma comunidad manual aplicar aplica define mide incluye produce exige permite indica requiere depende central local activa activo mantener
desarrollo refuerzo situacion situaciones hospital domicilio tejido color aparece rapida rapido lenta lento organos organo apoyo seguridad adecuada especial especiales basica basicas basico basicos llamada segura seguro cerca
mejora reduce retirar revisar buscar iniciar elegir ayuda nuevo nueva nuevos altos bajos debajo encima lateral abierta cerrada libre ideal union mixta mixto igual menudo hechos lugar parte partes orden plazo comun comunes
interno largo larga prueba positivo positiva negativo negativa curva alarga derecha izquierda centro centros vecinos quimica quimico reaccion molecular moleculares caracter movimiento transferencia terminos pequena pequeno grande acceso estructura
primario varios regla fragmento avanza productos vuelta fuente metodos campo angular estados propiedades supera probabilidad efecto celular inversa rompe media velocidad constante funcionales reconocimiento referencia libres
aislado orientacion contraste medias corriente exceso estacionaria universal ascenso limite blanco termica saliente sensible debiles duros blandos componentes coeficiente mecanismos etapa camara detiene organizacion falla unidad pared
circular sitio momento mezcla matriz muestras lineal preparacion paralelas analisis controlado angulo plano giran filtro calor calentamiento organica inorganico concentracion disolucion junto enlace enlaces compuesto compuestos sustancia sustancias
inerte triple hueco catalisis senal extraccion fuerzas electronica electronico atomo atomos molecula moleculas error errores diluir cociente retencion eficacia aparato desviacion'''.split())
def terminos(s):
    p = re.findall(r'[a-z0-9ñ]+', norm(s))
    u = {x for x in p if len(x) >= 5 and x not in GEN and not x[0].isdigit()}
    return u | {f'{a} {b}' for a, b in zip(p, p[1:]) if len(a) >= 5 and len(b) >= 5 and not a[0].isdigit() and not b[0].isdigit() and (a not in GEN and b not in GEN)}

def conexiones(G):
    tn = {k: set().union(*[terminos(x) for x in list(g['n'].values()) + [POR[k][1]['nombre']]]) for k, g in G.items()}
    tf = {t['id']: [(f, terminos(f)) for f, _ in frases(t)] for _, t in TEMAS}
    tt = {k: set().union(*[x for _, x in v]) for k, v in tf.items()}
    df = Counter(x for v in tt.values() for x in v); N = len(TEMAS); C = {}
    for k in G:
        c = []; propia = POR[k][0]['id']
        for j in G:
            com = [x for x in tn[k] & tt[j] if df[x] <= 28] if j != k else []
            if not com: continue
            pun = {x: math.log(N / df[x]) * (1.7 if x in tn[j] else 1) * (1.2 if ' ' in x else 1) for x in com}
            best = sorted(pun, key=lambda x: (-pun[x], x)); x = best[0]
            fr = min((f for f, z in tf[j] if x in z), key=lambda f: (len(f) > 170, abs(len(f) - 95)))
            c.append((sum(pun[x] * w for x, w in zip(best, (1, .5, .3, .2))), j, x, fr))
        c.sort(reverse=True); sel = []
        for s, j, x, fr in c:
            if len(sel) == 5 or (s < 4.3 and len(sel) >= 2): break
            if sum(z[1] == x for z in sel) >= 2: continue
            if POR[j][0]['id'] == propia and sum(POR[z[0]][0]['id'] == propia for z in sel) >= 3: continue
            m = re.search(r'\W+'.join(re.escape(p) for p in x.split()), norm(fr))
            y = fr[m.start():m.end()] if m and len(norm(fr)) == len(fr) else x
            sel.append((j, x, y if y.isupper() else y[0].lower() + y[1:], fr))
        C[k] = sel
    return C

# ---------- páginas ----------
def cuerpo(k, G, C, ant=None, sig=None, imp=False):
    a, t = POR[k]; g = G[k]; svg, cr = mapa(g, f'{k}-' if imp else ''); mx = max(t['por_anio']) or 1; fr = frases(t); T = g['T']
    def u(j): return f'#{j}' if imp else f'{j}.html'
    barras = ''.join(f'<i style="height:{4 + round(22 * v / mx)}px"{" class=on" if v else ""} title="{y}: {v}"></i>' for y, v in zip(D['anios'], t['por_anio']))
    cab = ''.join(f'<th scope="col">{E(x)}</th>' for x in T['h'])
    tabla = f'<h2>{E(T["t"])}</h2><table><thead><tr><td></td>{cab}</tr></thead><tbody>'
    for n, cs, rf in T['r']:
        cel = ''.join('<td class="no">—</td>' if c in ('-', '—', '') else f'<td>{E(c)}</td>' for c in cs)
        tabla += f'<tr title="{E(" · ".join(fr[i - 1][0] for i in rf))}"><th scope="row">{E(n)}</th>{cel}</tr>'
    tabla += '</tbody></table>'
    cx = ''.join(f'<a class="cx" href="{u(j)}"><b>{E(POR[j][1]["nombre"])}</b><span>{E(POR[j][0]["nombre"])}</span><em>{E(y)}</em><p>{E(f)}</p></a>' for j, _, y, f in C[k])
    vu = [(j, z[2]) for j in C for z in C[j] if z[0] == k and j not in [q[0] for q in C[k]]][:6]
    if vu: cx += '<p class="vu"><b>También enlazan aquí:</b> ' + ', '.join(f'<a href="{u(j)}">{E(POR[j][1]["nombre"])}</a> ({E(y)})' for j, y in vu) + '</p>'
    he = ''
    for i, h in enumerate(t['hechos'], 1):
        es = ','.join(str(n) for n, r in enumerate(g['e']) if i in r['refs'])
        he += '<li>' + (f'<span class="en" data-es="{es}" tabindex="0" role="button">' if es else '<span>') + f'{E(h["texto"])}</span> <small>{" ".join(cita(q) for q in h["preguntas"])}</small></li>'
    lista = ''.join(f'<li><b>{E(g["n"][r["a"]])}</b> <i style="color:{TXT[r["c"]]}">{E(r["v"])}</i> <b>{E(g["n"][r["b"]])}</b></li>' for r in g['e'])
    largo = sum(len(h['texto']) for h in t['hechos']); cl = ' class="m3"' if largo > 1900 else ' class="m2"' if largo > 1450 else ' class="m1"' if largo > 1100 else ''
    s = '' if imp else '<nav class="top"><a href="../index.html">← Todas las infografías</a><button onclick="print()">Imprimir en A4</button></nav>\n'
    s += f'<header><div><p class="as">{E(a["nombre"])}</p><h1>{E(t["nombre"])}</h1><p class="re">{E(t["resumen"])}</p></div>\n'
    s += f'<div class="da"><b>{t["preguntas"]}</b> {"pregunta" if t["preguntas"] == 1 else "preguntas"} en <b>{t["anios_con_pregunta"]}</b> de {len(D["anios"])} exámenes<br>Previsión 2027: <b>{num(t["prevision"])}</b> · tendencia: <b>{E(t["tendencia"])}</b><div class="ba" role="img" aria-label="Preguntas por año">{barras}</div><div class="ej"><span>{D["anios"][0]}</span><span>{D["anios"][-1]}</span></div></div></header>\n'
    s += f'<main{cl}><section class="pan" aria-label="Mapa de relaciones"><p class="ley"><span><i></i>Relación ya preguntada en el RFIR</span><span class="solo">Toca un concepto o un enlace para ver su explicación</span></p>\n<div class="sc">{svg}</div>'
    if not imp: s += f'<div id="det" aria-live="polite"><p class="ay">Elige un concepto del mapa: verás con qué se relaciona, la frase del temario que lo explica y las preguntas oficiales.</p></div>\n<details><summary>Leer las relaciones como lista</summary><ul id="li">{lista}</ul></details>'
    s += f'</section>\n<div class="dos"><div class="izq"><section class="pan">{tabla}</section><section><h2>Conecta con otros temas</h2><div class="cxs">{cx}</div></section></div><section class="pan"><h2>Lo que pregunta el RFIR</h2><ul class="he">{he}</ul></section></div>\n'
    if not imp:
        s += '<nav class="nv">' + (f'<a href="{ant}.html">← {E(POR[ant][1]["nombre"])}</a>' if ant else '<span></span>') + (f'<a href="{sig}.html">{E(POR[sig][1]["nombre"])} →</a>' if sig else '<span></span>') + '</nav>'
    s += '</main>\n<footer>' + (f'<b><a href="#indice">Índice</a> · <a href="{WEB}infografias/temas/{k}.html">Ver esta infografía en la web</a></b> · ' if imp else '')
    s += f'Contenido: temario de <a href="{WEB}temario/">OráculoRFIR</a> (<a href="{GH}temario/{a["id"]}/{k}.md">ficha del tema</a>). Cita = año·número de pregunta. Un guion indica que la ficha no recoge el dato. Relaciones redactadas con IA: contrástalas con la bibliografía.'
    return s + ('' if imp else f' <span class="solo"><a href="{WEB}?tema={k}">Practicar este tema</a></span>') + '</footer>', cr

EXTRA = '@media print{.m1 .he{font-size:8.5px}.m2 .he{font-size:7.9px}.m3 .he{font-size:7.3px}.m2 .he small,.m3 .he small{font-size:7px}}\n'
ICSS = ('.hoja{break-before:page}#indice h1{font:800 21px var(--d);margin:0 0 4px}#indice .pr{font-size:9.5px;color:var(--steel);margin:0 0 8px}.lis{columns:4;column-gap:18px}.lis h2{font:700 11.5px var(--d);color:#B93E19;margin:7px 0 3px;break-after:avoid}'
        '.lis p{display:grid;grid-template-columns:1fr auto auto;gap:7px;margin:0;font-size:8.2px;line-height:1.25;padding:2px 0;border-bottom:.5px solid var(--line);break-inside:avoid}.lis a{text-decoration:none}.lis .w{color:#1F6FB2;text-decoration:underline}')
def cabecera(tit, desc, css):
    return ('<!DOCTYPE html>\n<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n'
            f'<title>{E(tit)}</title>\n<meta name="description" content="{E(desc)}">\n<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
            '<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700;12..96,800&family=Instrument+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">\n'
            f'<style>\n{css}</style></head><body>')

def lista_frases(ids):
    for a, t in TEMAS:
        if a['id'] in ids or t['id'] in ids:
            print(f"\n@{t['id']} {t['nombre']}"); nh = len(t['hechos'])
            for i, (f, _) in enumerate(frases(t), 1): print(('--\n' if i == nh + 1 else '') + f'{i} {f}')

def main():
    if '--frases' in sys.argv: return lista_frases(sys.argv[sys.argv.index('--frases') + 1:])
    G, err = {}, []
    for a in D['asignaturas']:
        g, e = lee(a['id']); G.update(g); err += e
    if err: print('\n'.join(err)); sys.exit(f'{len(err)} avisos')
    faltan = [t['id'] for _, t in TEMAS if t['id'] not in G]
    if faltan and '--parcial' not in sys.argv: sys.exit(f'Faltan {len(faltan)} temas: ' + ' '.join(faltan))
    orden = [t['id'] for _, t in TEMAS if t['id'] in G]; C = conexiones(G)
    css = (I / 'plantilla' / 'tema.css').read_text(encoding='utf-8') + EXTRA; js = (I / 'plantilla' / 'tema.js').read_text(encoding='utf-8')
    (I / 'temas').mkdir(exist_ok=True)
    imp, cruces = [], {}
    for i, k in enumerate(orden):
        a, t = POR[k]; s, cruces[k] = cuerpo(k, G, C, orden[i - 1] if i else None, orden[i + 1] if i + 1 < len(orden) else None)
        d = json.dumps({'n': G[k]['n'], 'e': [{x: r[x] for x in 'abvcfq'} for r in G[k]['e']]}, ensure_ascii=False).replace('</', '<\\/')
        pag = cabecera(f'{t["nombre"]} · Infografía OráculoRFIR', f'Mapa de relaciones para el RFIR: {t["nombre"]} ({a["nombre"]}).', css) + f'<div class="in">\n{s}</div>\n<script>\nconst D={d},{js}</script></body></html>\n'
        (I / 'temas' / f'{k}.html').write_text(pag, encoding='utf-8')
        imp.append(f'<div class="in hoja" id="{k}">{cuerpo(k, G, C, imp=True)[0]}</div>')
    ind = []
    for a in D['asignaturas']:
        ts = []
        for t in a['temas']:
            if t['id'] not in G: continue
            g = G[t['id']]; txt = norm(' '.join(list(g['n'].values()) + [h['texto'] for h in t['hechos']] + [c for r in g['T']['r'] for c in [r[0]] + r[1]]))
            ts.append({'id': t['id'], 'n': t['nombre'], 'p': t['prevision'], 'r': len(g['e']), 'x': len(C[t['id']]), 'c': ' '.join(dict.fromkeys(w for w in re.findall(r'[a-z0-9ñ]+', txt) if len(w) > 1))})
        if ts: ind.append({'id': a['id'], 'n': a['nombre'], 't': ts})
    rel = sum(len(g['e']) for g in G.values()); mil = f'{rel:,}'.replace(',', '.')
    (I / 'index.html').write_text((I / 'plantilla' / 'indice.html').read_text(encoding='utf-8').replace('__TEMAS__', str(len(G))).replace('__REL__', mil).replace('__DATOS__', json.dumps(ind, ensure_ascii=False)), encoding='utf-8')
    fp = I / '_paginas.json'; pag = json.loads(fp.read_text()) if fp.exists() else {}   # lo escribe infografias_pdf.py
    li = ''
    for a in ind:
        li += f'<h2>{E(a["n"])}</h2>' + ''.join(f'<p><a href="#{t["id"]}">{E(t["n"])}</a><b>{pag.get(t["id"], "000")}</b><a class="w" href="{WEB}infografias/temas/{t["id"]}.html">web</a></p>' for t in a['t'])
    ix = f'<div id="indice"><h1>Infografías RFIR · Índice</h1><p class="pr">{len(G)} infografías a partir del temario de <a href="{WEB}">OráculoRFIR</a>. Pulsa un tema para ir a su página, o «web» para abrir su versión interactiva. Índice en línea: <a href="{WEB}infografias/">fborrasumh.github.io/oraculorfir/infografias/</a>. Relaciones redactadas con IA: contrástalas con la bibliografía.</p><div class="lis">{li}</div></div>'
    (I / '_imprimir.html').write_text(cabecera('Infografías RFIR · OráculoRFIR', 'Todas las infografías', css + ICSS) + ix + ''.join(imp) + '</body></html>', encoding='utf-8')
    print(f'{len(G)} infografías · {rel} relaciones · {sum(1 for g in G.values() for r in g["e"] if r["q"]) / max(1, rel):.0%} ya preguntadas · conexiones por tema {sum(map(len, C.values())) / max(1, len(C)):.1f} · más cruces: {sorted(cruces.items(), key=lambda x: -x[1])[:4]}')

if __name__ == '__main__': main()

"""Build colombia_tax/fuentes/articulos.jsonl (+ articulos_publicable.jsonl without editorial notes).
Usage: python -I build_corpus.py BASE_DIR   (BASE_DIR = .../colombia_tax)
Prerequisites (run in this order, all stdlib):
  extract_et.py raw derived derived/et_all.jsonl ; html2lines.py for the UVT/NIIF/PUC html files (see README)."""
import sys, os, re, json, datetime

base = sys.argv[1]
RAW = 'fuentes/raw/'
D = os.path.join(base, 'fuentes', 'derived')
def rd(p): return open(os.path.join(base, p), encoding='utf-8').read()
def fecha(rawrel):
    t = os.path.getmtime(os.path.join(base, rawrel))
    return datetime.datetime.fromtimestamp(t).astimezone().isoformat(timespec='seconds')
out = []
def add(**k):
    k.setdefault('notas', ''); out.append(k)

# ---------------- ET ----------------
ET_URL = 'http://www.secretariasenado.gov.co/senado/basedoc/'
def parts(a):
    m = re.match(r'^(\d+)(?:-(\w+))?$', a); return (int(m.group(1)), m.group(2)) if m else (None, None)
def tema_et(a):
    b, s = parts(a)
    if b is None: return None
    if a in ('206','241','242','387','388','592','593','594','594-1','594-2','594-3') or 329 <= b <= 355: return 'renta_pn'
    if a in ('868', '868-1'): return 'uvt'
    if 365 <= b <= 419: return 'retencion'
    if 420 <= b <= 512 and not (b == 512 and s): return 'iva'
    return None
TABLAS = {  # manual transcription of the GIF tables (Senado publishes these tables only as images)
 '241': ('estatuto_tributario_obj_20.gif', 'Rangos en UVT (Desde / hasta) | Tarifa marginal | Impuesto: 0-1090: 0% -> 0; >1090-1700: 19% -> (Base Gravable en UVT menos 1090 UVT) x 19%; >1700-4100: 28% -> (Base Gravable en UVT menos 1700 UVT) x 28% + 116 UVT; >4100-8670: 33% -> (Base Gravable en UVT menos 4100 UVT) x 33% + 788 UVT; >8670-18970: 35% -> (Base Gravable en UVT menos 8670 UVT) x 35% + 2296 UVT; >18970-31000: 37% -> (Base Gravable en UVT menos 18970 UVT) x 37% + 5901 UVT; >31000 en adelante: 39% -> (Base Gravable en UVT menos 31000 UVT) x 39% + 10352 UVT'),
 '383': ('estatuto_tributario_obj_37.gif', 'Rango en UVT (Desde / Hasta) | Tarifa marginal | Retención en la fuente: >0-95: 0,0% -> 0; >95-150: 19,0% -> (Ingreso laboral gravado expresado en UVT menos 95 UVT)*19%; >150-360: 28,0% -> (Ingreso laboral gravado expresado en UVT menos 150 UVT)*28%+10 UVT; >360-640: 33,0% -> (Ingreso laboral gravado expresado en UVT menos 360 UVT)*33%+69 UVT; >640-945: 35,0% -> (Ingreso laboral gravado expresado en UVT menos 640 UVT)*35%+162 UVT; >945-2300: 37,0% -> (Ingreso laboral gravado expresado en UVT menos 945 UVT)*37%+268 UVT; >2300 en adelante: 39,0% -> (Ingreso laboral gravado expresado en UVT menos 2300 UVT)*39%+770 UVT'),
}
seen = {}; derog = []; dups = []
for l in open(os.path.join(D, 'et_all.jsonl'), encoding='utf-8'):
    r = json.loads(l); a = r['articulo']; t = tema_et(a)
    if t is None: continue
    if not r['texto'].strip():
        derog.append((a, r['notas'])); continue
    if a in seen: dups.append(a); continue
    seen[a] = 1
    notas = r['notas']
    if r['tachado']: notas = (notas + ' [TEXTO TACHADO EN LA FUENTE (derogado/inexequible), omitido de `texto`]: ' + r['tachado']).strip()
    rec = dict(id='ET-' + a, fuente='Estatuto Tributario', tema=t, articulo=a, titulo=r['titulo'], texto=r['texto'], notas=notas,
               url=ET_URL + r['archivo'].split('secretariasenado.gov.co_senado_basedoc_')[1] + '#' + a, fecha_consulta=fecha(RAW + r['archivo']),
               archivo_raw=RAW + r['archivo'], uso_publico='permitido')
    if a in TABLAS:
        rec['tabla_imagen'] = TABLAS[a][0]; rec['tabla_transcrita_manual'] = TABLAS[a][1]
    add(**rec)
json.dump({'derogados_excluidos': derog, 'duplicados_omitidos': dups}, open(os.path.join(D, 'et_excluidos.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---------------- UVT ----------------
UVT = [('0187_2023', 2024, 'Resolución DIAN 000187 de 2023', '2023-11-28', 47065),
       ('0193_2024', 2025, 'Resolución DIAN 000193 de 2024', '2024-12-04', 49799),
       ('0238_2025', 2026, 'Resolución DIAN 000238 de 2025', '2025-12-15', 52374)]
for n, y, nombre, fres, val in UVT:
    raw = RAW + 'normograma.dian.gov.co_dian_compilacion_docs_resolucion_dian_%s.htm' % n
    L = rd('fuentes/derived/uvt_%s.txt' % n).split('\n')
    s = next(i for i, x in enumerate(L) if re.match(r'RESOLUCI.N 0*\d+ DE', x))
    e = next(i for i, x in enumerate(L) if x.startswith('Compilación Jurídica DIAN') and i > s)
    body = [x for x in L[s:e] if x not in ('Resumen de Notas de Vigencia', 'Notas de Vigencia', 'Legislación Anterior', 'Notas del Editor')]
    texto = '\n'.join(body)
    fij = next(x for x in L if re.search(r'Fijar en [a-z ]+pesos', x))
    sent = re.search(r'Fijar en .*?año %d"?\.' % y, fij).group(0)
    assert ('%s' % format(val, ',').replace(',', '.')) in sent, (n, sent)
    add(id='UVT-%d' % y, fuente=nombre, tema='uvt', articulo='1', titulo='Valor de la UVT para el año %d: $%s' % (y, format(val, ',').replace(',', '.')),
        texto=texto, notas='', url='https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_%s.htm' % n,
        fecha_consulta=fecha(raw), archivo_raw=raw, uso_publico='permitido', anio_uvt=y, valor_uvt_pesos=val, fecha_resolucion=fres, frase_literal_valor=sent)

# ---------------- NIIF pymes ----------------
raw = RAW + 'funcionpublica.gov.co_eva_gestornormativo_norma.php_i=74535.html'
L = rd('fuentes/derived/anexo2_2420_html.txt').split('\n')
WANT = {2, 3, 4, 5, 10, 11, 13, 17, 23, 29}
secs = {}; cur = None; sec = None; sub = ''
PN = re.compile(r'^(\d{1,2})\.(\d{1,2}[A-Z]?)(?:\s+(.*))?$')
last = {}
paras = []  # [sec, num, title, lines]
end_idx = next(i for i, x in enumerate(L) if 'son propiedad de la Fundación IFRS' in x)
i = 0
while i < end_idx:
    x = L[i]
    if x == 'Sección' and i + 2 < len(L) and re.fullmatch(r'\d{1,2}', L[i + 1]):
        sec = int(L[i + 1]); j = i + 2; tl = [L[j]]; j += 1
        while j < i + 5 and not L[j].startswith(('Alcance', 'Introducción')) and not PN.match(L[j]) and len(L[j]) < 50 and not L[j].startswith('Esta '):
            tl.append(L[j]); j += 1
        secs[sec] = ' '.join(tl); cur = None; i += 3; continue
    if x.startswith('Apéndice') or x.startswith('Glosario') or x == 'Tabla':
        cur = None
    m = PN.match(x)
    ok = False
    if sec in WANT and m and int(m.group(1)) == sec:
        mn = int(re.match(r'\d+', m.group(2)).group(0)); letter = m.group(2)[len(str(mn)):]
        # accept only a plausible next paragraph number (line-start cross references like "2.27 a 2.32." are rejected)
        ok = (mn - last.get(sec, 0) in (1, 2, 3, 4)) or (letter and mn == last.get(sec, 0)) or (last.get(sec, 0) == 0 and mn <= 2)
        rest = m.group(3) or ''
        if rest and not (rest[0].isupper() or rest[0] in '("¿'): ok = False   # cross-reference such as '2.27 a 2.32.'
        if ok and not letter: last[sec] = mn
    if ok:
        cur = [sec, m.group(1) + '.' + m.group(2), secs[sec], [m.group(3)] if m.group(3) else []]; paras.append(cur); i += 1; continue
    if cur is not None: cur[3].append(x)
    i += 1
glos_idx = None
n_niif = 0
for sec_, num, title, lines in paras:
    # trailing heading lines (short, no closing punctuation) belong to the NEXT paragraph, not this one
    heads = []
    while lines and len(lines[-1]) < 60 and not re.search(r'[.:;)]$', lines[-1]) and not re.fullmatch(r'\(\w+\)', lines[-1]) and len(heads) < 3:
        heads.insert(0, lines.pop())
    texto = ' '.join(lines).strip()
    if not texto: continue
    add(id='NIIF-PYMES-' + num, fuente='NIIF para pymes (Decreto 2420/2015 Anexo 2)', tema='niif_pymes', articulo=num,
        titulo='Sección %d %s' % (sec_, title), texto=texto,
        notas='Texto del Anexo 2 original (2015) tal como lo publica Función Pública; paso de líneas unidas con espacios. Vigencia: ver README (Anexo 2 fue sustituido por el Anexo Técnico Compilatorio No. 2 del Decreto 2483/2018 según fuentes secundarias, sin verificar).',
        url='https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=74535', fecha_consulta=fecha(raw), archivo_raw=raw, uso_publico='dudoso')
    n_niif += 1

# ---------------- PUC ----------------
raw = RAW + 'gestornormativo.creg.gov.co_gestor_entorno_docs_decreto_2650_1993.htm'
L = rd('fuentes/derived/decreto2650.txt').split('\n')
cs = next(i for i, x in enumerate(L) if x.startswith('CODIGO DENOMINACION')) + 1
starts = [i for i in range(2, len(L)) if re.match(r'^\d{4} \S', L[i]) and re.match(r'^\d{2} \S', L[i - 1]) and re.match(r'^\d\. \S', L[i - 2])]
ds = starts[0]
cat = {}  # code -> name
rng = {}  # code -> "240801 a 240898" style subaccount ranges
cl = []
for x in L[cs:ds - 4]:
    if re.match(r'^\d', x) or not cl: cl.append(x)
    else: cl[-1] += ' ' + x      # continuation of a wrapped annotation
for x in cl:
    m = re.match(r'^(\d{6}) [aA] (\d{6})', x)
    if m: rng[m.group(1)[:4]] = '%s a %s' % (m.group(1), m.group(2)); continue
    m = re.match(r'^(\d{1,6}) (\S.*)$', x)
    if m:
        code = m.group(1); name = re.sub(r'\s*<.*$', '', m.group(2)).strip()
        if code not in cat: cat[code] = name
tema = 'puc'; URL = 'https://gestornormativo.creg.gov.co/gestor/entorno/docs/decreto_2650_1993.htm'
blocks = {}
for k, st in enumerate(starts):
    code = L[st][:4]
    en = starts[k + 1] - 3 if k + 1 < len(starts) else len(L)
    body = [x for x in L[st + 1:en] if x not in ('Notas de Vigencia', 'Legislación Anterior', 'Notas del Editor', 'CLASE', 'GRUPO', 'CUENTA')]
    # stop at the footer of the page for the last block
    for j, x in enumerate(body):
        if x.startswith('Comisión de Regulación de Energía y Gas CREG') or x == 'autor': body = body[:j]; break
    if code not in blocks and body: blocks[code] = '\n'.join(body)
for code in sorted(cat, key=lambda c: (len(c), c)):
    if len(code) not in (1, 2, 4): continue
    name = cat[code]
    kids = [c for c in cat if len(c) == (len(code) + 2 if len(code) < 4 else 6) and c.startswith(code)] if len(code) != 1 else [c for c in cat if len(c) == 2 and c.startswith(code)]
    kids.sort()
    if len(code) == 4 and code in blocks: texto = blocks[code]; tipo = 'cuenta_con_descripcion_y_dinamica'
    else: texto = '%s %s' % (code, name); tipo = {1: 'clase', 2: 'grupo', 4: 'cuenta_catalogo'}[len(code)]
    notas = ''
    if tipo.startswith('cuenta_con'):
        tl = texto.split(chr(10)); k = 0; ann = []
        while k < len(tl) and tl[k].startswith('<'):
            while True:
                ann.append(tl[k]); k += 1
                if '>' in ann[-1] or k >= len(tl): break
        texto = chr(10).join(tl[k:]); notas = ' '.join(ann)
    rec = dict(id='PUC-' + code, fuente='PUC Decreto 2650/1993', tema=tema, articulo=code, titulo=name, texto=texto,
               notas=notas, url=URL, fecha_consulta=fecha(raw), archivo_raw=raw, uso_publico='dudoso', tipo_registro=tipo,
               contenido_catalogo=['%s %s' % (c, cat[c]) for c in kids] + ([rng[code]] if code in rng else []))
    add(**rec)

# ---------------- write ----------------
bad = [r['id'] for r in out if not r['texto'].strip()]
assert not bad, bad
ids = [r['id'] for r in out]; assert len(ids) == len(set(ids)), [i for i in ids if ids.count(i) > 1][:5]
with open(os.path.join(base, 'fuentes', 'articulos.jsonl'), 'w', encoding='utf-8') as f:
    for r in out: f.write(json.dumps(r, ensure_ascii=False) + '\n')
with open(os.path.join(base, 'fuentes', 'articulos_publicable.jsonl'), 'w', encoding='utf-8') as f:
    for r in out:
        if r['uso_publico'] != 'permitido': continue
        q = dict(r); q['notas'] = ''; f.write(json.dumps(q, ensure_ascii=False) + '\n')
import collections
print(collections.Counter(r['tema'] for r in out)); print('NIIF paras', n_niif, 'derog', len(derog), 'dups', dups)

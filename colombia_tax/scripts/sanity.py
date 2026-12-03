"""Sanity checks. Usage: python -I sanity.py BASE_DIR"""
import sys, os, json, random, collections, re
base = sys.argv[1]
R = [json.loads(l) for l in open(os.path.join(base, 'fuentes', 'articulos.jsonl'), encoding='utf-8')]
print('total', len(R)); print(collections.Counter(r['tema'] for r in R))
print('empty texto:', [r['id'] for r in R if not r['texto'].strip()])
print('missing fields:', [r['id'] for r in R if any(k not in r for k in ('id','fuente','tema','articulo','titulo','texto','notas','url','fecha_consulta','archivo_raw','uso_publico'))])
print('raw files missing:', [r['id'] for r in R if not os.path.exists(os.path.join(base, r['archivo_raw']))][:5])
random.seed(7)
et = [r for r in R if r['id'].startswith('ET-')]
for r in random.sample(et, 5):
    d = open(os.path.join(base, 'fuentes', 'derived', os.path.basename(r['archivo_raw']).replace('.html', '.txt')), encoding='utf-8').read()
    d = re.sub(r'\s+', ' ', d)
    s = re.sub(r'\s+', ' ', r['texto'][:200])
    print(r['id'], '| first200:', s[:120].replace('\n', ' '), '...', '| FOUND in derived text:', s in d)
# independent check: strip tags from the raw HTML with a regex (no parser) and look for the first 80 chars
import html
for r in random.sample(et, 5):
    t = open(os.path.join(base, r['archivo_raw']), encoding='latin-1').read()
    t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', t)))
    s = re.sub(r'\s+', ' ', r['texto'][:80])
    print('raw-check', r['id'], s in t)

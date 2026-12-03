"""Parse Senado basedoc Estatuto Tributario HTML pages into one record per article.
Usage: python -I extract_et.py RAW_DIR DERIVED_DIR OUT_ALL_JSONL
Stdlib only. Reads ISO-8859-1 HTML. Does not execute anything from the files."""
import sys, re, json, os, glob
from html.parser import HTMLParser

ART_RE = re.compile(r'^\s*ART[IÍ]CULO\s+(\S+?)\.?\s*(?:\.|$|\s)\s*(.*)$', re.S | re.I)

class P(HTMLParser):
    BLOCK = {'p', 'div', 'br', 'tr', 'li', 'table'}
    SKIP = {'script', 'style', 'select', 'head', 'option', 'title'}
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.items = []          # ('art', num, title) | ('sec', name, text) | ('text', s) | ('struck', s)
        self.skip = 0
        self.struck = 0
        self.in_bm = False
        self.bm_name = None
        self.bm_text = []
        self.bm_plain = False
        self.in_enc = 0
        self.skip_p = 0
        self.stop = False
        self.pstack = []
    def handle_comment(self, d):
        if 'Fin documento' in d: self.stop = True
    def handle_starttag(self, tag, attrs):
        if self.stop: return
        a = dict(attrs)
        cls = (a.get('class') or '')
        if tag in self.SKIP: self.skip += 1; return
        if tag == 'a' and (cls == 'bookmarkaj' or ('name' in a and 'href' not in a and not self.in_bm)):
            self.in_bm = True; self.bm_plain = (cls != 'bookmarkaj'); self.bm_name = a.get('name'); self.bm_text = []; return
        if tag == 'a' and cls == 'caja_vja_encabezado':
            self.in_enc += 1; return
        if tag == 'p' and cls == 'antsig': self.skip_p += 1
        if tag == 's': self.struck += 1
        if tag == 'img' and 'graficas' in (a.get('src') or ''):
            self.items.append(('text', ' [IMAGEN: %s] ' % os.path.basename(a['src'])))
        if tag in self.BLOCK: self.items.append(('text', '\n'))
    def handle_endtag(self, tag):
        if self.stop: return
        if tag in self.SKIP: self.skip = max(0, self.skip - 1); return
        if tag == 'a' and self.in_bm:
            self.in_bm = False
            txt = ' '.join(''.join(self.bm_text).split())
            m = ART_RE.match(txt)
            if m: self.items.append(('art', m.group(1), m.group(2).strip()))
            elif self.bm_plain: self.items.append(('text', txt + ' '))
            else: self.items.append(('sec', self.bm_name, txt))
            return
        if tag == 'a' and self.in_enc: self.in_enc -= 1; return
        if tag == 'p' and self.skip_p: self.skip_p -= 1
        if tag == 's': self.struck = max(0, self.struck - 1)
        if tag in self.BLOCK: self.items.append(('text', '\n'))
    def handle_data(self, d):
        if self.stop or self.skip or self.in_enc or self.skip_p: return
        if self.in_bm: self.bm_text.append(d); return
        self.items.append(('struck' if self.struck else 'text', d))

ANN_RE = re.compile(r'<[^<>]*>')

def clean_lines(s):
    out = []
    for ln in s.split('\n'):
        ln = ' '.join(ln.replace('\xa0', ' ').split())
        if ln: out.append(ln)
    return '\n'.join(out)

def parse_file(path):
    html = open(path, encoding='latin-1').read()
    # fix malformed headings such as <A name="868">A</A>RTICULO 868. <span><B>TITLE</B></span><B>.</B>
    html = re.sub(r'<A [^>]*?name="([^"]+)"[^>]*>A</A>(RTICULO\s+[^\s<]+?\.)\s*<span[^>]*><B>([^<]*)</B></span><B>\.</B>',
                  lambda m: '<a class="bookmarkaj" name="%s">A%s %s.</A>' % (m.group(1), m.group(2), m.group(3).strip()), html, flags=re.I)
    p = P(); p.feed(html)
    arts = []; cur = None; libro = titulo = capitulo = ''
    for it in p.items:
        k = it[0]
        if k == 'art':
            cur = {'articulo': it[1], 'titulo': it[2], 'raw': [], 'struck': [], 'libro': libro, 'tit': titulo, 'cap': capitulo}
            arts.append(cur)
        elif k == 'sec':
            name = (it[1] or '')
            if name.startswith('LIBRO'): libro = it[2]; titulo = capitulo = ''
            elif name.startswith('TITULO'): titulo = it[2]; capitulo = ''
            elif name.startswith('CAPITULO'): capitulo = it[2]
            cur = None   # heading text after a section bookmark is not article text
        elif cur is not None:
            cur['raw' if k == 'text' else 'struck'].append(it[1])
    return arts, libro

def main(raw_dir, derived_dir, out_all):
    os.makedirs(derived_dir, exist_ok=True)
    files = sorted(glob.glob(os.path.join(raw_dir, 'secretariasenado.gov.co_senado_basedoc_estatuto_tributario*.html')))
    recs = []
    libro = ''
    for f in files:
        arts, _ = parse_file(f)
        base = os.path.basename(f)
        with open(os.path.join(derived_dir, base.replace('.html', '.txt')), 'w', encoding='utf-8') as d:
            for a in arts:
                txt = clean_lines(''.join(a['raw']))
                notas = ANN_RE.findall(txt)
                body = clean_lines(ANN_RE.sub(' ', txt.replace('\n', '\n')))
                struck = clean_lines(''.join(a['struck']))
                a.update(texto=body, notas=' '.join(n.strip() for n in notas), tachado=struck, archivo=base)
                d.write('### ARTICULO %s | %s\n%s\n\n' % (a['articulo'], a['titulo'], txt))
                recs.append({k: a[k] for k in ('articulo','titulo','texto','notas','tachado','archivo','libro','tit','cap')})
    with open(out_all, 'w', encoding='utf-8') as o:
        for r in recs: o.write(json.dumps(r, ensure_ascii=False) + '\n')
    print(len(recs), 'articles from', len(files), 'files')

if __name__ == '__main__':
    main(*sys.argv[1:4])

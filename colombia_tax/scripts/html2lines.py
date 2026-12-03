"""Convert an HTML file to plain text lines (one per block element). Usage: python -I html2lines.py IN.html OUT.txt [encoding]"""
import sys
from html.parser import HTMLParser
class H(HTMLParser):
    B={'p','div','br','tr','li','h1','h2','h3','h4','h5','h6','table','td','th'}
    def __init__(s):
        super().__init__(convert_charrefs=True); s.o=[]; s.skip=0
    def handle_starttag(s,t,a):
        if t in('script','style','head','title'): s.skip+=1
        elif t in s.B: s.o.append('\n')
    def handle_endtag(s,t):
        if t in('script','style','head','title'): s.skip=max(0,s.skip-1)
        elif t in s.B: s.o.append('\n')
    def handle_data(s,d):
        if not s.skip: s.o.append(d)
inp,out=sys.argv[1:3]; enc=sys.argv[3] if len(sys.argv)>3 else 'utf-8'
h=H(); h.feed(open(inp,encoding=enc,errors='strict').read())
lines=[' '.join(l.replace('\xa0',' ').split()) for l in ''.join(h.o).split('\n')]
open(out,'w',encoding='utf-8').write('\n'.join(l for l in lines if l))

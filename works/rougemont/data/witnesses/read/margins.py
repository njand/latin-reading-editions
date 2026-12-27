"""Rougemont's OCR lines with the printed marginal notes taken out of the text lines (MDZ's OCR runs them together).
usage (from the repo root): python works/rougemont/data/witnesses/read/margins.py
Run after `python -m pipeline lines rougemont DIV`; rewrites voted/DIV.voted.tsv. On each page the straight, slightly
sloping line that the fewest words cross parts text and margin: right of the text on odd pages, left on even ones."""
import sys;sys.path.insert(0,'.')
from pipeline import works,lines,longs,mdz,paths,tsv

def split(words,width,right):
    """The words beyond the text block. Measured from the outer edge inwards, so both sides are one case."""
    if not words: return set()
    H=max(w.box[3] for w in words)
    spans=[]
    for w in words:
        a,b=(w.box[0],w.box[2]) if right else (width-w.box[2],width-w.box[0])
        spans.append((a,b,(w.box[1]+w.box[3])/2/H-.5,w))
    best=None
    for slope in range(-60,61,10):
        for x in range(int(.62*width),int(.97*width),4):
            cross=sum(a+6<x+slope*y<b-6 for a,b,y,_ in spans)
            k=(cross,x,abs(slope))
            if best is None or k<best[0]: best=(k,x,slope)
    _,x,slope=best
    return {id(w) for a,b,y,w in spans if (a+b)/2>x+slope*y}

w=works.load('rougemont')
for div in w.division_ids():
    span=lines.leaves(w,div)[w.base.key]; rows=[]
    for leaf,words in lines.base_pages(w,w.base,span).items():
        kinds=lines.classify(words,heads=w.heads)
        width=mdz.page_width(w.name,w.base,leaf)
        text=[x for x in words if kinds[x.line]=='text']
        out=split(text,width,right=leaf%2==1) if div=='Hist' else set()   # canvas odd = page odd, before and after the map
        for n,ws in lines.page_lines(words).items():
            kind=kinds[n]; ocr=' '.join(x.text for x in ws)
            keep=[x.text for x in ws if id(x) not in out and not x.margin] if kind=='text' else []
            gone=[x.text for x in ws if id(x) in out]
            if gone: rows.append((leaf,n,'margin',' '.join(gone),''))
            if keep or kind!='text': rows.append((leaf,n,kind,ocr,' '.join(keep)))
    mended=longs.mend([x for r in rows for x in r[4].split()])
    rows=[r[:4]+(' '.join(mended.get(x,x) for x in r[4].split()).replace('ſ','s'),) for r in rows]
    tsv.write(paths.witnesses(w.name)/'voted'/f'{div}.voted.tsv',rows,header=('leaf','line','kind','ocr','voted'))
    print(div,len(rows),'rows',sum(r[2]=='margin' for r in rows),'margin')

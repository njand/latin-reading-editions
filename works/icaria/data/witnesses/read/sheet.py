"""Reading sheet for Icaria: MDZ canvas C beside archive.org's copy of the same page, each cropped to its text block.
usage (from the repo root): py -3.12 sheet.py OUT C [C ...]   -> OUT/cNNNN.jpg (MDZ left, archive.org right)"""
import sys,pathlib,time;sys.path.insert(0,'.')
from concurrent.futures import ThreadPoolExecutor
from pipeline import works,archive,mdz,net,paths,lines
from PIL import Image
out=pathlib.Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
w=works.load('icaria');b=w.base;a=w.witness('ingolstadt-1637-ia')
pair={}
for d in w.division_ids():
    L=lines.leaves(w,d); pair.update(zip(map(int,L[b.key]),map(int,L[a.key])))
def fetch(c):
    m=net.download(mdz.image_url(b,c,width=1000),mdz.folder(w.name,b)/'pages'/f'{c:04d}_w1000.jpg')
    i=archive.page_image(w.name,a,pair[c],width=1250); return m,i
def trim(p,words):
    im=Image.open(p).convert('RGB'); return im
def bbox(words,W,H,pad=.03):
    return
def ink(im):
    """Crop to the block of dark pixels: rows/cols with enough ink, away from the scan's edges."""
    g=im.convert('L').resize((250,int(250*im.height/im.width))); W,H=g.size; px=g.load()
    vals=sorted(px[x,y] for x in range(0,W,3) for y in range(0,H,3)); mid=vals[len(vals)//2]; t=mid-50
    cols=[sum(px[x,y]<t for y in range(H//12,H-H//12)) for x in range(W)]; rows=[sum(px[x,y]<t for x in range(W//8,W-W//8)) for y in range(H)]
    f=im.width/W; m=int(W*.04)
    ys=[y for y in range(m,H-m) if rows[y]>=5]
    return im.crop((int(W*.02*f),int(max(0,min(ys)-8)*f),int(W*.98*f),int(min(H,max(ys)+8)*f)))
if __name__=='__main__':
    cs=[int(c) for c in sys.argv[2:]]
    with ThreadPoolExecutor(2) as ex: got=dict(zip(cs,ex.map(fetch,cs)))
    for c in cs:
        ims=[ink(Image.open(p).convert('RGB')) for p in got[c]]
        ims=[i.resize((1000,int(1000*i.height/i.width))) for i in ims]
        s=Image.new('RGB',(2010,max(i.height for i in ims)),'white'); s.paste(ims[0],(0,0)); s.paste(ims[1],(1010,0))
        s.save(out/f'c{c:04d}.jpg',quality=88); print(c,'archive image',pair[c],s.size)

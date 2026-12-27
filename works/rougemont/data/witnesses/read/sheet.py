"""Reading sheets for Rougemont: two facing canvases side by side at full size, cropped to the print.
usage (from the repo root): python works/rougemont/data/witnesses/read/sheet.py FIRST LAST -> sources/rougemont/sheets/cNNNN.jpg"""
import sys,pathlib
from PIL import Image
src=pathlib.Path('sources/rougemont/mdz/lovanii-1673/pages');out=pathlib.Path('sources/rougemont/sheets');out.mkdir(exist_ok=True)
def crop(c):
    im=Image.open(src/f'{c:04d}_w1044.jpg').convert('RGB');W,H=im.size
    return im.crop((int(.03*W),int(.02*H),int(.99*W),int(.93*H)))
cs=[c for c in range(int(sys.argv[1]),int(sys.argv[2])+1) if c not in (41,42)]
for k in range(0,len(cs),2):
    ims=[crop(c) for c in cs[k:k+2]]
    s=Image.new('RGB',(sum(i.width for i in ims)+10*(len(ims)-1),max(i.height for i in ims)),'white');x=0
    for i in ims: s.paste(i,(x,0));x+=i.width+10
    s.save(out/f'c{cs[k]:04d}.jpg',quality=88)
print(len(cs),'pages')

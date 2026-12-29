"""Reading sheets for Bidermann: two facing canvases of Lucerne 1642, enlarged half as much again.
usage (repo root): python works/bidermann/data/witnesses/read/sheet.py FIRST LAST -> sources/bidermann/sheets/cNNNN.jpg"""
import sys,pathlib
from PIL import Image,ImageEnhance
src=pathlib.Path('sources/bidermann/mdz/lucerna-1642/pages');out=pathlib.Path('sources/bidermann/sheets');out.mkdir(exist_ok=True)
def page(c):
    im=Image.open(src/f'{c:04d}.jpg').convert('RGB');im=im.crop((0,0,im.width,int(.98*im.height)))
    return ImageEnhance.Contrast(im.resize((int(im.width*1.5),int(im.height*1.5)),Image.LANCZOS)).enhance(1.25)
a,b=int(sys.argv[1]),int(sys.argv[2])
for k in range(a,b+1,2):
    ims=[page(c) for c in range(k,min(k+2,b+1))]
    s=Image.new('RGB',(sum(i.width for i in ims)+10*(len(ims)-1),max(i.height for i in ims)),'white');x=0
    for i in ims: s.paste(i,(x,0));x+=i.width+10
    s.save(out/f'c{k:04d}.jpg',quality=88)

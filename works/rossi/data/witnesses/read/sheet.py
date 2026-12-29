"""Reading images for Rossi: each canvas of the 1644 scan cropped to the print, at full size.
usage (from the repo root): python works/rossi/data/witnesses/read/sheet.py FIRST LAST -> sources/rossi/sheets/cNNNN.jpg"""
import sys,pathlib
from PIL import Image
src=pathlib.Path('sources/rossi/mdz/colonia-1644/pages');out=pathlib.Path('sources/rossi/sheets');out.mkdir(exist_ok=True)
for c in range(int(sys.argv[1]),int(sys.argv[2])+1):
    im=Image.open(src/f'{c:04d}.jpg').convert('RGB');W,H=im.size
    im.crop((int(.04*W),0,W,int(.97*H))).save(out/f'c{c:04d}.jpg',quality=88)

"""Bidermann's page images at full size -> sources/bidermann/mdz/<key>/pages/NNNN.jpg (cached).
usage (repo root): python works/bidermann/data/witnesses/read/images.py KEY VOLUME A-B [A-B ...]"""
import sys,time,urllib.request as u
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
key,vol=sys.argv[1:3];out=Path('sources/bidermann/mdz')/key/'pages';out.mkdir(parents=True,exist_ok=True)
def one(n):
    f=out/f'{n:04d}.jpg'
    if f.exists(): return 0
    for i in range(3):
        try:
            b=u.urlopen(u.Request(f'https://api.digitale-sammlungen.de/iiif/image/v2/{vol}_{n:05d}/full/full/0/default.jpg',headers={'User-Agent':'Mozilla/5.0'}),timeout=25).read()
            f.write_bytes(b);return 0
        except Exception: time.sleep(1)
    print('failed',n);return 1
ns=[n for r in sys.argv[3:] for n in range(int(r.split('-')[0]),int(r.split('-')[-1])+1)]
with ThreadPoolExecutor(4) as t: print(key,len(ns),'pages,',sum(t.map(one,ns)),'failed')

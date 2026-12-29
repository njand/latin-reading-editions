"""Lines of the 1644 page cut out by a word, to check a suspected misreading.
usage (repo root): python works/rossi/data/witnesses/strips.py OUT.png PAGE:WORD … (PAGE = printed page)"""
import re, sys, html, difflib
from pathlib import Path
from PIL import Image, ImageDraw
key = lambda s: re.sub("[^a-z]", "", s.lower().replace("æ", "ae").replace("ſ", "s").replace("f", "s").replace("j", "i"))
strips = []
for a in sys.argv[2:]:
    page, word = a.split(":"); c = int(page) + 14
    t = Path(f"sources/rossi/mdz/colonia-1644/{c:04d}.hocr").read_text(encoding="utf-8")
    best = (0, None)
    for box, w in re.findall(r"ocrx_word[^>]*bbox ([\d ]+)[^>]*>([^<]*)<", t):
        r = difflib.SequenceMatcher(None, key(word), key(html.unescape(w))).ratio()
        if r > best[0]: best = (r, [int(x) for x in box.split()])
    im = Image.open(f"sources/rossi/mdz/colonia-1644/pages/{c:04d}.jpg").convert("RGB")
    s = im.crop((60, max(0, best[1][1] - 34), im.width - 60, best[1][3] + 34)) if best[1] else Image.new("RGB", (900, 60))
    o = Image.new("RGB", (s.width + 130, s.height + 4), "white"); o.paste(s, (130, 0))
    ImageDraw.Draw(o).text((2, 20), f"p.{page} {word}\n{best[0]:.2f}", fill="red"); strips.append(o)
S = Image.new("RGB", (max(i.width for i in strips), sum(i.height for i in strips)), "white"); y = 0
for i in strips: S.paste(i, (0, y)); y += i.height
S.save(sys.argv[1]); print(S.size)

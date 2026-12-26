"""Bissel's own map (Ingolstadt 1637, the leaf before p. 1) from archive.org's copy, bub_gb__YB4xmAbQoAC image 29 (Public
Domain Mark 1.0): cut to its frame, its slant taken out, the paper's grey whitened. Needs Pillow.

  py -3.12 works/icaria/maps/render.py      (from the repository's root; the page image is cached by pipeline/archive.py)"""

import pathlib

from PIL import Image

PAGE = pathlib.Path("sources/icaria/archive/ingolstadt-1637-ia/pages/n0029_w2500.jpg")
LEFT, TOP, WIDTH, HEIGHT = 292, 556, 2100, 3436          # the frame, once the slant is out
SLANT = 36 / 3400                                         # the frame's sides lean to the right going down

page = Image.open(PAGE).convert("L")
upright = page.transform(page.size, Image.AFFINE, (1, SLANT, -SLANT * TOP, 0, 1, 0), Image.BICUBIC, fillcolor=255)
cut = upright.crop((LEFT, TOP, LEFT + WIDTH, TOP + HEIGHT))
clear = cut.point([0 if v < 45 else 255 if v > 205 else round((v - 45) * 255 / 160) for v in range(256)])
clear.resize((1400, round(1400 * HEIGHT / WIDTH)), Image.LANCZOS).quantize(16).save(
    pathlib.Path(__file__).parent / "Icaria-map.png", optimize=True)

"""A work's scans at the MDZ (Munich Digitization Center): hOCR pages, the IIIF manifest, page images and crops.

hOCR pages are cached in sources/<work>/mdz/<key>/<canvas:04d>.hocr, the manifest as manifest.json. Canvases are
the manifest's 1-based image numbers, as the MDZ viewer and its search-within service count them. Blocks narrower
than 15% of the page are kept but marked as margin: in the series' books they hold the printer's margin letters,
the author's marginal notes and, at times, a line's stray first letters."""

import html
import json
import re
from dataclasses import dataclass

from pipeline import net, paths

API = "https://api.digitale-sammlungen.de"
HOCR_URL = API + "/ocr/{volume}/{canvas}"
MANIFEST_URL = API + "/iiif/presentation/v2/{volume}/manifest"
SEARCH_URL = API + "/iiif/services/search/v1/{volume}"
IMAGE_URL = API + "/iiif/image/v2/{volume}_{canvas:05d}/{region}/{width},/0/default.jpg"

LINE = re.compile(r'<span class=[\'"]ocr_line[\'"] title=[\'"]bbox ([\d ]+)[^\'"]*[\'"]>(.*?)</span>\s*(?=<span class=[\'"]ocr_line|</p)', re.S)
BLOCK = re.compile(r'<div class=[\'"]ocrx_block[\'"] title=[\'"]bbox ([\d ]+)[^\'"]*[\'"]>(.*?)</div>', re.S)
WORD = re.compile(r'<span class=[\'"]ocrx_word[\'"] title=[\'"]bbox ([\d ]+)[^\'"]*[\'"]>([^<]*)</span>')
PAGE = re.compile(r"ocr_page[^>]*bbox (\d+) (\d+) (\d+) (\d+)")


@dataclass(frozen=True)
class Word:
    canvas: int
    text: str
    box: tuple          # (x0, y0, x1, y1) in the hOCR's pixels
    line: int           # the line's number on the page, in the hOCR's reading order
    margin: bool        # in a narrow block beside the text


def folder(work, witness):
    return paths.sources(work) / "mdz" / witness.key


def hocr_path(work, witness, canvas):
    return folder(work, witness) / f"{canvas:04d}.hocr"


def manifest(work, witness, refresh=False):
    path = net.download(MANIFEST_URL.format(volume=witness.volume), folder(work, witness) / "manifest.json", refresh)
    return json.loads(path.read_text(encoding="utf-8"))


def canvas_count(work, witness):
    return sum(len(seq.get("canvases", [])) for seq in manifest(work, witness).get("sequences", []))


def fetch(work, witness, canvases, refresh=False):
    """Download (cached) the hOCR of each canvas in `canvases`. Returns the number of pages now on disk."""
    for canvas in canvases:
        net.download(HOCR_URL.format(volume=witness.volume, canvas=canvas), hocr_path(work, witness, canvas), refresh)
    return sum(hocr_path(work, witness, c).exists() for c in canvases)


def page_words(canvas, source):
    """[Word] of one hOCR page, in the hOCR's block and line order."""
    page = PAGE.search(source)
    width = int(page.group(3)) if page else 2500
    out, n = [], 0
    for bbox, body in BLOCK.findall(source):
        x0, _, x1, _ = map(int, bbox.split()[:4])
        margin = x1 - x0 < 0.15 * width
        for _, line in LINE.findall(body):
            words = [Word(canvas, html.unescape(t), tuple(map(int, b.split()[:4])), n, margin)
                     for b, t in WORD.findall(line)]
            if words:
                out.extend(words)
                n += 1
    return out


def read_page(work, witness, canvas):
    """page_words of a cached page ([] if it has not been fetched)."""
    path = hocr_path(work, witness, canvas)
    if not path.exists():
        return []
    return page_words(canvas, path.read_text(encoding="utf-8", errors="ignore"))


def page_width(work, witness, canvas):
    """The width of a cached page's image, in the hOCR's pixels."""
    return int(PAGE.search(hocr_path(work, witness, canvas).read_text(encoding="utf-8", errors="ignore")).group(3))


def search(witness, query):
    """MDZ's search within the volume: [(canvas, (x, y, w, h))] for each hit."""
    found = net.get_json(SEARCH_URL.format(volume=witness.volume), q=query)
    hits = []
    for resource in found.get("resources", []):
        target = resource.get("on", "")
        match = re.search(r"/canvas/(\d+)#xywh=(\d+),(\d+),(\d+),(\d+)", target)
        if match:
            hits.append((int(match[1]), tuple(int(v) for v in match.groups()[1:])))
    return hits


def image_url(witness, canvas, box=None, width=1000):
    """A page image, or the crop `box` (x, y, w, h) of it, `width` pixels wide."""
    region = "full" if box is None else ",".join(str(int(v)) for v in box)
    return IMAGE_URL.format(volume=witness.volume, canvas=canvas, region=region, width=width)

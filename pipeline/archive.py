"""A work's scans on archive.org: OCR text, the hOCR search text and page index, (optionally) the full hOCR, and
page images one at a time.

Downloads go to sources/<work>/archive/<key>/: text.txt (the djvu text), searchtext.txt.gz and pageindex.json.gz
(the hOCR's plain text, and per page image its [start, end, …] offsets into it), metadata.json, and with --hocr
hocr.html (tens of MB). An item without hOCR (an older OCR) gives djvu.xml instead, which has the words' places too
(pipeline/djvu.py), and no search text or page index. Page images are never fetched whole-volume."""

import json
import urllib.parse

from pipeline import net, paths

DOWNLOAD = "https://archive.org/download"
METADATA = "https://archive.org/metadata"
PAGE_IMAGE = DOWNLOAD + "/{item}/page/n{leaf}_w{width}.jpg"

FILES = {"_djvu.txt": "text.txt", "_hocr_searchtext.txt.gz": "searchtext.txt.gz",
         "_hocr_pageindex.json.gz": "pageindex.json.gz"}
HOCR = {"_hocr.html": "hocr.html"}
DJVU = {"_djvu.xml": "djvu.xml"}


def folder(work, witness):
    return paths.sources(work) / "archive" / witness.key


def stem(metadata, item):
    """The file-name stem shared by the item's derivative files (`<stem>_djvu.txt`, …)."""
    stems = [f["name"][: -len("_djvu.txt")] for f in metadata.get("files", []) if f["name"].endswith("_djvu.txt")]
    if len(stems) != 1:
        raise SystemExit(f"archive: expected one OCR text in {item}, found {stems}")
    return stems[0]


def wanted(metadata, base, hocr=False):
    """{suffix: local name} of the files to download: an item without hOCR has none of the files made from it, and
    its djvu.xml serves for the hOCR."""
    names = {f["name"] for f in metadata.get("files", [])}
    if base + "_hocr.html" in names or base + "_djvu.xml" not in names:
        return {**FILES, **(HOCR if hocr else {})}
    return {**{s: local for s, local in FILES.items() if base + s in names}, **(DJVU if hocr else {})}


def fetch(work, witness, hocr=False, refresh=False):
    """Download one witness's files. Returns a manifest row (key, library, volume, images, ocr, url, note)."""
    where = folder(work, witness)
    meta = json.loads(net.download(f"{METADATA}/{witness.volume}", where / "metadata.json", refresh)
                      .read_text(encoding="utf-8"))
    base = stem(meta, witness.volume)
    for suffix, local in wanted(meta, base, hocr).items():
        net.download(f"{DOWNLOAD}/{witness.volume}/" + urllib.parse.quote(base + suffix), where / local, refresh)
    info = meta.get("metadata", {})
    return (witness.key, witness.library, witness.volume, info.get("imagecount", ""), info.get("ocr", ""),
            f"https://archive.org/details/{witness.volume}", witness.note)


def page_image_url(witness, leaf, width=1200):
    """The page image of 0-based image number `leaf` (archive.org's /page/nN)."""
    return PAGE_IMAGE.format(item=witness.volume, leaf=leaf, width=width)


def page_image(work, witness, leaf, width=1200, refresh=False):
    """Download (cached) and return the path of one page image."""
    path = folder(work, witness) / "pages" / f"n{leaf:04d}_w{width}.jpg"
    return net.download(page_image_url(witness, leaf, width), path, refresh)

"""archive.org's djvu.xml: the words and places of an item's OCR, for items that have no hOCR (their OCR is older).

One <OBJECT> per page image, whose PAGE parameter ends in the 0-based image number (`…_0036.djvu`); inside it
columns, regions, paragraphs, lines and words, a word's coords given as left, bottom, right, top (and at times the
baseline). `leaf_words` gives the same Words as hocr.leaf_words. The file has no confidences: conf is 100."""

import html
import re

from pipeline import hocr

PAGE = re.compile(r'<OBJECT [^>]*?width="(\d+)"[^>]*>\s*<PARAM name="PAGE" value="[^"]*_(\d+)\.djvu"')
TOKEN = re.compile(r'(?P<region><REGION>)|(?P<par><PARAGRAPH>)|(?P<line><LINE>)'
                   r'|<WORD coords="(?P<box>[\d,-]+)"[^>]*>(?P<text>[^<]*)</WORD>')

_INDEX = {}


def pages(path):
    """{leaf: (page width, start, end)} in the file's text (cached per path)."""
    key = str(path)
    if key not in _INDEX:
        text = hocr.read(path)
        found = list(PAGE.finditer(text))
        _INDEX[key] = {int(m[2]): (int(m[1]), m.start(), n.start() if n else len(text))
                       for m, n in zip(found, [*found[1:], None])}
    return _INDEX[key]


def page_words(leaf, source, width):
    """[hocr.Word] of one page's XML. A region narrower than 15% of the page is margin, as in the hOCR."""
    regions, line, par = [[]], -1, -1
    for m in TOKEN.finditer(source):
        if m["region"]:
            regions.append([])
        elif m["par"]:
            par += 1
        elif m["line"]:
            line += 1
        else:
            x0, bottom, x1, top = map(int, m["box"].split(",")[:4])
            parts = html.unescape(m["text"]).split()
            total = sum(map(len, parts)) or 1
            left = x0
            for part in parts:
                right = left + round((x1 - x0) * len(part) / total)
                regions[-1].append((part, (left, top, right, bottom), line, par))
                left = right
    out = []
    for words in filter(None, regions):
        span = max(w[1][2] for w in words) - min(w[1][0] for w in words)
        out.extend(hocr.Word(leaf, *w, 100, span < 0.15 * width) for w in words)
    return hocr.margin_letters(out)


def leaf_words(path, leaf):
    found = pages(path).get(leaf)
    return page_words(leaf, hocr.read(path)[found[1]:found[2]], found[0]) if found else []

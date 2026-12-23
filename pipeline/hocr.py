"""archive.org's hOCR (ABBYY): one file per volume, pages `page_NNNNNN` numbered by 0-based image (leaf).

`pages(path)` indexes the file once (a seek offset per leaf); `page_words` parses one page into Words carrying
their line, ABBYY paragraph and confidence. Blocks narrower than 15% of the page are marked as margin (the
printer's letters A, B, C, the author's marginal notes, stray marks)."""

import html
import re
from dataclasses import dataclass

PAGE = re.compile(r'<div class="ocr_page" id="page_(\d+)" title="bbox (\d+) (\d+) (\d+) (\d+)')
BLOCK = re.compile(r'<div class="ocr_carea" title="bbox (\d+) (\d+) (\d+) (\d+)"')
PAR = re.compile(r'<p class="ocr_par"')
LINE = re.compile(r'<span class="ocr_line"')
WORD = re.compile(r'<span class="ocrx_word"[^>]*title="bbox (\d+) (\d+) (\d+) (\d+); x_wconf (\d+)[^"]*">([^<]*)</span>')
TOKEN = re.compile("|".join(f"(?P<{n}>{p.pattern})" for n, p in
                            [("block", BLOCK), ("par", PAR), ("line", LINE), ("word", WORD)]))


@dataclass(frozen=True)
class Word:
    leaf: int
    text: str
    box: tuple          # (x0, y0, x1, y1)
    line: int           # line number on the page (0-based, hOCR order)
    par: int            # ABBYY's paragraph number on the page
    conf: int           # x_wconf, 0–100
    margin: bool


_INDEX = {}


def pages(path):
    """{leaf: (start, end)} character offsets of each page in the file (cached per path)."""
    key = str(path)
    if key not in _INDEX:
        text = read(path)
        starts = [(int(m[1]), m.start()) for m in PAGE.finditer(text)]
        _INDEX[key] = {leaf: (start, starts[i + 1][1] if i + 1 < len(starts) else len(text))
                       for i, (leaf, start) in enumerate(starts)}
    return _INDEX[key]


_TEXT = {}


def read(path):
    key = str(path)
    if key not in _TEXT:
        _TEXT[key] = path.read_text(encoding="utf-8", errors="ignore")
    return _TEXT[key]


def page_words(leaf, source):
    """[Word] of one page's hOCR (`source` holds that page)."""
    page = PAGE.search(source)
    width = int(page[4]) if page else 1600
    out, line, par, margin = [], -1, -1, False
    for m in TOKEN.finditer(source):
        if m["block"]:
            x0, x1 = int(m.group(2)), int(m.group(4))
            margin = x1 - x0 < 0.15 * width
        elif m["par"]:
            par += 1
        elif m["line"]:
            line += 1
        else:
            x0, y0, x1, y1, conf = (int(m.group(i)) for i in range(9, 14))
            parts = html.unescape(m.group(14)).split()
            total = sum(len(p) for p in parts) or 1
            left = x0
            for part in parts:                       # ABBYY at times puts two words in one span
                right = left + round((x1 - x0) * len(part) / total)
                out.append(Word(leaf, part, (left, y0, right, y1), line, par, conf, margin))
                left = right
    return margin_letters(out)


LETTER = re.compile(r"^[A-H]$")


def margin_letters(words):
    """Mark as margin a lone capital A–H that starts a line left of where the page's lines start (the printer's
    margin letters, which ABBYY reads into the line)."""
    starts = sorted(w.box[0] for i, w in enumerate(words)
                    if not w.margin and (i == 0 or words[i - 1].line != w.line) and not LETTER.match(w.text))
    if not starts:
        return words
    left = starts[len(starts) // 2]
    out = []
    for i, w in enumerate(words):
        first = i == 0 or words[i - 1].line != w.line
        if first and LETTER.match(w.text) and w.box[2] < left:
            w = Word(w.leaf, w.text, w.box, w.line, w.par, w.conf, True)
        out.append(w)
    return out


def leaf_words(path, leaf):
    span = pages(path).get(leaf)
    return page_words(leaf, read(path)[span[0]:span[1]]) if span else []

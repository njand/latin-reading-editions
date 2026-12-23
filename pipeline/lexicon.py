"""The macron lexicon, read through `python -m pipeline latin macron` (latin-ref, read-only): W = Wiktionary and
M = Macronizer give the candidate forms with their lemmas; G = Gaffiot 2016 gives headwords (and principal parts)
with its marks. Ported from the Castellio pipeline's macronize.lookup/parse.

Lookups are batched (one subprocess call per BATCH forms) and cached in sources/cache/lexicon.json (git-ignored).
Gaffiot is CC BY-NC-ND: its answers decide, and nothing of its text is written outside that cache."""

import json
import re
import unicodedata
from dataclasses import dataclass, field

from pipeline import latin, paths

CACHE = paths.SOURCES / "cache" / "lexicon.json"
BATCH = 200
LINE = re.compile(r"^(\S+)\s+\[([MW]+)\]\s+←\s+(.*)$")
FREQ = re.compile(r"\[freq (\d+)\]")


def nfc(text):
    return unicodedata.normalize("NFC", text)


def plain(word):
    """Without any marks (macrons, breves, diaeresis, accents), lower case."""
    return nfc("".join(c for c in unicodedata.normalize("NFD", word) if unicodedata.category(c) != "Mn")).lower()


def unligature(word):
    return word.replace("æ", "ae").replace("Æ", "Ae").replace("œ", "oe").replace("Œ", "Oe")


def key(word):
    """The lexicon's key: no marks, lower case, æ/œ → ae/oe, j → i, v → u."""
    return unligature(plain(word)).replace("j", "i").replace("v", "u")


@dataclass
class Candidate:
    form: str                                         # W/M's marked form, ae/oe written apart
    sources: str                                      # "W", "M" or "MW"
    lemmas: list = field(default_factory=list)


@dataclass
class Head:
    form: str                                         # Gaffiot's headword with its marks
    main: bool                                        # a full entry (principal parts or a frequency), not a cross-reference
    freq: int = None                                  # Gaffiot's frequency index (lower: commoner), if it gives one


@dataclass
class Entry:
    candidates: list = field(default_factory=list)
    gaffiot: list = field(default_factory=list)       # [[headword or part, principal parts …]] with Gaffiot's marks
    heads: list = field(default_factory=list)         # [Head]: the headwords alone, for spelling
    gaffiot_only: bool = False                        # "only Gaffiot knows this form"

    @property
    def known(self):
        return bool(self.candidates)


def keep_v(form, lemmas, gaffiot=()):
    """The candidate with v where it writes u but one of its lemmas, alike up to that letter, writes v: latin-ref
    merges forms by their folded key under the first spelling, so vī (vīs) came back as uī, spelled like the rare
    uō 'wet'. The consonant wins: the u-spelled lemma is the rare one in every case seen. Gaffiot's headwords
    (`gaffiot`) govern spelling (brief.md): where one alike up to that letter writes u, the u stays (ĕuangĕlĭum:
    the Greek diphthong εὐ-, not Wiktionary's evangelium)."""
    letters = unligature(plain(form))
    if ("u" not in letters and "v" not in letters) or len(letters) != len(form):
        return form
    folded = letters.replace("v", "u")
    spelled = [unligature(plain(lemma)) for lemma in lemmas]
    heads = [unligature(plain(h)) for h in gaffiot]

    def alike(s, i, letter):
        return len(s) > i and s[i] == letter and s[:i + 1].replace("v", "u") == folded[:i + 1]

    out = list(form)
    for i, c in enumerate(letters):
        before_vowel = i + 1 < len(letters) and letters[i + 1] in "aeiouy"       # a consonantal v only before a vowel
        if c not in "uv" or not before_vowel:
            continue
        if any(alike(s, i, "u") for s in heads) and not any(alike(s, i, "v") for s in heads):
            out[i] = "U" if form[i].isupper() else "u"  # Gaffiot writes v for every consonant: its u is a vowel,
                                                        # unless it also heads the v spelling (sĭlŭa · silva)
        elif c == "u" and any(alike(s, i, "v") for s in spelled):
            out[i] = "V" if form[i].isupper() else "v"
    return "".join(out)


def parse(block):
    entry = Entry(gaffiot_only="only Gaffiot knows" in block)
    for line in block.splitlines():
        match = LINE.match(line)
        if match:
            form, sources, rest = match.groups()
            lemmas = [nfc(name) for name in re.findall(r"([^\s,(]+) \(", rest)]
            entry.candidates.append(Candidate(unligature(nfc(form)), sources, lemmas))
        elif line.strip().startswith("G Gaffiot:"):
            for raw in line.split(":", 1)[1].split(" · "):
                raw = raw.strip().rstrip("…").strip()
                part = "(from " in raw
                flagged = raw.startswith(("?", "*", "("))
                freq = FREQ.search(raw)
                head = re.sub(r"\[.*?\]|\(.*?\)", "", raw).strip().lstrip("?* ").strip()
                parts = [nfc(p.strip()) for p in head.split(",") if p.strip() and p.strip() != "…"]
                if not parts:
                    continue
                entry.gaffiot.append(parts)
                if not part and not flagged:
                    entry.heads.append(Head(parts[0], bool(freq) or len(parts) > 1, int(freq.group(1)) if freq else None))
    for c in entry.candidates:                         # after the G line, read last: Gaffiot's u stands
        c.form = keep_v(c.form, c.lemmas, [h.form for h in entry.heads])
    return entry


def _load():
    return json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}


def _save(cache):
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8")


def fetch(keys):
    """{key: the lookup's raw block} for lexicon keys, BATCH per subprocess call."""
    out = {}
    keys = sorted(keys)
    for start in range(0, len(keys), BATCH):
        batch = keys[start:start + BATCH]
        code, text = latin.run(["macron", *batch], capture=True)
        blocks = [b for b in re.split(r"\n\s*\n", text.strip()) if b.strip()]
        if code != 0 or len(blocks) != len(batch):        # cannot tell which block is which: one at a time
            blocks = [latin.run(["macron", form], capture=True)[1] for form in batch]
        out.update(zip(batch, blocks))
    return out


def lookup(forms, fetcher=None):
    """{key: Entry} for words (any spelling), cached. `fetcher` (keys → {key: block}) replaces latin-ref in tests."""
    cache = _load() if fetcher is None else {}
    wanted = {key(f) for f in forms if f}
    missing = wanted - set(cache)
    if missing:
        cache.update((fetcher or fetch)(missing))
        if fetcher is None:
            _save(cache)
    return {k: parse(cache.get(k, "")) for k in wanted}

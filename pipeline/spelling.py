"""Spelling (brief.md, Orthography: Gaffiot 2016): a word of the printed text → the reading text's letters, before
macrons. In order:

  printed   the print's own marks dropped: accents (verò → vero), e caudata ę → æ, a diaeresis kept only as a
            hiatus (no ligature), small capitals set as a normal capitalized word (AETERNAE → Aeternae); roman
            numerals stay as printed; u/v and i/j folded to u and i (the print writes them by position: vniuersa,
            primordijs), to be decided again by the lexicon and the i/j rule (macrons.jv)
  rule      the approved rows of rules/orthography.tsv, then the work's own rows in works/<work>/data/rules/*.tsv
            (same columns; a work row wins over a series row with the same old): word rows, stem rows (the longest
            stem the word begins with), phrase rows (word division)
  gaffiot   for a word no rule covers: where Gaffiot heads the word's lemma under another spelling of it (a
            variant by the alternations the series decides: ae/oe/e, y/i, h-, mpt/nt, ci/ti, double consonants), the word
            is respelled the same way, if the lexicon knows the new form (cœlestī → cælestī)
  variant   a word no dictionary knows, one alternation away from the only known form (ALTERNATIONS: ae/oe/e,
            y/i, ph/f, quu/cu, circun/circum, ci/ti, h-, double consonants; Florence's ę serves for æ and œ:
            cępit → cœpit, syderum → siderum)

Proper names (capitalized inside a sentence; at its start, known to no dictionary in lower case) keep the printed spelling but for u/v, i/j and
ligatures (names are decided later, in the work's names list). Every respelling is recorded for the review file."""

import re
import unicodedata

from pipeline import paths, tsv
from pipeline.lexicon import key, nfc, plain, unligature

RULE_COLUMNS = ("old", "new", "scope", "status", "note")
ROMAN = re.compile(r"^M{0,4}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})$")
ACCENTS = {"̀", "́", "̂", "̃"}                     # grave, acute, circumflex, tilde (none written out)
CIRCUMFLEX = "̂"
DIAERESIS = "̈"
VOWELS = "aeiouy"


# ---------------------------------------------------------------- the printed word

def printed(word):
    """(base, info) for a printed word: base its letters with ę → æ, no accents, u/v and i/j as printed, small
    capitals lowered; info {"accent": bool, "caps": bool, "numeral": bool, "hiatus": bool, "long": {index}}, where
    `long` holds the indices (in the base, ae/oe written apart) of vowels the print marks with a circumflex."""
    word = nfc(word)
    info = {"accent": False, "caps": False, "numeral": False, "hiatus": False, "long": set()}
    if (len(word) > 1 or word == "V") and ROMAN.match(word):     # a lone V is never a word (Martino V.)
        info["numeral"] = True
        return word, info
    out, apart = [], 0                                  # apart: the index in the base with ae/oe written apart
    for char in word:
        if char in "ęĘ":
            out.append("æ" if char == "ę" else "Æ")
            info["accent"] = True
            apart += 2
            continue
        if unicodedata.category(char) == "Mn":          # an accent on a consonant (q́ue)
            info["accent"] = True
            continue
        parts = unicodedata.normalize("NFD", char)
        marks = [c for c in parts[1:] if unicodedata.category(c) == "Mn"]
        if marks:
            if CIRCUMFLEX in marks:
                info["long"].add(apart)
            if DIAERESIS in marks:
                info["hiatus"] = True
            info["accent"] = info["accent"] or bool(set(marks) & ACCENTS)
        out.append(parts[0])
        apart += 2 if parts[0] in "æœÆŒ" else 1
    base = "".join(out)
    if len(base) > 1 and base.isupper():
        base = base[0] + base[1:].lower()
        info["caps"] = True
    return base, info


def fold(word):
    """Lower case, ae/oe apart, j → i, v → u: how rules and the lexicon are matched."""
    return key(word)


# ---------------------------------------------------------------- the rules

class Rules:
    """The approved spelling rows: word rows, stem rows (longest first) and phrase rows, keyed by `fold`."""

    def __init__(self, rows=()):
        self.words, self.stems, self.phrases = {}, [], []
        self.hyphened = set()                            # the phrases whose rule has hyphens (pro-rex): they match only the printed hyphen
        for row in rows:
            old, new, note = fold(row["old"]), unligature(plain(row["new"])), row.get("note", "")
            if row["scope"] == "word":
                self.words[old] = (new, note)
            elif row["scope"] == "stem":
                self.stems = [s for s in self.stems if s[0] != old] + [(old, new, note)]
            elif row["scope"] == "phrase":
                words = old.replace("-", " ").split()
                if "-" in old:
                    self.hyphened.add(tuple(words))
                self.phrases = [p for p in self.phrases if p[0] != words] + [(words, new, note)]
        self.stems.sort(key=lambda s: -len(s[0]))

    def word(self, k):
        """(new, note) for a folded word, or None: a word row, else the longest stem row it begins with, else a
        word row for its host before -que/-ne/-ve."""
        if k in self.words:
            return self.words[k]
        for old, new, note in self.stems:
            if k.startswith(old):
                return new + k[len(old):], note
        for enclitic in ("que", "ne", "ue"):
            host = k[:-len(enclitic)]
            if k.endswith(enclitic) and host in self.words:
                return self.words[host][0] + ("ve" if enclitic == "ue" else enclitic), self.words[host][1]
        return None


def rule_rows(work):
    """The approved rows of rules/orthography.tsv, then the work's own (works/<work>/data/rules/*.tsv)."""
    rows = []
    series = paths.RULES / "orthography.tsv"
    if series.exists():
        rows += [r for r in tsv.read(series) if r.get("status") == "approved"]
    own = paths.data(work) / "rules"
    for path in sorted(own.glob("*.tsv")) if own.exists() else ():
        if path.name == "macrons.tsv":                  # the work's macron stem rules (propose.load_stems)
            continue
        rows += [r for r in tsv.read(path) if r.get("status") == "approved"]
    return rows


def load(work):
    return Rules(rule_rows(work))


# ---------------------------------------------------------------- Gaffiot's headwords

def variant_key(word):
    """Equal for spellings of one word that differ only by the alternations the series decides: æ/ae (and æ/e
    inside a word), œ/oe, i/j, u/v, y/i, ejic/eic, h-, mpt/mt/nt, lct/lt, ci/ti before a vowel, quidq/quicq, and
    tt/pp/mm/nn (from the Castellio pipeline's rules.variant_key)."""
    w = key(word).replace("y", "i")
    w = re.sub(r"^h", "", w)
    w = w.replace("quicq", "quidq").replace("mpt", "nt").replace("mt", "nt").replace("iic", "ic").replace("lct", "lt")
    w = re.sub(r"ti(?=[aeiou])", "ci", w)
    w = re.sub(r"(tt|pp|mm|nn)", lambda m: m.group()[0], w)
    return re.sub(r"[ao]e(?!$)", "e", w)


def edit(old, new):
    """(changed part of old, changed part of new, prefix) after removing the common ends."""
    start = 0
    while start < min(len(old), len(new)) and old[start] == new[start]:
        start += 1
    end = 0
    while end < min(len(old), len(new)) - start and old[-1 - end] == new[-1 - end]:
        end += 1
    return old[start:len(old) - end], new[start:len(new) - end], old[:start]


def gaffiot(k, entry):
    """The folded word respelled as Gaffiot heads its lemma, or None. For each W/M lemma not itself a full
    Gaffiot entry: the one full entry (else the only headword) among Gaffiot's spellings of that lemma, the
    difference applied to the word at the same place. None if the lemmas point different ways."""
    heads = [(key(h.form), h.main) for h in entry.heads]
    found = set()
    for lemma in {key(l) for c in entry.candidates for l in c.lemmas}:
        group = [(h, main) for h, main in heads if variant_key(h) == variant_key(lemma)]
        if not group or (lemma, True) in group:
            continue
        mains = {h for h, main in group if main}
        spellings = {h for h, _ in group}
        preferred = next(iter(mains)) if len(mains) == 1 else next(iter(spellings)) if len(spellings) == 1 else None
        if preferred is None or preferred == lemma:
            continue
        old, new, prefix = edit(lemma, preferred)
        if k.startswith(prefix) and k[len(prefix):].startswith(old):
            found.add(prefix + new + k[len(prefix) + len(old):])
    found.discard(k)
    return found.pop() if len(found) == 1 else None


# Alternations tried on a word no dictionary knows (the series' variants, Florence's habits), in tiers: the first
# tier with exactly one known form wins. ae/oe first (Florence's ę serves for both), then y/i (syderum), ph/f,
# quu/cu (subsequuti), circun/circum, ci/ti before a vowel, mt/nt/mpt and h-; then doubled or single consonants
# (solicito); last ae/oe/e.
TIERS = [[("ae", "oe"), ("oe", "ae")],
         [("y", "i"), ("ph", "f"), ("quu", "cu"), ("cun", "cum"), ("ci", "ti"), ("ti", "ci"), ("mt", "mpt"),
          ("nt", "mpt")],
         [(c, c + c) for c in "lmnprst"] + [(c + c, c) for c in "lmnprst"],
         [("ae", "e"), ("oe", "e"), ("e", "ae")]]


def variants(k):
    """[{folded respelling}] per tier for a word no dictionary knows: one alternation each, at each place, h- also
    added or dropped at the start (with the second tier). None for a word of three letters or fewer."""
    if len(k) <= 3:
        return []
    out = []
    for tier in TIERS:
        found = set()
        for a, b in tier:
            for m in re.finditer(f"(?={a})", k):
                found.add(k[:m.start()] + b + k[m.start() + len(a):])
        if tier is TIERS[1]:
            found.add(k[1:] if k.startswith("h") else "h" + k)
        found.discard(k)
        out.append(found)
    return out


def keep_j(base, letters):
    """The folded letters with j again where the print has j for a consonant (Pretejannes), not in its ij for
    ii (primordijs)."""
    printed_ = unligature(base).lower()
    if len(printed_) != len(letters):
        return letters
    return "".join("j" if p == "j" and (i == 0 or printed_[i - 1] != "i") and l == "i" else l
                   for i, (p, l) in enumerate(zip(printed_, letters)))


def is_name(base, entry, starts_sentence=True):
    """A name: capitalized inside a sentence, or at its start and known to no dictionary in lower case."""
    if not base[:1].isupper():
        return False
    return not starts_sentence or not any(c.form[:1].islower() for c in entry.candidates)


# ---------------------------------------------------------------- u/v where no dictionary knows the word

def uv_rule(letters):
    """v for consonantal u in a word no dictionary knows: initial u before a vowel, u between vowels, u after l or r
    before a vowel (Consaluus, Aluarus)."""
    out = list(letters)
    for i, c in enumerate(letters):
        if c != "u" or i + 1 >= len(letters) or letters[i + 1] not in VOWELS:
            continue
        if i == 0 or letters[i - 1] in VOWELS + "lr":
            out[i] = "v"
    return "".join(out)

"""Phase 2's first pass (PLAN.md, Phase 2): a division's printed text (text/orig/<div>.xml) → the reading text's
spelling and macrons, proposed.

  python -m pipeline propose WORK DIVISION [--force]

writes
  text/draft/<div>.xml           the draft: the reading text in the TEI subset (docs/tei.md), each section a
                                 <div type="section"> holding its paragraphs (the printer's, cut where a section
                                 starts), no line breaks, pages or margin letters; every proposal below already in it
  data/review/<div>-NN.md        review items, one file per run of sections (about ITEM_WORDS words), one numbered
                                 item per section (item 0 the heading): its respellings, the homographs that need a
                                 call, the words no source marks (each listed once, where first met), and Apply lines,
                                 a sentence or more each, as printed (lines joined) → as proposed. The draft holds the
                                 proposed text, so `review check` finds each one already applied.
  data/review/<div>-propose.md   the totals, every word no source marks, and the draft's checksum

How a word is spelled: pipeline/spelling.py; how it is marked: pipeline/macrons.py. A homograph (more than one
marking or u/v left by the dictionaries) is decided only by a line of data/decisions/<work>.forms.tsv
(`id word form note`: `L1.12#1 hoc hōc`, `L1.12#2 …` for the second copy of the word in the section; one line per
occurrence, never for a section, division or work, HUMAN.md decided 11); the draft
otherwise takes a suggestion (the print's circumflex; the ending long after an ablative preposition) or
macrons.default (the commoner word by Gaffiot's frequency index, else the option more sources give), and the item
lists it. Words in <foreign> are left exactly as printed.

A review file whose Decision is filled in is never overwritten or removed (undecided ones of an earlier run are
replaced); nor is a draft changed since propose wrote it (--force overrides the draft check only). Layout,
punctuation, paragraphs and notes come from data/decisions/<work>.layout.tsv and .notes.tsv.

A settled division (its reading text is the master copy, text/<div>.xml, or data/status.tsv marks it settled:
pipeline/status.py) is refused before anything is read or written, whatever the flags: its review files are the
record of how it was settled, and it changes only by accepted Apply lines or by hand."""

import collections
import datetime
import hashlib
import re
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from xml.sax.saxutils import escape, quoteattr

from pipeline import lexicon, macrons, orig, paths, review, spelling, status, tei, tsv

NS = tei.NS
WORD = re.compile(r"[^\W\d_]+(?:\u0301[^\W\d_]+)*")       # an accent may stand on a consonant (Icaria's q́ue)
ITEM_WORDS = 600
CHUNK_WORDS = 8
ABL_PREP = {"a", "ab", "abs", "de", "e", "ex", "pro", "prae", "sine", "coram"}


@dataclass
class Word:
    printed: str                                     # as the printed text has it (a phrase rule's words joined)
    base: str = ""                                   # spelling.printed: the print's marks dropped
    info: dict = field(default_factory=dict)
    spelled: str = ""                                # folded letters after the rules (may hold a space)
    new: str = ""                                    # as proposed
    kinds: list = field(default_factory=list)        # accent, caps, rule, gaffiot, variant, name, …
    note: str = ""
    how: str = ""                                    # lexicon, gaffiot, fixed, homograph, unknown, decided, numeral
    options: list = field(default_factory=list)      # a homograph's options, as written
    reason: str = ""                                 # why the draft has the option it has
    sources: tuple = ()
    start: bool = False                              # begins a sentence (a paragraph, or after . ? !)


@dataclass
class Section:
    number: int
    sid: str
    paras: list = field(default_factory=list)        # [[token]]: ("w", Word) | ("s", text) | ("f", lang, text)
    title: list = field(default_factory=list)        # tokens of the section's own heading (load_titles); [] without one

    def words(self):
        return [t[1] for p in [self.title, *self.paras] for t in p if t[0] == "w"]


# ---------------------------------------------------------------- the printed text

def _events(el):
    name = tei.local(el.tag)
    if name == "p":
        yield ("para",)
    elif name == "milestone" and el.get("unit") == "section":
        yield ("section", el.get("n"))
    elif name == "lb":
        yield ("text", "" if el.get("break") == "no" else " ")
    elif name == "foreign":
        yield ("foreign", el.get(tei.XML_LANG), "".join(el.itertext()))
        return
    elif name == "note":
        yield ("note",)
        return
    if el.text and name in ("p", "head", "div", "l", "lg", "quote"):
        yield ("text", el.text)
    for child in el:
        yield from _events(child)
        if child.tail:
            yield ("text", child.tail)


def _add(pieces, event):
    if event[0] == "text":
        if not event[1]:
            if pieces and pieces[-1][0] == "f":
                pieces.append(("join",))                  # a foreign span may continue on the next line
        elif pieces and pieces[-1][0] == "t":
            pieces[-1] = ("t", pieces[-1][1] + event[1])
        else:
            pieces.append(("t", event[1]))
    elif event[0] == "foreign":
        if len(pieces) > 1 and pieces[-1] == ("join",) and pieces[-2][0] == "f" and pieces[-2][1] == event[1]:
            pieces.pop()
            pieces[-1] = ("f", event[1], pieces[-1][2] + event[2])   # a span broken over a line, closed and reopened
        else:
            pieces.append(("f", event[1], event[2]))


def _run_on(head):
    """A heading's word that the page breaks with a hyphen (AU- / STRIÆ), joined; a printed text built before orig
    marked such breaks has them as a hyphen and a space."""
    return [(kind, re.sub(r"(?<=[^\W\d_])- (?=[a-zæœ])", "", rest[0]), *rest[1:]) if kind == "t" else (kind, *rest)
            for kind, *rest in head]


def read(xml):
    """(heading pieces, [Section]) from a printed text's TEI; margin notes counted, not kept."""
    root = ET.fromstring(xml)
    div = root.find(f"{NS}text/{NS}body/{NS}div")
    head, sections, notes = [], [], 0
    for child in div:
        if tei.local(child.tag) == "head":
            if not sections:                              # a half-title before the heading is not read (Rougemont's PARS PRIMA)
                head = []
            for event in _events(child) if not sections else ():      # a later part's heading comes from `titles`
                _add(head, event)
            continue
        for event in list(_events(child)) + ([("text", child.tail)] if child.tail else []):
            if event[0] == "section":
                number = int(event[1].rsplit(".", 1)[1])
                sections.append(Section(number, event[1], [[]]))
            elif event[0] == "para":
                if sections and sections[-1].paras[-1]:
                    sections[-1].paras.append([])
            elif event[0] == "note":
                notes += 1
            elif sections:
                _add(sections[-1].paras[-1], event)
            elif event[0] != "text" or event[1].strip():
                raise ValueError("text before the first section")
    for s in sections:
        s.paras = [tokens(p) for p in s.paras]
        s.paras = [p for p in s.paras if p]
        unnumbered(s)
    return tokens(_run_on(head)), sections, notes


def unnumbered(section):
    """Drop the section's own number where the page prints it at the section's start (Icaria: `2. Quærentibus`, and
    `I.` for 1): the reading text's sections are numbered by their ids."""
    first = section.paras[0] if section.paras else []
    if first and first[0][0] == "s" and (m := re.match(rf"{section.number}(?!\d)\.?\s*", first[0][1])):
        rest = first[0][1][m.end():]
        first[:1] = [("s", rest)] if rest else []
    elif len(first) > 1 and section.number == 1 and first[0][0] == "w" and first[0][1].printed == "I" \
            and first[1] == ("s", ". "):
        del first[:2]


def untitled(section):
    """Drop a title the page prints in the text, a paragraph in square brackets at the section's start (Bidermann:
    `[Bertulfi responsio.]`, or `57. [Vulpis …]` under a misprinted number): the reading text has it as the section's heading, from the table of titles."""
    first = section.paras[0] if section.paras else []
    if len(section.paras) > 1 and first and first[0][0] == "s" and re.fullmatch(r"(\d+\.\s*)?\[", first[0][1]) and first[-1][0] == "s" and first[-1][1].rstrip().endswith("]"):
        del section.paras[0]


def load_titles(work, division):
    """{section number: title} where work.tsv has `titles <division> <file>` (Icaria decided 10): the author's titles
    as printed, from a table with the columns section and title. In the forms, layout and notes files a title's id is
    its section's with a t: Ic.5t."""
    if division not in work.titles:
        return {}
    return {int(row["section"]): row["title"] for row in tsv.read(paths.work(work.name) / work.titles[division])}


def tokens(pieces):
    """A paragraph's pieces → tokens, whitespace collapsed and trimmed."""
    out = []
    for piece in pieces:
        if piece[0] == "join":
            continue
        if piece[0] == "f":
            out.append(piece)
            continue
        text = re.sub(r"\s+", " ", lexicon.nfc(piece[1]))
        at = 0
        for m in WORD.finditer(text):
            if m.start() > at:
                out.append(("s", text[at:m.start()]))
            out.append(("w", Word(m.group())))
            at = m.end()
        if at < len(text):
            out.append(("s", text[at:]))
    merged = []
    for t in out:
        if t[0] == "s" and merged and merged[-1][0] == "s":
            merged[-1] = ("s", merged[-1][1] + t[1])
        else:
            merged.append(t)
    if merged and merged[0][0] == "s":
        merged[0] = ("s", merged[0][1].lstrip())
    if merged and merged[-1][0] == "s":
        merged[-1] = ("s", merged[-1][1].rstrip())
    return [t for t in merged if not (t[0] == "s" and not t[1])]


# ---------------------------------------------------------------- decisions

def forms_path(work):
    return paths.data(work) / "decisions" / f"{work}.forms.tsv"


def load_forms(work):
    """{(section id, key, n): (form, note)} from data/decisions/<work>.forms.tsv. Every line decides one occurrence:
    `L1.12#2` is the second copy of the word in section L1.12. A homograph is read in its own context each time
    (est from sum or from edō), so a line for a whole section, division or work is refused (HUMAN.md decided 11)."""
    path = forms_path(work)
    out = {}
    for row in tsv.read(path) if path.exists() else []:
        sid, _, nth = row["id"].partition("#")
        sid = sid.split(":")[-1]
        if not nth.isdigit() or "." not in sid:
            raise SystemExit(f"{path}: {row['id']} {row['word']}: a forms line names one occurrence (L1.12#1), "
                             "never a section, division or work")
        k = (sid, lexicon.key(row["word"]), int(nth))
        if k in out:                                  # copies are counted regardless of capitals (Is, is)
            raise SystemExit(f"{path}: {row['id']} {row['word']}: two lines name the same copy")
        out[k] = (row["form"], row.get("note", ""))
    return out


# ---------------------------------------------------------------- spelling and macrons, every word at once

def phrases(paragraph, rules):
    """Apply the phrase rows (word division) to a paragraph's tokens; each match becomes one Word."""
    out, k = [], 0
    while k < len(paragraph):
        t = paragraph[k]
        if t[0] == "w":
            for old_words, new, note in rules.phrases:
                n = len(old_words)
                span = paragraph[k:k + 2 * n - 1]
                if len(span) == 2 * n - 1 and all(x[0] == "w" for x in span[::2]) and \
                        all(x[0] == "s" and x[1] == ("-" if tuple(old_words) in rules.hyphened else " ") for x in span[1::2]) and \
                        [spelling.fold(spelling.printed(x[1].printed)[0]) for x in span[::2]] == old_words:
                    word = Word("".join(x[1].printed if x[0] == "w" else x[1] for x in span))
                    word.spelled, word.note = new, note
                    word.kinds.append("rule")
                    out.append(("w", word))
                    k += 2 * n - 1
                    break
            else:
                joined = enclitic(paragraph, k, rules)
                if joined:
                    out.append(("w", joined))
                    k += 3
                else:
                    out.append(t)
                    k += 1
        else:
            out.append(t)
            k += 1
    return out


ENCLITICS = {"que": "que", "ue": "ve"}              # never words alone; ne is left out (the conjunction nē)


def enclitic(paragraph, k, rules):
    """The word at k joined to a lone que/ue/ve printed after it (partes ue → partēsve, series-fixes item 10a),
    the host first taking any approved spelling row; else None."""
    span = paragraph[k:k + 3]
    if len(span) < 3 or span[0][0] != "w" or span[1] != ("s", " ") or span[2][0] != "w":
        return None
    tail = ENCLITICS.get(spelling.fold(spelling.printed(span[2][1].printed)[0]))
    if not tail:
        return None
    base = spelling.printed(span[0][1].printed)[0]
    k_host = spelling.fold(base)
    rule = rules.word(k_host)
    word = Word(span[0][1].printed + " " + span[2][1].printed)
    word.spelled = (rule[0] if rule else spelling.keep_j(base, k_host)) + tail
    word.note = "enclitic joined (series-fixes item 10a)"
    word.kinds.append("rule")
    return word


def analyse(head, sections, rules, forms, look, used=None, stems=()):
    """Spell and mark every word in place. `look(forms)` → {key: Entry} (lexicon.lookup). The forms lines that
    decided a word are added to `used`. `stems` (load_stems) then set the quantities of a stem in every word,
    a decided one included."""
    heading = f"{sections[0].sid.split('.')[0]}.0" if sections else None      # the heading is section 0
    for k, t in enumerate(head[:-1]):                   # LIB. NONVS.: the abbreviation written out, its stop dropped
        if t[0] == "w" and t[1].printed.upper() == "LIB" and head[k + 1][0] == "s" and head[k + 1][1].startswith("."):
            head[k + 1] = ("s", head[k + 1][1], " ")
    groups = [(heading, [head])]
    for s in sections:
        groups += ([(s.sid + "t", [s.title])] if s.title else []) + [(s.sid, s.paras)]
    all_words = []                                     # [(section id, the word before, Word)]
    for sid, paras in groups:
        for para in paras:
            para[:] = phrases(para, rules)
            previous, start = None, True
            for t in para:
                if t[0] == "w":
                    all_words.append((sid, previous, t[1]))
                    t[1].start = start
                    previous, start = t[1], False
                elif t[0] == "f" or (t[0] == "s" and t[1].strip()):
                    previous = None
                    start = start or bool(re.search(r"[.?!]", t[1])) if t[0] == "s" else start
    for _, _, w in all_words:
        parts = [spelling.printed(x) for x in w.printed.split(" ")]
        w.base = " ".join(b for b, _ in parts)
        w.info = {k: any(i[k] for _, i in parts) for k in ("accent", "caps", "hiatus")}
        w.info["numeral"] = len(parts) == 1 and parts[0][1]["numeral"]
        w.info["long"] = parts[0][1]["long"] if len(parts) == 1 else set()
        if w.info["accent"]:
            w.kinds.append("accent")
        if w.info["caps"]:
            w.kinds.append("caps")
    words = [w for _, _, w in all_words if not w.info["numeral"]]
    lex = {}

    def look_all(forms):
        """Look up the forms, and the host of each one the lexicon does not know (before -que/-ne/-ve)."""
        forms = [f for f in forms if f]
        lex.update(look(forms))
        lex.update(look([macrons.split_enclitic(f, lex[lexicon.key(f)])[0] for f in forms]))

    look_all([w.base for w in words if not w.spelled])

    def entry_of(word):
        e = lex.get(lexicon.key(word), lexicon.Entry())
        if not e.known:
            host, _ = macrons.split_enclitic(word, e)
            e = lex.get(lexicon.key(host), e) if host != word else e
        return e

    # Spelling: the rules, then Gaffiot's headword or an ae/oe variant to verify.
    trial = {}
    for w in words:
        if w.spelled:
            continue
        k = spelling.fold(w.base)
        entry = entry_of(w.base)
        rule = rules.word(k)                            # an approved row holds for names too (Maffei decided 7:
        if rule:                                        # names in the series' spelling; Bœtica → Bætica)
            w.spelled, w.note = rule
            w.kinds.append("rule")
            continue
        if spelling.is_name(w.base, entry, w.start):
            w.spelled = spelling.keep_j(w.base, k)
            w.kinds.append("name")
            continue
        w.spelled = spelling.keep_j(w.base, k)
        own = lex.get(lexicon.key(w.base), lexicon.Entry())
        host, enclitic = macrons.split_enclitic(w.base, own)
        if own.known or (enclitic and entry.known):
            hk = spelling.fold(host)
            g = spelling.gaffiot(hk, entry)
            if g:
                trial[id(w)] = ("gaffiot", [g + spelling.fold(enclitic)])
        else:
            trial[id(w)] = ("variant", [sorted(t) for t in spelling.variants(k)])
    look_all([f for kind, tiers in trial.values() for t in (tiers if kind == "variant" else [tiers]) for f in t])
    for w in words:
        if id(w) not in trial:
            continue
        kind, found = trial[id(w)]
        for tier in (found if kind == "variant" else [found]):
            known = [f for f in tier if entry_of(f).known]
            if len(known) == 1:
                w.spelled = known[0]
                w.kinds.append(kind)
            if known:
                break
    look_all([sub for w in words for sub in w.spelled.split()])

    # Macrons.
    copies = collections.Counter()
    used = set() if used is None else used
    division = sections[0].sid.split(".")[0] if sections else ""
    for sid, previous, w in all_words:
        if w.info["numeral"]:
            w.new, w.how = w.printed, "numeral"
            k = lexicon.key(w.printed)                    # a misprinted numeral, corrected (Rossi: MDCLXIII for MDCXLIII)
            copies[("numeral", sid, k)] += 1
            d = (sid, k, copies[("numeral", sid, k)])
            if d in forms and d not in used and spelling.ROMAN.match(forms[d][0]):
                used.add(d)
                w.new, w.how, w.reason = forms[d][0], "decided", forms[d][1] or "data/decisions"
            continue
        capital = w.base[:1].isupper()
        out = []
        for n, sub in enumerate(w.spelled.split()):
            out.append(mark_word(w, sub, capital and n == 0, previous, entry_of, lex))
        w.new = " ".join(out)
        if sid is not None:
            # a forms line names the word as printed or as respelled; copies are counted for each
            k, kb = lexicon.key(w.spelled), lexicon.key(spelling.printed(w.base)[0])
            copies[(sid, k)] += 1
            if kb != k:
                copies[("printed", sid, kb)] += 1
            decided = next((d for d in ((sid, k, copies[(sid, k)]),
                                        (sid, kb, copies[("printed", sid, kb)] if kb != k else copies[(sid, k)]))
                            if d in forms), None)
            if decided:
                used.add(decided)
                form, note = forms[decided]
                w.new = macrons.finish(_letters(form), macrons.long_vowels(lexicon.unligature(form)), capital,
                                       "ë" in form)      # a decided ë: two vowels, no ligature (Aroezius)
                w.new = keep_decided_j(form, w.new)
                if len(form) > 1 and form.isupper():      # a numeral printed small, viii. (Maffei 8.61)
                    w.new = form
                w.how, w.reason = "decided", note or "data/decisions"
        marked = " ".join(apply_stems(part, stems, w.how == "decided") for part in w.new.split(" "))
        if marked != w.new:
            w.new = marked
            w.kinds.append("stem")
    return lex


def load_stems(work):
    """The approved macron stem rows as [(folded stem, marked stem)]: the work's own (works/<work>/data/rules/macrons.tsv),
    then the series' (rules/macrons.tsv), so that a work's row goes before the shared one. A stem's quantities are set in
    every word that begins with it (macron-stems.md)."""
    found = [paths.data(work) / "rules" / "macrons.tsv", paths.RULES / "macrons.tsv"]
    return [(lexicon.key(r["stem"]), r["form"]) for path in found if path.exists() for r in tsv.read(path)
            if r.get("status") == "approved"]


def apply_stems(word, stems, decided=False):
    """The word with its stem marked as an approved stem row has it (capital kept). A long last vowel that the stem covers stays long
    in a decided word (Gōānus under the row gōa) and where the row is the whole name (Malācā, abl.)."""
    for stem, form in stems:
        head = word[:len(form)]
        if len(word) >= len(form) and lexicon.key(head) == stem:
            marked = form[:1].upper() + form[1:] if head[:1].isupper() else form
            if (decided or len(word) == len(form)) and head[-1] in "āēīōū":
                marked = marked[:-1] + head[-1]
            return marked + word[len(form):]
    return word


def _letters(form):
    """A decided form's plain letters with j written i again (finish puts j back by rule)."""
    return lexicon.unligature(lexicon.plain(form)).replace("j", "i")


def keep_decided_j(form, word):
    """`word` with a decided form's own j where the rule leaves i (Majānum, jentāculō: a Greek pattern, Greek
    names in ion-)."""
    if len(form) != len(word):
        return word
    return "".join(f if f in "jJ" and w in "iI" else w for f, w in zip(form, word))


def mark_word(w, sub, capital, previous, entry_of, lex):
    letters = sub.lower()
    entry = lex.get(lexicon.key(sub), lexicon.Entry())
    host, enclitic = macrons.split_enclitic(letters, entry)
    if enclitic:
        entry = entry_of(host)
    choice = macrons.choose(host[:1].upper() + host[1:] if capital else host, entry, w.start)
    w.how, w.sources = choice.how, choice.sources
    tail = "ve" if enclitic == "ue" else enclitic
    if choice.how == "unknown":
        host_letters = spelling.uv_rule(host)
        longs = set()
        for ending in ("orum", "arum"):
            if len(host_letters) >= 6 and host_letters.endswith(ending):
                longs.add(len(host_letters) - 3)
        return macrons.finish(host_letters + tail, longs, capital, w.info["hiatus"])
    option = choice.option
    if choice.how == "homograph":
        w.options = list(dict.fromkeys(macrons.finish(o.letters + tail, o.longs, capital, w.info["hiatus"])
                                       for o in choice.options))
        if len(w.options) == 1:                        # options that finish alike (bāiulāret, baiulāret → bajulāret)
            w.how, w.options = "lexicon", []
            return macrons.finish(option.letters + tail, option.longs, capital, w.info["hiatus"])
        picked, why = suggest(w, choice.options, previous)
        if picked is not None:
            option, w.reason = picked, why
    return macrons.finish(option.letters + tail, option.longs, capital, w.info["hiatus"])


def suggest(w, options, previous):
    """(option, reason) for a homograph from the print or the word before it, or (None, '')."""
    hints = w.info.get("long") or set()
    if hints and spelling.fold(w.base) == spelling.fold(w.spelled):
        fit = [o for o in options if hints <= o.longs]
        if len(fit) == 1:
            return fit[0], "the print's circumflex"
    if previous is not None and spelling.fold(previous.base) in ABL_PREP:
        def last_long(o):
            vowels = [i for i, c in enumerate(o.letters) if c in macrons.VOWELS]
            return bool(vowels) and vowels[-1] in o.longs
        fit = [o for o in options if last_long(o)]
        if len(fit) == 1 and w.spelled.endswith(("a", "is")):
            return fit[0], f"after {previous.base.lower()}"
    return None, ""


# ---------------------------------------------------------------- the draft

def text_of(tokens_, side):
    out = []
    for t in tokens_:
        if t[0] == "w":
            out.append(escape(t[1].printed) if side == "old" else verse(escape(t[1].new)))
        elif t[0] == "s":                                # ("s", printed) or ("s", printed, as the layout row sets it)
            s = escape(t[2] if side == "new" and len(t) > 2 else t[1])
            out.append(verse(s.replace("⟨", "<quote>").replace("⟩", "</quote>")) if side == "new" else s)
        elif t[0] == "p":                                # a paragraph break the layout row adds inside a section
            out.append("" if side == "old" else PARAGRAPH_BREAK)
        elif t[0] == "n":                                # ("n", text, number): a footnote from the notes file
            out.append("" if side == "old" else f'<note place="foot" n="{t[2]}">{escape(t[1])}</note>')
        else:
            out.append(f"<foreign xml:lang={quoteattr(t[1])}>{escape(t[2])}</foreign>")
    return "".join(out)


# ---------------------------------------------------------------- layout and punctuation (series-fixes item 11)

PARAGRAPH_BREAK = "</p>\n        <p>"
LINE = "\n          <l>"


def verse(text):
    """A layout row's verse marks as TEI: ⟦ … ⟧ round verse, / (a space on each side) between its lines, // between stanzas. The verse
    stands outside the paragraphs, which end before it and start again after it."""
    text = re.sub(r"\s*//\s*", f"</l>\n        </lg>\n        <lg>{LINE}", text)
    text = re.sub(r"\s+/\s+", f"</l>{LINE}", text)
    text = re.sub(r"\s*⟦\s*", f"</p>\n        <lg>{LINE}", text)
    return re.sub(r"\s*⟧\s*", "</l>\n        </lg>\n        <p>", text)


def blocks(section):
    """The section's paragraphs and verse as they stand in the draft."""
    xml = "\n".join(f"        <p>{text_of(p, 'new')}</p>" for p in section.paras) + "\n"
    return re.sub(r" *<p>\s*</p>\n", "", xml)              # none before verse that opens the section, or after its last


def layout_path(work):
    return paths.data(work) / "decisions" / f"{work}.layout.tsv"


def load_layout(work):
    """{section id: (text, note)} from data/decisions/<work>.layout.tsv: each section's reading text without
    macrons, with its punctuation, capitals, quotation marks, ¶ for a paragraph break, ⟨…⟩ round a quotation
    of another author, set in italics, and ⟦ … / … ⟧ round verse (docs/style-rules.md)."""
    path = layout_path(work)
    if not path.exists():
        return {}
    out = {}
    for row in tsv.read(path):
        if row["id"] in out:
            raise SystemExit(f"{path}: {row['id']}: two layout rows for one section")
        out[row["id"]] = (row["text"], row.get("note", ""))
    return out


def apply_layout(section, text):
    """Set the section's punctuation, capitals and paragraphs from its layout row, keeping the draft's words (and
    so their macrons). The row's words must be the draft's, in order, compared without marks; else SystemExit."""
    tokens_ = [t for i, p in enumerate(section.paras) for t in ([("p",)] if i else []) + p]
    tokens_ = [t for t in tokens_ if t[0] != "p"]       # the row decides every paragraph break
    pieces = [(m.start(), m.end()) for m in WORD.finditer(text)]
    row_words = [text[a:b] for a, b in pieces]
    gaps = [text[(pieces[i - 1][1] if i else 0):(pieces[i][0] if i < len(pieces) else len(text))]
            for i in range(len(pieces) + 1)]
    draft_words = [w for t in tokens_ if t[0] != "s"
                   for w in WORD.findall(t[1].new if t[0] == "w" else t[2])]
    if [lexicon.key(w) for w in draft_words] != [lexicon.key(w) for w in row_words]:
        n = next((i for i, (a, b) in enumerate(zip(draft_words, row_words)) if lexicon.key(a) != lexicon.key(b)),
                 min(len(draft_words), len(row_words)))
        raise SystemExit(f"layout {section.sid}: the row's words differ from the draft's at word {n + 1}: draft "
                         f"{' '.join(draft_words[n:n + 4])!r}, row {' '.join(row_words[n:n + 4])!r}")

    def separator(old, gap):
        if "¶" not in gap:
            return [("s", old, gap)] if gap != old else ([("s", old)] if old else [])
        before, _, after = gap.partition("¶")
        return [("s", old, before.rstrip()), ("p",)] + ([("s", "", after.lstrip())] if after.strip() else [])

    out, k, pending = [], 0, ""
    for t in tokens_:
        if t[0] == "s":
            pending += t[1]
            continue
        out += separator(pending, gaps[k])
        pending = ""
        if t[0] == "w":
            w = t[1]
            parts = WORD.findall(w.new)
            new = []
            for j, part in enumerate(parts):
                target = row_words[k + j]
                part = part[0].upper() + part[1:] if target[0].isupper() else part[0].lower() + part[1:]
                new.append((gaps[k + j] if j else "") + part)
            w.new = "".join(new)
            k += len(parts)
        else:
            k += len(WORD.findall(t[2]))
        out.append(t)
    out += separator(pending, gaps[k])
    section.paras = [out]


# ---------------------------------------------------------------- notes (Maffei decided 6; L1-misprints.md 14)

def notes_path(work):
    return paths.data(work) / "decisions" / f"{work}.notes.tsv"


def load_notes(work):
    """{(section id, key, n): (word, note)} from data/decisions/<work>.notes.tsv (`id word note`): the note stands
    right after the n-th copy of the draft's word in the section (copies counted regardless of marks and capitals),
    and `word` is that word as the draft has it, so a row that lands elsewhere is refused."""
    path = notes_path(work)
    if not path.exists():
        return {}
    out = {}
    for row in tsv.read(path):
        sid, _, nth = row["id"].partition("#")
        sid = sid.split(":")[-1]
        if not nth.isdigit() or "." not in sid:
            raise SystemExit(f"{path}: {row['id']} {row['word']}: a note names one copy of a word (L1.12#1)")
        k = (sid, lexicon.key(row["word"]), int(nth))
        if k in out:
            raise SystemExit(f"{path}: {row['id']} {row['word']}: two notes on the same copy")
        out[k] = (row["word"], row["note"])
    return out


def apply_notes(sections, notes):
    """Put each note right after its word (before the punctuation that follows), numbered 1, 2, 3 … through the
    division. Returns the keys used; a row whose copy is not there, or whose word is not the draft's, is refused."""
    used, number = set(), 0
    for sid, paras in [x for s in sections for x in ((s.sid + "t", [s.title]), (s.sid, s.paras))]:
        copies = collections.Counter()
        for p in paras:
            out = []
            for t in p:
                out.append(t)
                if t[0] != "w":
                    continue
                k = lexicon.key(t[1].new)
                copies[k] += 1
                hit = notes.get((sid, k, copies[k]))
                if hit:
                    if hit[0] != t[1].new:
                        raise SystemExit(f"notes {sid}#{copies[k]}: the row's word {hit[0]!r} is not the draft's "
                                         f"{t[1].new!r}")
                    number += 1
                    used.add((sid, k, copies[k]))
                    out.append(("n", hit[1], number))
            p[:] = out
    return used


def header(work, note, head_text=""):
    """The draft's teiHeader. Its title is the reading text's own heading (spelled as the reading text spells it),
    else the config's author and title, which are in the same spelling (Nathan, 2026-12-22)."""
    base = work.base.note.split(";")[0]
    title = head_text or f"{escape(work.author)}, {escape(work.title)}: {escape(note)}"
    return (f'<TEI xmlns="{orig.TEI_NS}">\n  <teiHeader>\n    <fileDesc>\n'
            f"      <titleStmt><title>{title} "
            f"(reading text, draft)</title></titleStmt>\n"
            f"      <publicationStmt><p>Not yet published.</p></publicationStmt>\n"
            f"      <sourceDesc><bibl>{escape(base)}.</bibl></sourceDesc>\n    </fileDesc>\n  </teiHeader>\n")


def draft(work, division, head, sections):
    note = re.sub(r"\s*\([^)]*\)", "", dict(work.divisions).get(division, division))
    head_xml = text_of(head, "new") if head else ""
    head_text = re.sub(r"<note\b.*?</note>|<[^>]+>", "", head_xml).strip().rstrip(".")
    out = [header(work, note, head_text), f'  <text><body>\n    <div type="division" n="{division}">\n']
    if head:
        out.append(f"      <head>{head_xml}</head>\n")
    for s in sections:
        out.append(f'      <div type="section" n="{s.sid}" xml:id="{s.sid}">\n')
        if s.title:
            out.append(f"        <head>{text_of(s.title, 'new')}</head>\n")
        out.append(blocks(s))
        out.append("      </div>\n")
    out.append("    </div>\n  </body></text>\n</TEI>\n")
    return "".join(out)


def chunks(paragraph):
    """[(old, new)] for a paragraph, cut after a sentence's or clause's end once CHUNK_WORDS words are in."""
    out, current, count = [], [], 0
    for t in paragraph:
        current.append(t)
        count += t[0] == "w"
        if t[0] == "s" and re.search(r"[.;:?!]", t[1]) and count >= CHUNK_WORDS:
            out.append(current)
            current, count = [], 0
    if current:
        out.append(current)
    return [(text_of(c, "old"), text_of(c, "new")) for c in out]


def apply_lines(xml, sid, paragraphs, whole=None):
    """[(old, new)] for a section, each new found once in the draft's section and its old not at all (merging
    neighbouring chunks until they are), unchanged chunks left out. A section with verse is one line, `whole`."""
    if whole:
        return [(" ".join(text_of(p, "old") for p in paragraphs), " ".join(whole.split()))]
    span = review.section_span(xml, sid, "text")
    text = xml[span[0]:span[1]]
    lines = []
    for para in paragraphs:
        parts = chunks(para)
        k = 0
        while k < len(parts):
            old, new = parts[k]
            if old != new and (len(review._pattern(new.strip()).findall(text)) != 1
                               or review._pattern(old.strip()).search(text)):
                if len(parts) == 1:
                    raise ValueError(f"{sid}: no unique Apply line for {new[:60]!r}")
                j = k + 1 if k + 1 < len(parts) else k - 1
                a, b = sorted((k, j))
                parts[a:b + 1] = [(parts[a][0] + parts[b][0], parts[a][1] + parts[b][1])]
                k = a
                continue
            k += 1
        lines += [(o.strip(), n.strip().replace(PARAGRAPH_BREAK, "</p> <p>")) for o, n in parts if o != n]
    return lines


# ---------------------------------------------------------------- the review files

def _list(words, show):
    seen = collections.Counter(show(w) for w in words)
    return ", ".join(f"{label}" + (f" ×{n}" if n > 1 else "") for label, n in seen.items())


def item(work, number, sid, words, lines, unknown_first):
    """One numbered item: a section's (or the heading's) proposals and Apply lines."""
    homographs = [w for w in words if w.how == "homograph"]
    unknown = [w for w in words if w.how == "unknown" and id(w) in unknown_first]
    tags = [f"{len(words)} words"]
    if homographs:
        tags.append(f"{len(homographs)} homographs")
    if unknown:
        tags.append(f"{len(unknown)} unmarked")
    label = f"**{sid}**" + (" (heading)" if number == 0 else "")
    out = [f"{number}. {label} · " + " · ".join(tags)]
    rules_ = [w for w in words if "rule" in w.kinds]
    if rules_:
        out.append("   - spelling, approved rules: " + _list(rules_, lambda w: f"{w.printed} → {w.new}"))
    for kind, what in (("gaffiot", "Gaffiot's headword (check)"),
                       ("variant", "the only known form one alternation away (check)")):
        found = [w for w in words if kind in w.kinds]
        if found:
            out.append(f"   - spelling, {what}: " + _list(found, lambda w: f"{w.printed} → {w.new}"))
    caps = [w for w in words if "caps" in w.kinds]
    if caps:
        out.append("   - small capitals set as a capitalized word: " + _list(caps, lambda w: f"{w.printed} → {w.new}"))
    if homographs:
        out.append("   - homographs, a call each (`data/decisions/" + f"{work}.forms.tsv`" + "; the draft's in bold):")
        grouped = collections.OrderedDict()
        for w in homographs:
            grouped.setdefault((lexicon.key(w.spelled), w.new, tuple(w.options), w.reason), []).append(w)
        for (k, new, options, reason), ws in grouped.items():
            shown = " · ".join(f"**{o}**" if o == new else o for o in options)
            out.append(f"     - *{ws[0].printed}*" + (f" ×{len(ws)}" if len(ws) > 1 else "") + f": {shown}"
                       + (f" ({reason})" if reason else ""))
    decided = [w for w in words if w.how == "decided"]
    if decided:
        out.append("   - decided (forms.tsv): " + _list(decided, lambda w: f"{w.new}"))
    stems = [w for w in words if w.how == "gaffiot"]
    if stems:
        out.append("   - stem marked from Gaffiot against Wiktionary/Macronizer: " + _list(stems, lambda w: w.new))
    ruled = [w for w in words if "stem" in w.kinds]
    if ruled:
        out.append("   - stem marked by a rule (rules/macrons.tsv, data/rules/macrons.tsv): " + _list(ruled, lambda w: w.new))
    if unknown:
        out.append("   - no source marks (listed once, here): " + _list(unknown, lambda w: f"{w.printed} → {w.new}"))
    out += [f"   **Apply:** `{work}:{sid}` text: `{old}` → `{new}`" for old, new in lines]
    return "\n".join(out)


def decided(path):
    """True if a review file has a Decision line filled in."""
    if not path.exists():
        return False
    return any((m := review.DECISION.match(line)) and m.group(2).strip()
               for line in path.read_text(encoding="utf-8").splitlines())


def groups(sections):
    out, current, count = [], [], 0
    for s in sections:
        current.append(s)
        count += len(s.words())
        if count >= ITEM_WORDS:
            out.append(current)
            current, count = [], 0
    if current:
        out.append(current)
    return out


def checksum(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


SUMMARY_SUM = re.compile(r"^Draft checksum: `([0-9a-f]{64})`", re.M)


def run(work, division, look=None, force=False, today=None):
    """Write the draft, the review files and the summary. Returns a report dict."""
    name = work.name
    why = status.settled(name, division)
    if why:
        raise SystemExit(f"propose: {name} {division} is settled: {why}. Nothing written: a settled division "
                         f"changes only by accepted Apply lines (review apply) or by hand.")
    look = look or lexicon.lookup
    source = orig.path(name, division)
    if not source.exists():
        raise SystemExit(f"propose: {source} not found (the printed text is approved first)")
    head, sections, notes = read(source.read_text(encoding="utf-8"))
    titles = load_titles(work, division)
    if titles and list(titles) != [s.number for s in sections]:
        raise SystemExit(f"propose: {work.titles[division]} does not have one title for each section")
    for s in sections:
        s.title = tokens([("t", titles[s.number])]) if titles else []
        if titles:
            untitled(s)
    rules = spelling.load(name)
    forms = load_forms(name)
    used = set()
    analyse(head, sections, rules, forms, look, used, load_stems(name))
    stray = sorted(f"{sid}#{n} {k}" for sid, k, n in forms
                   if sid.split(".")[0] == division and (sid, k, n) not in used)
    if stray:
        raise SystemExit("propose: forms lines that match no word (the word as printed or as respelled, "
                         "the n-th copy in its section):\n  " + "\n  ".join(stray))
    layout = load_layout(name)
    stray = sorted(sid for sid in layout if sid.split(".")[0] == division
                   and sid not in {f"{division}.0", *(s.sid for s in sections), *(s.sid + "t" for s in sections if s.title)})
    if stray:
        raise SystemExit("propose: layout rows for no section: " + ", ".join(stray))
    if f"{division}.0" in layout:                        # the heading
        title = Section(0, f"{division}.0", [head])
        apply_layout(title, layout[title.sid][0])
        head = title.paras[0]
    for s in sections:
        if s.sid + "t" in layout:
            title = Section(0, s.sid + "t", [s.title])
            apply_layout(title, layout[title.sid][0])
            s.title = title.paras[0]
        if s.sid in layout:
            apply_layout(s, layout[s.sid][0])
    notes_ = {k: v for k, v in load_notes(name).items() if k[0].split(".")[0] == division}
    used_notes = apply_notes(sections, notes_)
    stray = sorted(f"{sid}#{n} {notes_[(sid, k, n)][0]}" for sid, k, n in notes_ if (sid, k, n) not in used_notes)
    if stray:
        raise SystemExit("propose: notes that match no word (the draft's word, the n-th copy in its section):\n  "
                         + "\n  ".join(stray))
    xml = draft(work, division, head, sections)
    problems = tei.check(xml, "text", division, work.first.get(division, 1))
    if problems:
        raise SystemExit("propose: the draft fails the TEI check:\n  " + "\n  ".join(problems))

    target = paths.text(name) / "draft" / f"{division}.xml"
    review_dir = paths.data(name) / "review"
    summary = review_dir / f"{division}-propose.md"
    if target.exists() and not force:
        recorded = SUMMARY_SUM.search(summary.read_text(encoding="utf-8")) if summary.exists() else None
        if not recorded or recorded.group(1) != checksum(target.read_text(encoding="utf-8")):
            raise SystemExit(f"propose: {target.as_posix()} was changed since propose wrote "
                             "it (or its checksum is missing); --force to overwrite")

    # The unknown words, listed once where first met.
    every = [("0", head_words(head))] + [(s.sid, s.words()) for s in sections]
    first_unknown, seen = set(), set()
    for _, ws in every:
        for w in ws:
            if w.how == "unknown" and lexicon.key(w.spelled) not in seen:
                seen.add(lexicon.key(w.spelled))
                first_unknown.add(id(w))

    today = today or datetime.date.today().isoformat()
    written, kept = [], []
    review_dir.mkdir(parents=True, exist_ok=True)
    for n, group in enumerate(groups(sections), 1):
        path = review_dir / f"{division}-{n:02d}.md"
        first, last = group[0].sid, group[-1].sid
        if decided(path):
            kept.append(path)
            continue
        items = []
        if n == 1 and head:
            items.append(item(name, 0, f"{division}.0", head_words(head),
                              [(text_of(head, "old"), text_of(head, "new"))]
                              if text_of(head, "old") != text_of(head, "new") else [], first_unknown))
        for s in group:
            whole = blocks(s) if "⟦" in layout.get(s.sid, ("",))[0] else None
            lines = apply_lines(xml, s.sid, [s.title], None) if s.title else []
            items.append(item(name, s.number, s.sid, s.words(), lines + apply_lines(xml, s.sid, s.paras, whole),
                              first_unknown))
        title = f"{first}–{last}" if first != last else first
        body = [f"# {work.short} {division} ({title}): spelling and macrons proposed", "",
                f"Made by `python -m pipeline propose {name} {division}` on {today} from `text/orig/{division}.xml`. "
                f"The draft `text/draft/{division}.xml` already holds every proposal here; each **Apply** line is a "
                "sentence or more as printed (lines joined) → as proposed, so `python -m pipeline review check` finds "
                "it applied. Not listed one by one: u/v and i/j (the dictionaries' and the i/j rule's), the print's "
                "accents dropped, and the dictionaries' one marking of a word. To change a call, write it in "
                f"`data/decisions/{name}.forms.tsv` (`id word form note`, one occurrence: `L1.12#2` the word's second copy in the section) or in the work's "
                f"rules (`data/rules/`), then propose again: this file is kept once its Decision is filled in. "
                f"Totals and every word no source marks: `{division}-propose.md`.", "",
                f"## {title}", "", "**Decision:**", "", "\n\n".join(items), ""]
        path.write_text("\n".join(body), encoding="utf-8", newline="\n")
        written.append(path)

    for path in sorted(review_dir.glob(f"{division}-[0-9][0-9].md")):
        if path not in written and path not in kept:
            if decided(path):
                kept.append(path)                       # a decided file a re-run no longer writes: kept, reported
            else:
                path.unlink()                           # an undecided file of an earlier run
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(xml, encoding="utf-8", newline="\n")
    report = totals(every)
    report.update(notes=notes, written=written, kept=kept, draft=target)
    summary.write_text(summary_text(work, division, every, report, checksum(xml), today), encoding="utf-8",
                       newline="\n")
    report["summary"] = summary
    return report


def head_words(head):
    return [t[1] for t in head if t[0] == "w"]


def totals(every):
    words = [w for _, ws in every for w in ws]
    hows = collections.Counter(w.how for w in words)
    kinds = collections.Counter(k for w in words for k in w.kinds)
    return {"words": len(words), "hows": hows, "kinds": kinds,
            "unknown_forms": len({lexicon.key(w.spelled) for w in words if w.how == "unknown"})}


def summary_text(work, division, every, report, digest, today):
    hows, kinds = report["hows"], report["kinds"]
    unknown = collections.OrderedDict()
    homographs = collections.Counter()
    for sid, ws in every:
        for w in ws:
            if w.how == "unknown":
                unknown.setdefault(lexicon.key(w.spelled), [w, sid, 0])[2] += 1
            if w.how == "homograph":
                homographs[" · ".join(w.options)] += 1
    lines = [f"# {work.short} {division}: what propose made", "",
             f"`python -m pipeline propose {work.name} {division}`, {today}. The draft is `text/draft/{division}.xml`; "
             f"the items are `{division}-NN.md`.", "",
             f"Draft checksum: `{digest}` (propose refuses to overwrite a draft changed since; --force)", "",
             "| | Words |", "|---|---:|",
             f"| words | {report['words']} |"]
    for label, n in (("marked as the dictionaries' one form", hows["lexicon"]),
                     ("stem marked from Gaffiot against Wiktionary/Macronizer", hows["gaffiot"]),
                     ("fixed forms (brief.md: final -i, usque, quandoquidem)", hows["fixed"]),
                     ("homographs (a call each)", hows["homograph"]),
                     ("decided (forms.tsv)", hows["decided"]),
                     ("no source marks", hows["unknown"]),
                     ("roman numerals as printed", hows["numeral"]),
                     ("respelled by an approved rule", kinds["rule"]),
                     ("respelled to Gaffiot's headword (check)", kinds["gaffiot"]),
                     ("respelled to the only known form one alternation away (check)", kinds["variant"]),
                     ("taken as names (printed spelling kept but u/v, i/j, æ/œ)", kinds["name"]),
                     ("accents dropped", kinds["accent"]),
                     ("stem marked by a rule (rules/macrons.tsv, data/rules/macrons.tsv)", kinds["stem"]),
                     ("small capitals lowered", kinds["caps"])):
        lines.append(f"| {label} | {n} |")
    if report["notes"]:
        lines += ["", f"{report['notes']} margin notes in the printed text are not in the draft (brief.md: they "
                  "become notes only where the work's HUMAN.md says)."]
    lines += ["", f"## Homographs by form ({sum(homographs.values())} words)", ""]
    lines += [f"- {form}: {n}" for form, n in homographs.most_common()]
    lines += ["", f"## Words no source marks ({len(unknown)} forms)", "",
              "Each listed once, in the item of the section where it is first met; the stem is left unmarked (endings "
              "-ōrum/-ārum marked). Names among them go to the names list.", ""]
    lines += [f"- {w.printed} → {w.new} ({sid}{', ' + str(n) + '×' if n > 1 else ''})" for w, sid, n in unknown.values()]
    return "\n".join(lines) + "\n"

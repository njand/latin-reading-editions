"""Macrons (brief.md, Macrons), ported from the Castellio pipeline's macronize.py.

W/M candidates give the forms; Gaffiot's headword and principal parts decide the stem and hidden quantities where
they mark them (`gaffiot_stem`); W/M decide endings. A candidate also says where u is consonantal (v), since the
printed text writes u and v by position only. The distinct (u/v, long vowels) markings left are the options: one
option is decided; several make a homograph, decided only by data/decisions/<work>.forms.tsv (or listed for a
call). Fixed forms from brief.md (final -i, usque, quandoquidem) override the lexicon.

Then `jv` (consonantal i → j, brief: j wherever pronounced) and `finish` (the vowel before j unmarked, æ/œ for
diphthongs where neither vowel is marked)."""

import re
import unicodedata
from dataclasses import dataclass

from pipeline.lexicon import Entry, key, nfc, plain, unligature

VOWELS = "aeiouy"
LONG = dict(zip("aeiouyAEIOUY", "āēīōūȳĀĒĪŌŪȲ"))

# brief.md, Macrons: final -i short in these, long in utī (conjunction), velutī, ibīdem, ibīque, ubīque (C141);
# quandoquidem with the o unmarked (C40). The whole form is fixed.
FIXED = {k: f for f in ("mihi", "tibi", "sibi", "ubi", "ibi", "mihique", "tibique", "sibique", "mihimet", "sibimet",
                        "nisi", "quasi", "cui", "sīcuti", "utinam", "utique", "ubinam", "ubivīs", "ubicumque",
                        "alicubi", "sīcubi", "nēcubi", "velutī", "ibīdem", "ibīque", "ubīque", "quandoquidem",
                        "ve")                     # -ve printed as a word of its own (Hercules ve)
         for k in [key(f)]}
# usque with a short u (C80): W/M's least-marked form, Gaffiot's ūsque overruled (hūcusque keeps hūc's ū).
NOT_GAFFIOT = {"usque", "adusque", "abusque", "hucusque", "quousque"}
ENCLITICS = ("que", "ne", "ve")
# Words that only end like an enclitic.
NEVER_SPLIT = {"atque", "neque", "quisque", "quaeque", "quodque", "quidque", "quoque", "ubique", "undique",
               "usque", "denique", "plerumque", "namque", "uterque", "utraque", "utrumque", "quicumque",
               "quaecumque", "quodcumque", "cumque", "itaque", "bene", "sine", "nomine", "homine", "siue", "seu",
               "neue", "caue", "pene", "paene", "superne", "mane", "sane", "plane", "fortasse", "quandoque", "unde",
               "ne", "pone", "inde", "deinde", "proinde", "abunde", "ue", "que", "utique", "quinque", "naue",
               "boue", "quemque", "cuique", "quique", "quaque", "unumquemque", "utroque", "quamque", "ubiue"}


def quantities(word):
    """[(vowel index in the plain word, 'L' long / 'S' short / '?' uncertain / '' unmarked)] for each vowel."""
    out, index = [], 0
    for char in unicodedata.normalize("NFD", nfc(word)):
        if unicodedata.category(char) == "Mn":
            if out and out[-1][0] == index - 1:
                mark = {"̄": "L", "̆": "S"}.get(char, "")
                if char == "̆" and out[-1][1] == "L":
                    mark = "?"
                if mark:
                    out[-1] = (out[-1][0], mark)
            continue
        if char.lower() in VOWELS:
            out.append((index, ""))
        index += 1
    return out


def long_vowels(word):
    return {i for i, m in quantities(word) if m == "L"}


def mark(word, longs):
    """The plain letters of `word` (case kept) with a macron on each index in `longs` and none elsewhere."""
    letters = nfc("".join(c for c in unicodedata.normalize("NFD", nfc(word)) if unicodedata.category(c) != "Mn"))
    return "".join(LONG[c] if i in longs and c in LONG else c for i, c in enumerate(letters))


# ---------------------------------------------------------------- Gaffiot for stems

def gaffiot_stem(candidate, heads):
    """{plain index: 'L'/'S'} that Gaffiot marks in this candidate's stem: from the headword and principal parts
    of the candidate's lemma (or of the only entry), each counting only the stem it shares with the word, before
    its own last vowel group. Where the parts disagree (vĕniō, vēnī) Gaffiot is silent."""
    word = key(candidate.form)
    lemmas = {key(lemma) for lemma in candidate.lemmas} - {word} or {word}
    entries = [parts for parts in heads if key(parts[0]) in lemmas] or (heads if len(heads) == 1 else [])
    scored = []
    for parts in entries:
        head_key = key(parts[0])
        for number, part in enumerate(parts):
            part_key = key(part)
            offsets = [0] + [k for k in range(1, 5) if number and plain(part)[:1] not in VOWELS + "æœ"
                             and word[:k] == head_key[:k]]
            for offset in offsets:
                shared = 0
                while shared < min(len(word) - offset, len(part_key)) and word[offset + shared] == part_key[shared]:
                    shared += 1
                if shared >= 3:
                    scored.append((offset + shared, offset, shared, part))
    if not scored:
        return {}
    best = max(total for total, *_ in scored)
    word_groups = [m.start() for m in re.finditer(r"[aeiouy]+", word)]
    ending = word_groups[-1] if word_groups else len(word)    # Gaffiot never decides the word's last syllable
    votes, heard = {}, {}
    for total, offset, shared, part in scored:
        part = unligature(part)
        part_key = key(part)
        groups = [(m.start(), m.end()) for m in re.finditer(r"[aeiouy]+", part_key)]
        for i, m in quantities(part):
            if m not in ("L", "S") or offset + i >= ending:
                continue
            after = next((start for start, _ in groups if start > i), None)
            if after is None or groups[-1][0] <= i:
                continue                                  # the part's own last syllable: its ending
            consonants_end = next(end for start, end in groups if start <= i < end)
            if after <= shared:
                heard.setdefault(offset + i, set()).add(m)
            if total == best and after < shared and consonants_end <= shared:
                votes.setdefault(offset + i, set()).add(m)
    return {i: marks.pop() for i, marks in votes.items() if len(marks) == 1 and heard[i] == marks}


def with_gaffiot(candidate, heads):
    """The candidate's long vowels with Gaffiot's stem marks applied, and how many marks Gaffiot changed."""
    longs = {i for i, m in quantities(candidate.form) if m == "L"}
    uncertain = {i for i, m in quantities(candidate.form) if m == "?"}
    stem = gaffiot_stem(candidate, heads)
    changed = 0
    for i, m in stem.items():
        if m == "L" and i not in longs:
            longs.add(i)
            changed += i not in uncertain
        elif m == "S" and i in longs:
            longs.discard(i)
            changed += i not in uncertain
    for i in uncertain - set(stem):
        longs.discard(i)                                  # quantity uncertain and Gaffiot silent: unmarked
    return frozenset(longs), changed


# ---------------------------------------------------------------- choosing

@dataclass(frozen=True)
class Option:
    letters: str          # the word's plain letters, lower case, v where consonantal, i for i and j
    longs: frozenset


@dataclass
class Choice:
    option: Option = None
    how: str = ""         # lexicon, gaffiot, fixed, homograph, unknown
    options: tuple = ()   # the distinct options when it was a homograph
    sources: tuple = ()   # [(W/M form, sources)] behind each option, for the review file


def fold(letters):
    return letters.replace("j", "i").replace("v", "u")


def with_uv(form, letters):
    """`letters` (plain, lower case) with v wherever the candidate form writes v; None if they spell otherwise."""
    cand = unligature(plain(form))
    if len(cand) != len(letters) or fold(cand) != fold(letters):
        return None
    return "".join("v" if c == "v" else ("u" if l == "v" else l) for c, l in zip(cand, letters))


def choose(word, entry, starts_sentence=False):
    """The Choice for `word` (its letters, ae/oe apart, any case) from its lexicon entry. A capitalized word inside
    a sentence takes the capitalized candidates if there are any (a name); at a sentence's start, all of them."""
    letters = unligature(plain(word))
    k = key(word)
    if k in FIXED:
        fixed = FIXED[k]
        return Choice(Option(with_uv(fixed, letters), frozenset(long_vowels(fixed))), "fixed")
    candidates = entry.candidates
    if word[:1].isupper() and not starts_sentence and any(c.form[:1].isupper() for c in candidates):
        candidates = [c for c in candidates if c.form[:1].isupper()]
    candidates = [c for c in candidates if with_uv(c.form, letters) is not None]
    # A diaeresis (W's Israël) only notes a hiatus another candidate marks with macrons.
    candidates = [c for c in candidates if "̈" not in unicodedata.normalize("NFD", c.form)] or candidates
    if not candidates:
        return Choice(how="unknown")
    if k in NOT_GAFFIOT:
        c = min(candidates, key=lambda c: len(long_vowels(c.form)))
        return Choice(Option(with_uv(c.form, letters), frozenset(long_vowels(c.form))), "fixed")
    options, given = {}, set()
    for c in candidates:
        longs, _ = with_gaffiot(c, entry.gaffiot)
        option = Option(with_uv(c.form, letters), longs)
        options.setdefault(option, []).append(c)
        given.add(Option(option.letters, frozenset(long_vowels(c.form))))
    sources = tuple((cs[0].form, "".join(sorted(set("".join(c.sources for c in cs))))) for cs in options.values())
    if len(options) == 1:
        # Gaffiot's stem can make two real forms one (eadem, eādem; supervenit, supervēnit). Where W and M both
        # give more than one, the word is still a homograph, its options as they give them.
        both = {}
        for c in candidates:
            if set(c.sources) >= {"M", "W"} and c.form[:1].islower():
                both.setdefault(Option(with_uv(c.form, letters), frozenset(long_vowels(c.form))), []).append(c)
        if len(both) > 1:
            picked, order = default(both, entry)
            return Choice(picked, "homograph", tuple(order), tuple((cs[0].form, "MW") for cs in both.values()))
        option = next(iter(options))
        return Choice(option, "lexicon" if option in given else "gaffiot", (), sources)
    picked, order = default(options, entry)
    return Choice(picked, "homograph", tuple(order), sources)


def frequency(cands, entry):
    """Gaffiot's frequency index of the commonest lemma behind these candidates (lower: commoner), or None."""
    found = [h.freq for h in entry.heads if h.freq is not None
             and key(h.form) in {re.sub(r"\d+$", "", key(l)) for c in cands for l in c.lemmas}]
    return min(found) if found else None


def default(options, entry):
    """(the option the draft takes, all options in order) for a homograph: the commoner word by Gaffiot's
    frequency index where every option has one and one is lowest; else the option more sources give; else the
    lexicon's order. A default only: the homograph is still listed for a call."""
    order = list(options)
    freqs = {o: frequency(options[o], entry) for o in order}
    count = {o: len(set("".join(c.sources for c in options[o]))) for o in order}
    order.sort(key=lambda o: -count[o])
    if all(f is not None for f in freqs.values()):
        order.sort(key=lambda o: freqs[o])
    return order[0], order


def split_enclitic(word, entry):
    """(host, enclitic) when `word` is unknown to the lexicon and ends in -que/-ne/-ve; else (word, '')."""
    if entry.candidates or key(word) in NEVER_SPLIT:
        return word, ""
    for enclitic in ENCLITICS:
        if key(word).endswith(fold(enclitic)) and len(word) > len(enclitic) + 1:
            return word[:-len(enclitic)], word[-len(enclitic):]
    return word, ""


# ---------------------------------------------------------------- consonantal i, and the finished word

PREFIXES = {"ab", "ad", "con", "dis", "in", "ob", "sub", "per", "e", "ex", "coad", "superin"}
# Compounds of jaciō, always with j (abjiciō, ējiciō), not Gaffiot's abiciō (brief: C16, C17).
JICIO_PREFIXES = {"ab", "ad", "con", "dis", "in", "ob", "sub", "e", "de", "re", "pro", "tra", "trans", "circum",
                  "inter", "super", "prae", "superin"}
# Compounds of jaciō whose prefix is long by nature: ējiciō, dējiciō, prōjiciō, trājiciō; dījūdicō.
LONG_BEFORE_J = re.compile(r"(e|de|pro|tra)j(?:ic|ec|ac)|(di)jud|(de)j(?:er|ur)|(e)jur")
OBEX = {"obicem", "obice", "obices", "obicibus", "obicum"}
# Greek initial i before a vowel (a fixed list).
GREEK_INITIAL = ("iamb", "ion", "iasp", "iacch", "iopas")
# i before a vowel that stays a vowel: forms of eō and its compounds (iērunt, redierant), and Greek ι between
# vowels (Achaia); Latin words the Greek pattern would catch, whose i is a consonant (major, pejor, plēbējus).
EO = re.compile(r"^(ab|ad|amb|co|ex|in|intro|ob|per|prae|prod|red|sub|trans|inter|circum|uen|ven)?ie(r|b|n|ram|ndu)")
GREEK_I = re.compile(r"[ae]i[ao]")
VOCALIC_I = re.compile(r"tenui|uior|^troiu[sm]$")                  # tenuiōre, adsiduior: the i begins the ending; Trōius (Trōja keeps its j)
LATIN_J = re.compile(r"^(maio|peio|plebei|petrei|eiac|aio|traian)")
MAY = {"maias": "majas", "maii": "maji", "maiis": "majis"}                # the month, as majo: Gaffiot's Maius, i between vowels


def jv(letters):
    """Consonantal i → j in a word's plain lower-case letters (u/v already decided): initial i before a vowel,
    i between vowels, i after a prefix before a vowel (con|jungō, ob|jēcit); ab|iciō → abjiciō."""
    if letters in MAY:
        return MAY[letters]
    if EO.match(letters) or VOCALIC_I.search(letters) or (GREEK_I.search(letters) and not LATIN_J.match(letters)):
        return letters
    out = list(letters)

    def vowel(i):
        if not 0 <= i < len(letters) or letters[i] not in VOWELS:
            return False
        return not (letters[i] == "u" and i > 0 and letters[i - 1] in "qg" and i + 1 < len(letters))

    for i, c in enumerate(letters):
        if c != "i":
            continue
        if vowel(i + 1) and (i == 0 or vowel(i - 1)) and (i + 1 >= len(letters) or letters[i + 1] != "i"):
            if i == 0 and letters.startswith(GREEK_INITIAL):
                continue
            out[i] = "j"
        elif letters[:i] in PREFIXES and re.match(r"i(ac|ec|ic|un|uc|ur|us|um|uv|ug|ut|ud|oc)", letters[i:]):
            out[i] = "j"
        elif letters[:i] in JICIO_PREFIXES and re.match(r"i(ic|ec|ac)", letters[i:]):
            out[i] = "j"
        elif letters[:i] in JICIO_PREFIXES and re.match(r"ic[ie]", letters[i:]) and letters.removesuffix("que") not in OBEX:
            out[i] = "ji"                                 # ab|iciō → abjiciō: the j is pronounced (C17)
    return "".join(out).replace("jurisiur", "jurisjur").replace("jusiur", "jusjur")   # jūris|jūrandum, jūs|jūrandum


def ligatures(word):
    """ae → æ, oe → œ where neither vowel is marked. A co- compound's oe stays two vowels (coeō, coerceō),
    except coepī's, coetus' and coenobium's and coemētērium's (cœnobium); so does intro-'s (introeō)."""
    out = re.sub(r"([Aa])e(?![̄̈])|AE(?![̄̈])", lambda m: "Æ" if m.group()[0] == "A" else "æ", nfc(word))
    hiatus = re.match(r"[Cc][Oo](?=[Ee](?![PpTtLl]|[Nn]ob|[Mm]ēt))|[Ii]ntro(?=e)", out)
    head, out = (hiatus.group(), out[hiatus.end():]) if hiatus else ("", out)
    out = re.sub(r"([Oo])e(?![̄̈])|OE(?![̄̈])", lambda m: "Œ" if m.group()[0] == "O" else "œ", out)
    return head + out


def finish(letters, longs, capital=False, hiatus=False):
    """The reading-text word from its plain letters (v decided, i not yet j) and long vowels: consonantal i → j,
    the vowel before j unmarked (ejus) but ē|jiciō, trā|jēcit long, æ/œ for diphthongs (none where the print
    shows a hiatus), the first letter capital if `capital`."""
    with_j = jv(letters)
    if len(with_j) != len(letters):                       # ab|iciō → abjiciō: indices after the j move on
        at = next(i for i, (a, b) in enumerate(zip(letters, with_j)) if a != b)
        longs = {i + (i > at) for i in longs}
    letters = with_j
    longs = {i for i in longs if not (i + 1 < len(letters) and letters[i + 1] == "j")}
    if m := LONG_BEFORE_J.match(letters):
        longs.add(m.end(m.lastindex) - 1)
    word = mark(letters, longs)
    if capital:
        word = word[:1].upper() + word[1:]
    return word if hiatus else ligatures(word)


def describe(option, capital=False):
    """An option as it would be written (for review files)."""
    return finish(option.letters, option.longs, capital)

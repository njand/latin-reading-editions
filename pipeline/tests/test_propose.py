import re
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from pipeline import lexicon, macrons, orig, paths, propose, review, spelling, status, tei, works
from pipeline.lexicon import Candidate, Entry, Head

# Blocks in the form `python -m pipeline latin macron` prints them (made up for the tests, not copied).
BLOCKS = {
    "est": "est  [MW]  ← sum (MW)\n    M:v3spia---",
    "hoc": "hoc  [MW]  ← hic (MW)\n    M:p-s---na-\nhōc  [MW]  ← hic (MW)\n    M:p-s---nb-",
    "uenit": "venit  [MW]  ← veniō (W)\n    W:present\nvēnit  [MW]  ← veniō (W)\n    W:perfect\n"
             "  G Gaffiot: vĕnĭō, vēnī, ventum, īre [freq 4]",
    "eius": "eius  [MW]  ← is (MW)\n    W:genitive",
    "seruus": "servus  [MW]  ← servus (MW)\n    W:nominative\n  G Gaffiot: servus, ī [freq 5]",
    "roma": "Rōma  [MW]  ← Rōma (MW)\n    W:nominative\nRōmā  [MW]  ← Rōma (MW)\n    W:ablative",
    "coelesti": "coelestī  [MW]  ← caelestis (M), coelestis (W)\n    M:a-s---fb-\n"
                "  G Gaffiot: cælestis, e [freq 9] · cœlestis",
    "caelesti": "caelestī  [MW]  ← caelestis (MW)\n    M:a-s---fb-\n  G Gaffiot: cælestis, e [freq 9]",
    "mihi": "mihī  [MW]  ← ego (MW)\n    W:dative",
    "uolui": "voluī  [MW]  ← volō (MW)\n    W:perfect\nvolvī  [W]  ← volvō (W)\n    W:perfect",
    "terra": "terra  [MW]  ← terra (MW)\n    W:nominative\nterrā  [MW]  ← terra (MW)\n    W:ablative",
    "ex": "ex  [MW]  ← ex (MW)\n    W:prep",
    "cepit": "cēpit  [MW]  ← capiō (MW)\n    W:perfect",
    "coepit": "coepit  [MW]  ← coepī (MW)\n    W:perfect",
    "magis": "magis  [MW]  ← magis (MW)\n    W:adv\nmagīs  [MW]  ← magus (MW)\n    W:dative\n"
             "  G Gaffiot: măgĭs [freq 4] · măgus, ī [freq 12]",
}


def fetcher(keys):
    return {k: BLOCKS.get(k, f"{k}: no source knows this form") for k in keys}


def look(forms):
    return lexicon.lookup(forms, fetcher)


class Lexicon(unittest.TestCase):
    def test_parse(self):
        entry = lexicon.parse(BLOCKS["coelesti"])
        self.assertEqual([c.form for c in entry.candidates], ["coelestī"])
        self.assertEqual(entry.candidates[0].lemmas, ["caelestis", "coelestis"])
        self.assertEqual([(h.form, h.main, h.freq) for h in entry.heads],
                         [("cælestis", True, 9), ("cœlestis", False, None)])

    def test_lookup_with_fetcher_folds_keys(self):
        found = look(["Venit", "vniuersa"])
        self.assertTrue(found["uenit"].known)
        self.assertFalse(found["uniuersa"].known)


class Printed(unittest.TestCase):
    def test_marks_dropped(self):
        self.assertEqual(spelling.printed("verò")[0], "vero")
        self.assertTrue(spelling.printed("verò")[1]["accent"])
        self.assertEqual(spelling.printed("pręclara")[0], "præclara")
        base, info = spelling.printed("fructûs")
        self.assertEqual((base, info["long"]), ("fructus", {5}))
        self.assertTrue(spelling.printed("poëta")[1]["hiatus"])

    def test_accent_on_a_consonant(self):
        self.assertEqual(spelling.printed("inauditæq\u0301ue")[0], "inauditæque")
        self.assertEqual([t[0] for t in propose.tokens([("t", "ignorantiæq\u0301ue pœnis")])], ["w", "s", "w"])

    def test_caps_and_numerals(self):
        self.assertEqual(spelling.printed("AETERNAE")[0], "Aeternae")
        self.assertTrue(spelling.printed("XVI")[1]["numeral"])
        self.assertTrue(spelling.printed("V")[1]["numeral"])              # Martino V.
        self.assertFalse(spelling.printed("I")[1]["numeral"])             # ī, the imperative
        self.assertEqual(spelling.printed("XVI")[0], "XVI")

    def test_keep_j(self):
        self.assertEqual(spelling.keep_j("Pretejannes", spelling.fold("Pretejannes")), "pretejannes")
        self.assertEqual(spelling.keep_j("primordijs", spelling.fold("primordijs")), "primordiis")


class Rules(unittest.TestCase):
    rows = [{"old": "quotidi", "new": "cotidi", "scope": "stem", "note": "s"},
            {"old": "caussa", "new": "causa", "scope": "word", "note": "w"},
            {"old": "me cum", "new": "mecum", "scope": "phrase", "note": "p"}]

    def test_word_stem_enclitic(self):
        rules = spelling.Rules(self.rows)
        self.assertEqual(rules.word("quotidie")[0], "cotidie")
        self.assertEqual(rules.word("caussa")[0], "causa")
        self.assertEqual(rules.word("caussaque")[0], "causaque")
        self.assertIsNone(rules.word("causa"))

    def test_phrase_with_a_printed_hyphen(self):
        rules = spelling.Rules(self.rows + [{"old": "pro-rex", "new": "prorex", "scope": "phrase", "note": ""}])
        spelled = lambda text: [t[1].spelled for t in propose.phrases(propose.tokens([("t", text)]), rules) if t[0] == "w"]
        self.assertEqual(spelled("Pro-Rex autem"), ["prorex", ""])
        self.assertEqual(spelled("pro rex autem"), ["", "", ""])          # a rule with a hyphen leaves two words alone
        self.assertEqual(spelled("me-cum eo"), ["", "", ""])              # and one without it a printed hyphen

    def test_phrase(self):
        rules = spelling.Rules(self.rows)
        para = propose.tokens([("t", "et me cum eo")])
        out = propose.phrases(para, rules)
        words = [t[1] for t in out if t[0] == "w"]
        self.assertEqual([w.printed for w in words], ["et", "me cum", "eo"])
        self.assertEqual(words[1].spelled, "mecum")

    def test_work_rows_come_last(self):
        rules = spelling.Rules(self.rows + [{"old": "quotidi", "new": "quotidi", "scope": "stem", "note": ""}])
        self.assertEqual(rules.word("quotidie")[0], "quotidie")


class Gaffiot(unittest.TestCase):
    def test_headword_spelling(self):
        entry = lexicon.parse(BLOCKS["coelesti"])
        self.assertEqual(spelling.gaffiot("coelesti", entry), "caelesti")

    def test_main_entry_kept(self):
        self.assertIsNone(spelling.gaffiot("caelesti", lexicon.parse(BLOCKS["caelesti"])))

    def test_variants_by_tier(self):
        tiers = spelling.variants("caepit")
        self.assertIn("coepit", tiers[0])
        self.assertIn("cepit", tiers[3])
        self.assertIn("siderum", spelling.variants("syderum")[1])
        self.assertEqual(spelling.variants("que"), [])


class UV(unittest.TestCase):
    def test_rule(self):
        self.assertEqual(spelling.uv_rule("consaluus"), "consalvus")
        self.assertEqual(spelling.uv_rule("paiua"), "paiva")
        self.assertEqual(spelling.uv_rule("quiloam"), "quiloam")
        self.assertEqual(spelling.uv_rule("uenit"), "venit")

    def test_from_candidate(self):
        self.assertEqual(macrons.with_uv("servus", "seruus"), "servus")
        self.assertIsNone(macrons.with_uv("servus", "seruos"))


class JV(unittest.TestCase):
    def test_consonantal_i(self):
        for plain, want in (("eius", "ejus"), ("cuius", "cujus"), ("iam", "jam"), ("maiorem", "majorem"), ("maias", "majas"), ("maii", "maji"),
                            ("troia", "troja"), ("adiumentum", "adjumentum"), ("subiugo", "subjugo"),
                            ("abicio", "abjicio"), ("iaponios", "japonios"), ("iurisiurandi", "jurisjurandi"), ("adiudicata", "adjudicata"), ("iusiurandum", "jusjurandum")):
            self.assertEqual(macrons.jv(plain), want, plain)

    def test_vocalic_i(self):
        for plain in ("iambus", "ionia", "ierunt", "redierunt", "achaia", "primordiis", "indi", "troius", "iopas", "obicemque"):
            self.assertEqual(macrons.jv(plain), plain)


class Ligatures(unittest.TestCase):
    def test_hiatus(self):
        for plain, want in (("introeunt", "introeunt"), ("coenobium", "cœnobium"), ("coerceo", "coerceo"), ("coepit", "cœpit")):
            self.assertEqual(macrons.ligatures(plain), want)


class Choose(unittest.TestCase):
    def test_one_option(self):
        c = macrons.choose("seruus", lexicon.parse(BLOCKS["seruus"]))
        self.assertEqual((c.how, c.option.letters), ("lexicon", "servus"))

    def test_consonantal_v_kept_from_lemmas(self):
        # latin-ref merges vī (vīs) into uī, spelled like uō 'wet'; the lemma's v wins
        self.assertEqual(lexicon.keep_v("uī", ["uō", "vis", "vī", "vīs"]), "vī")
        self.assertEqual(lexicon.keep_v("uerō", ["uō"]), "uerō")            # no lemma spells it v
        self.assertEqual(lexicon.keep_v("suāvis", ["suāvis"]), "suāvis")
        self.assertEqual(lexicon.keep_v("tuī", ["tū", "tuus"]), "tuī")      # a vowel u stays
        self.assertEqual(lexicon.keep_v("solūtīs", ["solvō"]), "solūtīs")    # before a consonant: a vowel
        self.assertEqual(lexicon.keep_v("neu", ["nēve"]), "neu")              # word-final
        self.assertEqual(lexicon.keep_v("soluerant", ["solvō"]), "solverant")
        self.assertEqual(lexicon.keep_v("Euangelium", ["evangelium"], ["ĕuangĕlĭum"]), "Euangelium")  # Gaffiot's u
        self.assertEqual(lexicon.keep_v("uī", ["vī"], ["vīs"]), "vī")
        self.assertEqual(lexicon.keep_v("ēvangeliō", ["evangelium"], ["ĕuangĕlĭum"]), "ēuangeliō")
        self.assertEqual(lexicon.keep_v("siluīs", ["silva"], ["sĭlŭa", "silva"]), "silvīs")    # Gaffiot heads both
        self.assertEqual(lexicon.keep_v("volvī", ["volvō"], ["volvō"]), "volvī")

    def test_options_that_finish_alike_are_one(self):
        block = ("baiulāret  [W]  ← baiulō (W)\n    W:subjunctive\nbāiulāret  [W]  ← bāiulāret (W)\n    W:form-of\n"
                 "  G Gaffiot: băjŭlō [freq 16]")
        lex = {"baiularet": lexicon.parse(block)}
        w = propose.Word("baiularet", base="baiularet", info={"hiatus": False}, spelled="baiularet")
        new = propose.mark_word(w, "baiularet", False, None, lambda f: lex[lexicon.key(f)], lex)
        self.assertEqual((new, w.how, w.options), ("bajulāret", "lexicon", []))

    def test_the_series_stems_after_the_works_own(self):
        stems = propose.load_stems("maffei")
        self.assertIn(("lusitan", "lūsītān"), stems)
        self.assertIn(("narr", "narr"), stems)                     # rules/macrons.tsv
        self.assertLess(stems.index(("lusitan", "lūsītān")), stems.index(("narr", "narr")))

    def test_stem_rule(self):
        stems = [("lusitan", "lūsītān")]
        self.assertEqual(propose.apply_stems("Lūsitānīs", stems), "Lūsītānīs")       # the tool's short ī
        self.assertEqual(propose.apply_stems("Lusitanicæ", stems), "Lūsītānicæ")     # a decided form, stem unmarked
        self.assertEqual(propose.apply_stems("lūsitānōrum", stems), "lūsītānōrum")
        self.assertEqual(propose.apply_stems("Lusus", stems), "Lusus")
        self.assertEqual(propose.apply_stems("Lūsī", stems), "Lūsī")
        self.assertEqual(propose.apply_stems("Malacā", [("malaca", "malāca")]), "Malācā")   # a decided ablative keeps its ending
        self.assertEqual(propose.apply_stems("Goānus", [("goa", "gōa")], True), "Gōānus")

    def test_lone_enclitic_joins(self):
        rules = spelling.Rules([{"old": "iudaei", "new": "judaei", "scope": "word", "status": "approved", "note": ""}])
        def para(*words):
            out = []
            for w in words:
                out += [("s", " "), ("w", propose.Word(w))] if out else [("w", propose.Word(w))]
            return out
        got = propose.phrases(para("partes", "ue", "duas"), rules)
        self.assertEqual([(t[1].printed, t[1].spelled) for t in got if t[0] == "w"],
                         [("partes ue", "partesve"), ("duas", "")])
        got = propose.phrases(para("Iudæi", "ve", "cùm", "que"), rules)
        self.assertEqual([t[1].spelled for t in got if t[0] == "w"], ["judaeive", "cumque"])
        got = propose.phrases(para("timeo", "ne", "veniat"), rules)       # ne alone is the conjunction
        self.assertEqual(len([t for t in got if t[0] == "w"]), 3)

    def test_homograph(self):
        c = macrons.choose("hoc", lexicon.parse(BLOCKS["hoc"]))
        self.assertEqual(c.how, "homograph")
        self.assertEqual([macrons.describe(o) for o in c.options], ["hoc", "hōc"])

    def test_uv_homograph(self):
        c = macrons.choose("uolui", lexicon.parse(BLOCKS["uolui"]))
        self.assertEqual(sorted(o.letters for o in c.options), ["volui", "volvi"])
        self.assertEqual(c.option.letters, "volui")                 # more sources

    def test_frequency_default(self):
        c = macrons.choose("magis", lexicon.parse(BLOCKS["magis"]))
        self.assertEqual(macrons.describe(c.option), "magis")

    def test_fixed_final_i(self):
        c = macrons.choose("mihi", lexicon.parse(BLOCKS["mihi"]))
        self.assertEqual((c.how, macrons.describe(c.option)), ("fixed", "mihi"))

    def test_unknown(self):
        self.assertEqual(macrons.choose("calecutum", Entry()).how, "unknown")

    def test_gaffiot_stem(self):
        cand = Candidate("venit", "W", ["veniō"])
        self.assertEqual(macrons.gaffiot_stem(cand, [["vĕnĭō", "vēnī", "ventum", "īre"]]), {})

    def test_gaffiot_does_not_merge_two_forms(self):
        """eadem and eādem, both in W and M, stay a homograph though Gaffiot's stem marks both alike."""
        entry = Entry(candidates=[Candidate("eadem", "MW", ["īdem"]), Candidate("eādem", "MW", ["īdem"])],
                      gaffiot=[["ĕădem"], ["ĕādem"], ["īdem", "ĕădem", "ĭdem"]],
                      heads=[Head("ĕădem", False, None), Head("ĕādem", True, 12), Head("īdem", True, 4)])
        c = macrons.choose("eadem", entry)
        self.assertEqual((c.how, {macrons.describe(o) for o in c.options}), ("homograph", {"eadem", "eādem"}))

    def test_finish(self):
        self.assertEqual(macrons.finish("eius", set()), "ejus")
        self.assertEqual(macrons.finish("aeternae", set(), capital=True), "Æternæ")
        self.assertEqual(macrons.finish("aer", {0, 1}), "āēr")
        self.assertEqual(macrons.finish("poeta", set(), hiatus=True), "poeta")
        self.assertEqual(macrons.finish("eicio", {0}), "ējicio")
        self.assertEqual(macrons.finish("deiurio", {1, 3, 6}), "dējūriō")
        self.assertEqual(macrons.finish("adiutore", {3, 5}), "adjūtōre")
        self.assertEqual(macrons.finish("tenuiore", {5}), "tenuiōre")


ROWS = [dict(zip(("leaf", "line", "kind", "text", "mark"), spec)) for spec in (
    ("12", "0", "title", "LIBER PRIMVS.", ""),
    ("12", "1", "text", "§Seruus vè=", "par"),
    ("12", "2", "text", "nit ex terra: eius cœlesti hoc est. Roma", ""),
    ("12", "3", "text", "{und:xa} hoc est. §Calecutum cępit hoc.", ""),
    ("12", "4", "text", "Mihi hoc est.", "par"))]


class Propose(unittest.TestCase):
    def setUp(self):
        self.work = works.load("maffei")
        self.tmp = Path(tempfile.mkdtemp())
        (self.tmp / "maffei" / "text" / "orig").mkdir(parents=True)
        (self.tmp / "maffei" / "text" / "orig" / "L1.xml").write_text(orig.build(self.work, "L1", ROWS),
                                                                      encoding="utf-8")
        (self.tmp / "rules").mkdir()
        (self.tmp / "rules" / "orthography.tsv").write_text(
            "old\tnew\tscope\tstatus\tnote\ncaussa\tcausa\tword\tapproved\t\n", encoding="utf-8")
        self.patches = [mock.patch.object(paths, "WORKS", self.tmp), mock.patch.object(paths, "RULES", self.tmp / "rules")]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in self.patches:
            p.stop()
        shutil.rmtree(self.tmp)

    def run_propose(self, **kw):
        return propose.run(self.work, "L1", look=look, today="2026-12-21", **kw)

    def draft(self):
        return (self.tmp / "maffei" / "text" / "draft" / "L1.xml").read_text(encoding="utf-8")

    def test_draft(self):
        report = self.run_propose()
        xml = self.draft()
        self.assertEqual(tei.check(xml, "text", "L1"), [])
        self.assertEqual(tei.sections(xml, "text"), ["L1.1", "L1.2"])
        self.assertIn("<p>Servus venit ex terrā: ejus cælestī hoc est. Rōma <foreign xml:lang=\"und\">xa</foreign> "
                      "hoc est.</p>", xml)                       # terrā after ex
        self.assertIn("<p>Calecutum cœpit hoc.</p>", xml)
        self.assertIn("<p>Mihi hoc est.</p>", xml)
        self.assertIn("<head>Liber Primus.</head>", xml)
        self.assertEqual(report["notes"], 0)

    def test_rule_holds_for_names(self):
        with (self.tmp / "rules" / "orthography.tsv").open("a", encoding="utf-8") as f:
            f.write("calecut\tcalicut\tstem\tapproved\t\n")         # as boetic → baetic (Bœtica)
        self.run_propose()
        self.assertIn("<p>Calicutum cœpit hoc.</p>", self.draft())

    def write_layout(self, rows):
        path = self.tmp / "maffei" / "data" / "decisions"
        path.mkdir(parents=True, exist_ok=True)
        (path / "maffei.layout.tsv").write_text("id\ttext\tnote\n" + "".join(f"{i}\t{t}\t\n" for i, t in rows),
                                                encoding="utf-8")

    def test_layout_quotation(self):
        self.write_layout([("L1.2", "Calecutum cœpit ⟨hoc⟩. ¶ Mihi hoc est.")])
        self.run_propose()
        self.assertIn("<p>Calecutum cœpit <quote>hoc</quote>.</p>", self.draft())
        self.assertEqual(tei.check(self.draft(), "text", "L1"), [])

    def test_layout_row(self):
        self.write_layout([("L1.1", "Servus venit ex terra; ejus caelesti hoc est. ¶ “Roma xa hoc est.”")])
        self.run_propose()
        xml = self.draft()
        self.assertIn("<p>Servus venit ex terrā; ejus cælestī hoc est.</p>\n        <p>“Rōma "
                      "<foreign xml:lang=\"und\">xa</foreign> hoc est.”</p>", xml)
        self.assertEqual(tei.check(xml, "text", "L1"), [])

    def test_verse_titles_and_printed_numbers(self):
        source = self.tmp / "maffei" / "text" / "orig" / "L1.xml"
        xml = source.read_text(encoding="utf-8")
        source.write_text(xml.replace("Calecutum", "2. Calecutum", 1), encoding="utf-8")
        (self.tmp / "maffei" / "titles.tsv").write_text("section\ttitle\n1\tServus.\n2\tEx terra Roma.\n", encoding="utf-8")
        self.work.titles = {"L1": "titles.tsv"}
        self.write_layout([("L1.1", "⟦Servus venit / ex terra // ejus caelesti⟧ hoc est. ¶ Roma xa hoc est."),
                           ("L1.2t", "Ex terra Roma"), ("L1.2", "Calecutum cœpit: ⟦hoc. / Mihi hoc est.⟧")])
        report = self.run_propose()
        xml = self.draft()
        self.assertEqual(tei.check(xml, "text", "L1"), [])
        flat = re.sub(r">\s+<", "><", xml)
        self.assertIn("<head>Servus.</head><lg><l>Servus venit</l><l>ex terrā</l></lg><lg><l>ejus cælestī</l></lg>"
                      "<p>hoc est.</p><p>Rōma", flat)
        self.assertIn("<head>Ex terrā Rōma</head><p>Calecutum cœpit:</p><lg><l>hoc.</l><l>Mihi hoc est.</l></lg></div>", flat)
        items = [i for path in report["written"] for i in review.parse(path.read_text(encoding="utf-8"))]
        self.assertEqual(review.failed(review.apply(items)[0]), [])

    def test_layout_row_with_other_words_is_refused(self):
        self.write_layout([("L1.1", "Servus venit ex terra: ejus caelesti hoc erat. Roma xa hoc est.")])
        with self.assertRaises(SystemExit) as caught:
            self.run_propose()
        self.assertIn("word 8", str(caught.exception))

    def test_layout_review_lines_apply(self):
        self.write_layout([("L1.1", "Servus venit ex terra; ejus caelesti hoc est. ¶ Roma xa hoc est.")])
        report = self.run_propose()
        items = []
        for path in report["written"]:
            items += review.parse(path.read_text(encoding="utf-8"))
        self.assertTrue(any("</p>" in r.new for i in items for r in i.replacements))
        outcomes, _ = review.apply(items)
        self.assertEqual(review.failed(outcomes), [])

    def write_notes(self, rows):
        path = self.tmp / "maffei" / "data" / "decisions"
        path.mkdir(parents=True, exist_ok=True)
        (path / "maffei.notes.tsv").write_text("id\tword\tnote\n" + "".join(f"{i}\t{w}\t{n}\n" for i, w, n in rows),
                                               encoding="utf-8")

    def test_notes(self):
        self.write_notes([("L1.2#1", "cœpit", "Ed. 1588: cępit."), ("L1.1#1", "terrā", "Ed. 1588: terra."),
                          ("L1.1#2", "hoc", "Nota & altera.")])
        report = self.run_propose()
        xml = self.draft()
        self.assertIn('ex terrā<note place="foot" n="1">Ed. 1588: terra.</note>: ejus', xml)   # before the colon
        self.assertIn('Rōma <foreign xml:lang="und">xa</foreign> hoc<note place="foot" n="2">Nota &amp; altera.'
                      '</note> est.', xml)                                                   # the second hoc
        self.assertIn('cœpit<note place="foot" n="3">Ed. 1588: cępit.</note> hoc.', xml)      # numbered on in L1.2
        self.assertEqual(tei.check(xml, "text", "L1"), [])
        items = []
        for path in report["written"]:
            items += review.parse(path.read_text(encoding="utf-8"))
        self.assertTrue(any("<note" in r.new for i in items for r in i.replacements))
        outcomes, _ = review.apply(items)
        self.assertEqual(review.failed(outcomes), [])

    def test_note_on_another_word_is_refused(self):
        self.write_notes([("L1.1#3", "hoc", "Nulla.")])                # L1.1 has two copies of hoc
        with self.assertRaises(SystemExit) as caught:
            self.run_propose()
        self.assertIn("match no word", str(caught.exception))
        self.write_notes([("L1.1#1", "Rōma", "Nulla."), ("L1.1#1", "Roma", "Bis.")])
        with self.assertRaises(SystemExit) as caught:
            self.run_propose()
        self.assertIn("two notes", str(caught.exception))
        self.write_notes([("L1.1#1", "Roma", "Sine macrō.")])          # the draft has Rōma
        with self.assertRaises(SystemExit) as caught:
            self.run_propose()
        self.assertIn("not the draft's", str(caught.exception))

    def test_review_files_check(self):
        report = self.run_propose()
        items = []
        for path in report["written"]:
            items += review.parse(path.read_text(encoding="utf-8"))
        outcomes, _ = review.apply(items)
        self.assertTrue(outcomes)
        self.assertEqual(review.failed(outcomes), [])
        text = report["written"][0].read_text(encoding="utf-8")
        self.assertIn("*hoc* ×2: **hoc** · hōc", text)
        self.assertIn("cœlesti → cælestī", text)
        self.assertIn("cępit → cœpit", text)
        self.assertIn("no source marks (listed once, here): Calecutum", text)

    def test_forms_decide(self):
        decisions = self.tmp / "maffei" / "data" / "decisions"
        decisions.mkdir(parents=True)
        (decisions / "maffei.forms.tsv").write_text(
            "id\tword\tform\tnote\nL1.1#2\thoc\thōc\ttest\nL1.1#1\troma\tRōmā\t\n", encoding="utf-8")
        self.run_propose()
        xml = self.draft()
        self.assertIn("cælestī hoc est. Rōmā <foreign xml:lang=\"und\">xa</foreign> hōc est.", xml)

    def test_forms_numeral_keeps_its_capitals(self):
        decisions = self.tmp / "maffei" / "data" / "decisions"
        decisions.mkdir(parents=True)
        (decisions / "maffei.forms.tsv").write_text("id\tword\tform\tnote\nL1.1#1\troma\tVIII\t\n", encoding="utf-8")
        self.run_propose()
        self.assertIn("hoc est. VIII <foreign", self.draft())

    def test_forms_correct_a_misprinted_numeral(self):
        decisions = self.tmp / "maffei" / "data" / "decisions"
        decisions.mkdir(parents=True)
        source = propose.orig.path("maffei", "L1")
        source.write_text(source.read_text(encoding="utf-8").replace("Roma", "MDCLXIII", 1), encoding="utf-8")
        (decisions / "maffei.forms.tsv").write_text("id\tword\tform\tnote\nL1.1#1\tMDCLXIII\tMDCXLIII\t\n", encoding="utf-8")
        self.run_propose()
        self.assertIn("MDCXLIII", self.draft())
        self.assertNotIn("MDCLXIII", self.draft())

    def test_forms_keep_their_own_j(self):
        self.assertEqual(propose.keep_decided_j("Majānum", "Maiānum"), "Majānum")
        self.assertEqual(propose.keep_decided_j("jentāculō", "ientāculō"), "jentāculō")
        self.assertEqual(propose.keep_decided_j("eius", "ejus"), "ejus")
        self.assertEqual(propose.keep_decided_j("abjiciō", "abiciō"), "abiciō")

    def test_verse_break_inside_a_joined_word(self):
        word = propose.Word("Deumtunc")                  # two words the print runs together (Icaria 172)
        word.new = "deum. / Tunc"
        self.assertEqual(propose.text_of([("w", word)], "new"), f"deum.</l>{propose.LINE}Tunc")

    def test_forms_line_must_name_one_occurrence(self):
        decisions = self.tmp / "maffei" / "data" / "decisions"
        decisions.mkdir(parents=True)
        for bad in ("L1", "*", "L1.1"):
            (decisions / "maffei.forms.tsv").write_text(
                f"id\tword\tform\tnote\n{bad}\test\test\t\n", encoding="utf-8")
            with self.assertRaises(SystemExit):
                self.run_propose()

    def test_two_lines_for_one_copy_are_refused(self):
        decisions = self.tmp / "maffei" / "data" / "decisions"
        decisions.mkdir(parents=True)
        (decisions / "maffei.forms.tsv").write_text(
            "id\tword\tform\tnote\nL1.1#1\tHoc\thoc\t\nL1.1#1\thoc\thōc\t\n", encoding="utf-8")
        with self.assertRaises(SystemExit) as caught:
            self.run_propose()
        self.assertIn("same copy", str(caught.exception))

    def test_forms_line_that_matches_nothing_is_refused(self):
        decisions = self.tmp / "maffei" / "data" / "decisions"
        decisions.mkdir(parents=True)
        for bad in ("L1.1#9\test\test", "L1.1#1\tnusquamverbum\tnusquam"):     # a copy too many; no such word
            (decisions / "maffei.forms.tsv").write_text(f"id\tword\tform\tnote\n{bad}\t\n", encoding="utf-8")
            with self.assertRaises(SystemExit) as caught:
                self.run_propose()
            self.assertIn("match no word", str(caught.exception))

    def test_decided_file_kept_and_draft_guarded(self):
        report = self.run_propose()
        first = report["written"][0]
        first.write_text(first.read_text(encoding="utf-8").replace("**Decision:**", "**Decision:** accept"),
                         encoding="utf-8")
        report = self.run_propose()
        self.assertEqual(report["kept"], [first])
        path = self.tmp / "maffei" / "text" / "draft" / "L1.xml"
        path.write_text(self.draft().replace("Servus", "Servos"), encoding="utf-8")
        with self.assertRaises(SystemExit):
            self.run_propose()
        self.run_propose(force=True)
        self.assertIn("Servus", self.draft())

    def snapshot(self):
        root = self.tmp / "maffei"
        return {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*") if p.is_file()}

    def assert_refused_unchanged(self, why):
        before = self.snapshot()
        for force in (False, True):                                    # no flag overrides it
            with self.assertRaises(SystemExit) as caught:
                self.run_propose(force=force)
            self.assertIn("L1 is settled", str(caught.exception))
            self.assertIn(why, str(caught.exception))
        self.assertEqual(self.snapshot(), before)

    def test_settled_by_master_copy_is_refused(self):
        report = self.run_propose()
        master = self.tmp / "maffei" / "text" / "L1.xml"
        master.write_text(self.draft(), encoding="utf-8")
        self.assertTrue(report["written"])
        self.assert_refused_unchanged("text/L1.xml")

    def test_settled_by_status_is_refused(self):
        self.run_propose()
        ledger = self.tmp / "maffei" / "data" / "status.tsv"
        ledger.write_text("division\tphase\tstatus\tdate\tevidence\nL1\t2\tsettled\t2026-12-22\tL1-edition.md\n",
                          encoding="utf-8")
        self.assert_refused_unchanged("status.tsv marks it settled")

    def test_status_not_settled_is_allowed(self):
        ledger = self.tmp / "maffei" / "data" / "status.tsv"
        ledger.parent.mkdir(parents=True, exist_ok=True)
        ledger.write_text("division\tphase\tstatus\tdate\tevidence\nL1\t2\tin review\t2026-12-21\t\n"
                          "L2\t2\tsettled\t2026-12-22\t\n", encoding="utf-8")
        self.assertIsNone(status.settled("maffei", "L1"))
        self.assertIn("status.tsv", status.settled("maffei", "L2"))
        self.run_propose()
        self.assertIn("<p>Mihi hoc est.</p>", self.draft())

    def test_status_without_ledger(self):
        self.assertEqual(status.load("maffei"), {})
        self.assertIsNone(status.settled("maffei", "L1"))


class PrintedTitles(unittest.TestCase):
    def section(self, *paras):
        return propose.Section(58, "I3.58", [propose.tokens([("t", p)]) for p in paras])

    def test_a_bracketed_title_is_dropped(self):
        for title in ("[Vulpis aduentus.]", "57. [Vulpis aduentus.]"):          # the number right (dropped before) or misprinted
            s = self.section(title, "Venit vulpes.")
            propose.untitled(s)
            self.assertEqual(len(s.paras), 1)

    def test_other_brackets_stay(self):
        for paras in (("[Vulpis aduentus.]",), ("Venit [vulpes]", "noctu."), ("[Venit] vulpes.", "Noctu.")):
            s = self.section(*paras)
            propose.untitled(s)
            self.assertEqual(len(s.paras), len(paras))


if __name__ == "__main__":
    unittest.main()

import re
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from pipeline import orig, paths, review, tei, works

DOCS = (paths.ROOT / "docs" / "tei.md").read_text(encoding="utf-8")
EXAMPLES = re.findall(r"```xml\n(.*?)```", DOCS, re.S)


def rows(*specs):
    return [dict(zip(("leaf", "line", "kind", "text", "mark"), spec)) for spec in specs]


DEDICATION = rows(
    ("10", "0", "title", "PHILIPPO REGI", ""), ("10", "1", "title", "CATHOLICO.", ""),
    ("10", "2", "text", "§Superioribus annis,cum ad compo-", "par"),
    ("10", "3", "text", "nendas Lusitaniæ res, Olisiponem ipse ve=", ""),
    ("10", "4", "text", "nisses, Catholice Rex, hortata me tua est", ""),
    ("11", "0", "page", "", ""), ("11", "1", "letter", "B", ""),
    ("11", "1", "text", "Maiestas & cetera. §Quod reliquum est", "quote"),
    ("11", "2", "text", "incolumem.", "par"))


class DocsExamples(unittest.TestCase):
    def test_examples_pass(self):
        self.assertEqual(tei.check(EXAMPLES[0], "orig", "Ded"), [])
        self.assertEqual(tei.check(EXAMPLES[1], "text", "Ded"), [])

    def test_layers_differ(self):
        self.assertTrue(tei.check(EXAMPLES[0], "text", "Ded"))
        self.assertTrue(tei.check(EXAMPLES[1], "orig", "Ded"))


class HeadingBreak(unittest.TestCase):
    def test_a_word_broken_in_the_heading(self):
        from pipeline import propose
        read = rows(("10", "0", "page", "", ""), ("10", "1", "title", "INFERIORIS AU-", ""), ("10", "2", "title", "STRIÆ", ""),
                    ("10", "3", "text", "§Libellus.", "par"))
        xml = orig.build(works.load("maffei"), "Ded", read)
        self.assertIn('<head>INFERIORIS AU<lb break="no" rend="hyphen"/>STRIÆ</head>', xml)
        self.assertEqual(tei.check(xml, "orig", "Ded"), [])
        old = xml.replace('AU<lb break="no" rend="hyphen"/>STRIÆ', "Au-<lb/>striæ")
        self.assertIn("Austriæ", [t[1].printed for t in propose.read(old)[0] if t[0] == "w"])


class Check(unittest.TestCase):
    def test_rejects(self):
        good = EXAMPLES[1]
        cases = {
            "unknown element": good.replace("<p>Superiōribus", "<p><hi>x</hi>Superiōribus"),
            "wrong number": good.replace('n="Ded.1" xml:id="Ded.1"', 'n="Ded.2" xml:id="Ded.2"'),
            "wrong division": good.replace('n="Ded">', 'n="L1">'),
            "p in division": good.replace("<head>", "<p>x</p><head>"),
            "two headings in a section": good.replace("<p>Superiōribus", "<head>A</head><head>B</head><p>Superiōribus"),
            "a heading after its paragraph": good.replace("</p>\n      </div>", "</p><head>A</head>\n      </div>"),
            "a heading in a paragraph": good.replace("<p>Superiōribus", "<p><head>A</head>Superiōribus"),
            "margin note in reading text": good.replace('place="foot"', 'place="margin"'),
            "not xml": good.replace("</TEI>", ""),
        }
        for name, xml in cases.items():
            with self.subTest(name):
                self.assertTrue(tei.check(xml, "text", "Ded"))

    def test_section_heading(self):
        good = EXAMPLES[1].replace("<p>Superiōribus", "<head>Dē opere</head><p>Superiōribus")
        self.assertEqual(tei.check(good, "text", "Ded"), [])
        bad = EXAMPLES[0].replace("<p><lb/>", "<p><head>A</head><lb/>", 1)
        self.assertTrue(any("<head>" in p for p in tei.check(bad, "orig", "Ded")))

    def test_orig_text_before_section(self):
        bad = EXAMPLES[0].replace('<milestone unit="section" n="Ded.1" xml:id="Ded.1"/>\n      <p><lb/>',
                                  '<p><lb/>Words <milestone unit="section" n="Ded.1" xml:id="Ded.1"/>')
        self.assertIn("text stands before the first section starts", tei.check(bad, "orig", "Ded"))
        nofacs = EXAMPLES[0].replace('<pb facs=', '<pb n="1" x=')
        self.assertTrue(tei.check(nofacs, "orig", "Ded"))


class Orig(unittest.TestCase):
    def setUp(self):
        self.work = works.load("maffei")

    def test_build(self):
        xml = orig.build(self.work, "Ded", DEDICATION)
        self.assertEqual(tei.check(xml, "orig", "Ded"), [])
        self.assertEqual(tei.sections(xml, "orig"), ["Ded.1", "Ded.2"])
        self.assertIn('compo<lb break="no" rend="hyphen"/>nendas', xml)
        self.assertIn('ve<lb break="no" rend="none"/>nisses', xml)
        self.assertIn('<lb rend="quote-mark"/><milestone unit="letter" n="B"/>Maiestas &amp; cetera.', xml)
        self.assertIn("<head>PHILIPPO REGI<lb/>CATHOLICO.</head>", xml)
        self.assertIn("page/n11_w1200.jpg", xml)

    def test_numbered_on_from_another_division(self):
        self.work.first["Ded"] = 19
        xml = orig.build(self.work, "Ded", DEDICATION)
        self.assertEqual(tei.sections(xml, "orig"), ["Ded.19", "Ded.20"])
        self.assertEqual(tei.check(xml, "orig", "Ded", 19), [])
        self.assertIn("expected Ded.1", tei.check(xml, "orig", "Ded")[0])
        self.assertIn("<head>PHILIPPO REGI<lb/>CATHOLICO.</head>", xml)

    def test_first_must_name_a_division(self):
        rows_ = [{"field": f, "value": v} for f, v in
                 (("witness", "a mdz bsb1"), ("base", "a"), ("division", "L1"), ("first", "L1 5"))]
        self.assertEqual(works.parse("x", rows_).first, {"L1": 5})
        for bad in ("L2 5", "L1 no", "L1 0"):
            with self.assertRaises(SystemExit):
                works.parse("x", rows_[:-1] + [{"field": "first", "value": bad}])

    def test_half_title(self):
        row = lambda leaf, kind, text, mark="": {"leaf": leaf, "line": "1", "kind": kind, "text": text, "mark": mark}
        rows = [row("10", "page", ""), row("10", "title", "HISTORIA,"), row("10", "title", "PARS PRIMA."),
                row("11", "page", "1"), row("11", "title", "HISTORIA."), row("11", "text", "§Primum est.", "par")]
        xml = orig.build(self.work, "Ded", rows)
        self.assertEqual(tei.check(xml, "orig", "Ded"), [])
        self.assertLess(xml.index("<head>HISTORIA,<lb/>PARS PRIMA.</head>"), xml.index('<pb n="1"'))
        self.assertLess(xml.index('<pb n="1"'), xml.index("<head>HISTORIA.</head>"))
        from pipeline import propose
        head, sections, _ = propose.read(xml)
        self.assertEqual([t[1].printed for t in head if t[0] == "w"], ["HISTORIA"])

    def test_heading_of_a_later_part(self):
        row = lambda leaf, kind, text, mark="": {"leaf": leaf, "line": "1", "kind": kind, "text": text, "mark": mark}
        rows = [row("10", "page", "1"), row("10", "title", "HISTORIA."), row("10", "text", "§Primum est.", "par"),
                row("11", "page", "2"), row("11", "title", "HISTORIA,"), row("11", "title", "PARS SECVNDA."),
                row("11", "note", "Moritur"), row("11", "text", "§2 Hactenus.", "par")]
        xml = orig.build(self.work, "Ded", rows)
        self.assertEqual(tei.check(xml, "orig", "Ded"), [])
        self.assertIn("<head>HISTORIA,<lb/>PARS SECVNDA.</head>", xml)
        from pipeline import propose
        head, sections, _ = propose.read(xml)
        self.assertEqual([t[1].printed for t in head if t[0] == "w"], ["HISTORIA"])
        self.assertEqual([t[1].printed for t in sections[1].paras[0] if t[0] == "w"], ["Hactenus"])

    def test_sections_with_their_own_headings(self):
        row = lambda leaf, kind, text, mark="": {"leaf": leaf, "line": "1", "kind": kind, "text": text, "mark": mark}
        rows = [row("15", "page", "1"), row("15", "title", "EXEMPLA."), row("15", "title", "I. Sacerdotes sanctos inter-"),
                row("15", "title", "dum esse."), row("15", "text", "Mulier quædam", "par"), row("15", "text", "abiit.", ""),
                row("16", "page", "2"), row("16", "title", "II. Eleemosynarum usum"), row("16", "title", "servandum."),
                row("16", "text", "Antistes quidam.", "par"), row("16", "text", "Sed satis.", "par")]
        config = [{"field": f, "value": v} for f, v in
                  (("witness", "a mdz bsb1"), ("base", "a"), ("division", "Ex"), ("headed", "Ex"))]
        work = works.parse("x", config)
        xml = orig.build(work, "Ex", rows)
        self.assertEqual(tei.check(xml, "orig", "Ex"), [])
        self.assertEqual(tei.sections(xml, "orig"), ["Ex.1", "Ex.2"])
        self.assertIn('xml:id="Ex.1"/>\n      <head>I. Sacerdotes sanctos inter<lb break="no" rend="hyphen"/>dum esse.</head>', xml)
        self.assertIn("<head>II. Eleemosynarum usum<lb/>servandum.</head>", xml)
        from pipeline import propose
        head, sections, _ = propose.read(xml)
        self.assertEqual([t[1].printed for t in head if t[0] == "w"], ["EXEMPLA"])
        self.assertEqual([len(s.paras) for s in sections], [1, 2])
        rows[7]["text"] = "III. Eleemosynarum usum"                       # a number skipped
        with self.assertRaises(ValueError):
            orig.build(work, "Ex", rows)
        with self.assertRaises(SystemExit):
            works.parse("x", config[:-1] + [{"field": "headed", "value": "L2"}])

    def test_foreign(self):
        self.assertEqual(orig.markup("lingua {ar:Mir}, hoc est dux & {und:Ca-}"),
                         'lingua <foreign xml:lang="ar">Mir</foreign>, hoc est dux &amp; '
                         '<foreign xml:lang="und">Ca-</foreign>')
        for bad in ("n{orbo", "pr{cfediis}", "{Mir}", "{ar:}", "{ar:Mir", "{ar:a § b}"):
            with self.assertRaises(ValueError, msg=bad):
                orig.markup(bad)
        rows = [dict(r) for r in DEDICATION]
        last = next(r for r in reversed(rows) if r["kind"] == "text")
        last["text"] = last["text"].rstrip() + " {und:Cabim}"
        xml = orig.build(self.work, "Ded", rows)
        self.assertEqual(tei.check(xml, "orig", "Ded"), [])
        self.assertIn('<foreign xml:lang="und">Cabim</foreign>', xml)

    def test_page_from_another_copy(self):
        rows = [dict(r) for r in DEDICATION]
        for row in rows:
            if row["leaf"] == "11":
                row["leaf"] = "60011"
        with mock.patch.object(orig, "copies", return_value={}), self.assertRaises(ValueError):
            orig.build(self.work, "Ded", rows)
        other = {"leaf": "60011", "page": "60", "copy": "another copy", "link": "https://example.org/a?b&c"}
        with mock.patch.object(orig, "copies", return_value={60011: other}):
            xml = orig.build(self.work, "Ded", rows)
            plain = orig.build(self.work, "Ded", DEDICATION)
        self.assertEqual(tei.check(xml, "orig", "Ded"), [])
        self.assertIn('facs="https://example.org/a?b&amp;c"/>', xml)
        self.assertIn("; p. 60 from another copy, https://example.org/a?b&amp;c.</bibl>", xml)
        self.assertNotIn("n60011", xml)
        self.assertNotIn("another copy", plain)

    def test_run_on_at_end(self):
        with self.assertRaises(ValueError):
            orig.build(self.work, "Ded", DEDICATION[:4])


REVIEW = """# Proposals

## Words read again on the page

1. *ve nisses*: printed with a hyphen after all.
   **Apply:** `maffei:Ded.1` orig: `ve<lb break="no" rend="none"/>nisses` → `ve<lb break="no" rend="hyphen"/>nisses`
   **Decision:** accept
2. Not this one.
   **Apply:** `maffei:Ded.2` orig: `incolumem.` → `incolumen.`
   **Decision:** reject
3. Breaks the file.
   **Apply:** `maffei:Ded.2` orig: `incolumem.</p>` → `incolumem.`
   **Decision:** keep
"""


class Review(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        (self.tmp / "maffei" / "text" / "orig").mkdir(parents=True)
        xml = orig.build(works.load("maffei"), "Ded", DEDICATION)
        (self.tmp / "maffei" / "text" / "orig" / "Ded.xml").write_text(xml, encoding="utf-8")
        self.patch = mock.patch.object(paths, "WORKS", self.tmp)
        self.patch.start()

    def tearDown(self):
        self.patch.stop()
        shutil.rmtree(self.tmp)

    def test_apply_accepted(self):
        items = review.parse(REVIEW)
        self.assertEqual([i.number for i in items], [1, 2, 3])
        chosen = review.select(items)
        self.assertEqual([i.number for i in chosen], [1])
        outcomes, texts = review.apply(chosen)
        self.assertEqual([o.status for o in outcomes], ["ok"])
        self.assertIn('ve<lb break="no" rend="hyphen"/>nisses', next(iter(texts.values())))
        again, _ = review.apply(chosen, texts)
        self.assertEqual(again[0].status, "already")

    def test_scoped_to_section(self):
        item = review.parse("1. x\n   **Apply:** `maffei:Ded.1` orig: `incolumem.` → `incolumen.`\n")[0]
        outcomes, _ = review.apply([item])
        self.assertEqual(outcomes[0].status, "missing")

    def test_invalid_result_is_refused(self):
        items = review.parse(REVIEW)
        outcomes, _ = review.apply(review.select(items, numbers=[3]))
        self.assertIn("invalid", [o.status for o in outcomes])
        self.assertTrue(review.failed(outcomes))


if __name__ == "__main__":
    unittest.main()

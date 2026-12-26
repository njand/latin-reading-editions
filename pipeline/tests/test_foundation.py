import unittest

from pipeline import latin, mdz, tsv, works

ROWS = [
    {"field": "title", "value": "Historiarum Indicarum libri XVI", "note": ""},
    {"field": "short", "value": "Hist. Ind.", "note": ""},
    {"field": "witness", "value": "flor archive bub_x", "note": "Florence 1588"},
    {"field": "witness", "value": "col mdz bsb1", "note": "Cologne 1589"},
    {"field": "witness", "value": "ven mdz bsb2", "note": ""},
    {"field": "base", "value": "flor", "note": ""},
    {"field": "voter", "value": "col", "note": ""},
    {"field": "voter", "value": "ven", "note": ""},
    {"field": "division", "value": "Ded", "note": ""},
    {"field": "division", "value": "L1", "note": "Liber primus"},
]


class SectionIds(unittest.TestCase):
    def test_round_trip(self):
        self.assertEqual(tsv.section_id("maffei", "L1", 12), "maffei:L1.12")
        self.assertEqual(tsv.parse_section_id("maffei:L1.12"), ("maffei", "L1", 12))
        self.assertEqual(tsv.parse_section_id("Ded.0"), (None, "Ded", 0))

    def test_rejects(self):
        for bad in ("L1", "maffei:L1", "1.2", "maffei:L1.x"):
            with self.assertRaises(ValueError):
                tsv.parse_section_id(bad)


class WorkConfig(unittest.TestCase):
    def test_parse(self):
        work = works.parse("maffei", ROWS)
        self.assertEqual(work.base.key, "flor")
        self.assertEqual([v.key for v in work.voters], ["col", "ven"])
        self.assertEqual(work.division_ids(), ["Ded", "L1"])
        self.assertEqual(work.witness("col").library, "mdz")

    def test_errors(self):
        cases = [
            ROWS + [{"field": "colour", "value": "red"}],
            ROWS + [{"field": "witness", "value": "x gallica y"}],
            ROWS + [{"field": "division", "value": "L1"}],
            ROWS + [{"field": "voter", "value": "flor"}],
            ROWS + [{"field": "voter", "value": "nobody"}],
            [r for r in ROWS if r["field"] != "base"],
        ]
        for rows in cases:
            with self.assertRaises(SystemExit):
                works.parse("maffei", rows)

    def test_heads(self):
        self.assertEqual(works.parse("maffei", ROWS).heads, [])
        self.assertEqual(works.parse("maffei", ROWS + [{"field": "head", "value": "ICARIA"}]).heads, ["ICARIA"])

    def test_maffei_config_loads(self):
        work = works.load("maffei")
        self.assertEqual(work.base.key, "florence-1588")
        self.assertEqual(work.division_ids()[:2], ["Ded", "L1"])
        self.assertEqual(len(work.divisions), 17)


HOCR = """<div class='ocr_page' title='bbox 0 0 2000 3000'>
<div class='ocrx_block' title='bbox 300 400 1800 600'><p>
<span class='ocr_line' title='bbox 300 400 1800 450'><span class='ocrx_word' title='bbox 300 400 500 450'>Superioribus</span> <span class='ocrx_word' title='bbox 520 400 700 450'>annis,</span></span>
<span class='ocr_line' title='bbox 300 460 1800 510'><span class='ocrx_word' title='bbox 300 460 500 510'>cùm</span></span>
</p></div>
<div class='ocrx_block' title='bbox 1850 400 1900 450'><p>
<span class='ocr_line' title='bbox 1850 400 1900 450'><span class='ocrx_word' title='bbox 1850 400 1900 450'>B</span></span>
</p></div></div>"""


class MdzPage(unittest.TestCase):
    def test_words_and_margin(self):
        words = mdz.page_words(5, HOCR)
        self.assertEqual([w.text for w in words], ["Superioribus", "annis,", "cùm", "B"])
        self.assertEqual([w.line for w in words], [0, 0, 1, 2])
        self.assertEqual([w.margin for w in words], [False, False, False, True])

    def test_image_url(self):
        witness = works.Witness("col", "mdz", "bsb10143392")
        self.assertEqual(mdz.image_url(witness, 121, (700, 2900, 900, 200)),
                         "https://api.digitale-sammlungen.de/iiif/image/v2/bsb10143392_00121/700,2900,900,200/1000,/0/default.jpg")


class LatinGuard(unittest.TestCase):
    def test_only_lookups(self):
        with self.assertRaises(SystemExit):
            latin.run(["rebuild"])
        with self.assertRaises(SystemExit):
            latin.run(["macron-check"])


if __name__ == "__main__":
    unittest.main()

"""The published formats (pipeline/edition.py, epub.py, pdf.py): the text goes through unchanged, notes and
citations are linked, and an element the builders cannot set stops the build."""

import unittest
from pathlib import Path
from unittest import mock

from pipeline import edition, epub, pdf

XML = """<TEI xmlns="http://www.tei-c.org/ns/1.0"><text><body><div type="division" n="L1"><head>Liber Prīmus.</head>
<div type="section" n="L1.1" xml:id="L1.1"><p>Æternæ mentis<note place="foot" n="1">Vidē L1.2 et L9.4.</note> nūmen &amp; <foreign xml:lang="ml">betele</foreign>.</p><p>Alterum.</p></div>
<div type="section" n="L1.2" xml:id="L1.2"><p>Post dīram.</p></div></div></body></text></TEI>"""
KNOWN = {"L1.1": "L1.xhtml#L1.1", "L1.2": "L1.xhtml#L1.2"}


class Build(unittest.TestCase):
    def setUp(self):
        self.division = edition.division(XML, "Liber Prīmus")

    def test_loads_sections_paragraphs_and_notes(self):
        self.assertEqual([(s.id, len(s.paragraphs)) for s in self.division.sections], [("L1.1", 2), ("L1.2", 1)])
        self.assertEqual(edition.notes(self.division), [("1", [("text", "Vidē L1.2 et L9.4.")])])

    def test_citations_as_readers_see_them(self):
        self.assertEqual([edition.cite(s) for s in ("L1.12", "Ded.1")], ["1.12", "Ded. 1"])

    def test_epub(self):
        page = epub.division_xhtml(self.division, KNOWN)
        self.assertIn('id="L1.1">1.1</span>Æternæ mentis<a class="note"', page)
        self.assertIn('nūmen &amp; <i xml:lang="ml" lang="ml">betele</i>.', page)
        self.assertIn('Vidē <a href="L1.xhtml#L1.2">1.2</a> et 9.4.', page)

    def test_tex(self):
        self.assertEqual(pdf.inline(self.division.sections[0].paragraphs[0], KNOWN),
                         r"Æternæ mentis\Nota{1}{Vidē \hyperref[L1.2]{1.2} et 9.4.} nūmen \& \textit{betele}.")

    def test_map_page(self):
        key = [{"kind": "voyage", "key": "4 #9a2a1c", "name": "Gamma, iter", "note": "1497–1498"},
               {"kind": "place", "key": "L1.2", "name": "Olisīpō", "note": "Lisbon"},
               {"kind": "place", "key": "L9.4", "name": "Gōa", "note": "Goa"}]
        found = {"title": "Liber Prīmus", "map": Path("L1-map.png"), "insets": [Path("L1-insets.png")], "key": key}
        page = epub.map_xhtml(found, KNOWN)
        self.assertIn('<b style="color:#9a2a1c">4</b> <i>Gamma, iter</i> 1497–1498', page)
        self.assertIn('<td><a href="L1.xhtml#L1.2">1.2</a></td><td><i>Olisīpō</i></td>', page)
        self.assertIn("<td>9.4</td><td><i>Gōa</i></td>", page)
        self.assertNotIn("Itinera", epub.map_xhtml({**found, "key": key[1:]}, KNOWN))

    def test_a_map_in_the_contents_stands_under_its_book(self):
        maps = {"L1": [{"id": "L1", "title": "Liber Prīmus"}, {"id": "A", "title": "India"}]}
        with mock.patch.object(edition, "maps", side_effect=lambda name, key: maps.get(key, [])):
            page = "\n".join(pdf.contents("opus", [self.division]))
        self.assertIn("\\Linea{L1}{Liber Prīmus}\n\\LineaTabulae{tabula.L1}{Tabula geōgraphica}\n"
                      "\\LineaTabulae{tabula.A}{Tabula geōgraphica: India}", page)
        self.assertEqual(edition.map_label(maps["L1"][0]), "Tabula geōgraphica: Liber Prīmus")

    def test_maps_before_a_division(self):
        self.assertEqual([m["id"] for m in edition.maps("maffei", "L5")], ["B", "C"])
        for key in ("L1", "L2", "L3", "L4", "L5", "L6", "L8"):
            for found in edition.maps("maffei", key):
                self.assertTrue(found["insets"] and found["key"], found["id"])
                self.assertTrue(found["pdf"].exists() and found["map"].exists(), found["id"])

    def test_unknown_element_stops_the_build(self):
        with self.assertRaises(SystemExit):
            edition.division(XML.replace("<p>Post dīram.</p>", "<lg><l>Arma</l></lg>"))


if __name__ == "__main__":
    unittest.main()

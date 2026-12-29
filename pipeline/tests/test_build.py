"""The published formats (pipeline/edition.py, epub.py, pdf.py): the text goes through unchanged, notes and
citations are linked, and an element the builders cannot set stops the build."""

import unittest
from pathlib import Path
from unittest import mock

from pipeline import edition, epub, pdf, works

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
        self.assertEqual([edition.cite(s) for s in ("L1.12", "Ded.1", "II2.21")], ["1.12", "Ded. 1", "II.21"])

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
            page = "\n".join(pdf.contents("opus", works.Work("opus"), [self.division]))
        self.assertIn("\\Linea{L1}{Liber Prīmus}\n\\LineaTabulae{tabula.L1}{Tabula geōgraphica}\n"
                      "\\LineaTabulae{tabula.A}{Tabula geōgraphica: India}", page)
        self.assertEqual(edition.map_label(maps["L1"][0]), "Tabula geōgraphica: Liber Prīmus")

    def test_maps_before_a_division(self):
        self.assertEqual([m["id"] for m in edition.maps("maffei", "L5")], ["B", "C"])
        for key in ("L1", "L2", "L3", "L4", "L5", "L6", "L8"):
            for found in edition.maps("maffei", key):
                self.assertTrue(found["insets"] and found["key"], found["id"])
                self.assertTrue(found["pdf"].exists() and found["map"].exists(), found["id"])

    def test_a_plain_division_is_cited_by_number(self):
        self.assertEqual(edition.cite("Ic.82", True), "82")
        self.division.plain = True
        self.assertIn('id="L1.2">2</span>', epub.division_xhtml(self.division, KNOWN))

    def test_a_long_heading_shares_its_lines_and_keeps_an_abbreviation(self):
        head = "Nōbilī dominō, dominō Jōachīmō, dē et in Kirperg, Windhang, Pragtall, cōnsiliāriō, Jōannēs s. d."
        self.assertEqual(edition.head_lines(edition.Division("Ded", "Dēdicātiō", head)),
                         ["Nōbilī dominō,", "dominō Jōachīmō,", "dē et in Kirperg, Windhang, Pragtall,", "cōnsiliāriō, Jōannēs s. d."])

    def test_a_numeral_stays_with_its_title(self):
        self.assertEqual(edition.head_lines(edition.Division("II2", "Virtūs cēlāta", "II. Virtūs cēlāta")), ["II. Virtūs cēlāta"])

    def test_a_long_title_breaks_before_its_et(self):
        work = works.Work("x", title="Exempla virtūtum et vitiōrum")
        self.assertEqual(edition.title_lines(work), ["Exempla virtūtum", "et vitiōrum"])
        self.assertEqual(edition.running_title(work), "Exempla virtūtum et vitiōrum")
        work = works.Work("x", title="Historiārum Indicārum librī XVI")
        self.assertEqual(edition.title_lines(work), ["Historiārum Indicārum", "librī XVI"])
        self.assertEqual(edition.running_title(work), "Historiārum Indicārum")

    def test_the_number_is_not_set_inside_a_note(self):
        self.assertEqual(pdf.marked(r"Bertulfī\Nota{1}{Ed. 1642.} dēsīderium", "#"), r"Bertulfī#\Nota{1}{Ed. 1642.} dēsīderium")
        self.assertEqual(pdf.marked(r"Jam ē\Nota{1}{Ed. 1642.} perductæ", "#"), r"Jam# ē\Nota{1}{Ed. 1642.} perductæ")

    def test_a_plate(self):
        found = {"id": "T", "title": "Īcaria", "plate": True, "map": Path("T-map.png"), "caption": "Īcariam in pelagō / inter stāgna",
                 "insets": [], "key": []}
        self.assertIn("Īcariam in pelagō<br/>inter stāgna", epub.map_xhtml(found, {}))
        self.assertIn(r"\includegraphics", "".join(pdf.plate(found)))
        self.assertIsNone(pdf.plate({"plate": False}))

    def test_preface_key_and_index(self):
        self.assertEqual(edition.italics("Clāvis, ⟨Vēlum⟩, est"), [("Clāvis, ", False), ("Vēlum", True), (", est", False)])
        self.assertIn("<i>Vēlum</i>", epub.preface_xhtml(("Præfātiō", ["Clāvis, ⟨Vēlum⟩, est"])))
        self.assertIn(r"\Clavis{Versius}{Servius.}", pdf.name_key(("Vēlum", [("Versius", "Servius.")])))
        self.division.sections[0].head = [("text", "Profectiō"), ("note", "1", [("text", "x")])]
        self.assertIn(r"\Indicis{L1.1}{1}{Profectiō}", pdf.section_index(self.division, "Index"))

    def test_section_heading(self):
        xml = XML.replace('<p>Post dīram.', '<head>Dē <foreign xml:lang="el">λόγῳ</foreign> ipsō'
                          '<note place="foot" n="2">Nota.</note></head><p>Post dīram.')
        division = edition.division(xml, "Liber Prīmus")
        self.assertEqual(len(division.sections[1].paragraphs), 1)
        self.assertEqual([n for n, _ in edition.notes(division)], ["1", "2"])
        page = epub.division_xhtml(division, KNOWN)
        self.assertIn('<h2 class="section"><span class="at" id="L1.2">1.2</span>Dē <i', page)
        self.assertIn('<p class="opening">Post dīram.</p>', page)
        self.assertEqual(page.count('id="L1.2"'), 1)
        work = works.Work("opus", title="Opus", author="Auctor", base=works.Witness("a", "archive", "v"), divisions=[("L1", "")])
        for div, wanted in ((division, True), (self.division, False)):
            with mock.patch.object(edition, "load", return_value=(work, [div])), \
                    mock.patch.object(edition, "maps", return_value=[]):
                tex = pdf.source("opus", "")
            self.assertEqual("\\newcommand{\\Titulus}" in tex, wanted)
            self.assertEqual("\\Titulus{Dē\\Sectio{L1.2}{1.2} " in tex, wanted)
            self.assertEqual(tex.count("\\Sectio{L1.2}"), 1)

    def test_the_parts_of_a_division(self):
        self.division.parts = {"1": "Pars prīma", "2": "Pars secunda"}
        page = epub.division_xhtml(self.division, KNOWN)
        self.assertIn('<h2 class="part" id="pars.2">PARS SECUNDA</h2>', page)
        with mock.patch.object(edition, "load", return_value=(works.Work("opus", title="Opus", author="Auctor"), [self.division])), \
                mock.patch.object(edition, "maps", return_value=[]), mock.patch.object(edition, "colophon", return_value=[]):
            tex = pdf.source("opus", "")
        self.assertIn(r"\clearpage\bookmark[level=1,dest=pars.L1.2]{Pars secunda}\Pars{L1.2}{PARS SECUNDA}", tex)
        self.assertNotIn(r"\clearpage\bookmark[level=1,dest=pars.L1.1]", tex)
        self.assertIn(r"\LineaTabulae{pars.L1.1}{Pars prīma}", "\n".join(pdf.contents("opus", works.Work("opus"), [self.division])))

    def test_roomy_spacing(self):
        close = pdf.PREAMBLE + pdf.HEADINGS
        for old, _ in pdf.ROOMY:
            self.assertEqual(close.count(old), 1, old)
        self.assertNotIn(r"\linespread", close)
        self.assertIn(r"\linespread{1.10}", pdf.roomy(close))
        base = [{"field": "witness", "value": "a archive v"}, {"field": "base", "value": "a"}]
        self.assertEqual(works.parse("opus", base).spacing, "")
        self.assertEqual(works.parse("opus", base + [{"field": "spacing", "value": "roomy"}]).spacing, "roomy")
        with self.assertRaises(SystemExit):
            works.parse("opus", base + [{"field": "spacing", "value": "wide"}])

    def test_section_numbers_leave_the_notes_alone(self):
        r"""\\marginpar would carry waiting notes on to the next page."""
        self.assertNotIn(r"\marginpar[", pdf.PREAMBLE)

    def test_roomy_front(self):
        """On a roomy page a long contents list keeps the closer lines; a short one and a closer page do not change."""
        division = edition.division(XML, "Liber Prīmus")
        for spacing, count, close in (("roomy", 30, True), ("roomy", 5, False), ("", 30, False)):
            work = mock.Mock(spacing=spacing, index={}, key=None)
            with mock.patch.object(edition, "maps", return_value=[]):
                rows = pdf.contents("opus", work, [division] * count)
            self.assertEqual(r"\linespread{1}" in rows[0], close)

    def test_unknown_element_stops_the_build(self):
        with self.assertRaises(SystemExit):
            edition.division(XML.replace("<p>Post dīram.</p>", "<table>Arma</table>"))

    def test_verse(self):
        xml = XML.replace("<p>Post dīram.</p>", '<p>Canit:</p><lg><l>Arma<note place="foot" n="2">N.</note> &amp;</l>'
                          "<l>virum.</l></lg><p>et cētera.</p><p>Tum abit.</p>")
        division = edition.division(xml, "Liber Prīmus")
        self.assertEqual([n for n, _ in edition.notes(division)], ["1", "2"])
        page = epub.division_xhtml(division, KNOWN)
        self.assertIn('<div class="verse"><p>Arma<a class="note"', page)
        self.assertIn('<p>virum.</p></div>\n<p class="opening">et cētera.</p>\n<p>Tum abit.</p>', page)
        work = works.Work("opus", title="Opus", author="Auctor", base=works.Witness("a", "archive", "v"), divisions=[("L1", "")])
        with mock.patch.object(edition, "load", return_value=(work, [division])), \
                mock.patch.object(edition, "maps", return_value=[]):
            tex = pdf.source("opus", "")
        self.assertIn("\\begin{Versus}\nArma\\Nota{2}{N.} \\&\n\n\\nobreak virum.\n\\end{Versus}\n\n\\noindent et cētera.", tex)


if __name__ == "__main__":
    unittest.main()

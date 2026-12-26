import unittest
from dataclasses import dataclass

from unittest import mock

from pipeline import archive, djvu, hocr, lines, longs, mdz, vote, works


@dataclass(frozen=True)
class W:
    text: str
    line: int = 0
    leaf: int = 1
    box: tuple = (0, 0, 100, 10)
    margin: bool = False


def page(*lines_):
    """Words from lines of text, one W per word, numbered by line."""
    return [W(t, n) for n, line in enumerate(lines_) for t in line.split()]


class Norm(unittest.TestCase):
    def test_keys(self):
        self.assertEqual(vote.norm("studioq."), "studioque")
        self.assertEqual(vote.norm("Lufitaniæ,"), "lufitaniae")
        self.assertEqual(vote.norm("verò"), "uero")
        self.assertEqual(vote.norm("&"), "et")
        self.assertEqual(vote.norm("ſpatia"), "spatia")

    def test_same(self):
        self.assertTrue(vote.same("contextu", "contextum"))
        self.assertFalse(vote.same("eptennium", "septennium"))


class Run(unittest.TestCase):
    def test_ocr_error_voted(self):
        base = page("hortata me tua eft")
        voters = {"a": page("hortata me tua eſt"), "b": page("hortata me tua eft")}
        votes = vote.run(base, voters)
        self.assertEqual([v.status for v in votes], ["ok", "ok", "ok", "long-s"])
        self.assertEqual(votes[3].form, "est")
        base = page("hortata rne tua eft")
        votes = vote.run(base, voters)
        self.assertEqual(votes[1].status, "voted")
        self.assertEqual(votes[1].form, "me")

    def test_run_over_with_hyphen(self):
        base = page("ad compo-", "nendas res")
        votes = vote.run(base, {"a": page("ad componendas res"), "b": page("ad compo-", "nendas res")})
        self.assertEqual(len(votes), 3)
        self.assertEqual([v.status for v in votes], ["ok", "ok", "ok"])

    def test_run_over_without_hyphen(self):
        base = page("ipse ve", "niſses Rex")
        votes = vote.run(base, {"a": page("ipse veniſſes Rex"), "b": page("ipse veniſſes Rex")})
        self.assertEqual([len(v.base) for v in votes], [1, 2, 1])
        self.assertEqual(votes[1].status, "ok")

    def test_voter_runs_two_words_together(self):
        base = page("per se et per amicos tandem")
        votes = vote.run(base, {"a": page("per se et peramicos tandem"), "b": page("per se et per amicos tandem")})
        self.assertEqual([v.status for v in votes], ["ok"] * 6)

    def test_base_punctuation_kept(self):
        base = page("tempore (latuit, trans")
        votes = vote.run(base, {"a": page("tempore ſtatuit trans"), "b": page("tempore ſtatuit trans")})
        self.assertEqual(votes[1].form, "statuit,")

    def test_lone_voter_is_only_a_doubt(self):
        base = page("quibus homines sunt")
        votes = vote.run(base, {"a": page("quibus mines sunt")})
        self.assertEqual((votes[1].status, votes[1].form, votes[1].voters), ("lone", "", {"a": "mines"}))
        votes = vote.run(page("quibus hornines sunt"), {"a": page("quibus homines sunt"), "b": page("quibus sunt")})
        self.assertEqual((votes[1].status, votes[1].form), ("single", "homines"))   # two voters, one read the place

    def test_split_and_unvoted(self):
        base = page("alpha qqq gamma")
        votes = vote.run(base, {"a": page("alpha beta gamma"), "b": page("alpha delta gamma")})
        self.assertEqual(votes[1].status, "split")
        votes = vote.run(page("alpha gamma"), {})
        self.assertEqual({v.status for v in votes}, {"unvoted"})

    def test_unfuse(self):
        self.assertEqual([w.text for w in vote.unfuse([W("fuafit;iuamq."), W("petijt.Inde"), W("re.edps")])],
                         ["fuafit;", "iuamq.", "petijt.", "Inde", "re.edps"])


class Fixes(unittest.TestCase):
    """The prompt D fixes, scored on the gold pages (data/calibration/vote-L1.md)."""

    def test_misread_hyphen_joins(self):
        base = page("cum al»", "ter ab")
        votes = vote.run(base, {"a": page("cum alter ab"), "b": page("cum al-", "ter ab")})
        self.assertEqual([len(v.base) for v in votes], [1, 2, 1])
        self.assertEqual(votes[1].status, "ok")
        self.assertEqual(lines.split_form("alter", ["al»", "ter"]), ["al-", "ter"])

    def test_insertion_needs_two_voters(self):
        base = page("cum honestissimo profectus in scapham")
        both = page("cum honestissimo comitatu profectus in scapham")
        votes = vote.run(base, {"a": both, "b": both})
        self.assertEqual(votes[2].insert, "comitatu")
        votes = vote.run(base, {"a": both, "b": page("cum honestissimo profectus in scapham")})
        self.assertEqual([v.insert for v in votes], [""] * 5)

    def test_insertion_leaves_stops_out(self):
        self.assertEqual(vote.agreed_insert({"a": [",", "&"], "b": [",", "&"]}), "&")
        self.assertEqual(vote.agreed_insert({"a": [","], "b": [","]}), "")

    def test_long_s_from_known_forms(self):
        self.assertEqual(longs.variants("poffet"), ["posfet", "pofset", "posset"])
        known = {"consilio", "posset", "fine", "sine", "posfet"}
        def unknown(forms):
            return {f for f in forms if f not in known}
        with mock.patch.object(longs, "unknown", unknown):
            got = longs.mend(["confilio,", "fine", "poffet;", "Caimales"])
        self.assertEqual(got, {"confilio,": "consilio,"})   # poffet: two known variants, left alone

    def test_garbled_head(self):
        self.assertTrue(lines.is_head([W("’"), W("LTBER"), W("PRIMVS.")]))
        self.assertTrue(lines.is_head([W("»6"), W("HISTORIARVM"), W("TND3CARVM")]))
        self.assertFalse(lines.is_head([W("liberis"), W("in"), W("tanto"), W("mysterio"), W("anteuertere"), W("non"),
                                        W("est"), W("passus."), W("Temporario")]))


class Lines(unittest.TestCase):
    def test_split_form(self):
        self.assertEqual(lines.split_form("componendas", ["compo-", "nendas"]), ["compo-", "nendas"])
        self.assertEqual(lines.split_form("venisses", ["ve", "nisses"]), ["ve", "nisses"])

    def test_classify(self):
        words = [W("LIBER", 0, box=(500, 0, 600, 10)), W("PRIMVS.", 0, box=(610, 0, 700, 10)),
                 *[W("text", n, box=(100, 0, 1500, 10)) for n in range(1, 5)],
                 W("ſimæ", 5, box=(1300, 0, 1400, 10))]
        self.assertEqual(lines.classify(words, width=1600), {0: "head", 1: "text", 2: "text", 3: "text", 4: "text", 5: "foot"})


HOCR = """<div class="ocr_page" id="page_000026" title="bbox 0 0 1600 2500; ppageno 26">
<div class="ocr_carea" title="bbox 100 100 1500 300">
<p class="ocr_par" title="bbox 100 100 1500 300">
<span class="ocr_line" title="bbox 100 100 1500 140"><span class="ocrx_word" title="bbox 60 100 80 140; x_wconf 90">A</span> <span class="ocrx_word" title="bbox 100 100 300 140; x_wconf 40">tis, eodem</span></span>
<span class="ocr_line" title="bbox 100 150 1500 190"><span class="ocrx_word" title="bbox 100 150 300 190; x_wconf 70">tia</span></span>
<span class="ocr_line" title="bbox 100 200 1500 240"><span class="ocrx_word" title="bbox 102 200 300 240; x_wconf 70">fine</span></span>
</p></div></div>"""


class Libraries(unittest.TestCase):
    """Either library can give the base or a voter, and a work can name its own running heads."""
    MDZ = works.Witness("m", "mdz", "bsb1")
    ARCHIVE = works.Witness("a", "archive", "item1")

    def make(self, base, voter):
        """One page whose base OCR reads `filuae`, the lone voter's `siluae`: the voted
        rows and the doubts."""
        work = works.Work("w", witnesses={"m": self.MDZ, "a": self.ARCHIVE}, base=base, voters=[voter], heads=["ICARIA"])
        texts = {base.key: ("28", "ICARTA.", "quem lucus filuae tegit"), voter.key: ("28", "ICARIA.", "quem lucus siluae tegit")}
        mdz_page = [mdz.Word(7, t, (0, 0, 9, 9), n, False) for n, line in enumerate(texts["m"]) for t in line.split()]
        ia_page = [hocr.Word(3, t, (0, 0, 9, 9), n, 0, 90, False) for n, line in enumerate(texts["a"]) for t in line.split()]
        written = {}
        with mock.patch.object(mdz, "fetch") as fetched, mock.patch.object(mdz, "read_page", return_value=mdz_page), \
                mock.patch.object(hocr, "leaf_words", return_value=ia_page), \
                mock.patch("pathlib.Path.exists", return_value=True), \
                mock.patch.object(lines, "leaves", return_value={"m": range(7, 8), "a": range(3, 4)}), \
                mock.patch.object(longs, "mend", return_value={}), \
                mock.patch.object(lines.tsv, "write", side_effect=lambda p, rows, header: written.update({p.name: rows})):
            lines.make(work, "Ic")
        self.assertTrue(fetched.called)
        return written["Ic.voted.tsv"], written["Ic.doubts.tsv"]

    def test_mdz_base_archive_voter(self):
        rows, doubts = self.make(self.MDZ, self.ARCHIVE)
        self.assertEqual([(r[0], r[2]) for r in rows], [(7, "head"), (7, "head"), (7, "text")])
        self.assertEqual(rows[2][3:], ("quem lucus filuae tegit", "quem lucus filuae tegit"))
        self.assertEqual(doubts, [(7, 2, "filuae", "lone", "", "siluae")])

    def test_archive_base_mdz_voter(self):
        rows, doubts = self.make(self.ARCHIVE, self.MDZ)
        self.assertEqual([(r[0], r[2]) for r in rows], [(3, "head"), (3, "head"), (3, "text")])
        self.assertEqual(rows[2][4], "quem lucus filuae tegit")
        self.assertEqual(doubts, [(3, 2, "filuae", "lone", "", "siluae")])

    def test_own_heads(self):
        self.assertTrue(lines.is_head([W("1CARIA.")], ["ICARIA"]))
        self.assertFalse(lines.is_head([W("LIBER"), W("PRIMVS")], ["ICARIA"]))
        self.assertFalse(lines.is_head([W("ICARIA.")]))


class FacingPage(unittest.TestCase):
    """A voter's scan that shows the edge of the facing page (work.tsv's `facing`)."""

    def line(self, n, *spans):
        return [W(t, n, box=(a, 0, b, 9)) for t, a, b in spans]

    def test_scraps_left_out(self):
        words = [*self.line(0, ("p", 2, 9), ("ſpitia", 40, 90), ("quærebamus", 100, 200)),
                 *self.line(1, ("is", 2, 15), ("cum", 37, 80), ("erant", 90, 150)),
                 *self.line(2, ("nidh", 0, 32), ("qui", 41, 60), ("Bunadij", 70, 180))]
        self.assertEqual([w.text for w in lines.inside(words, 600)],
                         ["ſpitia", "quærebamus", "cum", "erant", "qui", "Bunadij"])
        mirrored = [W(w.text, w.line, box=(600 - w.box[2], 0, 600 - w.box[0], 9)) for w in words]
        self.assertEqual(len(lines.inside(mirrored, 600)), 6)

    def test_page_without_scraps_kept_whole(self):
        words = [*self.line(0, ("Laudo", 200, 260), ("Corpora", 270, 380)), *self.line(1, ("Rura", 80, 130), ("vagantes", 480, 590)),
                 *self.line(2, ("Quid", 200, 250), ("Zephyrus", 470, 585))]
        self.assertEqual(lines.inside(words, 600), words)

    def test_config(self):
        rows = [{"field": "witness", "value": "m mdz b1"}, {"field": "witness", "value": "n mdz b2"},
                {"field": "base", "value": "m"}, {"field": "voter", "value": "n"}]
        self.assertEqual(works.parse("w", rows).facing, [])
        self.assertEqual(works.parse("w", [*rows, {"field": "facing", "value": "n"}]).facing, ["n"])
        with self.assertRaises(SystemExit):
            works.parse("w", [*rows, {"field": "facing", "value": "m"}])


class Leaves(unittest.TestCase):
    def test_several_rows(self):
        rows = [{"division": "Ic", "witness": "a", "first": "1", "last": "2"},
                {"division": "Ic", "witness": "a", "first": "5", "last": "6"},
                {"division": "Ded", "witness": "a", "first": "0", "last": "0"}]
        with mock.patch("pathlib.Path.exists", return_value=True), mock.patch.object(lines.tsv, "read", return_value=rows):
            self.assertEqual(lines.leaves(works.Work("w"), "Ic"), {"a": [1, 2, 5, 6]})


DJVU = """<OBJECT data="x" height="900" type="image/x.djvu" width="1000">
<PARAM name="PAGE" value="item_0036.djvu"/>
<HIDDENTEXT><PAGECOLUMN><REGION><PARAGRAPH><LINE>
<WORD coords="100,60,300,20,55">Et</WORD> <WORD coords="320,60,600,20">ille&amp;c. hic</WORD></LINE>
<LINE><WORD coords="100,90,400,70,90">lon\u00ac</WORD></LINE></PARAGRAPH></REGION>
<REGION><PARAGRAPH><LINE><WORD coords="900,60,950,20">nota</WORD></LINE></PARAGRAPH></REGION></PAGECOLUMN></HIDDENTEXT>
</OBJECT>
<OBJECT data="x" height="900" type="image/x.djvu" width="1000">
<PARAM name="PAGE" value="item_0038.djvu"/>
<HIDDENTEXT><PAGECOLUMN></PAGECOLUMN></HIDDENTEXT></OBJECT>"""


class Djvu(unittest.TestCase):
    """archive.org's djvu.xml, for an item without hOCR."""

    def test_words(self):
        with mock.patch.object(hocr, "read", return_value=DJVU), mock.patch.dict(djvu._INDEX, clear=True):
            words = djvu.leaf_words("p", 36)
            self.assertEqual(djvu.leaf_words("p", 38), [])
            self.assertEqual(djvu.leaf_words("p", 37), [])
        self.assertEqual([w.text for w in words], ["Et", "ille&c.", "hic", "lon¬", "nota"])
        self.assertEqual(words[0].box, (100, 20, 300, 60))
        self.assertEqual([w.line for w in words], [0, 0, 0, 1, 2])
        self.assertEqual([w.margin for w in words], [False, False, False, False, True])

    def test_files_wanted(self):
        def names(*suffixes):
            return {"files": [{"name": "i" + s} for s in suffixes]}
        whole = names("_djvu.txt", "_djvu.xml", "_hocr.html", "_hocr_searchtext.txt.gz", "_hocr_pageindex.json.gz")
        self.assertEqual(archive.wanted(whole, "i", True), {**archive.FILES, **archive.HOCR})
        self.assertEqual(archive.wanted(names("_djvu.txt", "_djvu.xml"), "i", True),
                         {"_djvu.txt": "text.txt", "_djvu.xml": "djvu.xml"})
        self.assertEqual(archive.wanted(names("_djvu.txt", "_djvu.xml"), "i"), {"_djvu.txt": "text.txt"})


class Hocr(unittest.TestCase):
    def test_page_words(self):
        words = hocr.page_words(26, HOCR)
        self.assertEqual([w.text for w in words], ["A", "tis,", "eodem", "tia", "fine"])
        self.assertEqual([w.line for w in words], [0, 0, 0, 1, 2])
        self.assertTrue(words[0].margin)
        self.assertFalse(any(w.margin for w in words[1:]))


if __name__ == "__main__":
    unittest.main()

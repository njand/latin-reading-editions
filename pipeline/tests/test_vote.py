import unittest
from dataclasses import dataclass

from unittest import mock

from pipeline import hocr, lines, longs, vote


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


class Hocr(unittest.TestCase):
    def test_page_words(self):
        words = hocr.page_words(26, HOCR)
        self.assertEqual([w.text for w in words], ["A", "tis,", "eodem", "tia", "fine"])
        self.assertEqual([w.line for w in words], [0, 0, 0, 1, 2])
        self.assertTrue(words[0].margin)
        self.assertFalse(any(w.margin for w in words[1:]))


if __name__ == "__main__":
    unittest.main()

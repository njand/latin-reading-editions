import unittest

from pipeline import pages


class Expand(unittest.TestCase):
    def test_abbreviations(self):
        text, done = pages.expand("se cõpescit, & neq; nõ vestiũ, deprehensã ꝑ [invit9=invitus] cõtendimus")
        self.assertEqual(text, "se compescit, et neque non vestium, deprehensam per invitus contendimus")
        self.assertIn(("cõpescit", "compescit"), done)
        self.assertIn(("invit9", "invitus"), done)

    def test_tilde_before_a_break(self):
        self.assertEqual(pages.expand("cõ-", "pescit")[0], "com-")
        self.assertEqual(pages.expand("cõ-", "tendit")[0], "con-")
        self.assertEqual(pages.expand("nõ-", "nunquam")[0], "non-")

    def test_acute_on_the_q(self):
        self.assertEqual(pages.expand("vitæq\u0301; suæ")[0], "vitæq\u0301ue suæ")

    def test_final_n(self):
        self.assertEqual(pages.expand("tamẽ carmẽ autẽ famẽ inꝗt")[0], "tamen carmen autem famem inquit")

    def test_other_signs(self):
        self.assertEqual(pages.expand("dum\u0303odo \uA753batis fulmẽ p\u0303ter Im\u0303ò")[0],
                         "dummodo probatis fulmen præter Immò")

    def test_accents_kept(self):
        self.assertEqual(pages.expand("mediò intrepidíq; tectâ aër")[0], "mediò intrepidíque tectâ aër")


class Parse(unittest.TestCase):
    PAGE = "# page 2\nque _spe_ didi-\ncimus.\n¶§2. Quærentibus\n? unclear: the stop\n¶/Arma virum\n"

    def test_rows(self):
        rows, doubts = pages.parse(34, self.PAGE)
        self.assertEqual(rows[0], (34, 1, "page", "2", ""))
        self.assertEqual(rows[1][3], "que spe didi-")
        self.assertEqual(rows[3], (34, 4, "text", "§2. Quærentibus", "par"))
        self.assertEqual(rows[4][3:], ("Arma virum", "par verse"))
        self.assertEqual(doubts, [(34, 2, "typeface", "spe"), (34, 4, "unclear", "the stop")])

    def test_word_over_the_page(self):
        page = "# page 2\nexperimẽ-\n"
        self.assertEqual(pages.parse(1, page, "to suo")[0][1][3], "experimen-")
        self.assertEqual(pages.parse(1, page, "bris")[0][1][3], "experimem-")

    def test_refused(self):
        for bad in ("que\n", "# page 2\nque , nos\n", "# page 2\nſe\n", "# page 2\n_se\n", "# page 2\n? odd\n"):
            with self.assertRaises(ValueError):
                pages.parse(1, bad)


class Compare(unittest.TestCase):
    def test_kinds(self):
        found = pages.compare(["que tincturâ didi-", "cimus, nos fuit."], ["que tinctura didi-", "cimus nos suit ."])
        self.assertEqual(found, [("accents", "tincturâ", "tinctura"), ("stops", "didicimus,", "didicimus")])
        self.assertEqual(pages.compare(["in villa"], ["in vllla"]), [("letters", "villa", "vllla")])

    def test_language_code_with_capitals(self):
        self.assertEqual(pages.compare(["ex {zh-Latn:Quám túm}"], ["ex Quám túm"]), [])

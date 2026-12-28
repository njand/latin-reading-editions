"""pipeline/scansion.py on lines whose metre is known; they are also the evidence of docs/vowel-evidence.md."""

import unittest

from pipeline import scansion


class Scansion(unittest.TestCase):
    def test_the_poets(self):
        for metre, good, bad in (
                ("hendecasyllable", "Sī tōtus tibi trīduō legātur", "Sī tōtus tibi triduō legātur"),                    # Martial 2, 6
                ("hexameter", "Harmoniam: nūllīs dēest sua fābula mēnsīs", "Harmoniam: nūllīs deest sua fābula mēnsīs"),   # Statius, Theb. 8, 236
                ("hexameter", "dēest servitiō plēbēs: hōs ignis egentēs", "deest servitiō plēbēs: hōs ignis egentēs")):   # Theb. 11, 276
            self.assertIn(metre, scansion.metres(good))
            self.assertEqual(scansion.metres(bad), [])


if __name__ == "__main__":
    unittest.main()

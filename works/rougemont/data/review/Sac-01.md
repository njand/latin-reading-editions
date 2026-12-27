# Hist. Tart.-Sin. Sac (Sac.1–Sac.3): spelling and macrons proposed

Made by `python -m pipeline propose rougemont Sac` on 2026-12-27 from `text/orig/Sac.xml`. The draft `text/draft/Sac.xml` already holds every proposal here; each **Apply** line is a sentence or more as printed (lines joined) → as proposed, so `python -m pipeline review check` finds it applied. Not listed one by one: u/v and i/j (the dictionaries' and the i/j rule's), the print's accents dropped, and the dictionaries' one marking of a word. To change a call, write it in `data/decisions/rougemont.forms.tsv` (`id word form note`, one occurrence: `L1.12#2` the word's second copy in the section) or in the work's rules (`data/rules/`), then propose again: this file is kept once its Decision is filled in. Totals and every word no source marks: `Sac-propose.md`.

## Sac.1–Sac.3

**Decision:**

0. **Sac.0** (heading) · 13 words · 2 homographs
   - small capitals set as a capitalized word: NOMINA → Nōmina
   - homographs, a call each (`data/decisions/rougemont.forms.tsv`; the draft's in bold):
     - *NOMINA*: **Nōmina** · Nōminā
     - *Curiâ*: Curia · Curiā (the print's circumflex)
   - stem marked by a work rule (data/rules/macrons.tsv): Pēkīnēnsī
   **Apply:** `rougemont:Sac.0` text: `NOMINA Sacerdotum triginta, qui Sinicæ persecutionis tempore stiterunt sese Judicibus in Curiâ Pekinensi.` → `Nōmina sacerdōtum trīgintā, quī Sīnicæ persecūtiōnis tempore stitērunt sēsē jūdicibus in curiā Pēkīnēnsī`

1. **Sac.1** · 124 words
   - spelling, approved rules: Gouvea → Gouvea, exilio → exsiliō
   - small capitals set as a capitalized word: SOCIETATE → Societāte, JESU → Jēsū
   - decided (forms.tsv): Ē, Jēsū, Schall, dē ×2, Gouvea, Lūsītānus ×5, Canevari, Genuēnsis, Trigaultius, Belga ×4, ā ×2, Costā, familiā, Faial, Brancatus, Buglio, Gabriēl, Magalhani, Pedemontānus ×2, Lubelli, Neāpolītānus, le, Faure, Stanislaus, Vallat, Pacheco, Motel, Gabiani, Augeri, Emanuēl, Verbiest, Couplet, Rougemont, Herdtrich, Grelon, Prosper, Intorcetta, Quantōniēnsī, missus, est
   - stem marked by a work rule (data/rules/macrons.tsv): Michaēl
   **Apply:** `rougemont:Sac.1` text: `E SOCIETATE JESU quinque et viginti.Pater Joannes Adamus Schall.` → `Ē Societāte Jēsū quīnque<note place="foot" n="1">Vīgintī quattuor tantum nōminantur: deest Jacques Motel, Gallus, 1619–1692.</note> et vīgintī</p> <p>Pater Jōannēs Ādāmus Schall,`
   **Apply:** `rougemont:Sac.1` text: `Germanus.P. Antonius de Gouvea. Lusitanus.P. Petrus Canevari.` → `Germānus</p> <p>P. Antōnius dē Gouvea, Lūsītānus</p> <p>P. Petrus Canevari,`
   **Apply:** `rougemont:Sac.1` text: `Genuensis.P. Michaël Trigaultius. Belga.P. Ignatius à Costa.` → `Genuēnsis</p> <p>P. Michaēl Trigaultius, Belga</p> <p>P. Ignātius ā Costā,`
   **Apply:** `rougemont:Sac.1` text: `Lusitanus, ex Familiâ Faiál.P. Franciscus Brancatus. Siculus.` → `Lūsītānus, ex familiā Faial</p> <p>P. Franciscus Brancatus, Siculus`
   **Apply:** `rougemont:Sac.1` text: `P. Ludovicus Buglio. Siculus.P. Gabriël Magalhani. Lusitanus.` → `</p> <p>P. Lūdovīcus Buglio, Siculus</p> <p>P. Gabriēl Magalhani, Lūsītānus`
   **Apply:** `rougemont:Sac.1` text: `P. Joannes Franciscus de Ferrariis. Pedemontanus.P. Andreas Lubelli.` → `</p> <p>P. Jōannēs Franciscus dē Ferrāriīs, Pedemontānus</p> <p>P. Andreās Lubelli,`
   **Apply:** `rougemont:Sac.1` text: `Neopolitanus.P. Jacobus de Faure. Gallus.P. Stanislaus Torrente.` → `Neāpolītānus</p> <p>P. Jācōbus le Faure, Gallus</p> <p>P. Stanislaus Torrente,`
   **Apply:** `rougemont:Sac.1` text: `Romanus.P. Joannes Vallat. Gallus.P. Felicianus Pachecoi.` → `Rōmānus</p> <p>P. Jōannēs Vallat, Gallus</p> <p>P. Fēlīciānus Pacheco,`
   **Apply:** `rougemont:Sac.1` text: `Lusitanus.P. Claudius Motel. Gallus.P. Joannes Dominicus Gabiani.` → `Lūsītānus</p> <p>P. Claudius Motel, Gallus</p> <p>P. Jōannēs Dominicus Gabiani,`
   **Apply:** `rougemont:Sac.1` text: `Pedemontanus.P. Humbertus Augeri. Gallus.P. Emanuël Georgius.` → `Pedemontānus</p> <p>P. Humbertus Augeri, Gallus</p> <p>P. Emanuēl Geōrgius,`
   **Apply:** `rougemont:Sac.1` text: `Lusitanus.P. Ferdinandus Verbiest. Belga.P. Philippus Couplet.` → `Lūsītānus</p> <p>P. Ferdinandus Verbiest, Belga</p> <p>P. Philippus Couplet,`
   **Apply:** `rougemont:Sac.1` text: `Belga.P. Franciscus Rougemont. Belga.P. Christianus Herdtrich Germanus.` → `Belga</p> <p>P. Franciscus Rougemont, Belga</p> <p>P. Chrīstiānus Herdtrich, Germānus`
   **Apply:** `rougemont:Sac.1` text: `P. Adrianus Grelon. Gallus.P. Prosper Intorcetta. Siculus.` → `</p> <p>P. Adriānus Grelon, Gallus</p> <p>P. Prosper Intorcetta<note place="foot" n="2">1625–1696, ūnus ex interpretibus Cōnfūciī (1687).</note>, Siculus,`
   **Apply:** `rougemont:Sac.1` text: `Qui deindè à Sociis in exilio Quantoniensi detentis Procurator Romam missus est.` → `quī deinde ā sociīs in exsiliō Quantōniēnsī dētentīs prōcūrātor Rōmam missus est`

2. **Sac.2** · 22 words
   - spelling, approved rules: quatuor → quattuor
   - small capitals set as a capitalized word: EX → Ex, DOMINICI → Dominicī, FAMILIA → familiā
   - decided (forms.tsv): familiā, Navarrete, Maria, Sarpeti
   **Apply:** `rougemont:Sac.2` text: `EX D. DOMINICI FAMILIA quatuorPater Dominicus Coronatus.` → `Ex D. Dominicī familiā quattuor</p> <p>Pater Dominicus Corōnātus,`
   **Apply:** `rougemont:Sac.2` text: `Hispanus.P. Dominicus Navarrete. Hispanus.P. Dominicus Maria Sarpeti.` → `Hispānus</p> <p>P. Dominicus Navarrete<note place="foot" n="3">Domingo Fernández Navarrete, obiit 1689.</note>, Hispānus</p> <p>P. Dominicus Maria Sarpeti,`
   **Apply:** `rougemont:Sac.2` text: `Siculus.P. Philippus Leonardus. Hispanus.` → `Siculus</p> <p>P. Philippus Leōnardus, Hispānus`

3. **Sac.3** · 11 words
   - small capitals set as a capitalized word: EX → Ex, FRANCISCI → Franciscī, FAMILIA → familiā
   - decided (forms.tsv): familiā, dē, Sānctā, Mariā
   **Apply:** `rougemont:Sac.3` text: `EX D. FRANCISCI FAMILIA unusPater Antonius de Sancta Maria.` → `Ex D. Franciscī familiā ūnus</p> <p>Pater Antōnius dē Sānctā Mariā,`
   **Apply:** `rougemont:Sac.3` text: `Hispanus.` → `Hispānus`

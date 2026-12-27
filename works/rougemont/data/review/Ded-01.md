# Hist. Tart.-Sin. Ded (Ded.1): spelling and macrons proposed

Made by `python -m pipeline propose rougemont Ded` on 2026-12-27 from `text/orig/Ded.xml`. The draft `text/draft/Ded.xml` already holds every proposal here; each **Apply** line is a sentence or more as printed (lines joined) → as proposed, so `python -m pipeline review check` finds it applied. Not listed one by one: u/v and i/j (the dictionaries' and the i/j rule's), the print's accents dropped, and the dictionaries' one marking of a word. To change a call, write it in `data/decisions/rougemont.forms.tsv` (`id word form note`, one occurrence: `L1.12#2` the word's second copy in the section) or in the work's rules (`data/rules/`), then propose again: this file is kept once its Decision is filled in. Totals and every word no source marks: `Ded-propose.md`.

## Ded.1

**Decision:**

0. **Ded.0** (heading) · 12 words · 3 homographs · 2 unmarked
   - spelling, approved rules: EPISTOLA → Epistula
   - small capitals set as a capitalized word: EPISTOLA → Epistula, DEDICATORIA → dedicatoria, AD → ad, JOANNEM → Jōannem, PAULUM → Paulum, OLIVA → Olīva, GENERALEM → generālem, SOCIETATIS → Societātis, JESU → Jēsū
   - homographs, a call each (`data/decisions/rougemont.forms.tsv`; the draft's in bold):
     - *EPISTOLA*: **Epistula** · Epistulā
     - *OLIVA*: **Olīva** · Olīvā
     - *JESU*: **Jēsū** · Jēsu
   - no source marks (listed once, here): DEDICATORIA → dedicatoria, Reverendissimum → reverendissimum
   **Apply:** `rougemont:Ded.0` text: `EPISTOLA DEDICATORIA AD Reverendissimum P. N. JOANNEM PAULUM OLIVA GENERALEM SOCIETATIS JESU.` → `Epistula dedicatoria ad reverendissimum P. N. Jōannem Paulum Olīva, generālem Societātis Jēsū`

1. **Ded.1** · 199 words
   - spelling, approved rules: qualemcunque → quālemcumque
   - small capitals set as a capitalized word: PAX → pāx, EJUSDEM → ejusdem, FRANCISCUS → Franciscus, ROUGEMONT → Rougemont
   - decided (forms.tsv): Jussus, ea, gesta, vice, prōvinciā, Matthīās, dē ×3, Maya, studiōsē, perquīsīta, sua, retulerat, reverendissimæ, aliīs, sī ×2, nostrā ×2, est, Chrīstiānā, gentis, mōre, ita, compendiōsam, Martinez, illīus, amplissima, monarchia, tōta, dēvēnit, Quā, nōnnūlla, ā, grātiā, utī ×2, reverendissima, vestra, trīstis, iī, hīc, cōnātūs, sapientia, plācāta, custōdiā, Octob, Reverendissimæ, Rougemont
   - stem marked by a work rule (data/rules/macrons.tsv): Sīnēnsī, narrātiōnem, narrātiōne
   **Apply:** `rougemont:Ded.1` text: `Reverendissime in Christo Pater, PAX EJUSDEM.Jussus ea mandare Latinis Litteris quæ per annos 1659. 60. 61. 62.` → `Reverendissime in Chrīstō Pater, pāx ejusdem.</p> <p>Jussus ea mandāre Latīnīs litterīs, quæ per annōs 1659, 60, 61, 62`
   **Apply:** `rougemont:Ded.1` text: `gesta fuerant in hac Sinensi Vice-Provincia, quæq́ue P.` → `gesta fuerant in hāc Sīnēnsī vice-prōvinciā, quæque P.`
   **Apply:** `rougemont:Ded.1` text: `Matthias de Mayâ Moderator ejusdem studiosè perquisita in Commentaria sua retulerat;` → `Matthīās dē Maya, moderātor ejusdem, studiōsē perquīsīta in commentāria sua retulerat,`
   **Apply:** `rougemont:Ded.1` text: `putavi non injucundum fore Reverendissimæ Paternitati Vestræ et multis aliis Sinicarum rerum curiosis, si antequam agerem de re nostrâ, id est, Christianâ, politicum gentis statum de more exponerem, et quidem paulò copiosiùs, quàm fieri consuevit:` → `putāvī nōn injūcundum fore reverendissimæ Paternitātī vestræ et multīs aliīs Sīnicārum rērum cūriōsīs, sī, antequam agerem dē rē nostrā, id est Chrīstiānā, polīticum gentis statum dē mōre expōnerem, et quidem paulō cōpiōsius, quam fierī cōnsuēvit,`
   **Apply:** `rougemont:Ded.1` text: `atque ita texerem quodammodò compendiosam narrationem P. Martini Martinez, finemq́ue perscriberem illius belli, quo amplissima tandem Monarchia in Tartarorum potestatem tota devênit.` → `atque ita texerem quōdammodo compendiōsam narrātiōnem P. Mārtīnī Martinez<note place="foot" n="1">Vulgō Martino Martini, Tridentīnus, 1614–1661, quī Dē bellō Tartaricō historiam (1654) scrīpsit.</note>, fīnemque perscrīberem illīus bellī, quō amplissima tandem monarchia in Tartarōrum potestātem tōta dēvēnit.`
   **Apply:** `rougemont:Ded.1` text: `Quâ in narratione si fortè nonnulla repeto quæ à Martino commemorantur, aut aliter etiam atque ipse scribit, commemoro;` → `Quā in narrātiōne sī forte nōnnūlla repetō, quæ ā Mārtīnō commemorantur, aut aliter etiam, atque ipse scrībit, commemorō,`
   **Apply:** `rougemont:Ded.1` text: `fiet id vel claritatis gratiâ, vel veritatis, quam nos posterioribus hisce annis, cessante armorum strepitu, commodiùs, uti fit, percepimus.` → `fīet id vel clāritātis grātiā vel vēritātis, quam nōs posteriōribus hīsce annīs, cessante armōrum strepitū, commodius, utī fit, percēpimus.`
   **Apply:** `rougemont:Ded.1` text: `Boni consulat interim Reverendissima Paternitas Vestra hunc qualemcunque fructum tristis insperatiq́ue otii, quod nobis ii fecerunt, qui omne prorsùs exercitium Christianæ Religionis hîc cessare volunt:` → `Bonī cōnsulat interim reverendissima Paternitās vestra hunc quālemcumque frūctum trīstis īnspērātīque ōtiī, quod nōbīs iī fēcērunt, quī omne prōrsus exercitium Chrīstiānæ religiōnis hīc cessāre volunt;`
   **Apply:** `rougemont:Ded.1` text: `quorum impios conatus vel eludet, vel etiam franget, uti spero, Sapientia Dei Omnipotens placata Sanctissimis Paternitatis Vestræ et Societatis Universæ Sacrificiis ac Precibus, quibus et ipse me supplex commendo.` → `quōrum impiōs cōnātūs vel ēlūdet vel etiam franget, utī spērō, sapientia Deī omnipotēns, plācāta sānctissimīs Paternitātis vestræ et Societātis ūniversæ sacrificiīs ac precibus, quibus et ipse mē supplex commendō.`
   **Apply:** `rougemont:Ded.1` text: `Ex Custodiâ nostrâ in <foreign xml:lang="zh-Latn">Quám chéu fú</foreign> Metropoli <foreign xml:lang="zh-Latn">Quám túm</foreign> Provinciæ Sinarum 1668. 5. Octob.` → `</p> <p>Ex custōdiā nostrā in <foreign xml:lang="zh-Latn">Quám chéu fú</foreign>, mētropolī<note place="foot" n="2">Hodiē Guangzhou (Canton).</note> <foreign xml:lang="zh-Latn">Quám túm</foreign> prōvinciæ<note place="foot" n="3">Hodiē Guangdong.</note> Sīnārum, 1668, 5. Octob.`
   **Apply:** `rougemont:Ded.1` text: `Reverendissimæ P. Vestræ Servus in Christo humillimus FRANCISCUS ROUGEMONT.` → `</p> <p>Reverendissimæ P. vestræ servus in Chrīstō humillimus Franciscus Rougemont.`

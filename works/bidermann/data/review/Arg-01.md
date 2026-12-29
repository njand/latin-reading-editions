# Acroāmata Arg (Arg.1): spelling and macrons proposed

Made by `python -m pipeline propose bidermann Arg` on 2026-12-28 from `text/orig/Arg.xml`. The draft `text/draft/Arg.xml` already holds every proposal here; each **Apply** line is a sentence or more as printed (lines joined) → as proposed, so `python -m pipeline review check` finds it applied. Not listed one by one: u/v and i/j (the dictionaries' and the i/j rule's), the print's accents dropped, and the dictionaries' one marking of a word. To change a call, write it in `data/decisions/bidermann.forms.tsv` (`id word form note`, one occurrence: `L1.12#2` the word's second copy in the section) or in the work's rules (`data/rules/`), then propose again: this file is kept once its Decision is filled in. Totals and every word no source marks: `Arg-propose.md`.

## Arg.1

**Decision:**

0. **Arg.0** (heading) · 3 words · 1 homographs
   - small capitals set as a capitalized word: OPERIS → Operis, TOTIVS → tōtīus, ARGVMENTVM → argūmentum
   - homographs, a call each (`data/decisions/bidermann.forms.tsv`; the draft's in bold):
     - *OPERIS*: **Operis** · Operīs
   - decided (forms.tsv): tōtīus
   **Apply:** `bidermann:Arg.0` text: `OPERIS TOTIVS ARGVMENTVM.` → `Operis tōtīus argūmentum`

1. **Arg.1** · 131 words
   - spelling, approved rules: sequutus → secūtus, quanquam → quamquam
   - small capitals set as a capitalized word: ACROAMATE → Acroāmate
   - decided (forms.tsv): meīs, iī, hīc, hic, sit, vōcem, sī, eō, est, ūsus, Themistoclem, suīs, agnōscere, eadem, Certē, Xenophontī, legimus, Æschinēs, virī, ferē, epigraphēn, porrō, amīce, meōrum
   - stem marked by a rule (rules/macrons.tsv, data/rules/macrons.tsv): narrātiōnēs ×2
   **Apply:** `bidermann:Arg.1` text: `Nolo, meis lectoribus, libri titulus imponat; vt ij, cùm frontem ACROAMATE inscriptam viderint, existiment, non nisi lætas hîc festásque narrationes promitti.` → `Nōlō<note place="foot" n="1">Hoc initium, usque ad verba nōn aliud ferē sonet ἀκρόαμα, quam, ex ed. 1654 sūmptum est; nam in exemplārī annī 1642 folium dēest.</note> meīs lēctōribus librī titulus impōnat, ut iī, cum frontem Acroāmate īnscrīptam vīderint, exīstiment nōn nisi lætās hīc fēstāsque narrātiōnēs prōmittī.`
   **Apply:** `bidermann:Arg.1` text: `Vulgi hic error sit, vt vocem Acroamatis tam angustis finibus circumscribat.` → `Vulgī hic error sit, ut vōcem acroāmatis tam angustīs fīnibus circumscrībat.`
   **Apply:** `bidermann:Arg.1` text: `Nec enim, si Tullius eo vocabulo in hanc partem semel est vsus;` → `Nec enim, sī Tullius eō vocābulō in hanc partem semel est ūsus,`
   **Apply:** `bidermann:Arg.1` text: `vt Themistoclem, in suis laudibus audiendis, <foreign xml:lang="el">ἥδιστον</foreign> <foreign xml:lang="el">ἀκρόαμα</foreign>, quasi aliquid mulso melléque delibutum, agnoscere diceret:` → `ut Themistoclem in suīs laudibus audiendīs <foreign xml:lang="el">ἥδιστον</foreign> <foreign xml:lang="el">ἀκρόαμα</foreign>, quasi aliquid mulsō melleque dēlibūtum, agnōscere dīceret<note place="foot" n="2">Cic. Arch. 20; Græcē jūcundissimum acroāma.</note>,`
   **Apply:** `bidermann:Arg.1` text: `continuò effecit, vt aliorsum flecti vox eadem non posset.` → `continuō effēcit, ut aliōrsum flectī vōx eadem nōn posset.`
   **Apply:** `bidermann:Arg.1` text: `Certè enim et Xenophonti <foreign xml:lang="el">τὴν λοιδορίαν</foreign>, legimus, <foreign xml:lang="el">ἀκρόαμα</foreign> <foreign xml:lang="el">χαλεπώτατον</foreign> vocari: et Æschynes ipse, cùm, nescio quid iniucundum recenseret, id <foreign xml:lang="el">βαρύτερον ἀκρόαμα</foreign> appellabat.` → `Certē enim et Xenophontī <foreign xml:lang="el">τὴν λοιδορίαν</foreign> legimus <foreign xml:lang="el">ἀκρόαμα</foreign> <foreign xml:lang="el">χαλεπώτατον</foreign> vocārī<note place="foot" n="3">Xen. Hier. 1, 14; Græcē convīcium molestissimum acroāma.</note>; et Æschinēs ipse, cum nesciō quid injūcundum recēnsēret, id <foreign xml:lang="el">βαρύτερον ἀκρόαμα</foreign> appellābat<note place="foot" n="4">Æsch. In Ctēs. 241; Græcē gravius acroāma.</note>,`
   **Apply:** `bidermann:Arg.1` text: `Vt proinde viri sint docti, quibus hodiéque, non aliud ferè sonet <foreign xml:lang="el">ἀκρόαμα</foreign>;` → `ut proinde virī sint doctī, quibus hodiēque nōn aliud ferē sonet <foreign xml:lang="el">ἀκρόαμα</foreign>,`
   **Apply:** `bidermann:Arg.1` text: `quàm quod sonaret, <foreign xml:lang="el">ἄκουσμα</foreign> generatim. Quos ego sequutus, cùm et has narrationes, quanquam non omnes perinde lætas, Acroamata nuncuparem;` → `quam quod sonāret<note place="foot" n="5">Græcē quidquid audītur.</note> <foreign xml:lang="el">ἄκουσμα</foreign> generātim.</p> <p>Quōs ego secūtus, cum et hās narrātiōnēs, quamquam nōn omnēs perinde lætās, Acroāmata nuncupārem,`
   **Apply:** `bidermann:Arg.1` text: `neminem arbitrabar fore, qui libri Epigraphen porro damnaret.` → `nēminem arbitrābar fore, quī librī epigraphēn porrō damnāret.`
   **Apply:** `bidermann:Arg.1` text: `Vale tu interim amice Lector; et breuem hunc Acroamatum meorum indicem habe.` → `</p> <p>Valē tū interim, amīce lēctor, et brevem hunc Acroāmatum meōrum indicem habē.`

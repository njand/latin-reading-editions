# Maffei: names (decided once, `HUMAN.md` decided 7)

The work's names list (M7, accepted 2026-12-21): one form per person and place, Maffei's most frequent across the
work (so a book's form may change when later books are read), spelled by the series' rules, quantities by
`brief.md` Names (Gaffiot first; then the Greek; then another dictionary that marks the word; otherwise the stem
unmarked and only the endings Latin morphology fixes marked). Misprints (*Guius*, *Occano*, *Crucę*) are not here: they
are corrected with notes in `L1-misprints.md`. *Barptolemæus* (L1.44) is not one: every printing has it, so it
stays as Maffei's form, unmarked (`L1-misprints.md` 12, accepted 2026-12-22), until a later book prints the name
otherwise. Each item has Apply lines and a Decision line.

## Book 1: what was checked (2026-12-21)

- **Every capitalized word of the draft** (after the layout pass), with its printed form and where its marks come
  from: 574 printed/draft pairs, of which 278 groups are names or adjectives from names (the register below; titles,
  *Deus*, *Rex*, months, winds and the like left out).
- **One form per name.** No person or place in book 1 is printed two ways, misprints aside. Names that look alike
  are different people or places, checked in context: *Abrahāmum* (L1.2, the patriarch) and *Abrahemō* (L1.59,
  Quiloa's ruler); *Mārtīnō* (Martin V, L1.13; Martinus Bohemus, L1.18) and *Martiniō* (Fernandus Martinius, the
  interpreter, L1.58); *Canāriās* (the islands) and *Ganariā* (L1.12, L1.13, Maffei's own form, twice, kept);
  *Mosēs* (L1.41, the people "whom they commonly call Moses", not the prophet).
- **The same stem marked the same way in every copy.** A script compared the marks of every name's stem across its
  copies. Two disagree (items 1 and 3); the rest agree.
- **Endings.** The propose tool marks only *-ōrum/-ārum* on a word no source knows; six copies still lack an
  ending Latin morphology fixes (item 2). Every other unknown name in book 1 has an ending with no fixed length
  (nominative *-a*, *-us*, *-um*, *-e*; genitive *-is*; *-ibus*; Greek accusative *Hesperidas*) or is not declined
  (*Terzanabale*, *Capocate*, *Ambasse*, *Tungubutu*), checked in context. One is left open: *Catuales* (L1.71,
  *præstō fuit Catuales, ūnus ex iīs*) is a nominative singular of a declension nothing fixes (*Catualī* L1.74;
  *Caimalēs* is a plural), so its *-es* stays unmarked.

## 1. *Mahomēt-* (Mahometanus, Mahometicus), the whole work

**The problem.** Book 1 has four words on this stem, marked two ways: *Mahomētānī* (L1.47, L1.59: the dictionary
lookup) and *Mahometānā* (L1.65, L1.74: forms lines that left the stem unmarked, "W only marks ē"), with
*Mahometicis* (L1.48) and *Mahometicæ* (L1.61) unmarked (no source knows *Mahometicus*).

**Evidence seen** (`python -m pipeline latin macron`, 2026-12-21): Wiktionary (W) *Mahomētānus*, *Mahomētāna*,
*Mahomētānā*, *Mahomētānī*. Gaffiot has no headword (the tool shows none); Morpheus does not know the word.
*Mahometicis*: "no source knows this form".

**Proposal.** By `brief.md` Names, a dictionary that marks the word decides where Gaffiot is silent, so the stem is
*Mahomēt-* in every word built on it (*-ānus*, *-icus*), as a work stem rule like *Lūsītān-* (`macron-stems.md` 1):
the books after this one will have many more.

**Apply:**
- Append to `works/maffei/data/rules/macrons.tsv`:
  `mahomet	mahomēt	approved	Wiktionary Mahomētānus; Gaffiot and Morpheus silent (names.md 1)`
- Rerun `python -m pipeline propose maffei L1`: *Mahometānā* ×2 → *Mahomētānā*, *Mahometicæ* → *Mahomēticæ*, and
  (with item 2) *Mahometicis* → *Mahomēticīs*; nothing else changes (checked by diffing the draft).

**Decision:** Accepted (Nathan, 2026-12-22: "Accept all three"). Applied: the row appended to `data/rules/macrons.tsv`;
propose rerun: *Mahometānā* ×2 → *Mahomētānā*, *Mahometicæ* → *Mahomēticæ*, *Mahometicis* → *Mahomēticīs* (with item 2).

## 2. Six endings Latin morphology fixes

Forms lines (`data/decisions/maffei.forms.tsv`), each read in its sentence:

| Copy | Draft | Proposed | Why |
|---|---|---|---|
| L1.48#1 | *Mahometicis* | *Mahometicīs* | abl. pl. with *viātōrum turmīs* (stem by item 1) |
| L1.49#1 | *Abassinos* | *Abassinōs* | acc. pl. with *in*: *Paiva in Abassinōs profectus* |
| L1.49#1 | *Abassino* | *Abassinō* | abl. with *cum*: *initā cum Abassinō societāte* |
| L1.49#1 | *Quilois* | *Quiloīs* | abl. pl.: *ipsīsmet Quiloīs vel Melindiīs ducibus* |
| L1.49#1 | *Melindiis* | *Melindiīs* | the same |
| L1.50#1 | *Abassinis* | *Abassinīs* | dat. pl. with *imperābat* |

The other copies of *Abassin-* already have their endings (*Abassinīs* L1.59, L1.61; *Abassinōs* L1.59).

**Apply:** append to `works/maffei/data/decisions/maffei.forms.tsv`:
```
L1.48#1	Mahometicis	Mahometicīs	abl. pl. with turmīs; Latin ending marked (names.md 2; stem by the work rule)
L1.49#1	Abassinos	Abassinōs	acc. pl. with in; Latin ending marked (names.md 2)
L1.49#1	Abassino	Abassinō	abl. with cum; Latin ending marked (names.md 2)
L1.49#1	Quilois	Quiloīs	abl. pl. with ducibus; Latin ending marked (names.md 2)
L1.49#1	Melindiis	Melindiīs	abl. pl. with ducibus; Latin ending marked (names.md 2)
L1.50#1	Abassinis	Abassinīs	dat. pl. with imperabat; Latin ending marked (names.md 2)
```
then rerun propose: these six words change and nothing else.

**Decision:** Accepted (Nathan, 2026-12-22: "Accept all three"). Applied: the six lines appended to
`maffei.forms.tsv`; propose rerun, the six words changed as listed.

## 3. *Prasiæ* (L1.59): Gaffiot's match is another place

**The problem.** L1.59: *Id oppidum īnsulæ Prāsiæ, cum tūtissimō portū* (Mozambique). The draft's *Prāsiæ* comes
from Gaffiot's *Prāsĭæ, ārum*, a town on the coast of Laconia (as W glosses it), not this island. Maffei's island
takes its name from the *Prasum promontorium* of L1.7 and L1.45, which the draft leaves unmarked (*Prasum*, *Prasō*).

**Evidence seen:** Gaffiot *Prāsĭæ, ārum*; W *Prasiae*, "a town … on the eastern coast of Laconia"; *Prasum*,
*Praso*: "no source knows this form"; Gaffiot *prăsŏn* and *prăsĭnus* (the Greek word behind *Prasum*, short ă).

**Proposal.** *Prasiæ*, stem unmarked like *Prasum* (the genitive *-æ* takes no mark); the note on L1.7 or L1.45
(M5) can say what Maffei's *Prasum* is.

**Apply:** append to `works/maffei/data/decisions/maffei.forms.tsv`:
```
L1.59#1	Prasiæ	Prasiæ	gen. of the island named from Prasum (L1.7); Gaffiot's Prāsiæ is the Laconian town, so the stem is unmarked like Prasum (names.md 3)
```
then rerun propose: this word changes and nothing else.

**Decision:** Accepted (Nathan, 2026-12-22: "Accept all three"). Applied: the line appended; propose rerun, *Prāsiæ* →
*Prasiæ*.

After all three: the draft compared word by word with the one before: 10 words changed (the ten above), nothing
else, the same 15,847 words; tests OK; `check maffei L1` ok; every review file L1-01 … L1-21 0 failed.

## Names no source marks: the names rule (2026-12-22)

Forty of book 1's names are marked by the names rule (root `HUMAN.md` decided 18), 137 copies; the names, the step that
decided each and what was read are in `L1-names-quantities.md` (accepted 2026-12-22). *Naires*, *Somatra*, *Chaunaria*,
*Ganaria*, *Maddena*, *Terzanabale* and *Aquitimus* were considered and stay unmarked. *Alphōnsus* and *Hēnrīcus* (`L1-names-quantities-2.md`) and sixteen more (`L1-names-quantities-3.md`) followed the same day. The register below shows the forms from before.

## Register: book 1's names as the draft has them (2026-12-21)

Grouped by their first five letters (so a group can hold two names, as *Abrahāmum*, *Abrahemō*); the section where
each is first met; where its marks come from (dictionary: the lookup's Morpheus/Wiktionary/Gaffiot answer; forms
line: a call in `maffei.forms.tsv`; none: no source, stem unmarked). Items 1–3 above (accepted 2026-12-22) changed four of these groups: the forms shown are from before them.

| Forms (draft, with copies) | First | Marks from |
|---|---|---|
| *Abassinis*, *Abassinīs* ×2, *Abassino*, *Abassinōrum* ×2, *Abassinos*, *Abassinōs*, *Abassinum* | L1.41 | forms line, none |
| *Abdutōs* | L1.66 | forms line |
| *Abrahāmum*, *Abrahemō* | L1.2 | forms line |
| *Adenum* | L1.48 | none |
| *Ægīdius* | L1.12 | dictionary |
| *Ægyptiō*, *Ægyptiōrum*, *Ægyptīque*, *Ægyptō* ×3 | L1.41 | dictionary |
| *Æthiopas* ×10, *Æthiopēs* ×2, *Æthiopiā* ×5, *Æthiopia*, *Æthiopiæ*, *Æthiopiæ*, *Æthiopiam* ×3, *Æthiopibus*, *Æthiopicārum*, *Æthiopicās*, *Æthiopicum*, *Æthiops*, *Æthiopum* ×8 | L1.7 | dictionary, forms line |
| *Āfricā* ×2, *Āfrica*, *Āfricæ* ×7, *Āfricæ*, *Āfricam* ×2, *Āfricī* ×2, *Āfricō* | L1.7 | dictionary, forms line |
| *Āfrōrum* | L1.12 | dictionary |
| *Agesymbam* | L1.45 | none |
| *Agrippæ* | L1.67 | dictionary |
| *Alanquerius* | L1.55 | none |
| *Alencastriā* | L1.9 | forms line |
| *Alexander* ×2, *Alexandrīam* ×2 | L1.43 | dictionary |
| *Alphonsī*, *Alphonsō* ×5, *Alphonsum* ×7, *Alphonsumque*, *Alphonsus* ×8 | L1.14 | forms line |
| *Alvarō* | L1.40 | forms line |
| *Ambasse*, *Ambassem* | L1.26 | none |
| *Amocōrum*, *Amocōs* | L1.68 | forms line |
| *Anchedivam* | L1.75 | none |
| *Annius* | L1.12 | dictionary |
| *Antōnium* | L1.24 | dictionary |
| *Aquitimus* ×2 | L1.28 | none |
| *Arabēs* ×2 | L1.59 | forms line |
| *Arabia*, *Arabiæ*, *Arabicæ*, *Arabicī* ×4, *Arabicō* ×2, *Arabicum* ×4 | L1.17 | dictionary, forms line |
| *Arabum* | L1.65 | forms line |
| *Argonautæ* | L1.4 | dictionary |
| *Arriānō* | L1.69 | forms line |
| *Arsinarium* ×2 | L1.14 | none |
| *Asiæ* | L1.52 | dictionary |
| *Asiātica*, *Asiāticī* | L1.44 | Gaffiot, forms line |
| *Atlanticō*, *Atlanticum*, *Atlantis* ×2 | L1.8 | dictionary, forms line |
| *Augustīnō* | L1.20 | dictionary |
| *Auream* ×2 | L1.46 | dictionary |
| *Autololas* | L1.45 | none |
| *Bacchī* | L1.4 | dictionary |
| *Bætica*, *Bæticæ*, *Bæticīs*, *Bæticōs* | L1.4 | dictionary, forms line, homograph |
| *Baiō* | L1.18 | forms line |
| *Bandam* | L1.46 | none |
| *Barptolemæus* | L1.44 | none |
| *Barrius* | L1.46 | none |
| *Bemoinus* | L1.38 | none |
| *Bengālæ* | L1.46 | dictionary |
| *Beniēnsium* | L1.37 | forms line |
| *Berrium* | L1.55 | none |
| *Bezeguicō* | L1.18 | forms line |
| *Bisacūtus* | L1.40 | forms line |
| *Blasiī* ×2 | L1.57 | forms line |
| *Bohemō* | L1.18 | forms line |
| *Borneum* | L1.46 | none |
| *Brachmānæ* ×2, *Brachmānārum* ×2, *Brachmāne*, *Brachmānibus* | L1.65 | forms line |
| *Britanniā*, *Britanniæ* | L1.9 | dictionary, forms line |
| *Cæsaris* | L1.43 | dictionary |
| *Cafrēs* | L1.45 | forms line |
| *Caimalēs*, *Caimalibus* | L1.65 | forms line, none |
| *Calecutānam*, *Calecutānī*, *Calecutānus*, *Calecutī*, *Calecutō*, *Calecutum* ×4 | L1.46 | forms line, none |
| *Cambojæ* | L1.46 | none |
| *Cananorem* | L1.46 | none |
| *Canāriās* | L1.42 | dictionary |
| *Canī* ×6 | L1.19 | forms line |
| *Canō* | L1.20 | forms line |
| *Canum* ×2 | L1.21 | forms line |
| *Canus* ×5 | L1.19 | forms line |
| *Capocate* | L1.71 | none |
| *Caramansā* | L1.18 | forms line |
| *Carolīque*, *Carolō* | L1.43 | dictionary |
| *Carthāginēnsibus* | L1.42 | dictionary |
| *Castella*, *Castellæ*, *Castellānō* | L1.42 | dictionary, forms line |
| *Catharinæ* | L1.14 | none |
| *Catuales*, *Catualī* | L1.71 | forms line, none |
| *Caucasō* | L1.46 | dictionary |
| *Caucincinæ* | L1.46 | none |
| *Ceilanum* | L1.46 | none |
| *Chaunariæ* | L1.8 | none |
| *Chersonēsō*, *Chersonēsum* ×2 | L1.46 | dictionary |
| *Chrīstī* ×13, *Chrīstiāna* ×5, *Chrīstiānā*, *Chrīstiānæ* ×6, *Chrīstiānæ* ×3, *Chrīstiānam* ×4, *Chrīstiānī* ×7, *Chrīstiānīs* ×5, *Chrīstiānō* ×4, *Chrīstiānōrum* ×3, *Chrīstiānōs* ×5, *Chrīstō* ×2, *Chrīstophorus*, *Chrīstum* ×7 | L1.3 | dictionary, forms line |
| *Ciampæ* | L1.46 | none |
| *Cocinum* ×2 | L1.46 | none |
| *Cœliō* | L1.55 | dictionary |
| *Columbus* ×3 | L1.42 | dictionary |
| *Commāgēnem* | L1.47 | forms line |
| *Comorinī*, *Comorinō* | L1.46 | forms line |
| *Congī* ×7 | L1.20 | dictionary |
| *Congō* ×2 | L1.30 | forms line |
| *Congum* ×5 | L1.20 | none |
| *Conimbricēnsem* | L1.55 | forms line |
| *Consalvō*, *Consalvus* ×2 | L1.12 | forms line, none |
| *Corī* ×3 | L1.46 | forms line |
| *Covillaniī* ×2, *Covillanium* ×3, *Covillanius* ×3 | L1.48 | forms line, none |
| *Crucæ* | L1.29 | none |
| *Crucis* ×8 | L1.14 | forms line |
| *Cuama* | L1.28 | none |
| *Curucēnsis* | L1.52 | forms line |
| *Daratumque* | L1.38 | none |
| *Diaziī*, *Diazius* ×2 | L1.44 | forms line, none |
| *Dionȳsius* | L1.9 | dictionary |
| *Dominicānā*, *Dominicānō* | L1.23 | dictionary, forms line |
| *Eboram* | L1.52 | dictionary |
| *Eduardī*, *Eduardum*, *Eduardus* | L1.9 | dictionary |
| *Elanam* | L1.48 | none |
| *Eleonora*, *Eleonoræ*, *Eleonoram* | L1.22 | none |
| *Emmanuel* ×8, *Emmanuele*, *Emmanuelem* ×3, *Emmanuelī* ×2, *Emmanuelis* ×2 | L1.24 | forms line, none |
| *Ēōōs* | L1.45 | forms line |
| *Ēōum* | L1.17 | forms line |
| *Epiphanīæ* | L1.57 | forms line |
| *Ēsāiās* | L1.5 | dictionary |
| *Etrūriæ* | L1.67 | forms line |
| *Euangelicæ*, *Euangelicī*, *Euangeliī* ×3, *Euangeliō* ×5, *Euangelium* ×2 | L1.3 | Gaffiot, dictionary |
| *Eurōpa* ×2, *Eurōpā*, *Eurōpæ*, *Eurōpæōs*, *Eurōpam* | L1.18 | dictionary, forms line |
| *Fernandī*, *Fernandō* ×4, *Fernandum*, *Fernandus* ×3 | L1.42 | forms line, none |
| *Fullōrum* | L1.41 | forms line |
| *Gabriēle* | L1.55 | forms line |
| *Gādītānum* | L1.45 | dictionary |
| *Galliā*, *Galliæ* | L1.10 | dictionary, forms line |
| *Gambea* | L1.38 | none |
| *Gamma* ×22, *Gammæ* ×5, *Gammæ* ×2, *Gammam* ×11 | L1.55 | dictionary, forms line, none |
| *Ganariā* ×2, *Ganariam* ×2 | L1.11 | forms line, none |
| *Gange*, *Gangēs* | L1.45 | dictionary |
| *Gatem* | L1.64 | none |
| *Gatis* | L1.64 | forms line |
| *Genne* | L1.14 | none |
| *Geōrgiī* ×2 | L1.59 | dictionary |
| *Germāniā* | L1.52 | forms line |
| *Goam* ×2 | L1.46 | none |
| *Græcē*, *Græcī*, *Græciæ*, *Græcīs*, *Græcō* | L1.9 | dictionary, forms line |
| *Guardafu* | L1.45 | none |
| *Guinea* ×2, *Guineam* | L1.14 | dictionary, forms line |
| *Guius* | L1.4 | none |
| *Gymnosophistās* | L1.66 | dictionary |
| *Hebræī*, *Hebræīs* | L1.48 | dictionary |
| *Henricī*, *Henricum* ×3, *Henricus* ×4 | L1.9 | forms line |
| *Herculēsve* | L1.4 | dictionary |
| *Hesperidas*, *Hesperidum*, *Hesperiōrum*, *Hesperiōs* ×3 | L1.8 | dictionary, none |
| *Hierosolymīs* | L1.48 | dictionary |
| *Hispalim*, *Hispāniam*, *Hispānicæ* | L1.42 | dictionary |
| *Jācōbī*, *Jācōbum* | L1.19 | dictionary |
| *Jalophī* ×2, *Jalophōs*, *Jalophum* | L1.38 | forms line, none |
| *Japoniōs* | L1.46 | forms line |
| *Javās* | L1.46 | forms line |
| *Icthyophagōs* | L1.45 | forms line |
| *Jēsum* | L1.35 | forms line |
| *Indī* | L1.72 | dictionary |
| *India* ×2, *Indiā* ×2, *Indiæ* ×8, *Indiam* ×8 | L1.13 | dictionary, forms line |
| *Indica* ×2, *Indicæ* ×3, *Indicārum*, *Indicās* ×3, *Indicī* ×2, *Indicīs* ×2, *Indicō*, *Indicum* | L1.6 | dictionary, forms line |
| *Indīs* | L1.61 | dictionary |
| *Indō* ×2 | L1.45 | dictionary |
| *Indōrum* ×2 | L1.47 | dictionary |
| *Indōs* ×2 | L1.49 | dictionary |
| *Innocentius* | L1.27 | dictionary |
| *Jōanne* ×5, *Jōannem* ×8, *Jōannēs* ×20, *Jōannī*, *Jōannis* ×11 | L1.9 | dictionary, forms line |
| *Joguēs* | L1.66 | forms line |
| *Joguibus* | L1.66 | none |
| *Jōsēphō* | L1.18 | dictionary |
| *Isundōs* | L1.29 | forms line |
| *Jūdæīve* | L1.47 | dictionary |
| *Jūdaicā* | L1.65 | forms line |
| *Jūliās* | L1.56 | forms line |
| *Jūliō* | L1.64 | dictionary |
| *Latīnīs* | L1.19 | dictionary |
| *Lauranus* | L1.52 | none |
| *Laurentiī* | L1.45 | dictionary |
| *Leænā*, *Leænam* | L1.12 | dictionary, forms line |
| *Lequiōs* | L1.46 | forms line |
| *Libyæ* ×4 | L1.10 | dictionary |
| *Ligur* | L1.42 | dictionary |
| *Lūnæ* | L1.7 | dictionary |
| *Lūsītānā*, *Lūsītānæ*, *Lūsītānam*, *Lūsītānī* ×10, *Lūsītānia* ×2, *Lūsītāniā* ×5, *Lūsītāniæ* ×12, *Lūsītāniæ* ×4, *Lūsītāniam* ×11, *Lūsītānica* ×2, *Lūsītānicā*, *Lūsītānicæ* ×3, *Lūsītānicæ* ×2, *Lūsītānicī* ×2, *Lūsītānicīs* ×2, *Lūsītānicum*, *Lūsītānīs* ×14, *Lūsītānō* ×5, *Lūsītānōrum* ×5, *Lūsītānōs* ×2, *Lūsītānum* ×4, *Lūsītānus* ×3 | L1.4 | dictionary, forms line |
| *Madagascarem* | L1.45 | none |
| *Maddena* | L1.48 | none |
| *Magadaxō* | L1.75 | forms line |
| *Mahometānā* ×2, *Mahomētānī* ×2, *Mahometicæ*, *Mahometicis* | L1.47 | dictionary, forms line, none |
| *Malabaricam*, *Malabaricī* ×2, *Malabaricum* ×2, *Malabaris* ×2 | L1.46 | dictionary, none |
| *Malaca* | L1.46 | forms line |
| *Mandingæ* | L1.41 | none |
| *Mariæ* | L1.56 | forms line |
| *Mārtem* | L1.68 | dictionary |
| *Martiniō*, *Mārtīnō* ×2 | L1.13 | dictionary, forms line |
| *Maurīs*, *Maurītānam*, *Maurītāniā*, *Maurītānia*, *Maurītāniæ* ×2 | L1.9 | dictionary, forms line |
| *Maurōrum* | L1.9 | dictionary |
| *Maximō* | L1.13 | dictionary |
| *Melinde*, *Melindem* ×3, *Melindiis*, *Melindis* | L1.49 | none |
| *Memphī*, *Memphim* ×3, *Memphīticum* | L1.47 | dictionary, forms line |
| *Molucās* | L1.46 | forms line |
| *Mombazam* ×2 | L1.62 | none |
| *Monteregiī* | L1.18 | forms line |
| *Monzaidem* | L1.74 | none |
| *Mosambicō* ×2, *Mosambicum* ×7 | L1.45 | forms line, none |
| *Mosēs* | L1.41 | forms line |
| *Mundequetī* | L1.28 | forms line |
| *Nahu* | L1.50 | none |
| *Nairem*, *Nairēs* ×3 | L1.65 | forms line, none |
| *Nairum* | L1.68 | none |
| *Nīcolāō* | L1.55 | dictionary |
| *Nīlī* | L1.19 | dictionary |
| *Nīlus* | L1.28 | dictionary |
| *Nonniō* | L1.55 | forms line |
| *Numidīs* | L1.39 | dictionary |
| *Obiōs* | L1.45 | forms line |
| *Occanō* | L1.8 | dictionary |
| *Ōceanī* ×3, *Ōceanō* ×2, *Ōceanum* ×10 | L1.6 | dictionary |
| *Olisīpōne* ×2, *Olisīpōnem* ×4 | L1.6 | dictionary |
| *Ophir* | L1.46 | none |
| *Pagelungōs* | L1.45 | forms line |
| *Paiva*, *Paivæ*, *Paivam* ×3 | L1.48 | none |
| *Pananem* ×2 | L1.71 | none |
| *Pansī* ×3 | L1.34 | forms line |
| *Pansum* ×3, *Pansus* ×4 | L1.28 | none |
| *Parabrammam* | L1.67 | none |
| *Paulī* | L1.55 | dictionary |
| *Paulō* ×2 | L1.71 | dictionary |
| *Paulus* | L1.55 | dictionary |
| *Pegusia* | L1.46 | none |
| *Persārumque* | L1.65 | dictionary |
| *Persicō*, *Persicum* | L1.45 | dictionary |
| *Petrō* | L1.55 | dictionary |
| *Petrum*, *Petrus* ×2 | L1.40 | dictionary |
| *Philippā* | L1.9 | forms line |
| *Phœnīcibus* | L1.42 | dictionary |
| *Prāsiæ* | L1.59 | Gaffiot |
| *Prasō* ×2 | L1.7 | forms line |
| *Prasum* ×2 | L1.45 | none |
| *Pretejannes* | L1.41 | none |
| *Procopius* | L1.9 | dictionary |
| *Ptolemæus* | L1.7 | dictionary |
| *Quiloæ* ×2, *Quiloam* ×5, *Quilois* | L1.49 | none |
| *Raphaēlī*, *Raphaēlis* | L1.55 | forms line |
| *Raptæ* | L1.49 | dictionary |
| *Raptī* | L1.49 | dictionary |
| *Rhotericō*, *Rhotericus* | L1.18 | forms line, none |
| *Rōmā* | L1.27 | forms line |
| *Rōmæ* | L1.67 | dictionary |
| *Rōmam* | L1.2 | dictionary |
| *Rōmānæ*, *Rōmānī* ×2, *Rōmānō* ×2 | L1.3 | dictionary |
| *Samanō* | L1.18 | forms line |
| *Saracēnī*, *Saracēnīs*, *Saracēnōrum* ×2 | L1.59 | dictionary |
| *Sengi* | L1.49 | none |
| *Septam* | L1.9 | forms line |
| *Septon* | L1.9 | none |
| *Sersadeneghil* | L1.50 | none |
| *Siculī* | L1.46 | dictionary |
| *Sīnārum* | L1.46 | dictionary |
| *Sofalæ*, *Sofalam* ×3 | L1.49 | none |
| *Somatrā*, *Somatram* | L1.46 | forms line, none |
| *Sosa* ×4 | L1.23 | none |
| *Stachirim* | L1.38 | none |
| *Stephanum* | L1.55 | dictionary |
| *Suezium* | L1.47 | none |
| *Sultanō* | L1.47 | dictionary |
| *Syriæ*, *Syriam*, *Syriāque* | L1.47 | forms line |
| *Syrtibus* ×2 | L1.8 | dictionary |
| *Tagumque* | L1.52 | dictionary |
| *Tāprobanam* ×2 | L1.46 | dictionary |
| *Terzanabale* | L1.10 | none |
| *Tharsis* | L1.46 | none |
| *Tingitānīs* | L1.10 | forms line |
| *Torum* | L1.48 | dictionary |
| *Transtaganō* | L1.56 | forms line |
| *Tristanus* | L1.12 | none |
| *Tūnētānum* | L1.74 | forms line |
| *Tungubutu* | L1.41 | none |
| *Turcā* | L1.50 | forms line |
| *Turcīs* | L1.59 | forms line |
| *Turdētānā* | L1.11 | forms line |
| *V* ×2 | L1.13 | numeral |
| *Vasæus*, *Vasæus* | L1.12 | dictionary |
| *Vascō* ×2 | L1.59 | dictionary |
| *Vascus* | L1.55 | dictionary |
| *Verberātī* | L1.61 | dictionary |
| *VI* | L1.43 | numeral |
| *VIII* | L1.27 | numeral |
| *Vīllam* | L1.10 | dictionary |
| *Virginis* ×2 | L1.12 | dictionary |
| *Viride* | L1.14 | dictionary |
| *Zacutā*, *Zacutæ*, *Zacutam* | L1.22 | forms line, none |
| *Zaires* ×2 | L1.19 | none |
| *Zamorinō*, *Zamorinum* ×2, *Zamorinus* ×4 | L1.65 | forms line, none |
| *Zanaga*, *Zanagæ* ×2, *Zanagam* | L1.14 | none |
| *Zanguebaris* | L1.57 | none |
| *Zanzibarem* | L1.75 | none |

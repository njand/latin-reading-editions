# Book 8: words and layout (102 sections)

Both parts are done for the whole book. `propose --force` and `check maffei L8` pass with 0 homographs; 102 layout rows, no paragraph over 250 words.
The macronized draft was read through once after the layout. No page image was read (wording is the approved printed text).

## 1. Questions, with recommendations

**For the settled books (nothing changed there)**
- `L2.xml` and `L3.xml` headings read *Līber Secundus*, *Līber Tertius* ('free'); book 1 has *Liber*. Recommend *Liber* in both.
- L2.20 (twice) and L2.50 have *miserat*; from *mittō, mīsī* it is *mīserat* (as 8.91 here). Recommend correcting all three.

**Shared code: two small patches in this copy's `pipeline/`, needed to reproduce the draft (unit tests pass; `check` passes on L1-L3, but propose was not rerun on them)**
- `propose.py`, `apply_stems`: a macrons.tsv stem ending in -a (goa, sosa, malaca) wiped the ablative's -ā (*Gōā* → *Gōa*). It now keeps it (8.40, 8.41, 8.43). Without the patch these three come out nominative.
- `macrons.py`, `ligatures`: *coenob-* stayed *coenobiumve*; now *cœnobiumve* (8.40, Gaffiot cœnobium).
- `L8/write.py`: the *Arabic-* line dropped a decided ending (*Arabicā* 8.36); fixed here. The other books' copies have the same line.

**Heading**: the page has LIB. OCTAVVS. The draft reads *Liber. Octāvus.*: the word is written out by a forms row (L8.0#1), but propose takes no layout row for a heading, so the stop after *Liber* must be removed by hand.

**Printer's slip corrected**
- 8.84 *Caletutano* → *Cālecūtānō*.

**Respellings no rule covers (all to Gaffiot)**
- 8.10 undevigesimi → ūndēvīcēsimī; 8.11 fræno → frēnō; 8.14, 8.45 diuersoria → dēversōria; 8.41, 8.60 vtranque → utramque;
  8.49 mœrentibus → mærentibus; 8.56 hyberna → hīberna; 8.69 naphta → naphthā; 8.70 nonnunquam → nōnnumquam; 8.99 excindere → exscindere.
- Left as they are: 8.11 *succum* beside 8.69 *sūcō* (Gaffiot has both headwords; one spelling would be better: *sūcum*); 8.10 *Pyrēneum*.
- Forms no dictionary has, marked by their parts: 8.14 conlībrātæ, 8.63 perēgregiē, 8.65 adfabrēfactās and prōrēge, 8.72 quōquōversum.

**Two readings possible**
- 8.45 *oneraria Lusitana … retenta, et onera … suffecit*: nominative, the ship 'supplied' cargo and planks; the ablative absolute would leave *suffecit* without a subject.
- 8.48 *duce et triginta viris amissis*: 'their leader and thirty men'.
- 8.72 *cum exorta repente flamma … prodidit*: *flamma* nominative.
- 8.78 *regina … elapsa*: nominative (ablative absolute possible).
- 8.2 *navibus … præficitur*: dative.
- 8.90 *ipsa, qua laborare semper solent, paucitas*: *ipsa* nominative, *quā* ablative.
- 8.72 *boli magnitudine*: *bolus* taken as the charge of powder; the sense is not in Gaffiot as far as looked.

**Layout calls**: each is in its row's note as `edge`. Those worth a look: 8.9 *Bonæ Spei* raised as a place name; sol and luna lowered (8.8, 8.34, 8.69, 8.86);
*Archiepiscopus*, *Pastor*, *Vicarius* keep capitals; 8.24 *mitteret!* kept; speech in “…” only at 8.26, 8.33, 8.79; reported messages (8.23, 8.27, 8.68, 8.95, 8.97) unmarked.

## 2. New names left unmarked (endings and the suffixes -ānus, -ēnsis, -ēnus marked)

People: Magalianes (Magellan; the dictionaries' false *Māgāliane* removed), Mathanus (king of Mactan), Barrius (João de Barros), Brittus (António and Jorge de Brito; Lopo de Brito), Silveria (Silveira),
Lemius (António de Lemos), Sequeria (Diogo Lopes de Sequeira), Jazius (Malik Ayaz of Diu), Saca (his son), Mamudius (Mahmud of Cambay; also the boy king of Hormuz), Beianus (Beja), Correa, Castrius,
Mocrinus (Muqrin of Bahrain), Hametes, Xarafus (Sharaf), Sadradinus, Bardadinus, Bucatus, Botus, Abulæus, Nizamalucus, Andradius, Menesius, Vega, Meria, Garzia Cotinius, Boleifes, Boahates, Almansor, Laudinus, Arœzius,
Aialus, Tabarias (Ternate and Tidore), Friæ, Mellus, Azevedius, Alodinus (king of Bintan), Raia Nara, Jusartes, Fonseca, Cernicius, Gometius Sequeria, Zagazabus, Alvarus, Arius (Aires Correia; a dictionary's *Arīus* removed), Henricius.
Places: Subum (Cebu), Guetaria, Hesperidæ, Columbum, Cambaia, Madaba, Icharam, Catifa, Madrafaba, Ciaulum, Dabulum, Curiatum (Curiate; a dictionary's *Cūriātus* removed), Soar, Mascatum, Queixome, Pemba, Querimba, Bacianum,
Tidor, Ternates, Paleacate, Mariacum, Maquienum, Pananes, Couletum, Celebes, Lingua, Dofar, Mazua, Dalaca, Arquicum, Canton. Peoples and words: Cingalæ, Balochii, Xebandara, terrada, pardaus.
The identifications are from general knowledge, not checked against a source.
Suffixes marked on a judgment: Columbānus, Cambaiānus, Ciaulānus, Mecānus, Gōānus, Narsingānus, Linguānus, Daiānus, Arvānus (-ānus); Pacēnus, Acenōrum; Pedirēnsis, Ternatēnsis, Molūcēnsis, Diēnsis.
Marked through the lexicon or by analogy, to confirm: Friās, Līma, Cānus (Elcano), Mīranda, Petrēius; Zenzibāris (as Zanzibār).

## 3. Paragraph splits
8.10, 8.20, 8.27, 8.32, 8.33, 8.43, 8.50, 8.58, 8.61, 8.72, 8.78, 8.80, 8.85, 8.101, 8.102 (one break each; the reason is in each row's note, 8.10's at the voyage's consequences).

## 4. Not finished
- The heading's stop (above). No notes were drafted, and names were not researched.
- The one-form dictionary words were only read through, not looked up one by one.

# L9: words and layout, report (2026-12-23)

Part 1 done for all 59 sections (1,935 rows in `maffei.forms.tsv`, 0 homographs left); part 2 done for all 59 (59 rows in `maffei.layout.tsv`).
`propose --force` and `check maffei L9` pass. I read the whole draft through once after the layout. No page image was looked at (none in this folder);
misprints rest on `L9-transcription.md`, which has the other three printings' readings.
`pipeline/macrons.py` and `propose.py` were copied in from the project at the end: its newer versions fix *Malācā* and *cœnobium*, which this book needs.
To merge: the L9 rows of the two decision files. The sources are `L9/c1–c5.txt`, `unk.txt`, `extra.py`, `write.py` (heading row added there) and `lay1–lay5.txt`.

## 1. Questions, with my recommendation

**Printer's slips corrected** (the printed text keeps them)
- L9.8 *auimorum* → *animōrum*; L9.13 *proprius* → *propius*; L9.32 *eum à cæteris littoribus, tum* → *cum* (cum … tum); L9.39 *vtruisque* → *utrīusque*;
  L9.51 *mllium* → *mīllium*; L9.58 *iusidiis* → *īnsidiīs*. The review file has the other printings' readings for each (Venice not found for *vtriusque*). Accept.
- L9.38 *rempub.* written out *rempūblicam*. The printed text should perhaps have it written out too (`brief.md`).

**Respellings no rule covers**
- *quemcunque* 7 → *quemcumque*; *arctissimo* 30 → *artissimō*; *arcto* 57 → *artō*; *hyberna* 59 → *hīberna*; *mœrentibus* 32 → *mærentibus*: each has an approved sister (*quicunque, arctum, hyeme, mœror*).
- *excindere* 10 → *exscindere* (Gaffiot exscindō; Gaffiot was not asked for *excindō*).
- *sepserant* 21 → *sæpserant* (as *septa* → *sæpta*); *inducias, induciæ* 33, 36 → *indūtiās, indūtiæ*. Gaffiot has an entry *indūcĭæ* too, which I take to be a cross-reference; not seen in full.
- *fautōribus, fautōrēs* 26, 37: Gaffiot prints *faūtor*; *au* is a diphthong, so unmarked as *nauarchus*.
- *dynasta* 20, 21, 46, 58 kept as printed; Gaffiot has only *dynastēs*. *assolet* 2 kept unassimilated as printed.

**Two readings possible**
- L9.4 *In ea cōnspecta*: acc. pl. (the boats). L9.9 *vindicāre … præturam;* read as a historical infinitive; it could hang on *cōnstituit*.
- L9.20 *pulsus quondam ab Alodinō dynasta*: nominative, the prince Alodinus had driven out; *dynastā* (Alodinus) is possible.
- L9.24 *grātulātiō facta* is nominative as printed, though *cum … facta* would like *esset*.
- L9.50 *hūmānīs laudibus adficta*: kept (all four printings); *affecta* is what one expects.
- L9.58 *Lūsītānī fistulātōrēs … effūsō … equī*: no verb for *fistulātōrēs*; kept as printed.
- L9.31, 32 *Bactiānō* and *Baciānō* are probably one place (Bacan); both kept.
- L9.52, 53 *Torum, Torō*: taken as the king of Hormuz's name, unmarked.
- *Diēns-* has Gaffiot's short i, though the draft marks *Dīum* 29, 50. One of the two should probably change.

**Name endings**: I marked the nominatives *Mascareniās, Garziās, Mexiās* (as *Cotiās* in books 1–3) and their ablatives in *-ā*. If the other books leave them unmarked, change `unk.txt`.

**Code and settled text (outside this book)**
- L9.28 *adjūdicātā* is set in the forms file but the draft still prints *adiūdicātā*: `macrons.jv` has no `iud` in its list after a prefix. Adding `ud` there should do it; not tested.
- The headings of books 2 and 3 are settled as *Līber Secundus, Līber Tertius*. "Book" is *Liber* (book 1 has it right). Correct both.
- L9's heading is printed *LIB. NONVS.* The draft now reads *Liber. Nōnus.*, with the abbreviation's stop left over. Write out *LIBER* in the printed text, or drop the stop by hand.

**Layout calls** (the notes column has them all)
- Printer's stops inside a sentence removed: 3 *latēre. parātōs*, 13 *fragōrem. et*, 52 *profectus. magna*, 56 *mora. novus*.
- 8 is one long reported speech, without quotation marks and with one question mark where the print has two.
- 48: a comma added before *Mahomētānī extemplō*, not in the print.

## 2. New proper names left without marks (identifications from general knowledge, unverified)

People: Mascarenias (Pero Mascarenhas), Mexia (Afonso Mexia), Menesius (Henrique, Simão and Jorge de Meneses, three men), Sampajus (Lopo Vaz de Sampaio), Deza (Vasco and João Deça),
Capralius (Jorge Cabral), Albuquercius, Silveria (António and Heitor da Silveira), Garzias (Garcia Henriques), Correa, Mesquita (Diogo de Mesquita), Botellius, Castrius, Pereria, Barrius Paiva,
Fernandus Lupius (Fernão Lopes de Castanheda, the historian), Nonnius and Simon Acunia (Nuno and Simão da Cunha), Mellus, Turrianus, Carquicianus, Magalianes (Magellan), Alvarus.
Rulers and officers: Alodinus (Sultan Alauddin of Bintan), Mamudius (his father), Laqueximena (laksamana), Sanaia, Cacil Arœzius (Ternate), Almansor (Tidore), Cutiales, Chinacutiales, Arel (Porca),
Rafus, Bardadinus, Tanadar (an office).
Places: Bacanor, Dabul, Bintanum, Pulopuar, Panen- (Pahang), Borneum, Somatra, Ugentana, Sunda, Java, Ternate, Tidore, Banda, Maquienum, Tolocum, Bactian-/Bacian-, Termapatanum, Catua, Ciaulum, Bombainum,
Mainus, Nagotane, Tanaha, Bazainum, Melinde, Ciales. Common nouns: *catur, calaluzis, balancum, caracora*.
Only endings and suffixes (-ānus, -ēnsis, cases) are marked on these.

## 3. Paragraph splits

One ¶ each in 22 sections: 9, 10, 12, 15, 26, 29, 32, 36, 37, 38, 39, 41, 42, 45, 46, 48, 50, 51, 52, 56, 57, 59 (reasons in the notes column). The longest paragraph is about 210 words (8).

## 4. Not finished

- No notes drafted, and no second proofread by another reader.
- Words with a single dictionary reading were checked only by my one read-through. It found three misread there (*prætentātīs* 12, *condōnātīs* 38, *lanciāræ* 12, 13, 15, 16), so a few more may remain.

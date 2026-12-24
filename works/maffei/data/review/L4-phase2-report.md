# L4: report

State: `propose maffei L4 --force` and `check maffei L4` pass, 0 homographs; 63 of 63 sections have a layout row (words compared by propose).
Not looked at: page images (every "slip" below is judged from the printed text in `text/orig/` and the sense). Identities in part 2 are from memory, unverified.

## 0. A change to shared code (must be carried over, or two forms are lost)
`pipeline/propose.py`, `apply_stems`: a stem row that includes the name's -a (*goa → gōa*, *sosa → sōsa*, *malaca → malāca*) overwrote a decided ablative -ā.
Two lines keep it. With them L4 has *dē Gōā repetendā* (59), *āmissā iterum Gōā* (62), *ā Pelagiō Sōsā* (10); without them it prints *Gōa, Sōsa*.
Tests pass; `check` on L1–L3 passes; L1–L3 were not re-proposed. *Sōsa* occurs 4 times in L1–L3: check whether any is an ablative that lost its mark.
Also `L4/write.py`: the Arabic- line now keeps the decided ending (*Arabicā linguā*, 37). L5 and L6 have the same line with `w.new` and may lose an ablative -ā.

## 1. Questions
Respellings not covered by a rule (recommend accepting all):
- *Pænos → Pœnōs* (27), *trophæi → tropæī* (28), *naphta → naphtha* (36; Gaffiot gave no entry, the other dictionaries do), *extirpare → exstirpāre* (61), *quocunque → quōcumque* (38), *cœlo → cælō* (36, 38), *heri → erī*, "of his master" (13; Gaffiot has *erus* and *hĕrus*).
- *arcto, arctis → artō, artīs* (9, 44, 53), after the approved *arctior → artior*. A stem rule would do for the later books.
- *benemerendi → bene merendī* (46), as *bene meritōs* in L3.
- *VII. Kal. Decembris → VII kalendās Decembrīs* (60), as L3.7.

Printer's slips corrected:
- *finitomox → fīnītō mox* (26); *exaltero euripiostio → ex alterō eurīpī ōstiō* (25); *hastisqeu → hastīsque* (21); *Lusitanornm → Lūsītānōrum* (27); *stamno → stannō* (36).
- *in frustra dissectos → in frusta dissectōs* (55): horses "cut in pieces". A change of word; worth a look at the page and Cologne.
- Stops inside a sentence: *flagitii. turpitudinem* (50), *conferunt. quod* (34); commas for full stops: *malui, Nunc* (18), *continuit, In* (48), *potuerim,* at the end of 17.

Two readings:
- 1 *suæ uterque gentis ac sectæ populos Regesque*: genitive with *populōs Rēgēsque*, so the printer's comma after *Arabs* goes.
- 42 *resīdere* (sit down, against *cōnsurgere*) rather than *residēre*.
- 47 *ex utrāque parte aditūs*: genitive. 52 *prōspectūs … beneficiō*: genitive. 55 *commeātūs … inopiā*: genitive.
- 61 *ex ipsāmet … fōrmulā*: ablative.
- 13 *Catum*: taken as a byname (Gato).
- 5, 19 *Decanī rēgnī*: the Deccan, left unmarked (the dictionaries gave *decānus*, dean). 37 *Sionis*: Siam, unmarked.
- *Cambaia* and *Sabaiō* keep i, while *Sabajus, Sabajum* have j: that is the i/j rule in the code. Recommend one treatment, later.
- *Gōanī, Gōanæ* follow the settled *Gōanōs* of L3 (*Gōānus* would be the suffix rule).

Layout calls:
- Almeida's speech runs over 17–19: “ opens each section and ” closes only at the end of 19. No precedent in books 1–3.
- *imperator, prætor, prætoria* (the flagship) lowered; *Oriens, Occidens, Septentrio, Meridies* keep the page's capital.
- Reported speech unmarked (15, 38, 40, 43, 47); direct speech only in 10, 17–19 and 42.
- *zalam* (14) and *Duas arbores* (53) stand without marks. The other edge calls are in the rows' notes.

## 2. New names without marks on the stem (identities unverified)
- Persons: Laurentius Almeida (viceroy's son); Campson (Mamluk sultan); Mamudius (king of Cambay; another in Malacca, 37); Maimames (Calicut's envoy); Hocenus (Mir Hussein, Egyptian admiral); Jazius Melicus (Malik Ayaz of Diu); Madrafaxaus; Nizamalucus; Andreas Amaralius; Laurentius Frerius Catus; Nonnius Vasæus Pereria; Fernandus Cotinius (the marshal Coutinho); Emmanuel Passanius; Antonius Laurerius; Didacus Lupius Sequeria; Hieronymus Texeria; Bendara (Malacca's office, not a name); Utimutis Raia and Patiacus; Timoja; Antonius Noronia; Camalcan; Zufolarinus; Miracenus; Joannes Machiadus; Naubeadora; Joannes Marianus; Atar.
- Places: Cambaia, Mandoa, Sanga, Dulcinda, Decania/Decana, Cairum, Dium, Gogala, Rumepolis, Ciaulum, Nabandes, Dabulum, Nabantia/Tomarium, Baticala, Surratum, Somatra, Balalvanum, Pedir-, Acen-, Sionis/Sabanni, Onor, Narsinga, Panginum, Bardesium, Ticuarin-, Taracolum, Palmul- (Palmela), Compostell-, Callaica terra, Congum. Also *Rumes, Guzarates, Mammaluci, zalam, agallochum, camphora*.
- *Camalcan*: recommend *Camalcān*, by the settled *Idalcān*. Endings and the suffixes -ānus, -ēnsis are marked.

## 3. Paragraph splits (26 sections; word counts and reasons in the notes)
3, 5, 9, 10 (three, round the speech), 14, 15, 21, 28, 29, 31, 35, 36, 38 (three, round the reported charge), 42, 44, 45, 46, 47, 49, 52, 54, 55, 56, 59, 60, 61.
Left whole though over 200 words: 1 (212) and 17 (203).

## 4. Not finished, or unchecked
- No page image or Cologne copy was read. No notes on the text, no names research, no places list.
- The whole macronized text was reread once in context after the decisions; that reread was mine, not an independent proofread.
- Words the dictionaries give in one form only were read in context but not looked up one by one.

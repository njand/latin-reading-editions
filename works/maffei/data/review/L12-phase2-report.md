# Book 12 (L12): words and layout

State: 101 sections, words and layout done; `propose --force` runs, 0 homographs, `check maffei L12` ok. The draft was read through once after layout.
Rows: `L12/forms-rows.tsv`, `L12/layout-rows.tsv` (also in the two decision files of this folder). No page image was opened; readings of the page come from `L12-transcription.md` and the read lines' doubts.

## 1. Questions for the editor

**12.35 *Si quidem Iafanapatani … tyrannus … exercuit*:** "since, for indeed": it gives the reason for the martyrs just named and has no main clause to condition. *Sīquidem*, one word (the approved phrase rule does it).

**Printer's slips corrected** (recommend all; the printed text keeps them): *mansuetitudinem* → *mānsuētūdinem* (13); *neligentia* → *neglegentiā* (26); *habebatur* → *habeātur* (34, corrected by hand in both copies); *patrocino* → *patrōciniō* (38); *narrrasti* → *nārrāstī* (40); *fluuitiali* → *fluviātilī* (62); *seditisos* → *sēditiōsōs* (82, corrected by hand).
Stops: *omnes. publico* (4) and *genere. Michaelis* (89) removed; *opificum.* (66) softened to a semicolon; *dederat, Is* (46) made a full stop; one supplied after *superimposita* (65).

**Respellings no rule covers.** Set by forms rows for their places; proposed as rows for `rules/orthography.tsv`:

| Printed | Reading text | Where | Why |
|---|---|---|---|
| *cœlum, cœli, cœlique* | *cælum, cælī, cælīque* | 3, 6, 23, 33, 34, 38, 42, 60 | as *cœlo* → *cælo*; Gaffiot |
| *cœlibem* | *cælibem* | 72 | Gaffiot *cælebs* |
| *existere* | *exsistere* | 7 | as *existeret*, *existunt* |
| *extinxit* | *exstīnxit* | 84 | Gaffiot *exstinguō* |
| *illuditur* | *inlūditur* | 79 | *in-* kept before *l* (*illæsus*, 28 and 68, is left as printed: decide with it) |
| *isthæc* | *istæc* | 92 | Gaffiot |
| *villicos* | *vīlicōs* | 97 | Gaffiot *vīlicus* |
| *lęuoris* | *lēvōris* | 66 | Gaffiot *lēvor*, "smoothness" |
| *numorum* | *nummōrum* | 71 | Gaffiot has *nūmus* and *nummus*; *nummulīs* in 50 |

Words divided: *pauloante* → *paulō ante* (25), *supradiximus* → *suprā dīximus* (65), *præseferunt* → *præ sē ferunt* (74), *ex antecondicto* → *ex ante condictō* (82; no source has *antecondictum*).

**Two things forms rows cannot do:**
- 12.30 *periochas* still comes out *perjochās*, which is wrong: Gaffiot *periocha*. The code turns *i* between vowels into *j*. It needs a row in `macrons.tsv` (`perioch perioch`, not tried) or a small fix.
- 12.94 *auunculi ne an parentis?* should be *avunculīne an parentis* by `brief.md` (-ne joined). It needs a phrase row `auunculi ne → auunculine`. The draft has *avunculī (ne an parentis?)*, in brackets with the printed question mark; if joined, the bracket has to go or move.

**Two readings** (the draft has the first; recommend keeping):

| Section | Draft | The other |
|---|---|---|
| 2 | *attribūta … nova … ædicula*, nominative | ablative with *appellātiōne antīquātā* |
| 32, 44 | *intervenit*, *supervenit*, present, beside *expōnit*, *interrogat* | perfects *intervēnit*, *supervēnit* (perfect in 11.78) |
| 57 | *aperta … cognita … terra Japonia*, nominative, explaining *ūna rēs* | ablative absolute |
| 58 | *urbe rēgnī cognōminis*, "a city of the kingdom of the same name" | *cognōminis* nominative, with the island |
| 65 | *orȳzā exprimunt vīnum*, "from rice" | — |
| 79 | *sī qua … alia … nūmina*, neuter plural | — |
| 92 | *nītēris*, future, beside *agēs*, *dabimus* | *nīteris*, present |

Left as printed: *dissiliit* (84; Gaffiot has only *dissiluī*), *retulit*, *Maiās* (28) beside *Majō* (60: the code's forms, which disagree), *Fāstus* read as *fastū* with short *a* (83).
*Arctum* (59) is the north and must not follow the rule *arctum* → *artum*. *Michaēl*, *Aerius*, *Sionis* follow 5b and 5d.

**Layout calls:**
- King John's letter (88–96): set apart; “ opens each section, ” only at the end of 96 (group 6, item 1). Date in its own paragraph; *S.* written out *salūtem*.
- Direct speech in 20, 39, 40, 42, 44. *Sānctōs esse, inquit, eōs …* (41) is reported speech in its grammar, so unmarked.
- Lowered: *prætor, præfectus, quæstor, vicārius, imperātor* (of Japan, 84), *pontifex* of the bishop (29), *collēgium, sēminārium, acadēmīās*. Raised: *Societās Jēsū* (10), *Sānctā Fidē* (2), *Alpibus* (16), *Lycæum* (30), *Novæ Hispāniæ* (59), *Latīnās* (74), *Sānctæ Crucis* (95), *Episcopus* (29).
- Foreign common nouns lowered, and most quoted once as words named: *patangatinī, canacapolī, becōs, fanonēs, tonōs, bonziī, fotoquēs, camis, cubīs, nanguinatam, quimonem*. *Chia, Vo, Dairi* keep their capitals: they are tagged as foreign and the layout row cannot lower them (*Chia* so in book 6).
- Sentences whose grammar does not close, left alone: 8, 49, 69. The other close calls are marked `edge:` in the rows.

## 2. New names, stems unmarked

Identifications are from the text or from general knowledge, all unverified.
- **People:** *Xaverius* (Francis Xavier; *Aspilcota*), *Lojola*, *Simōn Rhoterigius* (Rodrigues), *Paulus Camers* (of Camerino), *Franciscus Mansilia*, *Borbānus* (Diogo de Borba), *Fernandus Rhoterigius*, *Castaneriānus* (count of Castanheira), *Crucejus* (João da Cruz), *Paiva*, *Castrius* (João de Castro; also Franciscus and Garzias), *Faria*, *Lancilotus*, *Beira*, *Crīminālis*, *Mota, Zeimotus, Pexotus*, *Meales*, *Azedecan* (short last *a*, though *Idalcān* is marked: one or the other?), *Tolanus*, *Nubunanga* (Nobunaga), *Faxiba* (Hideyoshi), *Amida, Xaca*.
- **Peoples and places, India and Ceylon:** *Paravæ, Comorinum, Remanacor, Manar, Manarēnsēs* (the dictionary's *mānāre* set aside), *Macoæ, Travancor, Jafanapatanum, Ticuarinum, Divare, Cioranum, Noroa, Calapor, Baticala, Tremelānum, Bilganum, Visapor, Bardesiī*.
- **The East:** *Supanī, Sianum, Macazar, Amboinum, Mauricæ* (Moro), *Dodra, Liampum, Amacanum* (Macao).
- **Japan:** *Meacum, Ximum, Xicocum, Vosuquim, Funajum, Bungum, Tosa, Gotum, Figenojama, Tensa*.
- **Europe:** *Mondæ* (Mondego), *Pompelonis, Pontevetere, Almerinum*.
- Marked by Latin suffix only: *Borbānus, Castaneriānus, Baticalānus, Tremelānus, Scalabitānus, Paravānus, Socotorānus, Lutheriānus, Manarēnsis, Bungēnsis, Franciscānus, Parœciālis*.

## 3. Paragraph splits

62 of 101 sections, longest paragraph 186 words: 2, 4, 9, 11, 13, 14, 16, 17, 18, 20 (3), 22, 24, 25, 26, 29, 30, 31, 32, 33, 34, 37, 39, 40, 41, 42 (4), 43, 44, 45, 47, 48, 50, 51, 52, 54, 55, 56, 57, 64, 67, 68, 69, 70, 71, 72, 74, 75, 76, 79, 80, 82, 83, 84, 86, 88 (3), 91, 92, 94, 96 (3), 97, 99, 100, 101.
The reason for each is in its row's note. A figure in brackets is the number of paragraphs.

## 4. Not finished or not checked

- *Perjochās* (30) is wrong in the draft until the code or `macrons.tsv` has a row.
- Words with one dictionary reading: those not met in books 1–11 were compared by script with Gaffiot's headwords, and forms differing from the other books were looked at. Quantities Gaffiot leaves unmarked, and a word wrong everywhere, would still get through.
- No second reader, no notes, no names list, no map.

# Books 12–16: words and layout (proposals)

*Prepared 2026-12-24.* Each book's words and layout were decided by one reader and then proofread against `text/orig/` by another, who had not seen how the draft was made. **No word is missing or added** (the script comparison covers every section). The treatments
Nathan accepted for books 4–11 are applied throughout. The full lists are in `L12-phase2-report.md` … `L16-phase2-report.md` and `L12-proofread-finds.md` … `L16-proofread-finds.md`. Tried on a copy, on top of `L4-L11-proofread.md` and `L4-L11-names-notes.md`:
no homograph is left, `check` passes and the tests pass. **Not looked at:** the page itself, for the slips in 2. Names, notes, places and maps of these books are still to do.

## 1. Spelling, joins and macrons

As the rules already approved: *cælum*, *fēnerātor*, *exsistere*, *inrīdēre*, *adfore*, *namque*, *itane*, *quotquot*. New in kind:
- *percontārī* for *percunctārī* (Gaffiot): also **two words of settled books**, 1.25 and 3.1.
- *inlæsus* like the other *inl-* words; *oblitterāre*; *refōcilāre*; *quīntō decimō*, *sextō decimō* apart, like *tertiō decimō* (also 9.14).
- *nōnās* lower case like *kalendās*: 15.73, and **two places in settled book 1** (1.27, 1.39).
- Names: *Azedecān, Rumecān, Jusarcān, Celabatecān*, like *Idalcān*; *Ceilānam* for *Zeilanam* (19 times against 3); *Amangutiānō* for *Amangustiānō* (15.53).

**Apply:** O (`rules/orthography.tsv`), `approved`:
```
cœlum	cælum	word
cœli	cæli	word
cœlis	cælis	word
cœlorum	cælorum	word
cœlibem	cælibem	word
cœno	cæno	word
tetris	tætris	word
existere	exsistere	word
existant	exsistant	word
extinxit	exstinxit	word
excindit	exscindit	word
illuditur	inluditur	word
illisis	inlisis	word
illisu	inlisu	word
illæs	inlæs	stem
illici	inlici	stem
irrid	inrid	stem
isthæc	istæc	word
isthuc	istuc	word
villicos	vilicos	word
affore	adfore	word
abfuerit	afuerit	word
collectiti	collectici	stem
commendatiti	commendatici	stem
fœnebre	fenebre	word
fœnerator	fenerator	stem
fœcund	fecund	stem
tentant	temptant	word
thuribul	turibul	stem
connixi	conixi	word
benemeriti	bene meriti	word
nequis	ne quis	word
nanque	namque	word
qualicunque	qualicumque	word
qualecunque	qualecumque	word
quæcunque	quæcumque	word
duodetrigesimo	duodetricesimo	word
quintodecimo	quinto decimo	word
sextodecimo	sexto decimo	word
adspergine	aspergine	word
obliter	oblitter	stem
percunct	percont	stem
refocill	refocil	stem
zeilan	ceilan	stem
ita ne	itane	phrase
quot quot	quotquot	phrase
per honorifice	perhonorifice	phrase
auunculi ne	auunculine	phrase
et et	et	phrase
```
M (`data/rules/macrons.tsv`), `approved`:
```
perioch	perioch
monaian	monajān
gnaiæ	gnajæ
sabaian	sabajān
ciamaio	ciamajō
ienxuan	jenxuan
rumecan	rumecān
iusarcan	jusarcān
celabatecan	celabatecān
astut	astūt
chirurg	chīrurg
instill	īnstīll
aspern	aspern
circumuall	circumvall
norma	norma
conspir	cōnspīr
paterfamilias	paterfamiliās
```
In `pipeline/macrons.py`: *coad-* and *superin-* as prefixes before *j* (*coadjūtor*, *superinjectū*), and *œ* in *cœmētērium*. In `text/L1.xml`: `percunctārī` → `percontārī`, `V. Nōnās` → `V. nōnās`, `tertiō Nōnās` → `tertiō nōnās`; in `text/L3.xml`: `percūnctandō` → `percontandō`.

**Decision:** accepted and applied 2026-12-24 (Nathan: "Accept all").

## 2. Printer's slips corrected in the reading text

| Book | Slips |
|---|---|
| 12 | *mansuetitudinem* → *mānsuētūdinem* (13); *neligentia* → *neglegentiā* (26); *habebatur* → *habeātur* (34) and *seditisos* → *sēditiōsōs* (82), both corrected by hand in the copies; *patrocino* → *patrōciniō* (38); *narrrasti* → *narrāstī* (40); *fluuitiali* → *fluviātilī* (62) |
| 13 | *crebo* → *crēbrō* (25); *aqud* → *apud* (34); *Præroris* → *Prætōris* (54) |
| 14 | *agressus* → *adgressus* (32); *curatiouem* → *cūrātiōnem* (39) |
| 15 | *promssis* → *prōmissīs* (13); *Chrstianæ* → *Chrīstiānæ* (38); *petoristæ* → *petauristæ* (13), as in 6.11 |
| 16 | *Socitatis* → *Societātis* (50); a doubled *et* (50); *Ecelesiæ* → *Ecclēsiæ* (51); *consuetitudine* → *cōnsuētūdine* (73) |

*Petoristæ* in a second place makes it likelier that the spelling is Maffei's own; the note at 6.11 stays.

**Apply:** nothing; they are in the rows.

**Decision:** accepted and applied 2026-12-24 (Nathan: "Accept all").

## 3. Places that needed a judgment

- **12.94** *impiās (avunculīne an parentis?) effugiēns manūs*: "his uncle's, or his father's?"; the print sets *ne* apart.
- **_Cōnsidet_, _cōnsident_** (6.12, 6.26, 16.2; at 16.2 *cōnsidet*): by the usual *cōnsīdō* these would be futures, but the sense and the verbs around them are present. Three times, so Maffei uses a verb *cōnsideō*, "sit". Keep the words, with a short *i*.
- **Florence kept against the later printings:** *in prīmīs horrenda* (16.16; they have *præsertim*) and *nūpserant* (16.74; they have *matrimonio sese illigauerant*). Both with a note, as at 5.49.
- **13.74** *nova fossa novīque mūrī circumdatī*, nominative. **14.27** *bene mōrātam familiam*, "well-mannered". **16.19** *ex īmō*, "from the bottom", where a rule had made it *immō*.
- **13.58** *intergerīnōs* and **14.18** *avelam* (a food) are in no dictionary: kept, each with a note.
- **16.4** *quam inventā pecūniā lætior*: a word such as *potius* seems to be missing; kept as printed. (Corrected 2026-12-24, `L1-L16-last-read.md` 3: nothing is missing.)
- *Deōs*, *deōrum* lower case for gods in the plural (14.62, 14.74), as in book 10.
- **The other places with two readings** (about 50) keep the draft's; they are listed in the reports.

**Apply:** in F, `L6.12#1 consident cōnsident` and `L6.26#1 considet cōnsidet`; the rest is in the rows.

**Decision:** accepted and applied 2026-12-24 (Nathan: "Accept all").

## 4. Layout

- Long speeches and letters open each section with “ and close once: Xavier's speech (14.5–10), King John's letter (12.88–96), Ignatius's letter (16.55–72).
- Scripture inside Ignatius's letter is in ‘…’ now; by the rule accepted for 7.38 it goes in italics without marks. Changed 2026-12-24 in 16.58–60, 62, 66, 68, 70 and 71; the Creed (63) and the councils (64) keep ‘…’.
- Named words declined as Latin stand plain (*bonziī*, *fanonēs*, *cialatonēs*), as decided for books 4–11. Titles, *Rēx*, *Episcopus* as there.
- About 215 sections are divided into paragraphs; the reason is in each row.

**Apply:** the rows of `phase2-rows/L12-forms.tsv` … `L16-layout.tsv`, appended to `maffei.forms.tsv` and `maffei.layout.tsv`; `L9.14` `quintodecimo` → `quinto decimo`.

**Decision:** accepted and applied 2026-12-24 (Nathan: "Accept all").

# Book 1: the printed text, for approval (gate 1)

*Prepared 2026-12-21 (prompt E). Nothing here is applied yet; on approval the printed text is written to
`text/orig/L1.xml` by `python -m pipeline orig maffei L1` (the same build as the copy below).*

## What is ready

- **The printed text**, built and passing the TEI check: `data/review/L1-orig.xml`, from
  `data/witnesses/read/L1.read.tsv`. Florence 1588, pp. 1–29 (archive.org images 12–40): 1,407 printed lines, 87
  margin letters, the five-line book title, and 76 sections. Book 1 ends on p. 29 at *persol- / uit.*, in a
  narrowing tail-piece, followed by *Libri primi Finis.* (left out as a printer's mark, recorded as a doubt).
- **The read lines**, one file per page (`data/witnesses/read/L1/n0012.tsv` … `n0040.tsv`), each page read once on
  the image by one reader at a time, from the readers' brief (`data/witnesses/read/reading-L1.md`). Every page
  passed the format check: page row first, lines numbered through, TEI clean, and its line count reconciled with
  the vote's draft (differences explained: the draft counting a catchword or signature as a line, or breaking the
  last page's tapering lines differently). Every word the reader changed from the draft was looked at at 2x.
- **The doubts**, 600 in all, gathered in `data/witnesses/read/L1.doubts.tsv` (the line number is the row in that
  page's file): 293 other (spacing, ę, hyphens, specks, ii/ij), 110 unclear (a mark or letter read by its shape and
  the sense), 93 wording, 79 abbreviation (written out: -q., &, tildes, p and q with a stroke), 25 f/s.

## For your decision

1. **Approve the printed text as read** (*approved for now*, Castellio decision 30). It keeps the page's misprints
   and hand-set oddities exactly; phase 2 corrects them in the reading text with notes.
2. **Approve the 76 sections** (root `HUMAN.md` decided 6, Maffei application). Florence prints only two paragraph
   breaks in book 1, both on p. 1 (*AETERNAE* and *Orbem terræ*), so every other section is cut at a turn of the
   narrative, from a reading of the whole book: about 70 to 375 words each (about 200 on average; none near a page).
   The list is below and in `data/review/L1-sections.tsv`. Once approved, the numbers are fixed.
3. **Still open from before:** whether *&* is kept as printed in the printed text, rather than written *et* (the
   read lines write it out, as `brief.md` now says; changing that is a mechanical rewrite of the read lines).

## Wording the page prints against the sense (kept as printed; for phase 2)

Each was checked on the image at 2x or more; the reading text will correct it with a note.

- p. 2 *Guius* (for *Cuius*: the letter has a G's spur).
- p. 11 *quod*, with an *a* added in ink in this copy (making *quoad*, as the other printings read): the ink is not
  the printed text (`editions.md`).
- p. 14 *iurę* (for *iure*), p. 10 *Crucę*; p. 15 *Barptolemæus*; p. 16 *inueruallo* (for *interuallo*), *Icthyophagos*;
  p. 17 *quotamnis* (for *quotannis*); p. 18 *luoctuosa* (for *luctuosa*); p. 20 *Coelio*;
  p. 23 *concentum* (the sense wants *concentu*); p. 24 *parno* (for *paruo*); p. 27 and p. 28 *fædus* (æ).
- p. 14 *resilirentque sub ea Rex*: no stop printed before *sub*.

## What to know

- **Margin letters.** Florence's A–C / D–F reference letters are kept as milestones. On p. 1, A and B stand beside
  the title; the build puts them at the first text line, as the TEI subset places milestones (a change there
  would be to shared code, so it is only noted).
- **Foreign words.** The first in book 1: p. 27 *Malabaricum {ml:betele}, seu {ar:Tambul} Arabicum*.
- **Consistency.** Pages 1–8 were read before the brief's rules on squeezed spaces and stray accents were written;
  they follow the earlier wording of the brief and were not re-read. A later proofread (phase 2) reads every page
  again against the reading text.
- **The vote** (the draft the readers started from) is now scored on two gold pages: about 90.6% right per word
  (p. 15: 91.0%, p. 24: 90.3%; `data/calibration/vote-L1.md`). The p. 24 gold file was corrected on the image.

## The sections

| Section | Starts | First words | What |
|---|---|---|---|
| L1.0 | p. 1 | *IOANNIS PETRI MAFFEII* | The book's title |
| L1.1 | p. 1.9 | *AETERNAE* | Providence lays its foundations long before |
| L1.2 | p. 1.23 | *Post diram* | Examples: Abraham's people, Rome |
| L1.3 | p. 2.6 | *Denique, superiore* | The discoveries, made for the Gospel's sake |
| L1.4 | p. 2.18 | *Guius tam* | The scope: the Portuguese conquest and the Gospel |
| L1.5 | p. 2.29 | *Quæ cognitio* | How the pious will take it |
| L1.6 | p. 2.38 | *Nobis, rem* | Truth and the sources at Lisbon |
| L1.7 | p. 2.54 | *Orbem terræ* | (printed paragraph) What the ancients did not know |
| L1.8 | p. 3.10 | *Nauigandi vero* | Navigation before the astrolabe; Cape Non |
| L1.9 | p. 3.24 | *In ijs Lusitaniæ* | John I and Prince Henry |
| L1.10 | p. 3.43 | *Hęc illi* | Henry's resolve; the warning in sleep |
| L1.11 | p. 4.7 | *Itaque mane* | The first voyages, 1410 |
| L1.12 | p. 4.24 | *Sed nequaquam* | Henry persists; 1420; Gonçalves, Vaz, Gil Eanes |
| L1.13 | p. 4.44 | *Hos autem* | Rewards, the papal grant, Henry's death |
| L1.14 | p. 4.52 | *Huius animi* | Alfonso V |
| L1.15 | p. 5.12 | *Patet autem* | Guinea described |
| L1.16 | p. 5.21 | *Cum ijs igitur* | Trade, captives, forts; Alfonso's death |
| L1.17 | p. 5.39 | *Dein regni* | John II; the first Mass in Africa; his plan |
| L1.18 | p. 5.51 | *Quam ad rem* | Alliances; the astrolabe and latitude |
| L1.19 | p. 6.28 | *Veruntamen eius* | Diogo Cão and the Zaire |
| L1.20 | p. 6.50 | *Quo audito* | Four Congolese brought to Portugal and returned |
| L1.21 | p. 7.16 | *Inde Congum* | Cão at the king of Congo's court |
| L1.22 | p. 7.33 | *Iamque agro* | Zacuta's embassy; baptisms in Portugal |
| L1.23 | p. 7.52 | *Ac tum* | The embassy to Congo |
| L1.24 | p. 8.8 | *Magna interim* | The lord of Soyo baptized |
| L1.25 | p. 8.32 | *Quo tanto* | His zeal: idols burned |
| L1.26 | p. 8.49 | *Iamque ab* | The journey to the king |
| L1.27 | p. 9.19 | *Denique introductus* | Reception; the papal banner; the church begun |
| L1.28 | p. 9.39 | *Dum hęc* | The Mundequete revolt; the king's baptism |
| L1.29 | p. 10.7 | *Sub hæc* | Victory under the Cross; Alfonso baptized |
| L1.30 | p. 10.20 | *Quo tanto* | The priests left behind; good and bad divide |
| L1.31 | p. 10.40 | *Rex demum* | The king's relapse; the concubines |
| L1.32 | p. 11.8 | *Hæc et alia* | Pansus and the plot against Alfonso |
| L1.33 | p. 11.35 | *Hisce monitis* | Alfonso restored; his edict; the king's death |
| L1.34 | p. 12.8 | *Interea Pansus* | Pansus arms; Alfonso's speech |
| L1.35 | p. 12.31 | *Hæc, et* | The battle |
| L1.36 | p. 12.49 | *Hanc tam* | Pansus's end; the general converted; Alfonso's reign |
| L1.37 | p. 13.25 | *Per idem* | The king of Benin |
| L1.38 | p. 13.32 | *Lætioribus initijs* | Bemoin, king of the Jolof |
| L1.39 | p. 13.52 | *Celebratum est* | Bemoin's baptism and the games |
| L1.40 | p. 14.13 | *Iamque exulis* | The fleet for Bemoin; his murder |
| L1.41 | p. 14.36 | *Veruntamen eius* | Embassies to and from Africa |
| L1.42 | p. 14.49 | *Cæterum hisce* | Columbus |
| L1.43 | p. 15.18 | *Ioannes contrà* | The dispute with Castile; the line of division |
| L1.44 | p. 15.51 | *At ex* | Bartolomeu Dias; the Cape of Good Hope |
| L1.45 | p. 16.20 | *Sed quoniam* | The coasts of Africa |
| L1.46 | p. 16.40 | *In hac* | India and the lands beyond |
| L1.47 | p. 17.6 | *Harum autem* | The Eastern trade; John's aims |
| L1.48 | p. 17.31 | *Hoc ille* | Covilhã and Paiva sent |
| L1.49 | p. 17.47 | *Paiua in* | Paiva's death; Covilhã's journey and letter |
| L1.50 | p. 18.24 | *Hasce litteras* | Covilhã in Abyssinia |
| L1.51 | p. 18.41 | *Inter hæc* | John's death; Manuel succeeds |
| L1.52 | p. 19.12 | *Ac nihilominus* | The council: against the voyages |
| L1.53 | p. 19.36 | *Alij contrà* | For the voyages |
| L1.54 | p. 19.53 | *Media fuit* | The middle view |
| L1.55 | p. 20.25 | *Hæc et* | Manuel decides; the four ships |
| L1.56 | p. 20.48 | *Agebat eo* | The oath at Montemor; departure, 1497 |
| L1.57 | p. 21.16 | *Veruntamen regente* | To São Brás and Natal |
| L1.58 | p. 21.39 | *Quintum diem* | The Rio dos Bons Sinais; scurvy |
| L1.59 | p. 22.3 | *Mense iam* | Mozambique |
| L1.60 | p. 22.23 | *Nondum apparuerant* | The guns |
| L1.61 | p. 22.41 | *Inde prætor* | The treacherous pilot; Kilwa |
| L1.62 | p. 23.15 | *Ea spe* | Mombasa |
| L1.63 | p. 23.41 | *Gratiæ ingentes* | Melinde |
| L1.64 | p. 24.19 | *A Melinde* | The crossing; the monsoons |
| L1.65 | p. 24.38 | *Quo tempore* | The Zamorin; the four orders |
| L1.66 | p. 24.51 | *Cæterum apud* | The Brahmans |
| L1.67 | p. 25.18 | *Hosce omnes* | The Brahmans' gods, cults and books |
| L1.68 | p. 25.45 | *Naires autem* | The Nairs |
| L1.69 | p. 26.29 | *longe miserrima* | Farmers and craftsmen; Nair customs |
| L1.70 | p. 26.47 | *Aedificia, templis* | Calicut's buildings |
| L1.71 | p. 27.6 | *Zamorinus ipse* | Gama at Calicut; his landing |
| L1.72 | p. 27.29 | *Vt ad* | The audience with the Zamorin |
| L1.73 | p. 28.7 | *His rebus* | The Moors' plot |
| L1.74 | p. 28.28 | *Ad quæ* | Gama warned; his escape and letter; the reply |
| L1.75 | p. 28.47 | *Cum eo* | The voyage home |
| L1.76 | p. 29.16 | *Emmanuel, aduenienti* | Manuel honours Gama |

**Decision:** 2026-12-21, Nathan: "Approve both" (items 1 and 2). Written to `text/orig/L1.xml` the same day
(identical to the review copy; TEI check ok). Item 3 (*&*) still open. `works/maffei/HUMAN.md` decided 5.

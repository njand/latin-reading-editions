# Rougemont, *Historia Tartaro-Sinica nova*: for Nathan

François de Rougemont SJ, *Historia Tartaro-Sinica nova* (Louvain 1673): decisions for this work. The series-wide ones are
in the root `HUMAN.md` (decided 21 chose this work).

**Working order (Nathan, 2026-12-26):** "Do everything on your own, without stopping to ask for my input. If you really
need a key decision, use your best judgement, then record it and present it to me later when I ask". Every call below
marked *Claude* was made under it and is open to change.

## Now

- **Survey done** 2026-12-27: `editions.md`, `data/calibration/scans.md`.
- **Phase 1 done** 2026-12-27: all 331 pages read and checked, then the half-title and the list of priests; the printed text
  in `text/orig/`, approved for now (Nathan, 2026-12-27: "Approve for now") (R9; `data/review/Hist-transcription.md`).
- **Phase 2:** the reading text drafted, proofread twice and annotated 2026-12-27; the summary is `data/review/Hist-edition.md` (gate 2),
  settled, approved for now (Nathan, 2026-12-27: "Approve for now") (R19). Built from the decisions by `sources/rougemont/edit/merge.py`, then `propose rougemont <div> --force`.
- **The place names** (Nathan asked, 2026-12-27): every one looked up, `data/review/Hist-places.md`. Changed: *Peguānus* (was *Pegūānus*), *Chin-cheu* = Quanzhou,
  two dots moved a few kilometres; *Taí vám* and *Yún nán* off the map as towns, since the text means the island and the province.
- ***Siānus***, Siam, has a long *ā* (Portuguese *Sião*). Maffei's *Sianus* is another place, Siang in Celebes, so the two need not agree (corrected 2026-12-27).
- **Still unchecked:** WorldCat (its site asks for its terms to be accepted, which is Nathan's to do). **Nathan, 2026-12-27:** "I'll check WorldCat."

## Calls made by Claude, for Nathan to review

| # | Date | Call | Why |
|---|---|---|---|
| R1 | 2026-12-26 | Base: Louvain 1673 (MDZ bsb10433743), no voter | The only Latin printing found; no second digitized copy found |
| R2 | 2026-12-26 | Provisional scope: the dedication and the whole history, sections 1–209 (*Ad lectorem*, the approval, the list of priests, the map and the errata still to be weighed) | The dedication is the author's; the others' authorship is not settled |
| R3 | 2026-12-26 | Cited by the printed section number, one division `Hist`; the three *partes* as headings inside it | The printed numbers run on across the parts: 84 opens *Pars secunda*, 131 *Pars tertia* (seen on the page), 209 the last |
| R4 | 2026-12-26 | The Portuguese *Relaçam* (Lisbon 1672) as evidence for the translation check (PLAN.md, phase 1) | A version of the same work from its own time; how closely it follows the Latin is not yet tested |
| R5 | 2026-12-27 | *Ad lectorem*, the approvals and the list of priests left out | *Ad lectorem* is unsigned and written in Europe in 1673, and the approvals are the censors', so `brief.md`'s rule on printers' apparatus applies. **The list of the priests is an appendix: Nathan, 2026-12-27:** "Add the list of priests to the appendix." |
| R6 | 2026-12-27 | The printed text keeps the misprints; the errata of p. [328] are applied in the reading text, each weighed | `brief.md`: misprints stay in the printed text |
| R8 | 2026-12-27 | Shared code and `docs/tei.md`: the printed text may hold a `head` for a later part inside a division | *Pars secunda* and *tertia* stand inside one run of section numbers; the check already allowed it. Maffei and *Icaria* rebuilt before and after: identical (2026-12-27) |
| R7 | 2026-12-27 | Chinese words with tone accents marked `zh-Latn`, characters `zh`; Chinese names in roman type (*Xun-chi*) treated as names | The printer makes the same distinction |
| R9 | 2026-12-27 | Gate 1 passed by Claude, provisionally: the printed text written to `text/orig/` | The working order says not to stop; the evidence is in `data/review/Hist-transcription.md`. **Nathan, 2026-12-27:** "Approve for now." |
| R10 | 2026-12-27 | Names' quantities: *Pēkīnum, Nankīnum* (Wiktionary's Latin entries); *Manīla, Macāum, Quantōniēnsis, mandarīnus* by the stress of the Spanish and Portuguese (`data/rules/macrons.tsv`); *colāus* by the book's own accent (*Colái*, p. 267); *Chīna* unlooked-up | **Nathan, 2026-12-27:** "The stress patterns look good to me, but definitely look them up to confirm if any source contains them." Looked up the same day: all confirmed, and *Pēkīnum* corrected to a long *ē* |
| R11 | 2026-12-27 | Ranks, offices and institutions in lower case (*rēx, prōvincia, aula, patrēs, mandarīnus*); *Societās* (the Jesuits), *Deus* and names capital | The print capitalizes nearly every such noun; Maffei and *Icaria* are lower-cased (style rules 2.5) |
| R12 | 2026-12-27 | *Quatrumviri* and *Quatuorviri* both *quattuorvirī* in the reading text; one form per name (*Suncovamus, Magalhānius, Buglius, Trigaultius*) | `brief.md`: one form per person; the printed text keeps every form |
| R13 | 2026-12-27 | **The marginal notes are the section headings** | **Nathan, 2026-12-27:** "Use the marginal notes as section headings." (Claude had left them out.) How they are joined and placed: `data/titles.tsv` |
| R14 | 2026-12-27 | The work's own spelling rules (`data/rules/orthography.tsv`): *exst-, exs-, lacrim-, auctor-, lēt-, cār-, vindic-, -cumque* where the shared rules had no row, and the printer's word divisions (*per humanis* → *perhūmānīs*) | Gaffiot's headwords, looked up; the settled works write them so. Candidates for the shared rules |
| R15 | 2026-12-27 | *narr-* with a short *a* everywhere in the series | Gaffiot. **Nathan, 2026-12-27:** "Yes, always use narr-." Applied the same day to *Icaria* (47 places) and Maffei (1): `works/<work>/data/review/narr-2026-12-27.md` |
| R16 | 2026-12-27 | **A map is drawn for the edition** (`maps/`): the fifteen provinces with dotted borders and the two rivers, as on the 1673 map, 25 places of the text, three close-ups and an index | **Nathan, 2026-12-27:** "Let's draw one, as in Maffei, based on this map", and "Yes, download the two Natural Earth files". The 1673 map is folded in the scan, so only its edges can be read. Borders are today's, joined to the old provinces; the Yellow River is in its course before 1855, its lower part drawn by eye. The places' positions and modern names: `data/review/Hist-places.md` |
| R17 | 2026-12-27 | The three *partes* as headings above sections 1, 84 and 131 (`data/parts.tsv`) | The book prints all three: *PARS PRIMA* on a half-title before p. 1 (canvas 22), which the first survey missed; now in the printed text too |
| R18 | 2026-12-27 | The list of priests has 29 names, not the 30 of its heading: one French Jesuit is missing, Jacques Motel; to be said in a note | §186 counts six Frenchmen, the list has five, every other nation agrees; two Motel brothers were held at Canton (Meynard, mdpi.com 2077-1444/15/3/295, search extract; Jacques named in icm.gov.mo) |
| R19 | 2026-12-27 | Gate 2 passed by Claude, provisionally: the reading text with its notes in `text/` | The working order; the calls are in `data/review/Hist-edition.md`. **Nathan, 2026-12-27:** "Approve for now." |
| R20 | 2026-12-27 | The four verses of §206 in the author's own numbering (1–20), not the page's left-to-right order | The Portuguese *Relaçam* has the same numbers |
| R21 | 2026-12-27 | Shared code: a division can have parts (`parts` in `work.tsv`), each with a heading, a line in the contents and a bookmark | Maffei's and *Icaria*'s PDF source came out identical before and after |
| R22 | 2026-12-27 | *Maria* has a short *i* (*Antōnius dē Sānctā Mariā*, 169 and the list of priests) | **Nathan, 2026-12-27:** "I think the Biblia Castellionis decided that Maria has a short i." It did: its decision 161 |
| R23 | 2026-12-27 | **Trial release `rougemont-v0.1`, the whole work.** Cut from the preface before it: the sentence that the author speaks of the Chinese, Tartars and Dutch as a man of his time | **Nathan, 2026-12-27:** "Commit this and publish the new releases". The sentence apologized for the text, which Nathan had already ruled out for *Icaria* (its decided 15) |
| R24 | 2026-12-27 | **The shared vowel rules and the colon before speech**: 31 vowel marks and eight colons (`data/review/vowels-speech-2026-12-27.md`; root `HUMAN.md` decided 22, 23). Released as `rougemont-v0.1.1` | **Nathan, 2026-12-27:** "Apply all"; "Commit only your own changes and publish the new releases" |
| R25 | 2026-12-29 | **One vowel mark corrected**, *religiōsēque* (105; `data/review/Hist-vowels.md`). Released as `rougemont-v0.1.2` the same day | **Nathan, 2026-12-29:** "Accept all five", with Rossi's gate 2; then "Release both" |
| R26 | 2026-12-29 | **Prefix spellings on corrected counts**: 16 words, among them *colloquium, collātus, adrogāns* (`data/review/prefixes-2026-12-29.md`; root `HUMAN.md` decided 26). Released as `rougemont-v0.1.3` | **Nathan, 2026-12-29:** "Accept all"; "Commit and release" |
| R27 | 2026-12-29 | **Familiar prefix spellings**: 206 words and one in the preface (`data/review/familiar-prefixes-2026-12-29.md`; root `HUMAN.md` decided 27). Released as `rougemont-v0.1.4` | **Nathan, 2026-12-29:** "Accept all" |

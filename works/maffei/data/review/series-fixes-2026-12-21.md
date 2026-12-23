# Series fixes and phase 2 process, found porting phase 2 (C2), 2026-12-21

Found when `python -m pipeline propose maffei L1` first ran on book 1. Nothing here is applied.

## 1. The approved stem rule *illus → inlus* over-applies

`rules/orthography.tsv` (decided 9) carries Castellio's stem row `illus → inlus`, approved there on the evidence for
*inlūdō* / *inlūsiō* (classical 409 : 131). As a stem it also catches *illūstris* and its forms, so book 1's
*illustrius* (p. 1) became *inlūstrius*. Gaffiot heads *illūstris* (lookup 2026-12-21: `latin macron illustris`
gives only *illūstris*), and the rule's evidence does not concern it.

**Proposed:** keep the rule for the *illūd-/illūs-* family and exempt *illustr-*: either a narrower stem
(`illusi`, `illuso`, `illusu`, `illusa`, `illuse` in place of `illus`) or an exception row, whichever
`pipeline/spelling.py` supports (to be checked before applying; the Apply lines are written then). Castellio's
settled text is not affected by this series' rules.

**Decision:** 2026-12-21, Nathan: "Accept all three". Applied the same day as an exception row (`rules/orthography.tsv`: `illustr → illustr`, stem, approved; the longest stem wins in `pipeline/spelling.py`); `propose` rerun: book 1 now has *illūstrius* (2×), no *inlūstr-*. `HUMAN.md` decided 10. **Undone the same day** (item 5,
decided 12): the corpus favours *inl-*.

## 2. Settling homographs once for the whole book

About one word in five in book 1 has more than one macronization (3,025 words, 1,226 forms). `brief.md` (Macrons)
decides homographs "in context", which the port reads as per section. The port also lets
`data/decisions/maffei.forms.tsv` hold a whole-book line (`L1 est est`) for a form whose reading never varies
(*est*, *et*, *quæ* as relative …), so each such form is decided once and still listed where it occurs.

**Proposed:** keep whole-book lines for forms that do not vary in the book, each line written only after the form's
occurrences have been read; per-section lines for the rest.

**Decision:** 2026-12-21, Nathan: "Accept all three". `HUMAN.md` decided 10. **Withdrawn the same day** (Nathan:
"you can't decide homographs like 'est' once for the whole book. This word may need to be macronized differently
depending on if it is the copula or the verb 'to eat'"; `HUMAN.md` decided 11): every homograph is decided at each
occurrence (`L1.12#2`); `pipeline/propose.py` now refuses a forms line for a section, division or work. The example
*est* in this item was wrong: *est* (*sum*) and *ēst* (*edō*) differ only in length.

## 3. How a review item is accepted

The draft (`text/draft/L1.xml`) already holds every proposal, so `review check` finds each item's Apply lines
already applied. Rejecting a proposal means correcting the forms file or the work's rules and running `propose`
again, which rewrites the undecided items and the draft (decided items are never overwritten).

**Proposed:** keep this flow for phase 2: the review items record what was proposed and why, the draft is always
the result, and a rejection is made where it can be rerun (forms file, the work's rules), never by hand in the
draft. Gate 2 then moves the draft to `text/` as PLAN.md says.

**Decision:** 2026-12-21, Nathan: "Accept all three". `HUMAN.md` decided 10.

## 4. The approved stem rule *collus → conlus* over-applies (as *illus* did, item 1)

Castellio's stem row `collus → conlus` (for *conlūsiō*, from *conlūdō*) also catches *collūstrō*, so book 1's
*collustrato* (L1.4) became *conlūstrātō*. Gaffiot heads *collūstrō* (lookup 2026-12-21: `latin macron collustrato`
gives only *collūstrātō*). Found by the macron pilot on L1.0–L1.6.

**Proposed:** an exception row as for item 1: `collustr → collustr`, stem, approved (the longest stem wins).

**Decision:** withdrawn 2026-12-21 before a decision. Nathan asked "Doesn't Cicero use that form?", and he is
right: the corpus (`latin attest`, 2026-12-21) has *conlustrare* 2× and *conlustrata* 1×, all Cicero (*Rep.* III,
*Orator*), and *coll-* only later (*collustrata* in Apuleius, T4; *collustrauit*, T3). The rule keeps *con-*
unassimilated on classical evidence against Gaffiot's headword, as it should: *conlūstrātō* stands.

## 5. Undo item 1: *inlūstris* follows the same rule

The same check undoes item 1 (decided 10 (1)). Corpus counts (`latin attest`, 2026-12-21; forms *-is, -em, -i,
-ius, -ior, -e*), tiers T1–T2.5 (classical): *inl-* 67, *ill-* 54; tier T2.5 alone (Cicero's): *inl-* 62, *ill-* 21.
The rule's own note gives the same balance (classical 409 : 131, Cicero 156 : 56). Item 1 rested on Gaffiot's
headword alone, which this rule deliberately overrides; it was a mistake.

**Proposed:** remove the exception row `illustr → illustr` from `rules/orthography.tsv`, so book 1 reads
*inlūstrius* (2×), and correct decided 10 (1) in `HUMAN.md` to say it was withdrawn.

**Decision:** 2026-12-21, Nathan: "Remove the exception". Row removed the same day; `propose` rerun (book 1 reads
*inlūstrius*); `HUMAN.md` decided 12.

## 6. *-cunque* → *-cumque* in three more words (book 1)

The approved rows turn *quicunque* and *undecunque* into *-cumque* (Castellio decisions 18, 42: one form for the
*-cumque* words). Book 1 prints three more with *-cunque*, which the rows, being word-scoped, do not catch:
*plerunque* 2× (L1.15 and after), *vtcunque* 2×, *qua-/cunque* 1× (split across a line). Gaffiot heads *plērumquĕ*,
*utcumquĕ*, *quācumquĕ* (`latin macron`, 2026-12-21). Corpus (`latin attest`, 2026-12-21): *plerumque* 1,474 hits
(Cicero 93) against *plerunque* 79 (all T2/T4: Bacon, Erasmus); *utcumque* 345 (Plautus, Livy 25) against *utcunque*
124 (T2/T4); *quacumque* 450 (Cicero 36, Livy 40) against *quacunque* 96 (T2–T4). Found by the L1-03 macron pass.

**Proposed:** three word rows in `rules/orthography.tsv`, status approved on acceptance:
`plerunque → plerumque`, `utcunque → utcumque`, `quacunque → quacumque` (scope word; note: as *quicunque*,
*undecunque*). Each is checked against every settled work before it is applied (none settled yet besides book 1's
printed text, which no spelling rule touches).

**Decision:** 2026-12-21, Nathan: "Accept item 6". Rows added the same day; `propose` rerun; `HUMAN.md` decided 13.

## 7. *quantulumcunque* → *quantulumcumque* (the fourth *-cunque* word)

Found on rerunning `propose` after item 6: book 1 also prints *quantulumcunque* once (split across a line, so the
first search missed it). Gaffiot heads *quantŭluscumquĕ* (`latin macron`, 2026-12-21). Corpus (`latin attest`,
2026-12-21): *quantulumcumque* 31 (Cicero 2, Seneca 5, Columella 5, Quintilian 3) against *quantulumcunque* 5 (T2/T4:
Albert of Aix, Petrarca, Erasmus).

**Proposed:** one word row, `quantulumcunque → quantulumcumque`, as item 6.

**Decision:** 2026-12-21, Nathan: "Accept item 7". Row added the same day; `propose` rerun; `HUMAN.md` decided 13.

## 8. Fifteen spelling rows from book 1's spelling pass (shared rules)

Book 1 prints these words in spellings Gaffiot does not head. The approved rows cover them only in part: some
forms have word rows (*negligere*, *intelligeret* and about 40 more), while others are missed (*negligi*,
*negligenda*, *intelliget*). Each row below goes to Gaffiot's headword (`latin macron`, 2026-12-21). The corpus is
the check (`latin attest <word> --limit 0`, 2026-12-21; full counts by tier in `L1-phase2-notes.md`, "Spelling pass").

| | Row (old → new, scope) | Gaffiot | Corpus: printed form : Gaffiot's form (T1 = classical) | Book 1 words |
|---|---|---|---|---|
| a | `tanquam → tamquam`, word | *tamquam* | 1,876 (T1 0) : 3,282 (T1 62) | *tanquam* 5 |
| b | `quandiu → quamdiu`, word | *quamdĭū* | 64 (T1 0) : 757 (T1 10) | *quandiu* 2 |
| c | `tandiu → tamdiu`, word | *tamdĭū* | 29 (T1 0) : 273 (T1 5) | *tandiu* 1 |
| d | `iandiu → iamdiu`, word | *jamdiū* | 0 : 28 (T1 11) | *iandiu* 1 |
| e | `existat → exsistat`, word | *exsistō* | 166 : 144 (*exstat*; *exsistat* not counted) | *existat* 1 (a stem row would catch *existimō*) |
| f | `neglig → negleg`, stem | *neglĕgō* | *negligere* 60 (T1 0) : *neglegere* 74 (T1 6) | *negligi*, *negligenda* |
| g | `intellig → intelleg`, stem | *intellĕgō* | *intelligere* 479 (T1 22) : *intellegere* 408 (T1 21; Cicero 101 : 0) | *intelliget* 2 |
| h | `hyem → hiem`, stem | *hĭems* | *hyeme* 30 (T1 0) : *hieme* 347 (T1 9) | *hyeme*, *hyemem*, *hyemis*, *hyems* |
| i | `suppellect → supellect`, stem | *sŭpellex, lectĭlis* | 20 (T1 0) : 95 (T1 0, T2.5 11) | *suppellectilem* 1 |
| j | `ephœb → ephēb`, stem | *ĕphēbus* | *ephœbos* 0 : *ephebos* 5 | *ephœbos* 1 |
| k | `sylv → silv`, stem | *sĭlŭa · silva* | *sylvis* 7 (T1 0) : *silvis* 425 (T2.5 55) | *syluis* 2 |
| l | `hæred → hēred`, stem | *hērēdĭtās* (*hērēs*) | *haereditatem* 53 (T1 0) : *hereditatem* 1,730 (T1 15) | *hæredem* 4, *hæreditatem* 2, *hæreditas* 1 |
| m | `littor → litor`, stem | *lītŭs* | *littore* 138 (T1 0) : *litore* 648 (T1 5) | *littoris* 5, *littora* 4, *littore* 3, *littori*, *littoribus* |
| n | `anchor → ancor`, stem | *ancŏra* | *anchoras* 16 (T4 only) : *ancoras* 19 (T2–T3 18) | *anchoris* 3, *anchoras* 2 |
| o | `arena → harena`, stem | *hărēna · ărēna* | *arenam* 38 (T1 0) : *harenam* 88 (T1 0, T2.5 7) | *arenam* 1 (stem *arena*, not *aren*, which would catch *arent*, *arentēs*) |

**Effect, tried before proposing:** the spelling rules with these 15 rows added were run over every word of book 1.
They change 49 words, all listed in the last column, and nothing else. Of these, 17 already have Gaffiot's spelling
in the draft through propose's Gaffiot check: *hyems*, *hæreditas/-tatem*, and the *littor-* forms except *littorī*.
The other 32 change in the draft: *tanquam* 5, *anchor-* 5, *hæredem* 4, *hyeme/-em/-is* 3, *quandiu* 2,
*intelliget* 2, *neglig-* 2, *syluis* 2, and one each of *tandiu*, *iandiu*, *existat*, *suppellectilem*,
*ephœbos*, *littorī*, *arenam*.

*litter-* (*litteris*, *litteras*: Gaffiot *littĕra*) is untouched: the stem row is *littor*, not *litt*. The
existing word rows for *neglig-* and *intellig-* stay. The stems make them redundant but do not contradict them.

**Notes:**
- *k* (*sylv-*) would also catch names in *Sylv-*: there are none in book 1. A name kept as Maffei spells it
  (Maffei decided 7) would need a forms line or a names exception.
- No settled work is touched (book 1's printed text takes no spelling rule).
- Not in this item, for the next batch: *Bœtica*, *Ptolemeus*, *hālūcinātī*, *coll-/conl-*, *Hetruria*,
  *adventītius*, *expetiit*, *illicō*, *saccari*, *gossipina*, *Veruntamen*, *quamuis* forms.

**Apply** (on acceptance; any rows not accepted are left out): append to `rules/orthography.tsv`, one line each,
`<old>	<new>	<scope>	approved	Maffei L1 (Nathan, <date>, series-fixes item 8<letter>): Gaffiot <headword>`, for
rows a–o as in the table. Then `python -m pipeline propose maffei L1`, compare the draft word by word (expected:
the 32 words above and nothing else), and run the tests and `check maffei L1`.

**Decision:** 2026-12-21, Nathan: "Accept item 8". All 15 rows were added the same day, and propose was rerun. Two
things turned up while applying, and both are fixed:
- *quandiu*, *tandiu*, *jandiu* and *negligenda* had forms lines from the macron pass that wrote the old spelling.
  Their forms are now *quamdiū*, *tamdiū*, *jamdiū* and *neglegenda*. Gaffiot's main headwords are *quamdĭū* and
  *tamdĭū*; it also lists *quandĭū* and *tandĭū*, but not as main headwords.
- *syluis* came out *siluīs*: Gaffiot has two main headwords, *sĭlŭa* and *silva*, and `keep_v` took the u.
  `keep_v` now keeps the v when Gaffiot also heads the v spelling (test added).

The draft, compared word by word: exactly the 32 words, nothing else. Tests and `check maffei L1` ok. `HUMAN.md`
decided 14.

## 9. Eleven more spelling rows from book 1 (shared rules), and what stays

The second batch of book 1's spelling pass. Per `brief.md`, first-century-BC prose decides, Cicero above all.
Prefixes go by the classical authors, else Cicero, else the pattern (*con-* kept before *l*). Gaffiot's headword
decides where the corpus is thin or may reflect old editions. Below, "classical" means the republican, augustan,
classical and silver eras of `latin attest "<stem>*" --count` (2026-12-21), and "Cicero" means tier T2.5. Gaffiot
is cited from `latin macron` (2026-12-21).

| | Row (old → new, scope) | Evidence | Book 1 words |
|---|---|---|---|
| a | `boetic → baetic`, stem | Gaffiot *Bætĭca* (main); *baetic-* 64 classical : *boetic-* 0 | *Bœtica*, *Bœticis* |
| b | `ptoleme → ptolemae`, stem | Gaffiot *Ptŏlĕmæus* (main); *ptolemae-* 87 classical : *ptoleme-* 0 | *Ptolemeus* |
| c | `hetrur → etrur`, stem | Gaffiot *Etrūrĭa* (main); *etrur-* 258 classical (Cicero 25) : *hetrur-* 0 (neo-Latin 5) | *Hetruriæ* |
| d | `adventiti → adventici`, stem | Gaffiot *adventīcĭus* (main); *adventici-* 35 classical (Cicero 16) : *adventiti-* 0 | *aduentitias*, *aduentitios* |
| e | `gossip → gossyp`, stem | Gaffiot *gossypĭnus*; *gossyp-* 1 (silver) : *gossip-* 0 (neo-Latin 3); thin, so Gaffiot | *gossipina* |
| f | `colluvi → conluvi`, stem | Gaffiot heads *collŭvĭēs* (main); but *conluvi-* 20 classical : *colluvi-* 12, Cicero 4 : 0 (*De har. resp.* 40 among them) | *colluuie* |
| g | `collibr → conlibr`, stem | Gaffiot *collībrō*; *conlibr-* 2 (classical, one work) : *collibr-* 1 (post-classical). Thin; the pattern (*con-* kept before *l*) agrees | *collibrata* |
| h | `expetiit → expetivit`, word | as the approved *petiit → petivit* (C19: 3rd sing. *-īvit*); *expetiv-* 8 classical and 4 archaic (Cicero 7) : *expetii-* 0 (all 48 post-classical) | *expetijt* |
| i | `veruntamen → verumtamen`, word | Gaffiot *vērumtămĕn* (main); *verumtamen* 281 (T1 12) : *veruntamen* 53 (T1 0) | *Veruntamen* 4, *veruntamen* 2 |
| j | `saccari → sacchari`, word | Gaffiot *sacchărŏn* (not its main headword; the main was not seen); *sacchari* 4 : *saccari* 0, none classical. Gaffiot's spelling | *saccari* |
| k | `illico → ilico`, word | Gaffiot heads both, *illĭcō* main, *īlĭcō* not. The corpus decides against it: *ilico* 64 classical (Cicero 8) : *illico* 8 (Cicero 0), and T1 114 : 2 | *illico* 9 |

**Checked and left as they are** (no row):
- *collig-* (*colligendos*, *colligerent*): classical 450 : *conlig-* 84, Cicero 67 : 35. *collect-* (*collectio*,
  *collecto*): 202 : 42, Cicero 36 : 14. The ll stays.
- *colloc-* → *conloc-* (the approved row): classical *conloc-* 528 : 281, Cicero 176 : 101, so Cicero's usage agrees.
  The same holds for *conlaud-* (59 : 30), *conloq-* (238 : 145), *conlocūt-* (34 : 13) and *conlūstr-* (decided 12).
- *hālūcinātī* (L1.2): the classical spelling is Maffei's own, *halucin-* (4, Cicero 1), against *alucin-* (2) and
  *hallucin-* (0; neo-Latin 14). Gaffiot heads *hallūcĭnor*, but not as its main headword.
- *quinimo*, *retul-*: as item 8.

**Effect, tried before proposing:** the rules with these 11 rows were run over every word of book 1. They change 26
words, all in the last column, and nothing else. All 26 still have the old spelling in the draft. Four of them have
forms lines from the macron pass that write the old spelling and would override the rows, so their forms change too
(Apply below).

**Apply** (on acceptance; any rows not accepted are left out, with their forms lines):
- Append to `rules/orthography.tsv`, one line each, `<old>	<new>	<scope>	approved	Maffei L1 (Nathan, <date>,
  series-fixes item 9<letter>): <evidence in short>`, for rows a–k as in the table.
- In `works/maffei/data/decisions/maffei.forms.tsv`, change only the form column:
  `L1.59#1 saccari`: `saccarī` → `saccharī` (j); `L1.60#1 collibrata`: `collībrāta` → `conlībrāta` (g);
  `L1.67#1 Hetruriæ`: `Hetrūriæ` → `Etrūriæ` (c); `L1.72#1 gossipina`: `gossipinā` → `gossypinā` (e).
- `python -m pipeline propose maffei L1`. Compare the draft word by word: expect the 26 words and nothing else. Then
  the tests and `check maffei L1`.

**Decision:** 2026-12-21, Nathan: "Accept item 9". All 11 rows and the four forms lines were applied the same day.
Three things turned up while applying, and all are fixed:
- Rules had never applied to names: `propose` kept a name's printed spelling before it looked at the rules. So
  *Bœtica* and *Ptolemeus* did not change. The rule check now comes first (Maffei decided 7: names in the series'
  spelling; test `test_rule_holds_for_names`). No other name in book 1 changed.
- *Bœticis* (L1.4) had a forms line too: its form is now *Bæticīs*.
- *conluvie* came out with no macron, because no source knows that form. A forms line was added: `L1.74#1 colluuie
  conluviē`.

The draft, compared word by word: exactly the 26 words, nothing else. 69 tests pass; `check maffei L1` ok. `HUMAN.md`
decided 15.

## 10. Word division in book 1 (shared code and rules), and two leftover spellings

Book 1 prints some enclitics as separate words, and runs some phrases together that Gaffiot and the classical
authors write apart. The evidence comes from `latin attest "<words>" --count` and `latin macron` (2026-12-21);
"classical" means the republican, augustan, classical and silver eras.

**a. An enclitic printed apart joins its word: a code rule.** *que*, *ue* and *ve* are never words on their own,
so wherever the printed text has one standing after a word and a space, the reading text joins it to that word, as
the existing phrase rows *me cum → mecum* and *non ne → nonne* do. The host word first takes any approved spelling
row, and *ue* is written *ve*. Book 1 has 8: *Hercules ve* (L1.4), *partes ue* (L1.14), *quid ue* (L1.27), *haberet
ue* (L1.33), *soli que* (L1.40), *cùm que* (L1.43), *Iudæi ve* (L1.47), *de que* (L1.50). The draft would have
*Herculēsve*, *partēsve*, *quidve*, *habēretve*, *sōlīque*, *cumque* ('and when'), *Jūdæīve*, *dēque*.
- Mechanism: in `propose.phrases`, after the phrase rows, a word followed by a space and a lone *que*/*ue*/*ve*
  becomes one Word, as a phrase row's match does. Add a test. Being general, it also covers the later books.
- *ne* is left out: book 1 has it alone some 20 times as the conjunction *nē*. Its one enclitic case is (b).

**b. `vera ne → verane`, phrase row** (L1.50: *haud plane certus vera ne afferret*, 'not quite sure whether he
brought true reports'). As the approved *nec ne*, *non ne*. *verane*: 14 hits, classical 7, Cicero 2.

**c. Words written apart** (word rows; the new form holds a space, as *septimodecimo → septimo decimo* does):

| Row | Evidence | Book 1 |
|---|---|---|
| `idest → id est` | *id est* classical 780 (Cicero 221) : *idest* 0 (post-classical 167 only) | L1.65 (3 others printed apart) |
| `indies → in dies` | *in dies* classical 181 (Cicero 16) : *indies* 0 | L1.32 (3 others printed apart) |
| `quippequi → quippe qui` | *quippe qui* classical 61 (Cicero 15) : *quippequi* 0 | L1.24 |
| `operaepretium → operae pretium` | *operae pretium* classical 51 (Cicero 8) : *operaepretium* 0 | L1.67 (once printed apart) |
| `operaepretio → operae pretio` | *operae pretio* 1 (post-classical) : 0; as *operae pretium* | L1.54 |

**d. `siquis → si quis`: your call.** Gaffiot heads *sīquis* as one word. The classical texts write it apart
706 : 118 (Cicero: *si quis* 177, *siquis* 0), and Maffei prints *si quis* twice (L1.1, L1.8) and *siquis* once
(L1.64). The brief says "Joined where Gaffiot joins them", but I haven't seen whether Gaffiot's entry advises
joining or only lists the joined form. Recommended: apart, on the corpus and for one form in the book.

**e. Two spellings the earlier batches missed** (word rows, as the approved *tanquam* and *unquam*):
`quanquam → quamquam` (Gaffiot: *quamquăm* main, *quanquăm* not; classical 1,615 : 67, Cicero 472 : 0) and
`nunquam → numquam` (Gaffiot heads *numquam*; classical 2,050 : 160, Cicero 699 : 7). One each in book 1 (*quanquam*
L1.50, *nunquam* L1.3); the other 8 *quamquam* and 5 *umquam* are already right.

**Checked and left:**
- *nullidum* (L1.18) is Gaffiot's *nūllusdum* 'none yet' (plural *nūllīdum*). It is one word and the draft's
  *nūllīdum* stands, so the open question in the notes is answered.
- *se se* is already *sēsē* (all 8).
- *in primis* and *quo minus* / *quominus* stay as printed. *quō minus … eō* (L1.42) is two words in its sense.
- *refe rat* (L1.49) only looked like two words in my search: the printed text has a hyphenated line break.

**Effect, tried before proposing:** the rows of c–e (with d) change 8 words in book 1 and nothing else (tried on
every word). (a) and (b) join 9 pairs. The expected draft change is these 17 and nothing else.

**Apply** (on acceptance; any part not accepted is left out):
- (a) the code in `pipeline/propose.py` (`phrases`) with a test;
- (b), (c), (d), (e): rows appended to `rules/orthography.tsv`, status approved, noted `Maffei L1 (Nathan, <date>,
  series-fixes item 10<letter>)` with the evidence above;
- then `python -m pipeline propose maffei L1`. Compare the draft word by word: expect the 17 and nothing else. Run
  the tests and `check maffei L1`.

**Decision:** 2026-12-21, Nathan: "Accept item 10" (with *siquis* written apart, as recommended). Applied the
same day:
- (a) `propose.enclitic`, called from `phrases` (test `test_lone_enclitic_joins`);
- (b)–(e): nine rows in `rules/orthography.tsv`.

Seven forms lines from the macron pass named the words before the change, so they were moved to the new words with
their decisions kept: *soli* → *solique* (*solīque*), *vera* → *verane* (*vērane*), *de* #2 → *deque* #1 (*dēque*),
and *quippequi*, *indies*, *operæpretio*, *siquis* given forms written apart (*quippe quī*, *in diēs*, *operæ pretiō*,
*sī quis*).

The draft, compared word by word: exactly the 17 changes, nothing else. 70 tests pass; `check maffei L1` ok.
`HUMAN.md` decided 16.

## 11. Layout and punctuation: the rules, the decisions file and the pass (shared code and docs)

No code yet sets a reading text's punctuation, capitals, quotation marks or paragraphs (`propose` keeps the
printer's). Florence's punctuation is far from modern practice:
- semicolons end subordinate clauses (L1.1 *gubernantur;* closes a relative clause);
- commas stand between a subject and its verb (*Nihil est enim, cælestī …*);
- a capital follows a semicolon (*Dīvīnæ prōvidentiæ*);
- lower case follows a full stop (L1.5 *sublātō. punget*).

So almost every sentence of book 1 changes. This item proposes how.

**a. The rules: Castellio's `docs/style-rules.md` §2, adapted.** `brief.md` (Layout and punctuation) already points
to Castellio's rules (decision 91 there, the rulings C96–C101). They are rules for Latin prose and carry over as they
stand: 2.1 full stops, questions, exclamations; 2.2 colons; 2.3 semicolons; 2.4 commas; 2.5 capitals; 2.6 quotation
marks. The biblical parts are dropped: the NRSVue and BSB, *Jōva*, the persons of God. Paragraphs (2.7) take the
order of evidence `brief.md` gives for a work outside the Bible:
1. the Latin's turns;
2. Florence's own paragraphs (`text/orig/`) and the section cuts, which are fixed;
3. no paragraph over about 250 words, and a new paragraph at each change of speaker.

The adapted rules go in this repo as `docs/style-rules.md`, with Maffei's own sentences as examples, as `brief.md`
asks once a division has been read. Two more points need a rule:
- **Abbreviation dots.** The print writes *-que* as *q.* (*implexisq.*). The printed text writes it out, and the dot
  goes where the sentence needs it: kept as a full stop only where a sentence ends.
- **Capitals.** A capital the printer set after a semicolon or colon is lowered unless the word is a name or *Deus*,
  as 2.5 says.

**b. The decisions file: `works/maffei/data/decisions/maffei.layout.tsv`**, with header `id	text	note`, one row per
section (`L1.12`), as Castellio's had one per verse:
- **`text`** is the section's reading text without macrons. It has the modern punctuation, capitals and quotation
  marks, with `¶` where the section is split into a new paragraph.
- **`note`** gives the calls with the rules' numbers, and marks the uncertain ones **edge**.
- **The words must be the draft's words in order** (compared without marks; the case of a first letter may differ).
  Otherwise propose refuses the row.
- A section with no row keeps the printer's punctuation, so the pass can go section by section.

**c. The code.** After the macrons, `propose` applies each section's row:
- it takes the draft's words, so the macrons stay;
- it takes everything between the words, and each word's first-letter case, from the row;
- it splits the section into paragraphs at `¶`.

Tests would cover a word mismatch (refused), a paragraph split, and quotation marks round a speech. The review items
show the section as it will read.

**d. The pass**, as for the macrons: one reader per review file (21), launched one at a time within the usage pacing.
Each gets a brief with these rules and writes its sections' rows and an edge list; I check each before the next. The
edge calls come to you at the gate. My estimate is about as much usage as the macron pass.

**Pilot: L1.1 by hand** (draft first, then the row's text with the macrons kept, to show what changes):

> *Draft (the printer's marks):* Æternæ mentis nūmen, atque cōnsilium, quō ab ipsīs mundī prīmōrdiīs ūniversa
> pariter et singula gubernantur; fidē potius et silentiō venerandum, quam argūmentīs ac disputātiōnibus
> indāgandum, jūre præcipiunt sapientēs virī. Nihil est enim, cælestī rērum omnium dispēnsātiōne, vel propter
> ipsīus vim atque cōnstantiam inlūstrius, vel propter hūmānī lūminis imbēcillitātem obscūrius. Vērumtamen, quoad
> hominī speculārī fās est, quantumque valet mortālis tarditās ex ipsīs dumtaxat rērum ēventīs exīstimāre; Dīvīnæ
> prōvidentiæ ratiō vidētur ejusmodī, ut ingentium operum quæ mōlītur, multō ante fundāmenta jaciat; eaque per
> occultās causās, et incrēmenta latentia, sēnsim ad tēctum fastīgiumque perdūcat. Id adeō, sī quis animum
> advertat, jam inde ex ultimā veterum annālium memoriā facile intelleget.
>
> *Proposed:* Æternæ mentis nūmen atque cōnsilium, quō ab ipsīs mundī prīmōrdiīs ūniversa pariter et singula
> gubernantur, fidē potius et silentiō venerandum quam argūmentīs ac disputātiōnibus indāgandum jūre præcipiunt
> sapientēs virī. Nihil est enim cælestī rērum omnium dispēnsātiōne vel propter ipsīus vim atque cōnstantiam
> inlūstrius, vel propter hūmānī lūminis imbēcillitātem obscūrius. Vērumtamen, quoad hominī speculārī fās est,
> quantumque valet mortālis tarditās ex ipsīs dumtaxat rērum ēventīs exīstimāre, dīvīnæ prōvidentiæ ratiō vidētur
> ejusmodī, ut ingentium operum, quæ mōlītur, multō ante fundāmenta jaciat eaque per occultās causās et incrēmenta
> latentia sēnsim ad tēctum fastīgiumque perdūcat. Id adeō, sī quis animum advertat, jam inde ex ultimā veterum
> annālium memoriā facile intelleget.

The calls:
- *gubernantur;* → *,*: the relative clause closes (2.4).
- No comma in *nūmen atque cōnsilium*, *causās et incrēmenta latentia* (two nouns, one verb), before *quam* of the
  comparison, or between *indāgandum* and its verb (2.4, no comma).
- *enim,* → *enim*: no comma between the verb and its ablative of comparison.
- *exīstimāre;* → *,*: the *quoad*/*quantum* clauses close before the main clause (2.4).
- *Dīvīnæ* → *dīvīnæ* (2.5).
- *operum, quæ mōlītur,*: the relative clause is marked off (2.4).
- *jaciat; eaque* → *jaciat eaque*: two verbs of one *ut* clause, one subject (2.4). **Edge:** a comma could stand
  there.

The row would be `L1.1` with that text without macrons. One paragraph, as printed.

**Apply** (on acceptance):
- (a) write `docs/style-rules.md` (the adaptation above);
- (b) and (c): the code in `pipeline/propose.py` with tests, and the file with L1.1's row;
- (d) run the pass, file by file, each file's rows checked by `propose` and by me.

**Decision:** 2026-12-21, Nathan: "Accept item 11". Applied the same day:
- (a) `docs/style-rules.md` written.
- (b) `works/maffei/data/decisions/maffei.layout.tsv` holds L1.1's row, the pilot as shown.
- (c) `propose.load_layout` and `apply_layout`. A changed separator keeps its printed form for the review's old side,
  and a `¶` becomes a paragraph token written `</p> <p>` in the Apply lines. Tests: `test_layout_row`,
  `test_layout_row_with_other_words_is_refused`, `test_layout_review_lines_apply`; 73 pass.

The draft changed in L1.1 only (compared line by line); `check maffei L1` ok. (d), the pass, runs next, within the
pacing. `HUMAN.md` decided 17.

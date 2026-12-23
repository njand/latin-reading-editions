# Maffei: macron stem rules (proposals)

Work rules for a stem's quantities that the lexicon gets wrong in every form, so they need not be decided one
occurrence at a time in `data/decisions/maffei.forms.tsv`. Each item has Apply lines and a Decision line.

## 1. *Lūsītān-* (Lusitania, Lusitanus, Lusitanicus), the whole work

**The problem.** Book 1 has 93 words on this stem; the draft of 2026-12-21 (propose after the macron pass) gives
them three ways:

| Draft stem | Words | How |
|---|---|---|
| Lūsītān- | 39 | forms lines in L1.4, L1.8, L1.10, and the tool's stem (from Wiktionary) for *Lūsītānia/-niā* |
| Lūsitān- | 42 | the tool's stem from Morpheus (M) for *Lusitanus*: *Lūsitānīs* 14, *Lūsitānī* 9, *Lūsitānō* 5, *Lūsitānōrum* 4, *Lūsitānum* 4, *Lūsitānus* 3, *Lūsitānōs* 2, *Lūsitānā* 1 |
| Lusitan- (unmarked) | 12 | *Lusitanic-*: forms lines that decide the ending and leave the stem "for the work rule" (L1.12, 13, 14, 19, 20, 35, 37, 41, 47, 52, 68) |

(The printed text has 88 matches for *Lusitan* when searched as unbroken text. The other 5 are words split across
a line break, *Lu-sitanicę* and the like, so all 93 are counted in the draft.)

**Evidence seen** (`python -m pipeline latin macron`, 2026-12-21):
- Gaffiot: **Lūsītānĭa**, æ [freq 13]: long ū, long ī, long ā.
- Wiktionary (W): *Lūsītānia*, *lūsītānus*, *lūsītānicus* ("Portuguese, Lusitanian"), the same three longs.
- Morpheus (M): *Lūsitānia*, *Lūsitānus*, with a short second i. This is the only source against the long ī, and
  it is the source of the 42 *Lūsitān-* words.
- The corpus (`latin attest Lusitania`): 37 hits, classical among them (Cicero *ad Fam.* X; Caesar *BC* I).
  This shows the word is classical. It says nothing about the quantities, which come from the dictionaries above.
- Not seen: Gaffiot's own entries for *Lūsītānus* and *Lūsītānicus*. The tool shows only the *Lūsītānia*
  headword. The rule extends that headword's quantities to the stem, as the macron brief already does for other
  stems that share an origin.

**Proposal.** One work rule: every word that begins *Lusitan-* is marked *Lūsītān-*, whatever its source, with the
ending as decided (lexicon, forms line or context). Books 2–16 will have many more of these words: the series'
subject is the Portuguese in the Indies.

**Mechanism** (a change to `pipeline/`, so it needs your OK and goes through the tests):
- A new file `works/maffei/data/rules/macrons.tsv` with header `stem	form	status	note`. The spelling loader
  already reads every `*.tsv` in `data/rules/`, so the file gets its own name and loader. `spelling.rule_rows`
  would then skip `macrons.tsv`.
- In `propose.py`, after each word is marked (forms line included): if the folded word begins with an approved
  row's stem, the marked form's first `len(stem)` letters are replaced by the row's form, keeping a capital.
- A test (`Lūsitānīs` → `Lūsītānīs`, `Lusitanicæ` → `Lūsītānicæ`, a forms line's form also corrected), and
  `L1-propose.md` would list the words the rule changed.
- The forms lines stay as they are. They decide the endings (*Lusitanicā* abl., *Lūsītānia* nom.), and the rule
  then sets their stem. Their notes "stem left for the work rule" stay accurate.

**Apply** (once the code is in):
- Create `works/maffei/data/rules/macrons.tsv`:
  ```
  stem	form	status	note
  lusitan	lūsītān	approved	Gaffiot Lūsītānĭa; Wiktionary lūsītānus, lūsītānicus; Morpheus's short ī overruled (macron-stems.md 1)
  ```
- Rerun `python -m pipeline propose maffei L1`: the 54 words not yet *Lūsītān-* become *Lūsītān-*, and nothing else
  changes (to be checked by diffing the draft).

**Decision:** Accepted (Nathan, 2026-12-21: "Accept item 1"). Applied the same day: `data/rules/macrons.tsv` created as
above; `propose.load_stems`/`apply_stems` (test `test_stem_rule`, 68 tests pass); `spelling.rule_rows` skips
`macrons.tsv`. Propose rerun: 54 words changed, all on the stem, nothing else in the draft (compared word by word);
`L1-propose.md` counts them. `check maffei L1` ok. Recorded as `works/maffei/HUMAN.md` decided 8.

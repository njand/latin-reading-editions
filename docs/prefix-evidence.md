# Prefix spellings: Gaffiot's headword for near ties, on corrected counts

**Superseded** 2026-12-29 by `prefix-familiar.md`: familiar spellings throughout (Nathan).

*2026-12-29, on Nathan's "Draft them", after the Castellio Bible's decision 163 (2026-12-28: "If it's a near tie, I maybe want to prefer Gaffiot's head word"; "Accept all four"). Accepted and applied 2026-12-29 (Nathan: "Accept all"; `HUMAN.md` decided 26).*

**Decision (the rule and the rule rows):** accepted (Nathan, 2026-12-29: "Accept all")

## Why

The series copied the Bible's prefix rules on 2026-12-21 (`rules/orthography-import.md`). They rested on a survey that read "post-classical" as "classical" in 168 of its 906 counts, and took Cicero from a list of the top eight authors, so his "0" could be false. The Bible recounted all 453 stem pairs (`../biblia-castellionis/data/review/assimilation-gaffiot/stems-corrected.tsv`) and changed its rule.

## The rule

A clear classical majority (two to one or more, 20 hits or more) decides, unless Cicero clearly prefers the other; else a clear majority in Cicero (two to one, 10 or more). **New: where neither is clear and both spellings are really attested, Gaffiot's headword decides**, not the pattern. The pattern still decides where the evidence is sparse but one-sided; with no real evidence, Gaffiot again. A verb is judged with all its forms together.

## What it changes in the settled works: 197 words

A, 156 (near ties); B, 28 (the corrected counts are clear the other way); C, 13 (spellings that differ from the rest of the series). The words are in `works/<work>/data/review/prefixes-2026-12-29.md`, each section with its own decision line.

| | Word | Now | Classical, now : proposed | Cicero | Gaffiot heads | Words |
|---|---|---|---|---|---|---|
| A | *colloquor* | *conl-* | 272 : 158 | 41 : 23 | *collŏquor* | 75 |
| A | *collātus* | *conl-* | 209 : 145 | 27 : 19 | *collātus* | 24 |
| A | *adrogāns* | *arr-* | 73 : 126 | 29 : 57 | *adrogāns* | 19 |
| A | *colluviēs* | *conl-* | 20 : 12 | 4 : 0 | *collŭviēs* | 12 |
| A | *collīdō* | *conl-* | 11 : 20 | 1 : 0 | *collīdō* | 7 |
| A | *submergō* | *summ-* | 19 : 23 | 0 : 2 | *submergō* | 6 |
| A | *illaqueō* | *inl-* | 2 : 3 | 1 : 0 | *illăqueō* | 4 |
| A | *adtrectō* | *att-* | 11 : 8 | 4 : 1 | *adtrectō* | 4 |
| A | *collūdō* | *conl-* | 15 : 9 | 6 : 0 | *collūdō* | 3 |
| A | *irrigō* | *inr-* | 49 : 28 | 3 : 2 | *irrĭgō* | 2 |
| B | *alligō* | *adl-* | 44 : 265 | 17 : 12 | *adlĭgō* | 17 |
| B | *adnexus* | *ann-* | 2 : 28 | 2 : 2 | *adnexus* | 8 |
| B | *inlacrimō* | *ill-* | 4 : 35 | 1 : 2 | *illăcrĭmō* | 3 |
| C | *aspīrō* | *adsp-* | 35 : 39 | 10 : 11 | *aspīrō* | 6 |
| C | *conlābor* | *coll-* | 19 : 76 | 0 : 0 | *collābor* | 3 |
| C | *inlīberālis* | *ill-* | 5 : 13 | 4 : 8 | *illībĕrālis* | 2 |
| C | *inliciō* | *ill-* | 10 : 48 | 0 : 4 | *illĭciō* | 2 |

- *colluviēs*, *illaqueō* and *collūdō* are not in the Bible's list; these were counted for this file. *Conluvi-* was approved for Maffei (series-fixes 9f) on the same 20 : 12, before near ties went to Gaffiot.
- *aspīrō* is the rule already (`adspirant → aspirant` and others); six forms had no row.
- *inlīberālis* rests on Cicero alone, just at two to one (8 : 4). Gaffiot heads *illīberālis*.
- *collūdō* is counted with *collūsiō* and *collūsor*. The rule `collus → conlus`, meant for *conlūstrō*, had caught them.

**Checked and left alone:** every other compound of *ad-, con-, in-, ob-, sub-* in the five works, 376 stems with the Bible's counts and the doubtful ones of 136 that had none. Among them: *conlocō* and *conlaudō* (Cicero, narrowly), *summittō*, *summoveō*, *adliciō*, *adfluō*, *subripiō* (Gaffiot heads both), *inrīdeō* (88 : 28), *inligō* (53 : 14), *inlābor* (31 : 5), *inrevocābilis* (16 : 5), *irreverenter* (3 : 7). *Illigauerant* in the note at Maffei L16.74 quotes the printed editions, and *Collabitæ* in the note at Rossi Ex.159 is a name.

## Rows of `rules/orthography.tsv`

`docs/prefix-rules-changes.tsv` lists the rows to reject and to add. Section D there touches no settled word: *irremediābilis*, *submoneō*, *allēgoria*, for later works.

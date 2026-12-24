# Slips in settled books, found while editing the later ones (proposals)

*Prepared 2026-12-23. All six items approved and applied the same day.*

## 1. *actīs* → *āctīs*, "driven" (2.38, 3.40)

The participle of *agō* has a long first vowel: Gaffiot *āctum*, and the books write *āctum*, *āctæ*, *exāctīs*, *coāctī* everywhere else. *actīs* belongs to *acta*, "shore".
Found by the editing of book 6.

**Apply:** in `text/L2.xml`, `in fugam actīs` → `in fugam āctīs`; in `text/L3.xml`, `in oppidum actīs` → `in oppidum āctīs`; in `data/decisions/maffei.forms.tsv`, the forms of
`L2.38#1 actis` and `L3.40#1 actis` to `āctīs`.

**Decision:** 2026-12-23, Nathan: "Approve the fixes". Applied.

## 2. *Līber* → *Liber* in the headings of books 2 and 3

*Līber* is "free"; "book" is *Liber*, as book 1 has it. It shows in the published PDF and EPUB as *LĪBER SECUNDUS* and *LĪBER TERTIUS*. Books 4–11 are right in their drafts. **Recommended: fix, and bring out a corrected
release.** The heading will then stand on two lines, as the builder intends.

**Apply:** in `text/L2.xml`, `Historiārum Indicārum Līber Secundus` → `Historiārum Indicārum Liber Secundus` (twice: title and heading); in `text/L3.xml` the same for `Līber Tertius` (twice). Append to
`data/decisions/maffei.forms.tsv` `L2.0#1 LIBER Liber` and `L3.0#1 LIBER Liber`.

**Decision:** 2026-12-23, Nathan: "Approve the fixes". Applied.

## 3. *miserat* → *mīserat*, "had sent" (2.20 twice, 2.50)

From *mittō, mīsī* (Gaffiot). *Miserat* would be from *miserō*. Books 1 and 2 have *trānsmīserat*, *prōmīserat* and *mīserit*.

**Apply:** in `text/L2.xml`, `Caprālī subsidiō miserat` → `… mīserat`; `opprimendōs celeriter miserat` → `… mīserat`; `suīs labōrantibus miserat` → `… mīserat`; the same in the forms rows.

**Decision:** 2026-12-23, Nathan: "Approve the fixes". Applied.

## 4. *Gōanōs* → *Gōānōs*, "the people of Goa" (3.19)

The suffix is *-ānus*, and the decision already said *Gōānōs*; a fault in the code dropped the second mark (now fixed). Books 4–11 have *Gōān-*.

**Apply:** in `text/L3.xml`, `apud Gōanōs` → `apud Gōānōs`.

**Decision:** 2026-12-23, Nathan: "Approve the fixes". Applied.

## 5. *eique* → *eīque*, "and to him" (3.6)

*Eī* is long in books 1–3 when it stands alone, and book 10 has *eīque* twice.

**Apply:** in `text/L3.xml`, `eique præfēcit` → `eīque præfēcit`, and the forms row.

**Decision:** 2026-12-23, Nathan: "Approve the fixes". Applied.

## 6. Book 11's printed text: *re / rum* is one word (11.79)

*in summa re* stands at a line's end and *rum omnium* begins the next, with no hyphen. It was transcribed as two words. The sense needs *rērum*. The page was looked at again before applying: *re* ends the line, no hyphen, and *rum omnium* begins the next.

**Apply:** in `text/orig/L11.xml`, join the word across the line as elsewhere: `in summa re` + line break + `<lb/>rum omnium` → `in summa re<lb break="no" rend="none"/>rum omnium`; the same in the read lines; then in the
layout row L11.79 `re rum` → `rerum`.

**Decision:** 2026-12-23, Nathan: "Approve the fixes". Applied.

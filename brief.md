# Editorial brief

The rules every work in the series follows. **Approved 2026-12-21 as drafted** (`HUMAN.md` decided 8); he approves each later change to
this file. A work's own exceptions go in
its `HUMAN.md` and `data/rules/`, never by changing a rule here.

Each rule comes from the Castellio Bible's `brief.md` and `HUMAN.md` (its decision numbers are given as "C" plus the
number, e.g. C58). Each was checked for Latin outside the Bible: **Check** says what was changed and why, or what
still has to be tested against a work's own text in phase 2. No work's text has been read yet, so no rule has been
tested against one. Castellio's rules that concern only the Bible are listed at the end with the reason they were
left out.

## The text

- **Base edition, per work.** Each work has one base edition, chosen with the evidence of its survey and recorded in
  its `HUMAN.md` (C1, C15, C24). Its text as printed is the printed text. Where another printing differs in more
  than spelling, the difference is recorded as a variant with both readings; the reading text keeps the base
  edition's words unless a change is proposed with its evidence: a misprint against the sense, or a reading from a
  printing with a better claim to the author's text (for example one revised in the author's lifetime). Scans of
  other printings still serve to correct OCR.
  *Check:* the Bible's bases were chosen book group by book group; a work in the series may need the same (Busbecq's
  letters I–II exist in printings that letters III–IV do not, `works/busbecq/HUMAN.md` B1).
- **The author's words are kept.** The reading text normalizes spelling and adds macrons, punctuation and layout;
  it never replaces a word with a more classical one. Post-classical and Neo-Latin words, coinages, and Latinized
  names of offices, peoples and things stay as the author wrote them (C, brief: the later editions' *baptīzō* and
  *angelus* kept).
  *Check:* more needed outside the Bible. A sixteenth-century author writes many words no classical author used
  (botany, Ottoman offices, firearms); this rule keeps them, and the spelling and macron rules below say how they are
  treated.
- **Notes: brief, in Latin, few** (C53, C56, the 2026-11-18 form rules, Nathan's ruling of 2026-11-19 on minor
  notes): a one-line footnote after the word it explains; fixed formulas, defined once in the front matter and never
  varied; words written out, not abbreviated (the readers are learning Latin); classical idiom preferred; no
  modern opinions, no cross-references beyond a citation of another section as *division.section*; only what
  matters to the reader's understanding of what happens or what is argued.
  *Check:* changed. Castellio's notes recorded where he departed from the Greek or Hebrew; a work with no original
  behind it needs other notes. What each work's notes are for (identifying people and places, a foreign word, a
  passage the author revised between printings) is decided in its `HUMAN.md` (Busbecq B5). Whether the notes stay
  in Latin is part of that decision: a note naming an Ottoman official may be clearer in English, but the series'
  readers are learning Latin, so the recommendation is Latin.
- **The author's own apparatus** (headings, marginal notes, dates and places at a letter's head or foot) is read in
  phase 1 and kept in the printed text. In the reading text, the author's headings and a letter's opening and
  closing stay; marginal notes become notes only where the work's `HUMAN.md` says so.
- **The printers' apparatus** (running heads, catchwords, signatures, a printer's chapter summaries, indexes,
  prefaces by printers or later editors) is not printed in the reading text or the printed text (C50, C67). Prefaces
  and dedications by the author belong to the work and are read with it, unless the work's scope (its `HUMAN.md`)
  leaves them out.
  *Check:* new as a general rule; Castellio decided it for chapter summaries only. Which pieces of a printing are
  the author's has to be settled per work from its survey (`editions.md`).

## The printed text

The text of the base edition as printed, the second layer every work publishes beside the reading text (C57, C58,
C61, C67, C75, C76).

- The words exactly as printed: spelling, u/v and i/j, æ and œ, capitals, accents (*verò*, *quòd*, *à*), punctuation,
  misprints and word division as the page has them; the author's inconsistencies and the printer's misprints are
  never normalized.
- s for ſ; abbreviations written out (*&* → *et*, *q;* → *-que*, a tilde → *m* or *n*).
- The printer's own paragraphs; no macrons, no reading-text spelling, punctuation or quotation marks.
- A drop capital's word is set as a normal capitalized word.
- Once approved, it is never rewritten by code; a misreading found later is a proposal against it, corrected in the
  read lines in the same step.
- *Check:* unchanged. Sixteenth-century printings may use more abbreviations and contractions than 1738 did (to see
  in the survey); each new kind is written out by the same rule and listed in the transcription summary.

## Orthography: Gaffiot 2016

- **j for consonantal i, u and v distinguished, æ and œ written as ligatures** for the diphthongs; separate
  syllables apart (*āer*, *coēmptus*). j wherever it is pronounced, so in the compounds of *jaciō* (*ējiciō*,
  *abjiciō*), not Gaffiot's *ēiciō* (C16, C17).
  *Check:* holds for any Latin. Greek loanwords follow the same rule (*œconomia*, *Phœnīcē*).
- **Classical spellings as Gaffiot heads them** (*cælum*, *arcessō*, *temptō*, *contiō*, *umerus*, *condiciō*,
  *quidquid*, *quattuor*, *cum* not *quum*, *epistula*, *sollemnis*, *causa*, *intellegō*) (C18, C37, C41, C42, C51,
  C79).
  *Check:* holds. Two results to expect in a sixteenth-century text: *epistula* (C51) reaches Busbecq's own title,
  which the reading text would write *Epistulæ* and the printed text keeps as printed (`works/busbecq/HUMAN.md` B7);
  and humanist printers wrote the same *quum*, *tentō*, *conditiō* the Bible's printers did, so the existing rules
  should do most of the work.
- **Where spellings vary, first-century-BC prose decides, Cicero above all**, by corpus counts (`pipeline latin attest
  --count`); where the counts are near even or too thin, the spelling most consistent with the other choices; where
  the corpus may reflect outdated editions, Gaffiot's headword (C18, C42).
- **Verb forms by republican prose, form by form**: the *-īv-* perfects (3rd singular *-īvit*, short forms elsewhere,
  the 3rd plural by verb) (C19); the perfects of *eō* and its compounds (*-iī*, *-iit*, *-iērunt*, contracted *-īstī*,
  *-īsse*) (C26, C51); *-āstis* (C26).
- **Prefixes by the classical evidence** (C89, replacing C37's *ad-* and widening C81, C86, C87; amended by C163 and
  `HUMAN.md` decided 26): each compound of *ad-*, *con-*, *in-*, *ob-*, *sub-* as the classical authors mostly spell
  it, else as Cicero does; else, where both spellings are really attested, under two to one, as Gaffiot heads it
  (*colloquium*, *collātus*, *adrogāns*, *submergō*); else, where the evidence is sparse but one-sided, by the
  pattern, and with no real evidence as Gaffiot heads it again. A verb is judged with all its forms together
  (`docs/prefix-evidence.md`). The pattern: (*ad-* kept before *f, g, l, n, q, s* + vowel, *st*, assimilated before *c, p, r, sp, sc, t*; *con-* kept
  before *l*, assimilated before *m, p, b, r*; *in-* kept before *l, r*, assimilated before *m, p, b*; *ob-*
  assimilated; *sub-* assimilated but before *r*). A new word follows its stem's row.
- **Classical number forms** in the reading text (*ūndēvīgintī*, not *novemdecim*); the printed text keeps the
  print's (C70). Numerals the base edition prints in figures stay figures (C94).
- **Single forms by Golden Age usage**: *dextr-* (C59), *decuma* (C60), *ānulus* (C71), *sæp-* (C18 as applied in
  the audits).
- **Words Gaffiot advises writing apart are written apart**: *sē ipsum*, *tē ipsum*, *tēmet ipsum* (C51, C73); *eō
  usque* (C80); *n* before *d* in *eundem*, *quendam* (C52). Joined where Gaffiot joins them: *hujusmodī* (C73),
  *quousque* (C80); an enclitic *-ne* joined to its word (*Isne*, *sapiēnsne*; C129, C139).
- **Capitals**: a capital begins every sentence (after `?` and `!` too) and every proper name and adjective made from
  one (*Turcicus*, *Germānī*); *Deus* capital for God (C20, C91).
  *Check:* changed. Castellio's capitals for the persons of the Trinity and Christ's titles (*Pater*, *Fīlius*,
  *Servātor*) are left out as Bible-specific. Titles of rank (*imperātor*, *rēx*, *bassa*) stay lower case unless
  they stand as a name: to test on Busbecq's text and settle in phase 2.
- **Names: one form per person and place within a work** (C46, C88), the author's most frequent form, decided once
  in the work's names list; the printed text keeps every form as printed. A name with a classical form takes it
  where the author uses it (*Byzantium*); a name with none keeps the author's spelling.
  *Check:* changed. Castellio's rule took the Old Testament's form across both Testaments; outside the Bible the
  author's own most frequent form is the obvious base. Where the author deliberately uses two forms (as Castellio
  kept Sasbasar's three in 3 Esdras, C94, because they were the author's from his source), both are kept and noted.

## Macrons

- **Every long vowel, including hidden quantities; not vowels long only by position.**
- **Gaffiot decides stems and hidden quantities; Wiktionary and Macronizer decide endings.** Where the sources
  disagree, flag it.
  *Check:* extended (Nathan, 2026-12-27). An unmarked vowel in Gaffiot before a vowel or a single consonant is not "short":
  the other sources, verse and the word's formation decide it. Common words whose stem needs a rule are in
  `rules/macrons.tsv`, for every work, with the evidence in `docs/vowel-evidence.md`; a work's own file holds its names.
- **Final -i** short in *mihi, tibi, sibi, ubi, ibi* (and *mihique, tibique, sibique, mihimet, sibimet*), *nisi, quasi,
  cui*, *sīcuti*, *utinam, utique, ubinam, ubivīs, ubicumque, alicubi, sīcubi, nēcubi*; long in *utī* (the
  conjunction), *velutī*, *ibīdem, ibīque, ubīque* (C141).
- ***usque*** with a short u (*adusque*, *hūcusque*, *quousque*; *eō usque*) (C80); ***quandoquidem*** with the o
  unmarked (C40).
- **Homographs** (*venit/vēnit*, *-a/-ā*, *hic/hīc*, *hoc/hōc*, *-us/-ūs*, *solum/sōlum*) are decided per section from
  the syntax and the sense, into `data/decisions/<work>.forms.tsv`, and the length-only homographs get a second pass
  of their own (C146).
  *Check:* changed. Castellio took the Hebrew or Greek tense or case as evidence; a work with no original behind it
  has the syntax and, as evidence of the sense only, a translation where one exists.
- ***Maria*** (the name) has a short *i* (Castellio decision 161; Nathan, 2026-12-27).
- **Names** (C52, C82, C83): Gaffiot's marks first; then the Greek's long letters (η, ω, ει) for a name from Greek; then
  another dictionary that marks the word. A name no source marks takes its quantities, in this order (Nathan,
  2026-12-22, root `HUMAN.md` decided 18): (1) the vowel length of the language it comes from, if that language
  marks length (Arabic, Persian, Sanskrit, Pali, Malayalam, Tamil …), from a source read; (2) Latin's own tendencies
  (*-ānus*, *-ēnsis*, *-īnus* and the like); (3) the stress of the name in the modern languages (Portuguese,
  Spanish, Italian), a stressed penult taken as long. Where none of the three gives an answer, the stem is left
  unmarked, with only the endings Latin morphology fixes (*-ō*, *-ā*, *-īs*) marked. The names list records which
  step decided each name and what was read (*Ceilānum*: Portuguese *Ceilão*, stressed there, and *-ānum*).
  *Check:* changed. Castellio's last step, the Hebrew vowels, is dropped; it applied to biblical names only; step
  (1) takes its place for any language that marks length. Names in a work like Busbecq's (Turkish, Hungarian,
  Persian) go through the same three steps; the work's names list records each call (`works/busbecq/HUMAN.md` B7).
- **Words no dictionary marks** (Neo-Latin coinages, Latinized foreign words): the stem unmarked unless a dictionary
  or a classical analogue marks it; endings by morphology; each listed for review once, in the work's names and words
  list.
  *Check:* new. The Bible had few such words; a sixteenth-century work will have many (proposal §6).
- **Words in another language or script** (Greek in Greek letters, Turkish, Gothic, German) are printed as the base
  edition has them, with no macrons, and marked as foreign so the builders can style them. Latinized forms
  inflected as Latin are Latin.
  *Check:* new; the Bible had Greek letters only in *α et ω*. Proposed with Busbecq B4, series-wide once decided.

## Layout and punctuation

Written in the master copy (its format, `HUMAN.md` S1); every output renders them the same way.

- **Paragraphs**, with section numbers in the margin or as superscripts. The base edition's paragraphs are the
  evidence, with the turns of the Latin; a section may be divided into more than one paragraph, never merged with
  another (sections are fixed for citation, `HUMAN.md` S2). A new paragraph at each change of speaker in dialogue,
  inside a section if need be (C97).
  *Check:* changed. Castellio took paragraphs from the BSB, the NRSVue and SBLGNT; a work outside the Bible has no
  modern paragraphing to borrow, so the base edition and the sense decide.
- **Verse** quoted in prose is set as indented lines (C, brief), and in italics as a quotation (below).
- **Quotation marks** (C4, C25, C39, C65): “…” for direct speech; ‘…’ only for quotes within direct speech; reported
  discourse unmarked (indirect statements, questions and commands); words named rather than used in quotation marks
  (*“etiam”*); *inquit* set off by commas, never parentheses, the quotation closed and reopened around it.
  Before direct speech always a colon, whether or not *inquit* follows inside it (Castellio decision 161; Nathan, 2026-12-27).
  *Check:* holds. A letter is the author's own speech and is not itself quoted; a document, letter or speech
  quoted inside it is set in a paragraph of its own after its frame (C134, C150).
- **Quotations of other authors** (a classical poet, Scripture) in italics, as Castellio set quoted Scripture (C, brief
  `\qt`); the source identified in a note only where the reader needs it to follow the passage, and only from a
  source actually found.
  *Check:* changed from quotations of Scripture to quotations of any author. Humanist letters quote the classics;
  how often Busbecq does is to see.
- **A letter's salutation and closing set apart**: the heading with the addressee, the closing (*Valē*), and the
  place and date at its foot, as Castellio set the subscriptions of Paul's letters (C37).
  *Check:* new for a whole work of letters; the master's marker for it follows S1.
- **Punctuation, capitals and paragraph breaks to modern critical editions of Latin prose** (C91, with the rulings
  C96–C98 and C101; Castellio's `docs/style-rules.md`): colons only before speech, an explanation, a list or a
  title; commas by the syntax (every subordinate clause, ablative absolute, participle with words of its own,
  vocative and parenthesis marked off; none between subject, verb and object; in lists only where the members are
  single words or short phrases); a semicolon before *nam*/*enim*, or a full stop when the reason is long; no comma
  after a conjunction before a nested clause; exclamation marks only where the Latin exclaims; the author's
  parentheses kept round an aside, commas where they hold a clause the sentence needs. The printed text keeps the
  printer's marks.
  *Check:* holds; these are rules for Latin prose, not for the Bible. Castellio's `docs/style-rules.md` is to be
  adapted into this repo's `docs/` with examples from the series' own texts once a division has been read (its
  present examples are biblical).

## Left out as Bible-specific

| Castellio rule | Why it does not carry over |
|---|---|
| KJV versification everywhere (C5) | No canonical numbering outside the Bible; replaced by the reference scheme, `HUMAN.md` S2 |
| Notes on departures from the Greek or Hebrew, and their formulas (*Hebraicē*, *Cōdicēs antīquiōrēs*) (C53, C56) | No original behind the works; the note rule above keeps the form and drops the content |
| Brackets for passages not in the earliest manuscripts (C52, ruling 2C) | A textual-critical convention of the New Testament |
| ⸢ ⸣ for the KJV's Apocrypha passages (C152) | Bible only |
| Chapter summaries not printed (C50) | Kept in general form as the printers' apparatus rule above |
| Capitals for the persons of God and Christ's titles (C20) | Bible only; *Deus* capital kept |
| Names: the Old Testament's form across both Testaments (C46); Hebrew vowels for names (C82); names in *-ias* by the Christian poets' scansion | Bible only; the names rules above replace them |
| The later editions' ecclesiastical vocabulary kept | Kept in general form as "the author's words are kept" |
| The Apocrypha's scope and order (C2, C55, C93, C152) | Bible only |
| The finished chapters transcribed from 1726–27; Wikisource as a working text and its credit (C1, C54) | Particular to the Castellio project's sources; the credit rule is in `CLAUDE.md` |

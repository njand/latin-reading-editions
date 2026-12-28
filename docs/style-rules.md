# Punctuation, capitals and paragraphs in the reading text

Approved 2026-12-21 (root `HUMAN.md` decided 17; `works/maffei/data/review/series-fixes-2026-12-21.md` item 11),
adapted from the Castellio Bible's `docs/style-rules.md` §2 (its decision 91 and rulings C96–C101), which
`brief.md` (Layout and punctuation) cites. The model is the way modern critical editions of Latin prose are
punctuated (Teubner, Oxford, Loeb): marks by the syntax and the sense, not the habits of the sixteenth-century
printer. Where those editions differ, the syntactic (Teubner) practice is taken. The words never change for
punctuation's sake, and the printed text (`text/orig/`) keeps the printer's marks.

## Where the calls go

One row per section in `works/<work>/data/decisions/<work>.layout.tsv` (`id	text	note`):
- **`text`** is the section's reading text without macrons, with its punctuation, capitals and quotation marks, and
  `¶` where the section is split into paragraphs. `⟨…⟩` stands round a quotation of another author or of Scripture,
  set in italics without quotation marks (Maffei 7.38); it may not cross a `¶`. `⟦ … ⟧` stands round verse, ` / ` between
  its lines and ` // ` between stanzas; the paragraph ends before it and starts again after it.
- **`note`** gives the calls, each with its rule number (2.4, 2.5 …). A call the rules do not settle is marked
  **edge**, and the edge calls go to Nathan at the gate.

`python -m pipeline propose` takes each row's marks and capitals and keeps the draft's words with their macrons. It
refuses a row whose words differ from the draft's (compared without marks). A section with no row keeps the printer's
punctuation.

## 2.1 Full stop, question mark, exclamation mark

- A sentence ends with `.` `?` or `!`, and the next begins with a capital (2.5). Florence's lower case after a full
  stop is raised (L1.5 *sublātō. punget* → *sublātō. Punget*). Where the printer's full stop falls inside a sentence,
  a comma or semicolon takes its place.
- A question mark goes after every direct question. An indirect question takes none.
- An exclamation mark goes only where the Latin exclaims: an interjection, or an exclamation with *quam*, *quantus*,
  *quot*, *ut* 'how!' (L1.2 *Quot ante sæculīs … sēposuit!*, *Quam multīs ante annīs … passus est!*). A solemn
  statement keeps the full stop.
- An abbreviation's dot (Florence's *-q.* for *-que*, written out in the printed text: *implexisque.*) is not a
  stop. A full stop stands there only where a sentence ends.

## 2.2 Colon

Kept where it announces what follows:
- direct speech or a quotation: always the colon, whether or not *inquit* follows inside it (*ad sociōs conversus:
  “Adeste animīs,” inquit, “virī”*); commas stand only round *inquit*, and where a quotation reopens. Not where the
  quoted words are part of the narrator's own sentence;
- an explanation, reason or result that the clause before leads up to (not a reason given by *nam* or *enim*: there
  a semicolon, or a full stop when the reason is long);
- a list, or a title or inscription.

Elsewhere a colon becomes a full stop (a new action or subject) or a semicolon (two halves of one thought).

## 2.3 Semicolon

A semicolon goes between clauses closely joined in sense (a contrast, a result, a series of parallel clauses), and
between the items of a list that have commas of their own. It never goes before a clause that depends on the one
before (a relative, *ut*, *cum*, *quia*): that clause takes a comma. Florence's semicolon at the end of a
subordinate clause becomes a comma (L1.1 *gubernantur;* → *gubernantur,*).

## 2.4 Comma

**A comma marks off:**
- every subordinate clause with its own finite verb, before and after (relative clauses; clauses with *cum*, *ut*,
  *nē*, *quod*, *quia*, *quoniam*, *quandō*, *sī*, *nisi*, *dum*, *dōnec*, *postquam*, *antequam*, *priusquam*,
  *ubi*, *quamquam*, *etsī*, *licet*, *quasi*, *tamquam*, *sīcut*, *quemadmodum*, *quoad*; indirect questions).
  L1.1 *ut ingentium operum, quæ mōlītur, multō ante fundāmenta jaciat*;
- an ablative absolute, and a participle with words of its own; a bare participle or a two-word ablative absolute
  at a clause's head may stand without;
- a vocative, and a parenthetical word or clause (*inquit*, *ut inquit Ēsāiās*, *nī fallor*), on both sides;
- coordinated main clauses, each with its own verb, before *et*, *atque*, *ac*, *sed*, *at*, *aut*, *vel*, *neque*,
  and *-que* when it joins a clause; always before *sed*, *vērum*, *at*;
- the items of a series without a conjunction; *A, B et C* takes no comma before *et*;
- apposition that stands apart (a name with its description after it), but not a title that names (*rēx Jōannēs*).

**No comma:**
- between a subject and its verb, a verb and its object or complement (L1.1 *Nihil est enim cælestī rērum omnium
  dispēnsātiōne … inlūstrius*), or a phrase and the word it modifies;
- before an infinitive or an accusative and infinitive that is the verb's object;
- before *et*, *-que*, *ac*, *atque*, *aut*, *vel* joining two words or phrases that share one verb (L1.1 *nūmen
  atque cōnsilium*, *per occultās causās et incrēmenta latentia*);
- before *quam* of a comparison, unless a clause with its own verb follows it (L1.1 *venerandum quam argūmentīs …
  indāgandum*);
- after a conjunction that a nested phrase or clause follows: the nested piece is closed by a comma, not opened by
  one;
- in *et … et*, *nec … nec*, *vel … vel*, *tum … tum* lists of single words or short phrases. Long members keep their
  commas (L1.1 *vel propter ipsīus vim … inlūstrius, vel propter hūmānī lūminis imbēcillitātem obscūrius*).

Two finite verbs with one subject (*jaciat eaque … perdūcat*) are not settled by the rules: use a comma or none by
the length, and mark the call **edge**. A sentence that would chain five or six commas may take a semicolon at its
main joint.

## 2.5 Capitals

- A capital begins every sentence, direct speech, and a quotation that is a sentence; after `?` and `!` too, when a
  new sentence begins.
- No capital after a colon or semicolon, unless speech or a title begins there. Florence's capital after a semicolon
  is lowered (L1.1 *Dīvīnæ prōvidentiæ* → *dīvīnæ*).
- Names, peoples, places and their adjectives, *Deus* and *Chrīstus* keep their capitals (`brief.md`, Capitals).
  Titles and institutions keep the capital the printed text gives them (*Ecclēsia*, *Pontifex*); lowering one is
  an **edge** call. Nothing is capitalized for emphasis.

## 2.6 Quotation marks

As `brief.md` gives them:
- “…” for direct speech, and ‘…’ only for a quotation inside it;
- reported discourse unmarked;
- words named rather than used go in quotation marks;
- *inquit* is set off by commas, and the quotation closed and reopened around it.

Each quotation must open and close at the right words, nested correctly. A letter or speech quoted at length goes
in a paragraph of its own after its frame.

## 2.7 Paragraphs

The evidence, in order:
1. the Latin's turns: a new episode, time, place, voyage or argument;
2. the printed text's paragraphs and the section cuts (fixed for citation, never merged);
3. length: no paragraph over about 250 words, and none of a single short sentence unless the text sets it apart.

A paragraph never breaks inside a sentence. A new paragraph starts at each change of speaker in dialogue. Each break
inside a section is a `¶` in the row, with its reason in the note.

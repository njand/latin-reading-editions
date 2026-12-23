# Book 3: names no source marks, under the names rule (proposal)

*Prepared 2026-12-23. Accepted and applied the same day.* 15 names to mark. The rule (root `HUMAN.md` decided 18): (1) the source language's own
length; (2) Latin tendencies; (3) modern stress on the Latin penult; else unmarked. "The tool" is `python -m pipeline latin macron`; "W" is the
opening of the English Wikipedia article named, read 2026-12-23. A transliteration marked *unverified* is from general knowledge, not seen.

## 1. Fourteen names

| Name | Copies | Proposed | Step | Evidence | Confidence |
|---|---:|---|---|---|---|
| *Armuzia*, *Armuziānus* (Hormuz) | 14 | *Armūzia*, *Armūziānus* | 1 | Persian *Hurmūz* with a long *u* (unverified). W "Kingdom of Hormuz" has the spelling هرمز, without the letter for it, and Portuguese *Ormuz* | medium |
| *Zeifadinus* (the boy king) | 8 | *Zeifadīnus* | 1 | W "Sayf al-Din": *Sayf al-Dīn* | high |
| *Monomotapa* | 2 | *Monomotāpa* | 3 | W "Mutapa Empire": Portuguese *Monomotapa*; stress by its spelling | medium |
| *Turumbacum* | 2 | *Turumbācum* | 1 | the well-garden on Hormuz, Persian *bāgh* "garden" (unverified) | low |
| *Suezium* | 1 | *Suēzium* | 1 | Arabic *as-Suways*, *ay* as *ē* (unverified) | medium |
| *Solimanus* | 1 | *Solimānus* | 1 | W "Suleiman": *sulaymān* | high |
| *Idalcanem* (Adil Khan) | 1 | *Idalcānem* | 1 | W "Yusuf Adil Shah": *Adil Khan*, Portuguese *Hidalcão*; *khān* long (unverified) | high |
| *Xoarem* (Sohar) | 1 | *Xoārem* | 1 | W "Sohar": *Ṣuḥār* | high |
| *Orfazanum* (Khor Fakkan) | 1 | *Orfazānum* | 1 | W "Khor Fakkan": *Khawr Fakkān* | high |
| *Calaiatum* (Qalhat) | 1 | *Calajātum* | 1 | W "Qalhat": *Qalhāt*; *j* between vowels | high |
| *Baharenum* (Bahrain) | 1 | *Baharēnum* | 1 | Arabic *al-Baḥrayn*, *ay* as *ē* (unverified) | medium |
| *Serafinum* (a gold coin) | 1 | *Serafīnum* | 1 | W "Ashrafi": أَشْرَفِيّ, a long final *i* | high |
| *Guadalaiara* (a Castilian) | 1 | *Guadalajāra* | 3 | W "Guadalajara": Spanish [ɡwaðalaˈxaɾa] | high |
| *Barretus* | 1 | *Barrētus* | 3 | Portuguese *Barreto*, stress by its spelling | medium |

*Rosalgatum* (Ras al-Hadd) stays unmarked: W has *Raʾs al-Ḥadd* with a short *a*, against the stress of Portuguese *Rosalgate*.

**Apply:** append to `data/rules/macrons.tsv` (`stem form approved`, note *names rule, accepted for book 3 (L3-names-quantities.md)*):
`armuz armūz`, `zeifadin zeifadīn`, `monomotap monomotāp`, `turumbac turumbāc`, `suez suēz`, `soliman solimān`, `idalcan idalcān`, `xoar xoār`,
`orfazan orfazān`, `calaiat calajāt`, `baharen baharēn`, `serafin serafīn`, `guadalaiar guadalajār`, `barret barrēt`.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

## 2. *Sultanus* → *Sultānus* (3 copies here, 1 in settled book 1)

Arabic *sulṭān* has a long *a* (unverified), and *-ānus* is the Latin tendency. Wiktionary has *sultanus* unmarked, and book 1 followed it.
Recommended: mark it in both.

**Apply:** append `sultan sultān` to `data/rules/macrons.tsv`; in `text/L1.xml`, `Sultanō` → `Sultānō`.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

## Left unmarked

- Short in the source, or no evidence seen: *Adenum* (as book 1), *Mecam*, *Mascatum* (W *Masqaṭ*), *Geru*, *Merim*, *Atar*, *Quexomen*, *Larecius*, *Amis*,
  *Fartacum*, *Socotora*, *Magadaxō* (as book 1), *Quiloa*, *Sincapurānus*, *Lequiī*, *Maimames*, *Campson*, *Izufus*, *Mengus Musafus*, *Mocondes*,
  *Gnaia*, *Sabajus*, *Naubeadora*, *Calles* (Galle), *Sophi*.
- The Portuguese whose penult is closed, a diphthong or not stressed: *Almeida*, *Albuquercius*, *Acunia*, *Noronia*, *Brittus*, *Castrius*, *Lupius*,
  *Laurerius*, *Passanius*, *Barrius*, *Alvarus*.
- Endings are marked as usual. Long by the dictionaries: *Ōgyris*, *Candacēs*, *Dōrotheus*, *Ismaēlis*, *Māldīvānus* (as *Māldīvæ*).

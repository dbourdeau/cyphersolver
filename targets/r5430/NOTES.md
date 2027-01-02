# Six letters from a Milanese agent at the court of Frederick III, Graz, 16 March to 22 April 1479 (ASMi, cart. 1597 nos. 125-130; DECODE R5425-R5430)

Status: read (1 Jan 2027). 3,245 of 3,411 cipher words (95.1%) are exactly what the key gives, each letter between 90.6% and 97.2%; 14,930 cipher signs. Key state: recovered from R5430 alone and completed on the five other letters: 62 signs with a letter value and one mark for a shortened word. Thirty-one signs for names, titles and perhaps small words have no key sheet and count as holes, also where the letters make their meaning clear.

Contributed by [Andrew Aymeloglu](https://github.com/aaymeloglu) with Claude Opus 5.6.

**Earlier partial readings.** Prabal Gupta published one key for R5425 to R5430, recovered from the ciphertext alone, with partial readings of all six letters in short passages ([branicki-1757, `sforza-1597`](https://github.com/prabal-rje/branicki-1757/tree/main/sforza-1597), 13 November 2026; sign rows 19 November). His is the first break; these are the first continuous readings. The contributor says that his files were not seen before the solve (PR #6054, 2 January 2027); the review found them. His copies and key were made apart from ours, so they test the text: of the 12,963 letters that his decode shows, 11,932 (92.0%) stand in the same order in the decryptions here (longest common subsequence, each letter between 90.6% and 92.3%); with our letters shuffled it is 44% to 46%.

## The letters

Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1597 nos. 125 to 130; DECODE [R5425](https://de-crypt.org/decrypt-web/RecordsView/5425) to [R5430](https://de-crypt.org/decrypt-web/RecordsView/5430) (images with a login). This is all of catalogue 2399, sign family A. Whole letters in cipher without word division; R5425 has an account of ducats in clear near the end. R5425 and R5426 keep an address leaf.

| Text | Date | To | Cipher words | As the key gives | Holes | State |
|---|---|---|---|---|---|---|
| no. 127 (`r5427`) | 16 March | probably Cicco Simonetta | 495 | 481 | 14 | read |
| no. 128 (`r5428`) | 16 March | the duke and duchess of Milan | 510 | 484 | 26 | read |
| no. 125 (`r5425`) | 28 March | Cicco Simonetta (address) | 986 | 947 | 39 | read |
| no. 126 (`r5426`) | 28 March | the duke and duchess of Milan (address) | 847 | 806 | 41 | read |
| no. 129 (`r5429`) | 22 April | the duke and duchess of Milan | 275 | 257 | 18 | read |
| no. 130 (`r5430`) | 22 April | Cicco Simonetta, by the title | 298 | 270 | 28 | read |

**What they say.** The pope and the king of Naples are at war with Milan's allies, and the Swiss threaten Milan from the north. The pope's envoys are in Graz to turn the emperor against Milan, and the writer, a subject of Savoy, works to stop them.

- **16 March.** The emperor has had a fever for twenty days. He answers that he dislikes the war in Italy, but Milan has sent no embassy to do its duty to him. Prospero da Camogli is there too: he wants 111,000 ducats from Milan for his arrest and prison, and says that the Swiss will not make peace until he is paid.
- **28 March.** The papal legate, the bishop of Forli, is secretly a friend of Milan and dictated the emperor's letters telling the Swiss to stop. The emperor refuses to invest the king of Naples with Milan, and laughs at a plan to bring back the banished Sforza brothers. Prospero urges him to lend his banners to the Swiss and so become master of Italy. He answers that a newly made bishop should not look for wars, and that he will not put the imperial banners in the hands of peasants.
- **22 April.** A herald reports that the Swiss want peace, in the hope of money. Prospero left on the 14th, deposited his baggage in an abbey a mile out and went off against the emperor's will. The ambassador in France must discredit him before he gets there.

## The key

`key.tsv`: one to six signs for each letter, one sign each for *tt*, *ff* and *at*, one mark that a word is shortened. Word division, accents, capitals and stops are ours. Abbreviated words stand as written (*q*, *p*, *eps*).

Every place where a name sign stands counts as a hole (140 of the 166). Twelve are clear from the letters and are named in square brackets in the English:

| Sign | Meaning | Why |
|---|---|---|
| `<bars>` | the emperor | his court, his fever, his investiture of Milan |
| `<hasho>` | the pope | "his holiness", the apostolic see |
| `<flag>` | Your Magnificence | Simonetta's title, written *la v. M.* in clear in R5425 |
| `<lambda>` | Lordship or Excellency | with *vostra*, in the same place in the letters to the duke |
| `<Rcap>` | Majesty | "his ...", of the emperor |
| `<zeta>` | the duchess | "the ... of Milan", with a son |
| `<tube>` | Savoy | the writer is its subject, the duchess comes from it |
| `<archa>` | the envoys | a plural, listed by name in R5428; the list has Prospero too, and R5425 calls the legate their enemy, so "the opposing party" would also fit |
| `<rings>` | the Swiss, or their league | told by the emperor to stop their move; sometimes a feminine singular |
| `<Aloop>` | the king of France | protector of Milan; Prospero suffered for his sake |
| `<ohash>` | the king of Hungary | at war with the Turk, 60,000 men |
| `<theta>` | the king of Naples | "dearest son" of the pope, wants Milan |

## Who and when

- **The year is 1479.** No letter gives it. Prospero is "newly made a bishop" (R5426), and he became bishop of Caithness on 25 May 1478 (G. Chiesi, *Ticino ducale*, vol. III). R5425 is addressed to Simonetta as first ducal secretary, and he fell from power in September 1479. Only one March and April lie between. Chiesi also places Prospero among the Swiss late in 1478 and in Lucerne in July 1479.
- **Prospero da Camogli** belonged to the Medici of Genoa; Chiesi calls the surname Schiaffino, used by B. de Mandrot and others, a mistake.
- **The recipients.** The torn address of R5425 keeps the end of Simonetta's name and his office. That of R5426 is in the plural and names Galeazzo Maria Sforza's son, which fits the young duke Gian Galeazzo and his mother Bona of Savoy.
- **The writer** is not named. **The bishop of Forli** from 1470 to 1485 was Alessandro Numai.

## How it was done

1. R5430: two AI agents copied the page separately, without a key and without seeing each other's copy. 1,271 of 1,278 positions agree.
2. A homophonic solver (simulated annealing, Italian letter model, `cipherkit` in the contributor's repository) ran on R5430 without word division. It gave continuous Italian at once, and so did the second copy. About ten rare signs got their value from the words around them.
3. R5425 to R5429: one agent copied each page without the key. The R5430 key read them at once. Thirteen rare signs that R5430 does not have got their value from the words around them.
4. About ninety signs in those five letters were then corrected on the enlarged images, with the text known. Their copies are therefore not blind, and there is no second copy of them.

**Controls.** R5430: the solver scores 151.5, and 56.6 to 58.4 on the same signs in five shuffled orders; a key from the first half gives 583 of 602 signs right in the second, and the reverse 597 of 639. R5425 to R5429: each letter solved by itself, without the R5430 key, scores 154 to 161 against 40 to 61 for its signs shuffled, and 13,214 of 13,479 letter signs (98.0%) get the value in `key.tsv`. Sums agree across the letters: 400 lire at 84 soldi to the ducat make the 95 ducats written in clear, and the 100,000 and 11,000 ducats of R5427 are the 111,000 of R5425.

## Transcription doubts

- `_` - read: a damaged, blotted or struck sign; checked: image, decode, transcription. Places: R5425 row L18 *l[i]* and L37 *es[er]* (two signs, in a tear); R5426 L05 *[s]pione*, L09 *denand[e]*, L17 *figlol[o]*, L25 *qu[al]e* (two signs); R5427 L02 *na[r]andoli*, L21 *qu[e]sti*, L25 *gr[at]isima*; R5429 L07 *[N]* (a wave with a dot, not a plain `div`), L14 *[e]t*, L16 *s[a]pi*; R5430 L02 *quatorde[x]e*, L17 *l'altr[o]* (a hole in the paper), L18 *haver[e]*. All counted as holes.
- `obar` against `sbar` (all letters) - read: the closed ring with a bar is *x*, the open one *g*; checked: image, decode, transcription; the copies had mixed them in about a dozen places.
- `hash2` (R5426 L45, R5430 L20, after *Gret*) - read: open; checked: image, decode, transcription; *z* if the place is written as in R5425 and R5429.
- `Bx` and `8x` - read: two signs, both *e*; checked: image, decode, transcription; they may be one.
- `cn` (nine places) - read: c; checked: image, decode, transcription; shaped like N, its value is from the words.
- R5426 L21 *guere*, last three signs of the row - read: `z q S`; checked: image, decode, transcription; the reviewer sees `e oring` for `z q`, which gives no word.
- R5427 L14 *canava* (for *cavava*) and R5426 L22 *meno* (for *mano*) - read: as the signs stand; checked: image, decode, transcription; slips of the writer.
- R5425 L05 *secondo per sua il figlol nostra duchesa* - read: as the signs stand; checked: image, decode, transcription; garbled; taken as "her daughter is our duchess", Bianca Maria Sforza, married to the young duke of Savoy.
- `<gamma>`, `<gammacap>`, `<vbar>`, `<Pbar>`, `<qwave>`, `<Q>` and `<ringwave>` - read: open; checked: image, decode, transcription; most stand at the start of a sentence and may be small words.
- R5430 `k` (L05, *come*), `q` (L14, L20), `div` (L15, *insuper*), `q2` (L22, *lettere*) - read: as given; checked: image, decode, transcription; the two copies differed there.

## Verification

- `python decode.py --check`: 3,245 of 3,411 words, no unmarked difference. `docs/_replay.py r5430 --check` reproduces.
- `docs/_validate.py r5430`: **pass**.
- `docs/_check_reading.py r5430` gives a clean share of only 0.498. The name signs account for about four words in a hundred. The rest are period spellings that its Italian list does not know, such as *meser*, *magesta* and *ilustrisimo*.
- Review before submission: Gemini 4 Neon (an AI model, through `agy`) compared fourteen rows of R5425 to R5429 with the images, 1,161 signs, and disputed six. Two were changed: in R5425 row 37 the sign before the tear is *s* and two signs are lost (*es[er]*), and in R5429 row 7 a wave read as *n* is now a hole. It sees *m* and *o* at the end of R5426 row 21, where the copy has *u* and *e* (*guere*); the faint stem and the sense keep *guere*. Two smaller doubts changed nothing. It applied the key by hand to fifteen rows and got the reading each time. It checked the English of all six letters against the Italian, which was then corrected in more than thirty places. Among them are *opera non innimicorum* (the work of people who are no enemies, not of enemies), *venendo da* (coming to the emperor, not from him) and *per esermi già monstrato alieno* (the writer, not Prospero, had shown himself an outsider). It did not compare the other rows of those five letters with the image. In R5430 five rows had been compared in an earlier review, and no wrong sign was found.
- The signs were compared with the images by AI agents only. No person has checked them.

## Remaining gaps

- the 31 signs for names, titles and small words (140 places) - blocker: no-key-material; no key sheet with these signs is known
- R5425 *l[i]*, *es[er]*; R5426 *[s]pione*, *denand[e]*, *figlol[o]*, *qu[al]e*; R5427 *na[r]andoli*, *qu[e]sti*, *gr[at]isima*; R5429 *[N]*, *[e]t*, *s[a]pi*; R5430 *quatorde[x]e*, *l'altr[o]*, *haver[e]* - blocker: illegible; damaged, blotted or struck signs
- R5425 *ch[e]*, *confide[n]temente*; R5426 *ch[e]*; R5427 *scrip[t]a*; R5428 *[c]he*, *molt[o]*; R5429 *hera[l]do*, *[r]altre*; R5430 *denar[i]* - blocker: illegible; the writer left out, added or changed a sign
- *Gret[z]* in R5426 and R5430 - blocker: too-short; `hash2` stands only in these two places, and the other letters write *Gretz* and *Gretx* with other signs

## Escalation

- [x] siblings: all six records of catalogue 2399 are read here. Prabal Gupta's sign rows of the same six were compared in the review.
- [x] clear-pages: the letters have no decipherment. The only clear text is the account at the end of R5425 and two address leaves.
- [x] known-keys: by the notes of catalogue 2399 no key sheet in cart. 1597 uses these signs. The register in Cremona, Albertoni 97 (DECODE R2853), was not compared.
- [x] print: searched on 1 January 2027 in Google Books and the Internet Archive, and inside *Ticino ducale* vol. III (1476-1480), which prints Milanese papers on the Swiss of these months: not found. R5430 also in Mandrot's *Dépêches* (vols. 1 to 3), Gingins-la-Sarra's *Dépêches* (two vols.) and Schlecht. The *Calendar of State Papers, Milan* was not searched.
- [x] key-rebuild: every sign for a letter has a value but one, `hash2`.
- [x] retry: the doubtful places were looked at again on the enlarged images.

## Files

For each letter `transcription_<id>.txt` (the manuscript rows in the comment lines, then one cipher word a line), `decryption_<id>.txt`, `reading_<id>.md` and `translation_<id>.md`; for all six `key.tsv`, `decode.py`, `replay.py`, `validation.tsv`, `profile.json`. The images are not ours to share and are not here.

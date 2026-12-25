# paets1673_1674: Adriaen Paets to Grand Pensionary Gaspar Fagel, Madrid, 21 June 1673, 17 January 1674 and 5 December 1674 (catalogue 4334, 4335, 4338)

Three letters of the Dutch envoy in Madrid, Adriaen Paets, to Gaspar Fagel, in the cipher that the States General
adopted for the Madrid embassy in 1672. They are read with the key that **minimumnz** published on Cyphersolver on
7-8 December 2026 (the seven targets `paets1673_feb`, `paets1673_mar`, `paets1674_oct`, `paets1674_oct24`,
`paets1675_feb`, `paets1675_mar`, `paets1675_jun`). F.J.L. Krämer compiled the same key in 1892 and quoted
sentences of all three letters from the originals. Method: **read with known key**.

Status: read with known key, 97.3% of cipher words (1,579 of 1,622), written up on the site as `paets1673-1674` (12 Dec 2026; corrected 25 Dec 2026, issue #3785).

## Documents

| document | scans | catalogue | cipher words | holes | read share |
|---|---|---|---|---|---|
| 21 June 1673, the copy without decipherment | 0073R-0076R | 4334 | 408 | 9 | 0.9779 |
| 17 January 1674 | 0081R-0087L | 4335 | 920 | 32 | 0.9652 |
| 5 December 1674 | 0143R-0147R | 4338 | 294 | 2 | 0.9932 |
| together | | | 1,622 | 43 | 0.9735 |

Nationaal Archief, The Hague, 3.01.18 (Raadpensionaris Fagel), inv. 385, open scans (CC0) in the archive's viewer
(`https://www.nationaalarchief.nl/onderzoeken/archief/3.01.18/invnr/%40385/file/NL-HaNA_3.01.18_385_0073` and so on).
No image is committed.

- **21 June 1673 (4334).** The folder holds two copies of this letter. The copy on 0073R-0076R has no decipherment;
  it is the one read here. The copy on 0077R-0080L was enciphered separately (other stretches are in cipher, one copy
  writes "met de vijandlijcke Coningen" in clear where the other has the codes 323 and 308) and carries the clerk's
  decipherment over its figures. It was used as a held-out test (below), not as a source of the reading. The letter
  ends with the Dutch translation of the Queen Regent's answer of the same day, with Paets's note in the margin of
  0076L.
- **17 January 1674 (4335).** Twelve page sides, no decipherment.
- **5 December 1674 (4338).** Nine page sides in another hand, no decipherment. This clerk writes 8 as an open figure
  with a hook at the upper right; read as 0 it turns 28 into 20, 381 into 301, 78 into 70 and 88 into 108.

## System and key

Five numeric alphabets of 23 letters (one sign for u and v, one for i and j, c also for k), each a run of
consecutive numbers, switched by a one-digit indicator: 6 = A (10=a .. 32=z), 3 = B (32=a, 10=b .. 31=z),
5 = C (33=a .. 55=z), 9 = D (77=a down to 55=z), 4 = E (78=a .. 100=z). Three-digit numbers are codes. A comma joins
the numbers of a word and a full stop ends it, though the writers run words together in places.

`key.tsv` lists every value used, with its source:
- the five tables and 29 code values: **minimumnz**, from the clerks' glosses on the sibling letters (status
  `published`); applied unchanged, nothing fitted to these letters;
- nine code values read in this work from clerks' glosses on other letters of inv. 385, each looked at on the
  full-size scan (status `gloss`): 336 *den Paus* (0138R twice, 0138L), 165 *don Jan d'Austria* (0133R), 381
  *Leger* and 380 *volck* (0164L), 391 *Tractaten* (0164L, 0095R), 402 *voorn.* and 148 *Secretaris* (0095R), 378
  *Middellantsche Zee* (0136L), 407 *hooghstged.* (0138L, "aen den hooghstged. Coninck"); 148 and 380 do not occur
  in these letters;
- five values added on 25 Dec 2026 from issue #3785 (status `gloss`): 139 *den Hertogh van Medina Celi*, 144 *den
  Cardinael d'Arragon*, 158 *den Ambassadeur van den Keyser*, 301 *den Coninck van Sweeden*, 405 *welgem.*; the last
  three from clerks' glosses in inv. 385 and the clear copies, the first two from the clear copy of 5 December 1674;
- four codes without a value (status `open`), which stay holes: see Remaining gaps.

## Transcription

Each page was cut into bands of about ten written lines from the full-size scan. Each band was read by three model
witnesses (GPT 6.2 Sol, Gemini 4 Carbon, Gemini 4 Hydrogen); the witnesses were merged number by number without any
use of sense (unanimous, majority, no majority). Every number without a majority and every cipher word that did not
decode to a word was read on the enlarged scan: 219, 243 and 381 numbers of the three letters were settled that way.
For the hand of 5 December 1674 all three first-round witnesses read the hooked 8 as 0 or 10, so the majority vote
agreed on wrong numbers; a second round with a description of the figures repaired most of it, and then every
cipher band of that letter was read whole by eye. Agreement between model witnesses is not independent evidence when
a glyph is unusual.

`transcription_<date>.txt` gives the letter line by line, clear text and cipher, with `MARGIN:` for the margin note
of 0076L. `decryption_<date>.tsv` has one row per cipher word or code: page, line, place (text or margin), the
numbers, the grade of each number (u unanimous, m majority, e settled by eye), the table, the letters the table gives,
the status (plain, ok, slip, lost, code, code-open, sup) and the reading. The clear text is a machine transcription,
checked by eye where a cipher word depended on it and in 33 further places; it is not a critical text.

## Reading

`reading_<date>.md` keeps the clear text in place and marks the cipher: cipher words in *italics*, codes with a known
value in *{braces}*, codes without one as *[NNN]*, every letter not given by the numbers on the page in [square
brackets]. Words that the cipher runs together are divided; v and j are printed where the word asks for them. Where
the writer wrote the article before a code whose value begins with one, the article of the code is not printed.
`translation_<date>.md` is the English translation; cipher passages are in italics there too.

Counts (bracket rule): a cipher word is one spelled word of the reading made from cipher numbers, or one code group;
a hole is a cipher word with a letter in [ ] (a slip of the encipherer or a lost digit) or a code without a known
value. Numerals and clear text are not counted. The raised 26 (t) after "hoogh." on 0145R is part of the abbreviation
*hoogh^t^* and is not counted as a word of its own. `python targets/paets1673_1674/replay.py` recounts the three
letters from the decryption tables and checks the figures in `profile.json`.

## Checks

The held-out comparisons in item 1 and the controls in item 2 cannot be reproduced from this repository. The JSON files record the outputs. The scripts, the model transcriptions of the clerk’s glosses and the intermediate number streams used for those tests are absent. The supplied replay checks the published readings and word counts separately.

1. **Held-out test (21 June 1673).** The copy on 0073R-0076R was transcribed, merged and decoded and its token
   stream frozen (hash recorded) before the clerk's words on the second copy (0077R-0080L) were read. Two
   measurements, each with the clerk's decipherment as read by two different models:
   - the cipher of the glossed copy decoded with the published tables against the clerk's words above it: 88.3% and
     88.6% of the decoded letters match (1,514 and 1,518 of 1,714); every number shifted by +1, +2 or -1: 20.9-21.8%;
     tables swapped: 20.0-20.2%; 200 shuffled tables: mean 19.2-19.6%, max 32.0%;
   - cipher words of three or more letters of the frozen reading, looked for at the matching place of the clerk's
     text: 261 and 263 of 284 (91.9%, 92.6%); shifted tables 3-8 of 284; swapped 5; 100 shuffled tables mean 6.1,
     max 17-18.

   The words not found were then looked at on the image: three were misread numbers and were corrected after the test
   (with the final stream: 264 and 266 of 284). The rest are slips of the encipherer, spelling differences between
   the copies (c for k, y for ij) or places where the machine reading of the clerk's small hand fails. Results:
   `heldout_gloss_test.json`, `heldout_dup_vs_gloss.json` (final) and the `.run1` / `.FROZEN_run1` files (the frozen
   run).
2. **Controls on the three letters** (`controls.json`). Lexicon: only the words of minimumnz's seven sibling readings,
   so nothing from these letters feeds the score. Cipher words of four or more letters that are lexicon words: 175 of
   236, 325 of 512 and 131 of 173 with the published tables; 0 with every number shifted by 1 or 2 or with the tables
   swapped; at most 5, 8 and 5 in 200 random re-assignments.
3. **Krämer's printed sentences.** Krämer quotes Paets's originals in the States General archive (another copy).
   His sentences agree with the decoded cipher here, among them: "Met discoursen is hier niet te vorderen" and "ne
   latum quidem unguem sal recederen" (17 Jan 1674, 0083R; Krämer pp. 43-44); "flaeuw antwoort", "frigide bejegend"
   (0083L-R; p. 136); the 14,000-15,000 men for Catalonia, 2,000 for the Netherlands, two new ships and galleys for
   the Mediterranean (0085R; pp. 136-137); "by het Tractaat hadde gedefinieert ... De simpele aenmaningen sullen vrees
   Ick van geen groote operatie syn" (0085R; p. 187, where this copy writes 190 for 390); "compagnon uyt te mergelen
   en te ruineren", "per metum", "voorgaende defecten" (5 Dec 1674, 0147L-R; pp. 187-189).
4. **Second reading of samples on the scans** (Claude Opus 5.5, same toolchain, after the readings were finished).
   Eleven bands were transcribed from the scans and compared number by number with the transcription: 0073R lines
   13-24, 0075L lines 11-20 and 0076L lines 11-20 with the margin note (21 June 1673); 0082R lines 21-30, 0084R lines
   1-11 and 0085R lines 21-30 (17 January 1674); 0144R lines 1-12, 0145L lines 1-11, 0145R lines 28-36, 0146R lines
   1-11 and 0147L lines 23-33 (5 December 1674): 1,484 numbers by hand count, no digit difference after zoom. Four
   first readings of the reviewer differed (one 37 read as 33, three 13 read as 17) and the zoomed image gave the
   transcription's figure each time; one figure stays doubtful (0082R, below). All 35 slips and 4 lost digits were looked at on the images: the digits are as
   recorded. This is a check inside the same toolchain, not an independent verification.

5. **Image on the write-up page (12 Dec 2026).** The page shows the top of scan 0145R (5 December 1674), cut from the full-size scan of the Nationaal Archief (CC0, IIIF service). The figures of its lines 2, 3, 5 and 6 and the codes 165, 404, 158 and 142 were read by eye against `transcription_1674-12-05.txt`: no difference. One band, not an audit.

6. **Second copy (issue #3785, 24-25 Dec 2026).** Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6, copied
   all 28 pages again from the scans and compared: 8,198 of 8,210 figures are the same. The copies of 17 January and 5
   December 1674 were made before the transcriptions here were opened; the copy of 21 June 1673 was not blind. The
   letters of 21 June 1673 and 5 December 1674 stand **in clear in the States General's registers of secret letters
   received**, NA 1.01.02 inv. 11671 scans 0316-0318 and inv. 11672 scans 0534-0537. By the issue's own comparison 644 of the
   702 cipher words of the two readings stand there as the same word, 41 in another form and 9 in other words for the
   same thing; the other 8 are the seven open codes and one garbled word. The review looked at ten of the places on the
   scans and saw what the issue says; it did not compare the registers itself.

## Corrections of 25 December 2026 (issue #3785)

- Cipher: a line left out at the head of 0084R, "26,17,13. te weegh brengen." (*allian-tie*); 0085R line 32, 27 for 22
  (*goets te*); 0086L line 30, 28 for 25 (*manufacturen*); 0084L line 8, 13 under the blot (*den*); 0076R line 20, 24 for 29
  (*vers[e]c[e]rt*, assured, not "vers[terct]"). One hole is new: 0081R line 10 has 17, not 12 (*a[c]te*), a slip that the
  first transcription had mended without a mark; the issue lists it but does not take it off its count (1,580).
- Clear text, where the sense changes: *V. Majesté* for "S. Majesté" (0076R); *opereuselyck* for "oprechterlyk" (0082R);
  *derselver ... aspireren* for "desselver ... disponeren" (0083L); *pressance* for "prestance" (0081R); *toegevloeyt* for
  "toegebracht" (0086L); *konden* for "souden" and *verhuysinge* for "verkiesinge" (0144L); *kan* for a word not read
  (0145L). Smaller ones: *al was*, *Edoch*, *voorkomende*, *haer ront*, *hoewel*, *enterveue*, *insonderheyt*, *seer gerne*;
  *verbelgde*, *depit*, *impossible*, *verdocht*, *aenmaeningen*. The close of the letter of 17 January 1674 and the
  signature *el Condestable* under the Queen's answer were left out before; they are in the readings now.
- `validation.tsv` and `controls.json` were made from the first version of the transcriptions.

## Notes on the published key (offered to minimumnz)

These concern the description of the key in the sibling targets, not their readings. Nothing in their files is
changed here.

1. **336 is the Pope.** The clerk glosses 336 "vanden Paus" twice on 0138R ("de intentie van den Paus ontrent de
   continuatie van desselfs offre"; "dat de mediatie van den Paus niet heel efficacieus kan syn, alsoo de woorden
   sonder macht gemeynelyck sonder klem syn") and once on 0138L. In the letter of 5 December 1674 an answer "van den
   336" is expected "met de naeste Post van Italie", on whether he will continue "in syne pacifique offres".
   `paets1674_oct24/NOTES.md` says 336 is not glossed anywhere in inv. 385.
2. **Krämer's sentence on 136 and 336 has the numbers the wrong way round.** In the preface he gives as an
   example of a clerk's error the report that the French King asked the King of Spain for a third of the church
   revenues, which "alleen te verbeteren [is], wanneer men in het cijferschrift het getal 136 heeft gevonden,
   waarmede de Paus wordt aangeduid, en niet 336, dat voor den Koning van Spanje gebruikt wordt". The passage is on
   0098R: the cipher there reads "dat den 323. van den 336. ..." and the clerk's decipherment in the margin has "Dat den
   Coninck van Vranckryck van [den] Coninck van Spaignen soude hebben versocht een derde part van ecclesiastique renten
   t'employeren ... tot voortsettinge van den oorlog tegens de Hollanders". So the number in the cipher is 336, the
   Pope, and the clerk took it for the King of Spain; 136 is glossed *Coninck van Spaignen* on 0025L, 0071L, 0095L and
   0162L-R (minimumnz's sweep). Krämer's correction is right in substance and the two numbers changed places in his
   sentence.
3. **The "Alphabet F (indicator 1)" of `paets1674_oct24` is table E.** The passage on 0125R is written by the clerk of
   5 December 1674. It opens with a heavy figure read here as 4 and continues 96, 93, 86, 82, 89, 81, 94, 80, 85, 78,
   91. 96, 78, 89. 81, 82, 89.: in table E (78=a .. 100=z) "vriendschap van den", the words of the published reading.
   Read with this clerk's hooked 8 taken as 0, 78 becomes 70 and 80-89 become 100-109, which is the published table F
   (70=a, 100=c .. 109=n, 90=o .. 99=y). So there is no sixth table; the published plaintext of that passage is not
   affected.

## Transcription doubts

- 2? in "11,2?,20,17,20,15" (0145R, *c[o]ning*) - read: 2?; checked: image, decode; the second digit of the second number is under an ink blot.
- lost digits (0082L *sat[i]sfactie*, 0085L *ae[n]*) - read: ?; checked: image, decode; a digit lost in a hole or under a blot.
- 132 in "132,31,13,14" (0085R, *[z]yde*) - read: 132; checked: image, decode; read as 32 written over a cancelled figure; counted as a hole.
- 11 in "21,20,25,13,11,13,24,16,13,30,12" (0082R, *onsecerheyd*) - read: 11; checked: image, decode; the fifth number has a flourish and could be read 14; 11
  gives the word.
- 24 for 29 (0076R, "28,14,25,26,29,12,13,25,27", first read *vers[terct]*) - read: 24; checked: image (issue #3785), decode; the fifth number is 24, or a 14 whose 1 runs into the 4,
  not 29 (corrected 25 Dec 2026): *versecert*; still a hole.
- 311 (0085R) - read: 311; checked: image, decode; it may be no code: 31 (y) after a 1 too many gives *yeder*, "what force each of the partners had to bring", as
  132 stands for 32 six lines higher. Proposed in issue #3785; not counted as read.

## Remaining gaps

- codes without a value, 7 holes: 190, 220, 311, 320 x4 (1674-01-17) - blocker: open-codes; no gloss found in inv. 385. 190 is 390 (*Tractaet*) with a wrong first figure (Krämer prints "Tractaat"); 320 is the Marquis del Fresno (Krämer, p. 135) and 220 most likely the Dukes of Brunswick-Lüneburg (Krämer, p. 137), but the wording of the values is not attested; 311 may be the word *yeder* (Transcription doubts).
- 33 slips of the encipherer (9 in 1673-06-21, 23 in 1674-01-17, 1 in 1674-12-05) - blocker: needs-physical-access; the digits are clear on the scans and give a non-word, and the letter meant is supplied in [ ]. The clear copies settle the words of 21 June 1673 and 5 December 1674; they stay holes by the bracket rule. For 17 January 1674 no clear copy is online: the letter is not in the register inv. 11672 (scans 0044-0115 searched, issue #3785), and the archive's inventory lists the original to the Griffier in NA 1.01.02 inv. 12588.104, which is not scanned.
- 3 lost digits (0082L, 0085L in 1674-01-17; 0145R in 1674-12-05) - blocker: illegible; a hole in the paper or an ink blot over one digit; the letter is supplied in [ ].

## Escalation

What was tried to close the gaps:
- **Glossed letters of the same folder.** A model pass listed the code numbers with the clerk's word above them on
  about 62 glossed page sides of inv. 385 (196 rows); it is a finding list, not a key: six of its entries were wrong
  when looked at (301 for 381 Leger, 300 for 380 volck and for 308, 140 for 148, "Staet" for 336 Paus, "franschen" for
  407). The nine values in `key.tsv` were each read on the scan. That pass missed the glosses of 158 (0063R, 0170L), 301 (0080L) and 405 (0016L), found in issue #3785.
  Not done: a by-eye search of all 176 scans for the nine open codes (83 scans were not classified by the inventory
  pass).
- **Catalogue-listed and sibling keys.** minimumnz's key, from the seven sibling targets, has none of the nine.
- **Edition.** Krämer (1892) read the originals with his own key; his paraphrases identify four of the codes (above)
  but give no code values. No edition of the letters exists (PRIOR_ART.md).
- **Parallel copies.** The second copy of 21 June 1673 (0077R-0080L) was used as the held-out test. The registers of
  secret letters received (NA 1.01.02 inv. 11671, 11672) were not searched in the first work; issue #3785 found two of the
  three letters there in clear (Checks, 6).

## Credits

- **minimumnz**: the five letter tables and 29 code values (key or decipherment used), and the readings of the seven
  sibling letters, whose words were the lexicon of the controls.
- **F.J.L. Krämer** (1892): compiled the key of the cipher and quoted sentences of all three letters from the originals
  (prior solution, partial).
- The **clerks** of the States General and of Fagel (1673-1675): the glosses that give the nine added code values and
  the decipherment of the second copy of 21 June 1673.
- **Craig Vander Galien**: transcription and reading of the three letters (directed the AI-assisted work).
- **Jacob Houtrouw** (writing as Jake Tschakka), with Claude Opus 5.6: second copy, corrections, five code values and the
  clear copies in the registers (issue #3785, CC BY 4.0).

## AI disclosure

Transcription witnesses: OpenAI GPT 6.2 Sol, Google Gemini 4 Carbon and Gemini 4 Hydrogen (paid API, one band of
about ten lines per call). Merging, decoding with the published tables, the by-eye checks on the full-size scans, the
held-out test and controls, the readings and the translations: Anthropic Claude Fable 5.2. Second reading of sample
bands and of every slip on the scans, the checks of the key notes on the scans, and this folder: Anthropic Claude Opus
5.5. Craig Vander Galien directed the work and is responsible for the result. No human palaeographer has checked the
transcriptions.

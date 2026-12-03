# Sir Edward Stafford (Paris) to Sir Francis Walsingham, 19 September 1586 (BL Harley MS 1582 ff. 74-75; DECODE R8503)

DECODE refill catalogue entry "Sr. Edw. Stafford to unknown recipient" (rule-scored class B). Worked 21 Sept 2026.

Outcome: **read.** The letter was deciphered at the time (interlinear glosses). All four cipher runs are re-read here
sign by sign, and the letter values of the key are rebuilt from the glosses.

## What the record is

DECODE R8503 (4 images: f. 74r, f. 74v, f. 75r blank, f. 75v address) is a holograph despatch in clear English from Stafford,
ambassador in Paris, dated "Paris this 19th of September 1586" and signed "E. Stafford". The address on f. 75v reads "To the
right honorable Sir Francis Walsingham knight, her Majesty's principal secretary". The endorsement reads "19 Sept. 1586. From
Sr Edw: Stafford". So the recipient is **Walsingham**, not "unknown", and the place is **Paris**, not London (London is where
the manuscript is now held).

Contents (f. 74r): the ambassador's report that has caused astonishment in England; Mary Queen of Scots and the King of France;
Mendoza and "that vile traitor Charles Paget", who went to the Capuchins to speak with the King; Paget's claim that he will be
received by the King. f. 74v: a copy of a letter "of Villequier" about Épernon; an attempt against the Queen; the King of Navarre
warned of three men sent to kill him and the Prince of Condé, some of them of the Duke of Guise's guard; the Queen Mother's
new powers to treat with Navarre; the point of religion.

The cipher is only four short runs on f. 74v. Each has a contemporary decipherment written above it in darker ink:

| run | line | ciphertext | gloss | reading |
|---|---|---|---|---|
| 1 | 2-3 | `D x ◇ 6 ◇ 6 / Δ Ɗ X 6 · ⊕ 6 ꟻ ʃ ⊗` | villequier | "a letter of **Villequier**('s) to come about Espernon" |
| 2 | 11 | `47` | K. Navar | "**the King of Navarre** be advertised of it that there are three fellows sworn" |
| 3 | 12 | `M x ◇ h 6 47 ω ʒ ϖ 59` | Kyll him and ye P. of Condé | "dispatched to **kill him and the Prince of Condé**, whereof some are" |
| 4 | 13 | `74` | D. Guise | "of the guard of **the Duke of Guise**, who assure themselves to bring it to pass" |

## Key rebuilt from the glosses

Letters, with homophones: v = D, i/y = x and ⊕, l = ◇ and h, e = Δ and ꟻ, q = Ɗ, u = X, r = ʃ, k = M. Run 1 spells
v-i-l-l-e-q-u-i-e-r across the line break (D x ◇ ◇ | Δ Ɗ X ⊕ ꟻ ʃ) once the four `6` signs are dropped; ⊗ is a final s ("Villequier's")
or a stop. Run 3 spells k-y-l-l (M x ◇ h) with the same x and ◇, then `6` again, which confirms `6` as the null. ω ʒ ϖ = "and"
(a word sign or three letters; not split). Codes: 47 = King of Navarre (read as "him" in run 3), 59 = Prince of Condé, 74 = Duke of Guise.
`·` is a separator. Every sign is accounted for; no key sheet for Stafford's Walsingham cipher was found (Tomokiyo's cryptiana
Elizabethan page only notes that Stafford used different ciphers for Walsingham and Burghley and added names to Walsingham's).

Files: `ciphertext.txt` (28 tokens with the separator, 20 distinct, measured), `plaintext.txt`.

## Prior art and print

CSP Foreign Elizabeth XXI part 1 (September 1586, 16-30, British History Online pp. 89-104) calendars Stafford's SP 78
letters of that month but not this one: it is a Harley manuscript, outside the State Papers. No printed decipherment found.
The reading was made at the time by Walsingham's office; the sign-level check and the key values are new here.

## Stafford's Burghley cipher: key sheet and a negative frozen test (issue #1042, Andrew Beling with AI agents, 29-30 Nov 2026)

Not this letter's cipher (this one is Stafford's Walsingham cipher, read above); recorded here as the nearest Stafford material.

- **Key sheet location.** Stafford's cipher with Burghley is TNA SP 106/2 (Ciphers, Elizabeth, vol. II), old ink ff. 120-121, stamped 104-105; in State Papers Online it is document MC4323480003, images 121-123 (subscription only; not seen here). The back is docketed "1583/4 Mr Stafford France" and "from Mr Stafford to my lo. Tresorer ... his cipher". f.120 has 24 letters with three signs each and about 20 nulls; f.120v has numbers for names (120 Mr Secretary, 124 Leicester, 76 Pope); f.121 is headed "To be added to your former cipher" and holds Greek-letter and Roman-numeral codes (for example a Greek word for Burghley himself). CSP Foreign vol. 21 pt 1 no. 159 cites this folio in a footnote. The "France XI. 25a" decipher sheet in #1007 (CSP vol. 18 no. 417) is SP 78/11 f.25a, not SP 78/12; it decodes the numbers in a letter to Walsingham, so it is not this key.
- **Frozen test, failed.** The sheet was tested on Stafford to Burghley, 6 Nov 1586 (SP 78/16 f.148, France XVI. 72; Brice Dudout's #1007, row 16). The plan, the key transcription, a blind sign transcription of the letter's 79 cipher runs and the script were frozen and hashed; FreeTSA timestamped the manifest at 28 Nov 2026 04:32:35 UTC, and the test was run once. The real key matched English words or listed names in 7 of 19 unglossed runs; the 99th percentile of 1,000 shuffled keys was 7, so the test failed its pass mark. Two reasons given: the check used a modern word list that cannot see most proper names, and several runs are code groups from the sheet's additions, which a letter-key test cannot read. The miss does not rule the key out. The test is negative as run.
- **The 6 Nov 1586 letter is already read in print.** CSP Foreign vol. 21 pt 1 no. 158 (1927) prints its cipher words in italics ("Cipher words mostly undeciphered" describes the manuscript, not the edition). After the miss, one AI agent read the runs sign by sign with the sheet; every word read agrees with the calendar's italics (the Abbot's letter to Busanval, the Bastile, Junius, Cambray, Morgan, Mendoza, Walter Williams). That reading came after the test from one AI agent's transcription, so it is no new reading of the letter, only the identification of its key.
- **SP 78/13 f.16r, Stafford to Burghley, 25 Jan 1584/5** (CSP vol. 19 no. 360, France XIII. 16; the calendar gives a summary only and says "Names in cipher, undeciphered"). Reading status: with the sheet, the four cipher words read "from Rome to Batson", "from 76 [the Pope's] nuntio", "to give Aldred" (4 of 4 cipher words, 22 signs, plus code 76). Made after the test and not frozen. One AI agent read it first; a second AI agent (Claude Opus), shown only crops of the runs, the page and the key sheet, gave the same five readings blind. They differed only on the first sign of "Batson" (W or B); on the image it is the sheet's B sign. No person has checked it. This is the letter after #1007's row 13 (XIII. 14-15, to Walsingham, same day), not that row. Decision by Daniel Bourdeau, 1 Dec 2026: filed as lead 3949 (`research/issue_leads_2026-12-01/`), not as a target or a reading of record, until a person checks the five runs on the image; issue #1042 closes.
- **SP 78/16 f.148, calendar reading (6 Nov 1586):** see the frozen-test bullet above; read only after the test.
- Page images are State Papers Online material (subscription) and are not in the repo; the contributor's transcriptions are not attached to the issue.

## Remaining gaps

None. ω ʒ ϖ is read as "and" from the gloss without splitting it into letters.

## Escalation

- [x] siblings: none needed; all four images of R8503 read (f. 75r blank, f. 75v address)
- [x] clear-pages: the glosses on f. 74v are the decipherment
- [x] known-keys: Tomokiyo's cryptiana Elizabethan page checked; no Stafford-Walsingham key published
- [x] print: CSP Foreign XXI pt 1, September 1586 (BHO pp. 89-104): letter not calendared
- [x] key-rebuild: letter values rebuilt from the glosses; null 6 confirmed across runs 1 and 3
- [x] retry: all four runs re-read with the rebuilt values; all agree with the glosses

Images are BL material behind the DECODE login: kept git-ignored in `img/`.

## Correction (22 Sept 2026)

The sibling letters R8501/R8502 (see [targets/harley1582r8500/](../harley1582r8500/)) show that `6` is the letter e, not a null: run 1 is v-i-l-l-e-q-u-i-e-r with `6` as the e after the doubled l, and run 3 k-y-l-l with `6` = e ("kylle"). The readings are unchanged.

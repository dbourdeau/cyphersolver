# keeremans1607: J. B. Keeremans to the Prince of Orange, The Hague, 15 December 1607 (and 23 January 1608)

**Status: already solved.** A clerk of the time wrote a full French decipherment above every cipher line of both
letters; that is the first reading. **New here:** the writer, addressee and date (15 Dec 1607, not 1605 as first
registered), the key itself (rebuilt from the clerk's text, frozen and tested on lines not used to build it), a measured
count (276/285 cipher words given by the key), and the places where the key corrects the clerk ("commande" is
*commencé*, "bons" is *vous*, "baster" is *haster*).

**Source.** Nationaal Archief, The Hague, Staten-Generaal 1.01.02, inv. 8307, scans 229-232 (open viewer,
https://www.nationaalarchief.nl/onderzoeken/archief/1.01.02/invnr/8307/file/NL-HaNA_1.01.02_8307_0229). Images not
reproduced here. The archive's catalogue title for inv. 8307 is the report of the 1598 embassy to France and England;
these letters are bound in the same volume.

| Letter | Scans | What is in cipher |
|---|---|---|
| 15 Dec 1607, The Hague | 229 (f. 1r), 230 (f. 1v); address on 231 (f. 2v): "Monseigneur le Prince d'Orange", endorsed "15 Decemb. 1607" | 23 lines on f. 1r after the first plain line, 9 lines on f. 1v: 273 cipher words |
| 23 Jan 1608, The Hague | 231-232 | three short passages inside plain French: 12 cipher words |

The neighbouring letter of 10 October 1605 by the same writer (scans 227-228) is in plain French. The pencil date
"1605" in the register came from that letter; the cipher letter is dated in the writer's hand "de la Haye ce 15.
decemb. 1607" (scan 230) and endorsed 15 Dec. 1607 on the address leaf (scan 231). The writer signs "J B Keeremans"
on scan 232 (the 1607 signature on scan 230 is cramped and could be read Kesseman; same hand). He writes to "Votre
Excellence", his lord, whose brother is in the Republic and whose sister is Madame de Hohenlohe: the addressee is
Philip William, Prince of Orange (1554-1618), then in the Spanish Netherlands; "vostre frère" is Maurice of Nassau,
"Madame de Hoenlo" their sister Maria of Nassau, Countess of Hohenlohe. (Identification from the address and the
letter's own content; the writer's office is not established here.)

## How the cipher works

A simple substitution of single letters, written as lower-case letters, a few digit-like signs and a capital-S-like
sign, word spacing kept. Six signs each serve two letters (g = a or p, 6 = c or m, d = d or o, a = i, j or y, r = u or
v, q = x or z), so the reader chooses by sense. Two abbreviations: "rd sq" = Vo(stre) Ex(cellence).

| sign | g | 7 | 6 | d | s | 2 | 4 | 3 | a | c | f | S | l | m | n | r | q |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| plain | a p | b | c m | d o | e | f | g | h | i j y | l | n | q | r | s | t | u v | x z |

Worked line (229.06, d'advis qu'il ne bouge de ces quartiers devant la):

    dgdram   Srac   fs  7dr4s  ds  6sm  Srglnaslm  dsrgfn  cg
    d a d v i s  q u i l  n e  b o u g e  d e  c e s  q u a r t i e r s  d e v a n t  l a

## What was happening

In December 1607 the Republic had agreed a ceasefire with Spain and the Archdukes, and the peace conference opened at
The Hague in February 1608; it ended in the Twelve Years' Truce of 1609 (standard history, not from this file). The
letter says the treaty "commencera au mois prochain". Philip William, eldest son of William of Orange, Catholic and
living under Spanish rule, wanted the treaty to restore the rights of the House of Nassau (Breda, the principality of
Orange are named in the cipher of January 1608). Keeremans reports that the provinces disagree, that "your brother"
(Maurice) speaks against what the House's other members want, and advises the Prince to get Henri IV to instruct his
ambassadors at The Hague (Jeannin and Buzanval, not named in the letter) to defend the House's rights. "Don Baltazar"
and "Parafan" are not identified here. How the letter came to the States General's archive (interception, seizure or
gift) is not known from these pages.

## Who read it before

- **A clerk of the time** wrote a full French decipherment above every cipher line (a second hand, smaller ink).
  That decipherment is the basis of the key. The clerk made a few slips that the key corrects: "commande" for
  *commencé* (229.10), "bons" for *vous* (230.04), "baster" for *haster* (230.06), and normalised spellings
  (traicter, mains, droicts, ceux, longueur).
- No edition or modern reading of these letters was found. Searched: G. Groen van Prinsterer, *Archives ou
  correspondance inédite de la maison d'Orange-Nassau*, 2e série, t. II (1600-1625; Utrecht 1858; archive.org item
  archivesoucorres02unse, full text): no Keeremans, Hoenlo or Parafan, and the volume passes from letter CCCXLVII
  (10 November 1607) to November 1608; the Dutch National Archives machine text of 1.01.02 (plain words only); the DB
  repo; our own lists. Not searched: van Cappelle's biography of Philip William (Haarlem 1828).

## Method

1. Two transcriptions of the cipher made without sight of each other or of any decode: A (Claude Opus 5.5, main
   session) and B (an independent Claude Opus helper told to ignore the interlinear). 268 of 278 aligned words
   identical; the ten differences and one split were settled on the full-resolution image region crops (IIIF from the
   archive), before decoding: b and 6 are one sign; g and 9 are one sign; 4 (g) and q (x, z) are distinct; the fifth
   sign of the word for *madame* is d (a writer's slip). Settled text: `transcription/cipher_settled.tsv`.
2. Test written first (`verification/TEST_PLAN.md`): key built only from the clerk's text on lines 229.01-229.08 and
   frozen (`verification/key_train.tsv`, sha256 0caabca2a07f3cc196a8411b3ade2f59200d4aff06ddfdecf896c5a842b9f1f2);
   tested on the other 201 aligned words: 175 agree (87%), 19 disagree, 7 use a sign the training lines never met
   (4 = g). Every disagreement is a sign absent from training (h = 3), a clerk's slip, or a spelling difference.
   Control: the same key against random clerk words of the same length, 200 shuffles: mean 9.5%, max 14.7%. Pass bar
   (85% and null under 15%) set before the run: passed. `scripts/key_test.py`, `scripts/null_test.py`.
3. Full key (`key.tsv`) completed from the rest of the clerk's text; every word decoded by `scripts/read.py`, which
   accepts the clerk's word only where the key allows it letter for letter, and otherwise uses a reading that the key
   itself gives (listed with reasons in the script). Word table: `reading_words.tsv`.

4. Blind check: an independent Claude Opus agent, without the reading, checked the key against the clerk (15
   contradictions in 11 words, all clerk misreadings or writer's slips, none a key error), decoded every word itself
   and compared: same text throughout; it graded three words as slips that the first count had as spellings
   (incloeses, longeur, espainnole); the count below takes its stricter grading. It confirmed on the image that the
   fifth sign of *madame* is d and the third sign of *d'obte-* is 6.

## Transcription doubts

Settled on full-resolution region crops of the archive's images (no overlay), before decoding, by comparing the two
blind transcriptions; the blind checker looked again at the first two.
- 229.11, fifth sign of the word for *madame*: d (curl back to the left, like the d sign), not 6 (stem to the right).
  Read ma[m]e as a writer's slip.
- 229.23, third sign of *d'obte-*: 6, not 7. Read d'ob[t]e- as a writer's slip.
- 229.06 *bouge* and the other g's: the open-topped 4, distinct from q (straight tail); 230.03 *singulièrement* has a q
  shape there (slip).
- 229.07 *Baltazar*: the sign for z is q (transcription A had 3; B and the image give q).
- 229.02 *incloses*: a small sign after the d, read s (e) in B, unclear in A: counted as a slip either way.
- 229.17: one over-inked sign in *stipulera*, read r (u); a struck-out word before it is not counted.
- 229.19 and 230.02 *genneral*, 230.01 *ambassadeurs*, 230.09 *espagnole*: doubled f and the r confirmed on the image
  (B right, A had missed them).
- Two blots (229.12, 229.23) are not signs and are not counted.

## Count

285 cipher words on the image (273 in 1607, 12 in 1608; one struck-out word and two blots not counted).

- **276 / 285 = 96.8 %** read by the key alone (abbreviation rd sq counted as read).
- 9 words need one writer's slip corrected: ma[i]ns, tr[a]icter, long[u]eur (a letter left out); suis[-j]e (j left
  out); inclo[e]ses (an extra e); ma[m]e (d written for 6), d'ob[t]e- (6 written for 7), sin[g]ulièrement (q written
  for 4), espa[g]nole (f written for 4, or the spelling espainnole). With them, 285/285.
- Text lost at the torn outer edge of f. 1r (lines 229.10-229.15) is not in the count: the clerk's decipherment
  survives for it ("-ité", "en", "pour", "c'est", "-ction", "s par"), written on the leaf beneath the tear.

The 1607 letter alone: 264/273 by the key (96.7 %); the 1608 passages: 12/12.

## Remaining gaps

- **Lost text at the tear (229.10-229.15).** Blocker: the paper is missing. The clerk's decipherment supplies the sense;
  no cipher survives to check it.
- **Nine one-sign slips** (above). Blocker: the writer's own errors; nothing to settle.
- **Persons** Parafan and Don Baltazar are not identified. Blocker: historical research outside the cipher; it does not
  affect the reading.

## Escalation

- Siblings: the other letter of the writer in the volume (10 Oct 1605, scans 227-228) is plain; the 23 Jan 1608 letter
  is included here. No other Keeremans cipher was found in scans 227-232.
- Clear copy: the clerk's interlinear is the clear text; no separate copy was looked for in the States General machine
  text, since the interlinear already covers every surviving cipher word.
- Torn edge: the full-resolution crop shows no remaining strokes of the lost line ends.

## Files

- `transcription/cipher_settled.tsv` (settled cipher with the clerk's interlinear), `transcription_A.tsv`,
  `transcription_B.txt` (the two blind transcriptions), `scripts/diff_AB.py` (their comparison).
- `key.tsv`; `verification/key_train.tsv` and `TEST_PLAN.md` (frozen held-out test).
- `reading.txt` (French), `15dec1607_en.md` (English), `reading_words.tsv` (word by word, with status and notes).
- Rebuild, from this folder or any other (each script moves to the target folder itself; no arguments needed):
  `python3 scripts/read.py` (word table and counts: 276/285), `python3 scripts/key_test.py` (rebuilds the training key
  into `verification/key_train_rebuilt.tsv`, prints its sha256, which must equal that of `verification/key_train.tsv`,
  and scores the held-out lines: 175/201), `python3 scripts/null_test.py` (shuffled control: mean 0.095),
  `python3 scripts/diff_AB.py` (the two blind transcriptions compared).

Andrew Beling (ajbeling), with AI agents (Claude Opus 5.5 for transcription A, the key and the reading; independent
Claude Opus agents for transcription B and the blind check). No person has checked the images.

# Six L. C. 15 notices in Le Figaro, 1881-1882, second key

Status: in progress

Six later L. C. 15 notices in the personal column (catalogue 5689, 5691, 5692, 5693, 5701, 5738) share one monoalphabetic table of 31 signs (23 letters and the digits 2 to 9), with digit signs for digraphs (2 = OI, 3 = OU, 4 = EU, 7 = ON, 8 = IN, 9 = EN). The table was recovered by Anxo (@jgs) in [issue 2039](https://github.com/dbourdeau/cyphersolver/issues/2039). It decodes all 180 signs to the literal lines below; the readings are partial. One key, so one folder for the six catalogue entries, which stay separate records.

| Catalogue | Issue | Transcription | Literal key output (`;` and `?` as printed) | Reading proposed by the contributor |
|---|---|---|---|---|
| 5689 | 1881-08-16 | [text](notices/5689/transcription.txt) | SAMEDIPARISDEUJOURSRAGAZ;MB | *samedi Paris, deux jours, Ragaz. M. B.* |
| 5691 | 1881-08-30 | [text](notices/5691/transcription.txt) | RAPAZ?TRISTLOINTADPQJAM;MLENDB | *Ragaz? triste, loin, t'ad(ore) p. q. jam(ais)*; MLENDB open |
| 5692 | 1881-09-18 | [text](notices/5692/transcription.txt) | BERNE;VOYINTTMSENTOIAUCJOI?AIECRITTADMB | *Berne*; VOY... uncertain; EN TOI resumes |
| 5693 | 1881-09-28 | [text](notices/5693/transcription.txt) | GENEV;REVPARSAMED?MERCTADTMCEURMB | *Genève ... par samedi, merci, t'ad(ore)* |
| 5701 | 1881-10-18 | [text](notices/5701/transcription.txt) | JOIBONHEURENFINTADENBRJEUNMOCCTONFRERTENDB | *joie, bonheur enfin, t'ad(ore) ... ton frère* |
| 5738 | 1882-07-02 | [text](notices/5738/transcription.txt) | AUGMCHAGRCRUELINJUSTICJURJAMAIADORTOUJOUR | *cruel, injustice, jur(e), jamais, adore toujours* |

The readings in the last column are the contributor's, stated in the issue; they are not tested here beyond the key output. The signs are those printed in Didier Müller's crops (apprendre-en-ligne.net/crypto/Figaro/1881 and /1882); the transcriptions were compared with all six crops (a PR review by an AI agent, not a person).

## Key

[key.tsv](key.tsv): 31 signs, 31 distinct values, no sign with two values. `python targets/figaro1881lc15b/replay.py` prints the six literal outputs, checks them against the lines above and counts the 180 signs (24, 26, 31, 30, 33, 36). The singletons h = Q (once, 5691) and q = Y (once, 5692) are weak: h = Q is supported only if PQJAM is read as *plus que jamais*; q = Y rests on VOY. Both stay provisional.

## How the key was found

By the contributor, working by hand across all six notices with code to check consistency. The earlier L. C. 15 family suggested that *eiv* is *t'ad*; trying *rianv* = SAMED and *git* = PAR explained the opening of 5689 and part of 5693; *v4w3tr* = DEU JOURS then predicted *e3w3t* = TOUJOUR in 5738, and *eiv* recurs after BONHEUR ENFIN in 5701. The contributor's script is a retrospective reconstruction with editorial anchors, not a blind solver. In the contributor's count 171 of 180 positions carry signs seen on another date; that is not an independent test. No reading of these notices was known to the contributor before; the family study by Daniel Navarro Leiva ([link](https://github.com/Dani-Navarr0/Ciphers/tree/5b0481799d3f5b2713c0e5c915e9ca9d22126dad/Solved/Le%20Figaro/1879-1881%20L.%20C.%2015%20family)) lists the six later notices as unidentified, and his table shares no value with this one.

## Extent

The contributor counts 130 of 180 signs as interpretable (22, 11, 21, 23, 27, 26 for the six notices in the order above), 72%. This is a count of signs, not words, and 5691 is at 11 of 26 (42%). With PQJAM (5 signs) added as a probable expansion the contributor's count is 135 of 180. No word count has been made. Below the 80% word bar and with one notice under 60%, so this is not written up.

## Transcription doubts

- tigik (5691, first five signs) - read: tigik giving RAPAZ; checked: image, decode, transcription; 5689 has tiuik giving RAGAZ, so the g may be a typesetting error for u. Kept as printed.
- ghwia (5691, signs 17-21) - read: ghwia; checked: image, decode, transcription; gives PQJAM with h = Q, a singleton.

## Remaining gaps

- 5691: positions 22 to 26 (MLENDB) open; Tigik gives RAPAZ where 5689 gives RAGAZ (tiuik); the print may carry g for u. Open.
- 5692: VOY and the following IN T T M S; q = Y provisional; resumes at EN TOI. Open.
- Interpretive gaps (abbreviations such as TAD, OCC, TEND B, JUR) in all six: not blocked, work remains.
- No independent test yet: other L. C. 15 notices of Oct 1881 to Jul 1882 not in this set that use the same key would be one.

## Escalation

- [x] siblings: the earlier L. C. 15 family (Navarro Leiva) compared; tables share no value.
- [ ] clear pages: not done.
- [ ] word-level count of the reading: not done.
- [ ] other L. C. 15 notices of the period tried with this key: not done.

## Credits

Key and partial readings: Anxo (@jgs). Transcriptions and the family study of the earlier system: Daniel Navarro Leiva. Crops and index of the Figaro notices: Didier Müller. Tool used by the contributor: OpenAI Codex (GPT-6). Source of the newspaper: gallica.bnf.fr / Bibliothèque nationale de France.

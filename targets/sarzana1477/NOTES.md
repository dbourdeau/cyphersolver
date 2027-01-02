# Sforza informer at Sarzana, ten cipher letters on nine DECODE records (ASMi cart. 1597 and 1598; catalogue 2629, family B of catalogue 1311, with catalogue 2402)

Status: read in part (2 Jan 2027). Nine of the ten letters are read; R5586 is read in part (68% of its words). Key recovered from
ciphertext-only. 1,146 of 1,349 cipher words (0.850, strict count; see "Read share" below). First landed 15 Nov 2026; further
reading 17 Dec 2026; two letters of cart. 1597 added 2 Jan 2027.

Split out of `targets/sforza1598` (family B) because it has its own key (one key, one entry). The work log, with every step and the
controls, is in `../sforza1598/NOTES.md` under "family B". The working files (flags, emendations, crops) are in `../sforza1598/famB/`.

The folder name `sarzana1477` is historical: it records the working date of 15 Nov 2026 (1477-1479), which the letters' own
names now argue against (see Setting). The name is kept so that links do not break.

## Documents
Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598 and, for the last two, cart. 1597 (via DECODE). All are wholly in cipher, with no year written:
- R5562, no. 88, 5 December, from Sarzana (the date line reads *Sarzane* on the image, 17 Dec 2026), 686 signs
- R5572, no. 98, 13 March, from Sarzana
- R5573, no. 99: **two cipher letters and a slip in clear on one DECODE record** (found by Jakub Frąckiewicz, issue #2605):
  - f. 150, 23 March, from Sarzana, 259 signs (`transcription_R5573.txt`)
  - f. 149, 23 May, from Sarzana (*Serzene*), 342 signs (`transcription_R5573b.txt`, called R5573b here)
  - f. 148, a slip in clear in another hand: five lines from the end of a letter ("... restaremo ben satisfacti de lui"), looked
    at on the image 17 Dec 2026 but not transcribed. Its words do not match either cipher slip, so it is not their decipherment;
    whether it belongs to them is not known
- R5575, no. 101, 20 February, from Sarzana
- R5576, no. 102, 7 June, from Sarzana
- R5577, no. 103, 17 July, from Sarzana
- R5586, no. 112, 8 February, from Florence
- R5416, **cart. 1597** no. 116, April (the day rests on one doubtful sign), from Sarzana, 760 signs (added 2 Jan 2027, issue #6061)
- R5456, **cart. 1597** no. 156, 11 September, from Sarzana, 633 signs (added 2 Jan 2027, issue #6045)

## Cipher and key
A homophonic substitution of about 35 signs, with one to three signs per letter (`keyB2.json`). Two pairs of look-alike signs:
- The underlined "rr4" (W) is o; the plain "r4" (R) is m.
- S is h; the 5-like sign is v.

The 3-like sign with a tail below (label `g`) is **z** (17 Dec 2026, issue #2605); it was s in the key until then. It stands in a
z-place at all 27 of its occurrences in the seven letters: Firenza, Galeaz-, Sarzane, cominza, mezo, Ponzano, senza, mezani, and
R5572's *Zenoa*, *zenoese*, *Zenoa*. In R5572 this turns "Seno ... senese" (read as Siena) into **Genoa**: "a Zenoa uno Bartolomeo
Borela, zenoese ... gubernatore de Zenoa, retenendo in lei Casteleto", the Castelletto being Genoa's fortress.

The o-with-cross and the digit-like signs 6 and 10 are nulls set between doubled letters. No code words were seen.

`decrypt.py` writes `decryption_R*.txt` (keyB2.json applied to `transcription_R*.txt`, nothing edited); `measure.py` gives the
read share below.

## How it was read
1. CTTS (Lasry's solver, run headless) on R5562 alone: 24.09 M against 10.73 M shuffled. Two seeds agree.
2. The key read the six other letters unchanged. Cover by words of 4+ letters: 0.54-0.67, against 0.10-0.17 shuffled.
3. Review: 130 positions flagged by a 5-gram model. 38 fixes were confirmed on image crops and 5 dropped.
4. The doubling-mark nulls were then identified.
5. Further reading by Jakub Frąckiewicz (issue #2605, 17 Dec 2026), below.

## 17 Dec 2026: further reading by Jakub Frąckiewicz (issue #2605)
Jakub Frąckiewicz (KubaFracek, Historical Cipher Decipherment Laboratory; Anthropic Claude made his transcription and assisted with
the reading) sent sign lists of six of the letters (R5586 not read), a key table, a decoder and an edition (his repository,
commit 3d2a1f3, `experiments/exp39_sforza_sarzana/`, MIT licence). He says his key was found independently from R5562 and that he
saw this work only after his readings were made; that cannot be checked here, and our readings were public from 15 Nov 2026.
His key is ours in other labels. Checked by the PR review (17 Dec 2026):
- **R5573 f. 149.** His rows 7-12 were decoded with his key table by our own code and give his text letter for letter; relabelled
  into our sign names (tt=T, rr=D, rb=R, mb=M, t+=H, o+=O, pp=P, q=4, ff=F, nb=N, q+=Q, xrb=W, z=g, g+=G), `decrypt.py` gives the
  same text with keyB2.json (`decryption_R5573b.txt`). The sign in *du[b]itare* (row 7) is the crossed t (p) on the image, the
  sign of *al presente*, so the writer wrote p for b. On f. 150 his signs and ours agree on 252 of 260.
- **g = z**, as above: our own transcription already kept `g` apart from the s-signs T and d; the key alone gave it s.
- **Open words.** Applied:
  - R5573 *canteera* → "ma che Iocante era in pensiero": a re-division of the key output, no sign changed. Giocante as a
    Corsican lord is his identification, not checked.
  - R5572 *Miser Andremto* → *miser Andreoto dal Maino*: on the image (row 5, enlarged) the sign after *Andre* is the x run into
    r4 (W, o), a different shape from the plain r4 of *miser* in the same row, and the row ends "9 k" (*to*). Transcription R→W.
    His row 5 seems to drop that final k, so his *Andreot[o]* needs no bracket; the name is written in full. Andreotto del Maino
    as a ducal courtier is his identification, not checked.
  - R5562 *{ma}miglio* → *famiglio* (row 5): on the image (17 Dec 2026) the first sign has a bar through it, like the barred n
    (N, f) of *Firenza* in row 1, and unlike the r4 two signs later; it lies on a fold. His key lists it as a barred 4-like q, f;
    either way it is f. Transcription R→N. R5575 has *famiglio di l'arcivescovo* in full.
  - R5575 *{mas}cano* → *passano*: on the image (row 4) the first sign is the crossed t (H, p), not r4. Transcription R→H. The two
    x-signs of the word look alike on the image; our transcription takes both as a (X), giving *passano*; he reads the second as e,
    *passeno*. The sense is the same.
  - R5562 date line → *Sarzane*: on the image (row 14) the signs are "r4 p tt p 3 ʒ 8 o+ m": the sign after 3 is the tailed 3 (z),
    not 5, and the row is not torn there. Transcription 5→g. The place is Sarzana.
- **Still open in his text too:** *vala* (his "di se luale gli o", not understood), *promqso* (R5577, his prom[e<q]so), *si
  s'gain* (R5562, his "si s[t<d]a"); in R5573b *ser che*, *tacetendo* and *u*, which he leaves not understood.
- **Second transcription.** His sign lists of six letters are a second transcription by another reader. His decode against our
  raw key output (difflib over letters): R5562 0.964, R5572 0.957, R5573 (f. 150) 0.969, R5575 0.951, R5576 0.947, R5577 0.976.
  Most differences are the h/v and o/m look-alikes already fixed by hand in our readings, plus the z sign.
- His files are not copied into this folder; the relabelled f. 149 sign list is `transcription_R5573b.txt`.

## 2 Jan 2027: two letters of cart. 1597, R5456 and R5416 (issues #6045 and #6061)
Mikael Hammarlind, with ChatGPT, copied both letters again in our sign names and applied `keyB2.json` unchanged; Muse (Meta AI) checked
the flagged places on the images for him. Packages: Zenodo 10.5281/zenodo.25879648 (R5456) and 10.5281/zenodo.25883956 (R5416), CC BY 4.0.
He had the key and the earlier decode in sight, so the copies are not blind.

**Earlier work on the same two letters.** Prabal Gupta recovered his own keys for them from the ciphertext alone (PR #825, 20 Nov 2026)
and sent partial readings (PR #928: 98 of 136 and 131 of 166 words). They are in `../sforza1597/outside_prabal-rje_2026-11-19/`. His keys
were not known to be this one until now.

Checked by the review (an AI agent, for the maintainers): our copy of the key on his signs gives his text. 629 of 633 and 753 of 760 signs
have a value. The images were not seen.
- R5416: he counts 148 of 166. *referto* (row 3) and *ferarese* (row 12) are holes here, because his own image check reads the first sign
  otherwise and cannot decide the second: 146.
- R5456: 128 of 139, his count too. A few places of the English were corrected (*E stato quieto, ha confortato*).
- *La Meglia* (R5456) is probably Ameglia near Sarzana, from the sense; not checked.

**Seven letters move to read.** Since 1 January 2027 a letter is read when 75% of its words stand in connected sentences. The eight
letters of cart. 1598 were read again for this: R5562, R5572, R5573 (both slips), R5575, R5576 and R5577 (85% to 91%) are connected Italian,
with no more than four words in any of them that give no sense, and are now marked read. R5586 (68%) stays read in part. No count changed.

## Read share (17 Dec 2026; two letters added 2 Jan 2027)
Measured with `measure.py`: each reading aligned with the key output by `docs/_replay.py`'s compare(), words counted over the
reading. A word is read only when it is the key's output (u/v, i/j, i/y folded). Holes: words in { }, [?] and [...], words with a
supplied or corrected letter in [ ], and words that depart from the key output without a mark. The last are most of the holes:
the readings of 15 Nov 2026 were made before the rule that every emendation is marked (16 Nov 2026), and their h/v and o/m
look-alike corrections (*che* for key *cve*, *haver* for *vaver*, *Tomasino* for *Tomasinm*) and spelling normalisations
(*esser* for *eser*) are not marked. Under the strict count they are holes.

| Letter | Words | Read | Share |
|---|---|---|---|
| R5562 | 146 | 127 | 0.870 |
| R5572 | 81 | 73 | 0.901 |
| R5573 (f. 150) | 62 | 53 | 0.855 |
| R5573b (f. 149) | 76 | 69 | 0.908 |
| R5575 | 224 | 194 | 0.866 |
| R5576 | 106 | 90 | 0.849 |
| R5577 | 126 | 114 | 0.905 |
| R5586 | 223 | 152 | 0.682 |
| R5416 | 166 | 146 | 0.880 |
| R5456 | 139 | 128 | 0.921 |
| all | 1349 | 1146 | 0.850 |

The earlier figure, 0.897 (15 Nov 2026), was a different measure (letters inside dictionary words by a segmenter over the
decryption) and is replaced. R5573b: 3 marked (*du[b]ita* three times) and 4 not understood (*ser*, *che*, *tacetendo*, *u*).

## Setting
**Date: undated, probably 1464-1468 (inference).** Proposed by Jakub Frąckiewicz (issue #2605) from the letters' own names:
- *Piero de Cosmo* (R5572), Piero di Cosimo de' Medici, died 2 Dec 1469, is alive;
- *duca Iohani* (R5575), John of Anjou, died Dec 1470, is alive;
- *Iovan Coscia* (R5575), Giovanni Cossa, died 1476, is alive.

*Madona* and *el signore* fit Bianca Maria Visconti and Galeazzo Maria Sforza (1466-1468) as well as Bona of Savoy and Gian
Galeazzo (1477-1479). On this dating *meser Ludovico* would be Ludovico Campofregoso, lord of Sarzana to 1468 (his inference), not
Ludovico Sforza in exile at Pisa. *Nicodemo*, to whom the writer reports in Florence (R5562), fits Nicodemo Tranchedini as Milanese
resident in Florence in the 1450s-60s (the PR review's addition from general knowledge, to check in DBI). The death dates above are
his, not checked here against a reference work. None of this is checked in the archival registers.

The working date of 15 Nov 2026 was 1477-1479: Ludovico Sforza's exile at Pisa (May 1477 - Sept 1479) under the regency of Bona of
Savoy, with Tommasino Campofregoso as lord of Sarzana, Corsica held by Milan from 1464 to 1481, and Nicodemo Tranchedini at Genoa in
1478 (DBI). The three living men above make that date unlikely.

The writer is a Sforza informer at Sarzana, and arranged to be given the chancellorship of Volterra as cover (R5575).

## Transcription doubts
- N (R5416 row 3, sign 13) - read: N, f (*referto*); checked: image (the contributor's tool reads the sign for i), decode; a hole
- N (R5416 row 12, sign 33) - read: N, f (*ferarese*); checked: image (the contributor's tool cannot decide), decode; a hole
- ? (R5416: 7 signs; R5456: 4 signs) - read: no value; checked: image (contributor); folds, blots, a tear, a hole, a stamp
- six marks at the end of R5416 row 14 - read: left out, perhaps not letters; checked: image (contributor)
- R (R5572 row 5, before "9 k") - read: W, o (*Andreoto*); checked: image, decode, transcription (KubaFracek: xrb); the x run into r4, unlike the plain r4 of *miser* in the row
- R (R5562 row 5, first sign) - read: N, f (*famiglio*); checked: image, decode, transcription (KubaFracek: qb, f); a barred sign on a fold, not r4
- R (R5575 row 4, before "X T T X O 7") - read: H, p (*passano*); checked: image, decode, transcription (KubaFracek: t+); the crossed t
- 5 (R5562 row 14, sixth sign) - read: g, z (*Sarzane*); checked: image, decode, transcription (KubaFracek: z); the tailed 3, not 5
- X (R5575 row 4, second of the two x-signs of *passano*) - read: X, a; checked: image, transcription (KubaFracek: x, e, *passeno*); the two signs look alike on the image; either value gives the same sense
- the h/v (S/5) and o/m (W/R) look-alike pairs elsewhere - read: by sense in the readings of 15 Nov 2026, not marked; checked: image at the 43 flagged positions (15 Nov 2026); counted as holes until marked or corrected in the transcription

## Remaining gaps
- R5586 ends of ll. 9, 11, 12 and a struck word in l. 13 - blocker: illegible; creases, holes and an erasure on the leaf
- R5586 date line in numeral-like signs (dd, bb, e) - blocker: open-codes; signs outside the letter key, each once
- open words si s-gain (R5562), vala (R5573), promqso (R5577), ser che, tacetendo, u (R5573b) - blocker: open-codes; the key's letters, not understood here or by the second reader
- eleven signs without a value in R5416 and R5456 - blocker: illegible; folds, blots, a tear, a hole, a stamp
- R5416 na, vvla, Risana, te dano vita, lice; R5456 fucto and a word of one lost sign - blocker: open-codes; the key's letters, doubtful or not understood

## Escalation
- [x] siblings: all 110 letters of cart. 1598 grouped by hand; no other letter uses this key; in cart. 1597, R5416 and R5456 use it (2 Jan 2027); the second cipher slip of R5573 (f. 149) found by the contributor and read (17 Dec 2026)
- [x] clear-pages: the clear leaves in cart. 1598 were checked; none is a decipherment of these letters. R5573 f. 148 (clear, looked at 17 Dec 2026) does not match either cipher slip
- [x] known-keys: the 93 key sheets of cart. 1598 and the 115 of cart. 1597 were scanned (for family C); no family B alphabet among them
- [x] print: DBI and web reference works for the names; no edition of these letters found
- [x] key-rebuild: key annealed on R5562, refined by 5-gram flags, image checks and the doubling-mark nulls; g = z added 17 Dec 2026
- [x] retry: every flagged position and open word was retried with the refined key; whole-line image pass on the open words; five open words settled on the image with the second reader (17 Dec 2026)

## Credits
Key, transcription of seven letters, readings and translations: this project (Daniel Bourdeau with Claude, 15 Nov 2026). Further
reading (17 Dec 2026): Jakub Frąckiewicz (KubaFracek), Historical Cipher Decipherment Laboratory, with Anthropic Claude for the
transcription and reading help: the second cipher slip of R5573, g = z (Genoa for Siena), *che Iocante era*, *Andreoto*,
*famiglio*, *passano* and *Sarzane*, and the 1464-1468 dating. DECODE (images). R5416 and R5456 (2 Jan 2027): transcription, reading and translation by Mikael
Hammarlind, with ChatGPT and, for the image check, Muse (Meta AI); earlier keys and partial readings by Prabal Gupta.

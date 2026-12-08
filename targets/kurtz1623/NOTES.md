# kurtz1623: Kurtz von Senftenau's main cipher, letters of 23 Dec 1623 and 27 Apr 1624

Status: in progress

Catalogue 1227 (in part: regests 59078 and 59133).

Contributed by Andreas Jäger (GitHub JaegerAndi) in issue #1498 (8 Dec 2026), as the archive
"Kurtz 1623/24" (Zenodo), made with Claude through Claude Code. This target holds the part about the
Kurtz main cipher (catalogue 1227 in part: regests 59078 and 59133). The third item, regest 59173
(Kurtz to Althan, 8 Oct 1624), is in another cipher and is filed as `targets/kurtzalthan1624/`
(key recovered from ciphertext-only, written up). The pointer to the online edition came from
issue #1101 (aymeloglu).

## Documents

| id | shelfmark | from / to | cipher |
|---|---|---|---|
| 16231223a | HHStA Wien, Türkei I, Kt. 109, Kv. 1, fol. 166r-169v (regest 59078) | Kurtz, Constantinople, to Ferdinand II | 42 passages |
| 16240427 | HHStA Wien, Türkei I, Kt. 109, Kv. 2, fol. 151r-152v (regest 59133) | Kurtz to Hans Caspar von Stadion | passages throughout |

Images and the edited clear text: QhoD (Quellen zur habsburgisch-osmanischen Diplomatie, GAMS Graz),
`o:kuse.l.hbg.16231223a` and `o:kuse.l.hbg.16240427`; the edition prints the cipher as `[chiffre]`.

## Key

`contributor_jaeger/key_system1.tsv` (= `daten/schluessel.tsv`). Built from the 24 cipher passages of
Kurtz to Ferdinand II, 12 Dec 1623 (`o:kuse.l.hbg.16231212`), which carry an interlinear decipherment
of the time: 54 sign forms (42 letter signs for 23 letters, most letters two signs and n three; 8 nulls;
4 word signs: e. May., Bethlen, obristen visier, probably zu). A digit pair written as one sign differs
from two digits (27 = a against 2 7 = e f; 25 null against 2 5 = e t; 45 = c against 4 5 = t t).
20 more forms first seen in 1624 were valued by hill climbing against a 5-gram model of the edition's
clear text (`daten/neue_zeichen_werte.json`, `daten/neue_zeichen_lm.log`).

Method class: key recovered based on adjacent plaintext (a sibling letter's decipherment in the same
series), not ciphertext-only and not a key of the time.

## Reading (contributor's count, `daten/wortzaehlung.json`)

| letter | words | sure | probable | unresolved | sure share |
|---|---|---|---|---|---|
| 16231223a | 756 | 714 | 40 | 2 | 94.4% |
| 16240427 | 542 | 495 | 45 | 2 | 91.3% |

Reading files: `daten/lesung_*.md` (every change with its reason and grade) and
`daten/lesefassung_*.md` (the reading), English in `readings.csv`. Both letters are under the read bar:
probable words count as holes. The content agrees with the decipherments of the time of 6 and 26 Jan
1624 (the deal with Ali Aga: 8,000 for him, 5,000 for the grand vizier, a bond for 13,000).

Edition corrections the contributor proposes from the 12 Dec 1623 key passages (not checked here):
passage 13 "dreyssig tausent", not 3,000; passage 15 "amovirung".

## Review (8 Dec 2026, maintainer round 23)

- **Test 1 (held out from the key).** `code/05` (read, not run: running the contributor's code was
  refused by this session's permission check) builds the key from `abschrift_1212_A` passages 1-24 only.
  Applied to the 33 deciphered passages not used (24 Sep 1623, all 27; 12 Dec 1623, six): 89.4% of 682
  letters, 74.8% of 135 words; 200 shuffled keys at best 11.4%. Structurally held out, but no freeze
  reached GitHub, no timestamp and no issue comment came before it, and it was made after 27 Nov 2026,
  so the order rests on the contributor's record. Normalisation is lenient (u/v, i/j, doubled letters).
- **Test 2.** 29 Aug 1624 against its chancery copy, reported with the 12 Dec key alone: 87.7% of
  letters in common runs. Not touched by the language model.
- **Test 3** ("22 passages of 1624 decrypted blind before their decipherments were found", 91.5%):
  not verifiable as blind. The 5-gram model's corpus (`tei_corpus`, left out of this filing) holds the
  edition's printed decipherments, and the values of the new 1624 signs were fitted with that model.
- **Not checked here:** the transcriptions against the images (gams.uni-graz.at refused by the
  network on 8 Dec 2026); the archive's own scripts were not run.
- `contributor_jaeger/SHA256SUMS.txt` lists the whole Zenodo archive; `tei/`, `tei_corpus/` and
  `daten/lm5.json` were left out (edition copies and a derived model), and the Althan files moved to
  `targets/kurtzalthan1624/contributor_jaeger/`.

## Transcription doubts

- 16231223a, 16240427: the probable words are mostly places where the blind transcriptions x and y
  disagree, or where a digit pair could be one sign or two (27/2 7, 25/2 5, 45/4 5). Not checked:
  image, decode. The reading files list each one.
- 16231223a passage 23: sign after "fr" (high loop with a dot), valued from sense only. Not checked:
  image.

## Remaining gaps

- 85 probable words (40 + 45): each needs its sign looked at on the QhoD facsimile. Blocker: none from
  outside; GAMS was unreachable from the review session only.
- 16231223a/23: the large half-circle word sign read as "Sultan" (single use, from sense). Open code.
- 16240427/1: a Gamma-shaped and a box-shaped word sign (a person at the Porte; a party allied with
  England). Single uses, no decipherment. Open codes.
- The other letters of the series read in the archive (`lesefassung_16240318`, `0525`, `0810`, `0903`,
  `1003a`, `1008`) are outside catalogue 1227 and not reviewed.

## Escalation

1. Image check of every probable word and digit-pair split on the QhoD facsimiles (from a network
   that reaches gams.uni-graz.at, or with Chrome). If most resolve, both letters may pass 95%.
2. Look for the word signs in other Kurtz letters with a decipherment of the time in the edition.
3. Ask the HHStA whether a decipherment of 59078 or 59133 is filed elsewhere (the contributor could
   not reach the archive's information system).

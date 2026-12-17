# Saltillo, 13 May 1912: Roque González Garza to Federico González Garza (catalogue 10765)

Status: read after matching with an external key (16 Dec 2026), written up as docs/saltillo1912.html: 111 of 112 groups, the card
Clave No. 0 of the Archivo Federico González Garza (CEHM-Carso CMXV.16.1557.1, scan 2). Submitted as issue #2465 by
Kazuma Hakushi (`kazumah1`, with OpenAI Codex); integrated here from the issue and a reproduction by the PR review
(an AI agent, for the maintainers). Page: docs/saltillo1912.html (16 Dec 2026).

## The document

One telegram, Saltillo, 13 May 1912, from Roque González Garza to Federico González Garza (secretary of President Madero),
about changes to the Coahuila ticket. Two copies in CEHM-Carso: manuscript `CMXV.26.2557.1` (two images, Hotel Coahuila
paper) and typescript `CMXV.26.2560.1-2`. The cipher is 13 passages inside clear Spanish; 112 groups, 63 distinct
(`transcription.txt`, one line per passage; counts by `docs/_check_profile.py --measure`). Where the typed groups are
ambiguous the submitter follows the manuscript (131 in passage 02, 23 in passage 11). This is catalogue 10765 ("The
González Garza brothers and the Clave D.O. letter").

## The key

`key.tsv`: Clave No. 0, CEHM-Carso `CMXV.16.1557.1` scan 2. The two-digit letter grid (row digit then column digit;
column digits 4 9 3 7 8 0 2 6 1 5; each letter has three numbers, one per row digit 3,1,7 / 8,9,2 / 6,4,5) and the 58
syllables numbered 180 ba ... 123 tu. The word values 85-122 of the card are not used. The card was matched to the
telegram by application, not by the heading: the label "Clave D.O." alone does not identify it. The key is our own
earlier transcription (`targets/ornelas1914/plan/frozen_run/keys/clave0_words.tsv` and `grids_1557-1.tsv`, an AI agent,
25 Nov 2026), which agrees with the card the submitter used (he names the transcription of Andrew Beling and
collaborators, PR #1032, as his source; not compared here). Clave No. 0 had been tried on `dieguez1914`, a different
telegram, and missed; this is the first text it reads.

## Reading (reproduced)

The PR review rebuilt the card from the layout above, wrote its own decoder (no code of the submitter copied; his repo
licence was not checked) and decoded the 13 passages: sunto, interesesmodificarlista, pdrgonsalezgarsa, antoniorodriguez,
gm, andresviescasenado[236]spreginaldocepeda, jesuscarranza, locales, trito, candidatura, iniciarcampana, carranza,
modificaciones. 111 of 112 groups decode; `decryption.tsv` lists every group. Matches the submitter's table exactly.
The numbers 87, 91, 95 and 97 also carry word values on the card; the letter grid is used throughout, and reads
sensibly. A check inside the document: on 14 May Federico queried `176 27 169 171 124 25` (candidatos) and Roque
corrected with `176 97 169 171 123 137` (candidatura), identical to passage 10; 27 and 97 are both n.
Context agrees: Reginaldo Cepeda, Jesús Carranza, Andrés Viesca and Antonio Rodríguez are consistent across passages and
with the Coahuila ticket of 1912. Sense reading: about 99 percent of groups, one open code.

The wording "sunto" and "trito" are literal outputs: the cipher groups begin after the clear first letter ("a-sunto",
"[dis]-trito"). Initials (P. D., G. M.) and "Hernández pase partidarios" are left as the submitter gave them.

## Images seen

The PR review viewed the typescript `CMXV.26.2560.1-2.0001.jpg` in the Browser pane and found the printed groups equal to
`transcription.txt` on the lines visible. The manuscript images (`2557.1`) were not opened. No person has checked a sign
against the image. Images: CEHM-Carso; a write-up would use a snip of the typescript, credited, not the sheet.

## Transcription doubts

- Passage 02 (131 in the manuscript, the typescript differs) and passage 11 (23 in the manuscript, the typescript differs). read: 131 = se (intereses), 23 = m (iniciarcampana). checked: image, decode, transcription; image means the typescript 2560.1-2 lines visible only (the manuscript images were not opened); the submitter collated both copies.

## Remaining gaps

- Group 236 (passage 06, position 14, in both copies) is outside the card (no value; blocker: no key material for it).
  Changing it to 136 would give "senadores" (re), which is conjecture. Status: blocked until a key page or a
  further card is found.
- Initials P. D. and G. M. and the clear words "Hernández pase partidarios" are not expanded here (workable: a
  historian of the 1912 Coahuila elections).
- The manuscript copy was not collated by us (workable: open `CMXV.26.2557.1.0001/0002.jpg`).

## Escalation

- [x] known-keys: Clave No. 0 matched (this reading).
- [x] siblings: `dieguez1914` (Clave No. 0 missed, different telegram); the 14 May query and correction (CMXV.26.2566.2-2,
  CMXV.26.2568.1) agree with passage 10.
- [n/a] clear-pages: clear Spanish within the telegram is the submitter's reading.
- [x] print: no earlier reading found (his own search, priority.md in his repository; ours: none in the repository or in
  vetting_2026-12-13_dbourdeau_gonzalez_garza). Manuel Plana described the negotiations only.
- [ ] 236: see Remaining gaps.

## Credit

Kazuma Hakushi (`kazumah1`): the transcription, the match of the card, the reading and translation (issue #2465,
`https://github.com/kazumah1/historical-findings`, commit 8ff9b2e, saltillo-1912). Contamination: Clave No. 0 had been
posted by us (25 Nov 2026) and sat in the fonds, so this is a known-key match; no earlier reading of the telegram is known.

## Reproduction

`key.tsv` plus `transcription.txt` give `decryption.tsv` with any 20-line script; no replay script is stored here.

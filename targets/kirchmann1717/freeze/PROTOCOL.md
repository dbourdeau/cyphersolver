# Protocol: DECODE key R5075 on the Kirchmann-Manteuffel cipher of Loc. 00695/05 (written 9 Dec 2026, before decoding)

AI agent (Claude Opus 5.5) with one blind helper; local only; nothing posted.

## Why this key
"Copie de la lettre de 131 du 26 Xbre 1716" (695/05 frame 0046R) and the letters around it name 131 as the writer and
126 as a destination ("le voiage de 131 envers 126", frame 0045R). DECODE R5075 (HStA Dresden 10026 Loc. 03233/02 ca.
f. 135; title page "Chiffre de Monsr. Pultenay et Loss, Kirchmann, Watzdorff") lists 131 Kirchmann and 126 Mr de Loos,
has letters in threes from A = 10-12 (plus 82-105), and a second table of numbers written struck through ("Chiffres
raiez": 200-225 = a-st, names 1-9 and 226-325) with the note "Un chiffre raie d'une seule ligne p.e. [12] est
signifiant, et annulle le precedent". The 695/05 letters have many struck groups. The earlier single trial on 0046
(flemming_decode_2026-12-09/T1717) dropped the struck groups as nulls, which this note says is wrong.

## Disclosure (what was seen before this protocol)
- While identifying the key the lead agent decoded by eye the first cipher run of 0046R (after "d'abord en sorte, que";
  it gave "[339 Görtz] en eut avis par la t..") and the first dozen groups of 0052R ("je ne doute pas qu..").
- The lead agent has READ the period decipherments 0048R/0049L (letter of 26 Dec 1716) and 0054R (answer of 5 Jan 1717)
  and transcribed them (`../clear/`), and has seen 0049L items 3-8, used only as plant text.
- No other run of any letter has been decoded. Those two runs are EXCLUDED from scoring (below).
- The key is a period original, not built from these letters, so the ground-truth tests are tests of the key
  identification and the cancel rule, not of a break.

## Key
`keys/R5075_key.tsv` = reading A (`keys/R5075_readingA.tsv`, lead agent) settled against reading B (helper, made later
from the DECODE images, without the letters' decodes) by the settle rule below. Only the letter table (6-105), the
struck table (1-9, 200-325) and the names 106-489 are used. No value is added from the letters. Values the key does not
give (unstruck 1-5, blank numbers, blank struck numbers such as 268) are holes.

## Decoder (`scripts/r5075.py`, frozen)
Left to right within a run: a plain number gives its value; a struck number (written xN) removes the preceding output
item of the same run and gives its own value from the struck table (or a hole if the table is blank there); a doubtful
group {a|b} is a hole and cancels nothing. Letter segments are separated by names and holes.

## Letters, transcriptions, settling
- G1: Kirchmann ("131") to Manteuffel, 26 Dec 1716, copy: 0046R from "d'abord en sorte, que" to the page end, and 0047L.
  Run 1 of 0046R excluded. Clear: `clear/C0048R_0049L.txt` (period decipherment items 1-2).
- G2: Manteuffel to Kirchmann, 5 Jan 1717, copy: 0052R. Its first cipher run (after "en gros sur l'une et l'autre, que")
  excluded. Clear: `clear/C0054R.txt`.
- N1: "Copie de la lettre de 131" (p. 42), 0059R, all runs. No period decipherment of this letter was found in frames
  0044-0086 (contact sheets and the openings of the clear pages 0048, 0049, 0054, 0055, 0065-0067 were looked at); a
  few interlinear glosses are on the page and are not used.
- Transcription A: lead agent. Transcription B: one helper that never saw any key, decode or A (done, `blindB/`).
  `scripts/compare.py` lists disagreements. Settling rule: a disagreement is settled when the lead agent, looking at an
  enlarged crop of that group without decoding it, reads it as A or B (or a third reading) with confidence; otherwise
  it stays {a|b} and is a hole. Settled files are hashed (manifest addendum) before decoding.

## Measures and pass marks (fixed now)
- Ground truth (G1, G2): `scripts/gt_test.py <clear> 1000 1717 <settled>:<excluded runs>`: decoded letters inside
  matching blocks (length >= 3) of an alignment with the clear / all decoded letters. Null: 1,000 keys with the letter
  values shuffled over the plain and, separately, the struck letter numbers (seed 1717). **Pass: >= 0.80 and above the
  null maximum.** Also reported, not graded: the same letters decoded with struck groups dropped as nulls.
- Language (N1, and also run on G1 and G2 for information): `scripts/lang_test.py 1000 1717 <settled>`: strict word
  cover with the round-1 scorer and lexicon, unchanged. Nulls: shuffled key, and shuffled order of the groups within each
  run. **Pass: >= 0.80 and above both null maxima.** Plants (`plants/plants_A.txt`, French enciphered with reading A
  and the rule, 150-400 letters): language 0.88-0.92 against shuffled-key maxima 0.61-0.67; ground truth 0.99-1.00
  against 0.07-0.14.
- Each test is run once on the settled files. Misses are reported as misses.

# M. Pérez Romero (Tokyo) to President Venustiano Carranza, two letters in key "ONCE", 18 September 1918 (`perezromero1918_once`)

Status: read in part, open avenues

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

875 of 949 cipher words come from the key (92.2%). The other 74 have a wrong letter, almost always one, and their sense is clear; one more word (*que*) is supplied.

- **Catalogue:** `#12996`
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/101, tomo VIII, PDF pp. 270–275 (Memórica México; legation folios 1979–1984).
- **Correspondents:** M. Pérez Romero (Mexican Legation, Tokyo) → President Venustiano Carranza (Mexico City).
- **Date:** 18 September 1918 (stamped received Palacio Nacional 27 December 1918).
- **Cipher system ("ONCE"):** Period-5 polyalphabetic substitution using five mixed alphabets (`K1..K5`) written without word breaks, with two polyphonic cipher letters (`K3:j = e/p` and `K5:j = o/s`). Both letters open with the key indicator `ONCE` and use the exact same five alphabets.
- **Prior work:** `research/sweep_2026-12-27_ahsedena_4815/make.py` and catalogue `#12996` already record that Daniel Bourdeau solved the five alphabets on PDF p. 270 on 27 December 2026 with a draft of its opening. The present folder independently transcribes and deciphers all 5 cipher pages across both letters (4,735 cipher letters).

## Recovered five alphabets (cipher `a..z` → plain)

- `K1`: `eroalbxcydfzhjuwmgnpiqstvk`
- `K2`: `ueroiazbxcdyfhgjwlmnkpqstv`
- `K3`: `zkilwgtuqersoaybcxdfvhjpmn` (`j` polyphonic `e/p`)
- `K4`: `oabcudlfkhjizmrnpeqsgtvwxy`
- `K5`: `ilguyekrtoavbcwdfzsjxhmnpq` (`j` polyphonic `o/s`)

## Coverage and verification

- **Transcription:** 4,735 cipher letters across both letters (all 5 cipher pages, PDF pp. 270–274; p. 275 carries the signature of Letter 2), split into 16 segments at the 7 single-letter clerk phase slips (marked with pencil slashes on the original scans).
- **Mechanical replay:** `docs/_replay.py perezromero1918_once --check` compares the key output with `reading.md` itself (since 29 December 2026; before, with a copy of the text typed into `replay.py`, which differed from `reading.md` in 16 words, as Brice Dudout found). It reproduces all 4,735 cipher letters with `0.0%` unmarked differences: `4,547` exact + `1` `i/y` + `106` declared polyphony = `4,654/4,735` units (`98.3%`), and `778` exact + `1` `i/y` + `96` declared polyphony = `875/949` words of the reading (`92.2%`), with `74` bracket-marked words (`81` letters) and one supplied word (*que*). Words are now counted over the words of the reading: the earlier 957 counted a word split by a phase slip twice. Because `92.2%` is below the 95% word-level read bar, the target is classified as `read in part`. Marking the 16 words alone gives 864 of 949 (91.0%); the two key points below give the rest.
- **Two changes from the text itself (Brice Dudout, review of PR #4742, 28 December 2026; applied 29 December):** `K5:s` gives *h*, not *s*: the letter falls in K5 eight times and the reading has *h* every time (*He*, *haber*, *Ishii*, *Nawashima*, *ha pedido*, *había* twice, *habrá*); plain *s* in K5 is `j`. The sheet has *s* at these places (PDF p. 270, *oesbs* and *jddrsdhjoi*, compared with the scan in the review), so this is the key and not a misreading; `K5:v` also gives *h* (twice). *Mendes* is spelt so all three times, through two well-attested cells (`K4:t`, `K2:x`), so it is the writer's spelling and not a slip. Together 11 words. `K4:m` stands three times for *w* in *Nawashima* and once for *m*; not changed, because the three are one name. `control.py` was not run again after the change of `K5:s`.
- **Statistical control:** `control.py` runs 5,000 independent random permutations of the 5 mixed alphabets against `es-modern` 4-gram LM: real = -2.259439, null mean = -7.913821 (sd = 0.322890), z = +17.51, 0/5000 exceedances, p = 0.000200.

- **Test on the second letter (`letter2_test.py`, write-up of 28 December 2026):** the five alphabets were solved again from letter 1 alone (2,561 letters), without `key.tsv`. Applied unchanged to letter 2, they give the same letter as `key.tsv` in 2,134 of 2,174 places (98.2%); the best of 1,000 shuffled keys scores -6.89 against -2.39. The test was not announced beforehand. Run again on 29 December 2026 with the corrected key (`K5:s` = h); before that 2,151 of 2,174.

## Transcription doubts

- one letter on PDF p. 270 (c or e) - read: as in ciphertext.txt; checked: image, decode; noted in the review of PR #4742, which compared seven lines of that page.
- the letters of the 74 bracketed words - read: as in ciphertext.txt; checked: image, decode; only those in the 700 letters of p. 271 were compared with the scan a second time (two corrected), the rest are open (see Remaining gaps).

## Remaining gaps

- **74 bracket-marked words across Letters 1 and 2 (`81` single-letter differences, blocker: workable):** All 74 words where the reading differs from the mechanical output of `key.tsv` are marked in square brackets in `reading.md` and enumerated in `replay.tsv`. Most are single-letter clerk/typist slips or OCR/visual misreads on the 5-page typescript (e.g. `Nawashima` typed as `nazashima`/`nawassima`/`napaoima`, `usted` as `usved`/`usoed`, `había` as `hauia`/`sabia`, plus 7 single-letter phase slips marked by pencil slashes on the scans). In the review of PR #4742 (an AI agent, 28 December 2026) 700 letters of p. 271 were compared with the scan: two were copied wrong (`r` for `b`, `c` for `d`), and each had made a bracketed word (*de*, *con*); both are corrected. So some of the 74 are slips of the copy and not of the clerk.

## Escalation

- [x] siblings: Checked neighbouring leaves in `exp. XI/481.5/101` tomo VIII (both letters on pp. 270–275 transcribed in full).
- [x] clear-pages: Checked p. 275 and headers/signatures; no contemporary decipherment is present in the file.
- [x] known-keys: Noted Daniel Bourdeau's prior 27 December 2026 five-alphabet solution and draft opening on p. 270 (`research/sweep_2026-12-27_ahsedena_4815/make.py`, catalogue `#12996`).
- [x] print: Checked DECODE, Cryptiana, Lasry WWI Cipher Repository, and Bernardo Montalvo's AHSEDENA index; no published edition found.
- [ ] key-rebuild: All 130 mappings across `K1..K5` (including polyphonic `K3:j=e/p` and `K5:j=o/s`) are recovered; re-collating the 74 marked words against zoomed page crops remains open to separate typist slips from transcription slips.
- [ ] retry: Re-grade the 74 marked words after scan re-collation to determine whether strict word-level agreement reaches the 95% read bar.

## Open avenues

- Compare the 74 marked words with the scan, one by one. Some will become whole.

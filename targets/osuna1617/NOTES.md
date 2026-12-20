# osuna1617: Philip III to the Duke of Osuna, El Pardo 16 Nov 1617 and Madrid 11 Apr 1618 (PARES 3911018): system A key, partial, not validated

Status: in progress. **Key partial, not validated; no reading claimed.** Class: not read ("decoded, not read" is not even claimed: only a small part of the key is shown to decode). The plaintext of every letter is the decipherment of the time filed in the same unit. This is lead 4016 (listed by Brice Dudout, issues #1193 and #1215, vetted on 5 Dec 2026 with verdict "read" / status EXISTING); this folder adds a measured, partial key table, not a new reading. No `reading_review` is recorded and none is claimed.

Credit: the Archivo Historico Nacional, seccion Nobleza (Toledo), fonds Osuna, and PARES (Archivos Estatales) for the file; the clerks who wrote the contemporary decipherments (margin of image 18, "Descifrado" on image 20, copy-book images 95-97), names unknown. Transcriptions, key table and measures: Brice Dudout with Claude agents. **No image is in this folder** (PARES images are (c) Archivos Estatales): text transcriptions with the shelfmark only.

## The unit

AHNOB, OSUNA, leg. 14 (PARES 3911018, 122 images). Royal letters of Philip III to Pedro Giron, 3rd Duke of Osuna, viceroy of Naples, with cipher passages in clear Spanish:
- images 17 (original) and 18 (duplicate, with the decipherment in the margin): El Pardo, 16 Nov 1617, about 6 lines of cipher. Subject: the resident of Venice for the Princess of Stigliano, "concluir lo de Sabioneda" (Sabbioneta).
- images 19 and 20: Madrid, 11 Apr 1618; image 19 is a full page of cipher; image 20 holds the "Descifrado de carta de Su Mag.d para el Duque mi senor de Madrid 11 de Abril 1618" (complete plaintext).
- image 21: Madrid, 21 Dec 1618 or 1619, a second system (B), not transcribed here. The copy-book (images 95-97) repeats the letters each followed by a "Descifrado".

## The system (analysis)

System A: a syllabic nomenclator with reversed digraphs (`ed` = de, `od` = do), numbers 2-99 standing for letters and syllables, three-digit codes (`410` Venecia, `747` venecianos?) and signs. The two tables here are partial and overlap on high-frequency groups (`ed` de, `26` que, `hur` co, `68` re, `v` n, `92` ta, `95` to). Two values differ and are listed as unsettled: `77` (ese in K_A1617_partial, se in K_A1618) and `fer` (lo in K_A1617_partial; la/lo not settled in 019/020).

## How it was done

1. Prior art (19 Dec 2026, clone commit 87f0c4ba): lead 4016, vetted by Daniel Bourdeau on 5 Dec 2026, verdict "read", status EXISTING: the decipherments of the time are in the unit; keys Anover 1610, K6A, K_OA1, K4b, K3, K2 do not fit. No pull request or issue on 3911018 / 3911325 / 3911330 found (read-only `gh` search).
2. **Table K_A1617_partial** (25 values): built on 3 Dec 2026 from image 18 aligned with its marginal decipherment (`T_018_cipher.txt`, `T_018_gloss.txt`), by hand, `?` values probable.
3. **Measure 1** (19 Dec 2026, 01:32-01:33 CET): protocol hashed before the transcription of 019 (SHA-256 `f349cce4bbe93782889e291b1d3c23f2b6c53061638e12e91269616963915489`); key, transcription of 019 and plain text of 020 frozen. K_A1617_partial on image 19 against the plain text of image 20: characters **0.948**, coverage 0.44 (121 of 272 groups); 200 shuffled keys: median 0.623, **best 0.675**. Criterion (characters >= 0.85 and >= best witness + 0.30 = 0.975): **not met**.
4. **Table K_A1618** (15 values): learned on images 19 and 20 only (hard-EM alignment constrained by Spanish syllable shapes, `learn_A1618.py`, with 12 hand-set seeds from line 1 of 019; retention rule: modal non-empty value, >= 2 occurrences, share >= 0.5). The frozen table comes from `learn_A1618.py` run with its default weight W = 1.0, not the W = 2 written in the header of `K_A1618.tsv` (frozen file, left as it is): W = 2 gives a different table of 23 values, 14 of them the same (review of PR #2763, 20 Dec 2026). Image 17/18 were not used. Frozen 19 Dec 2026 01:47 CET (key `c9acfc121019188bceec77790157fde4ef3417e6a1fe0b6c5f42a654a5ddaa69`).
5. **Measure 2** (one, last): protocol `PROTOCOLE-OSUNA-017` hashed 19 Dec 2026 01:47 CET (SHA-256 `480b1d70bf2b6f2d0fe6611773b61d980c57e1999e1ebee607ddbb0791c8c1b6`) before image 17 was opened; transcription of 17 made afresh from the image, then frozen (`2edcdfa8899a5658555c27e85f29b7715778d607836ba01f066a90f3f02c0718`); plain-text reference = the decipherment of the time (margin of image 18, transcribed 3 Dec 2026, `c63c4bc53127121effabf03b616dc47cf5d4bb087c0192453b3313de91486f19`). K_A1618 on image 17: 86 groups, 36 decoded (0.42): characters **0.970**; 200 shuffled keys: median 0.662, **best 0.793**; threshold max(0.85, 0.793 + 0.30) = 1.093: **not met** (unreachable above 1.0 here: the witnesses already agree at 0.79 because the reference is longer than the decode and the metric is a longest common subsequence over the whole reference).

## Result and how to read it

Both measures fail the pre-set criterion, which is stricter than the agreement observed (0.95-0.97 against 0.68-0.79 for shuffled keys). Analysis: the groups the tables cover decode to the right letters at a rate far above chance; the criterion's margin is out of reach with a short reference and a metric that favours long references. **The tables are not validated.** They are published as partial, for others to extend and test.

## Deviations and reservations

- Measure 1: image 19/20 were looked at by eye for triage on 19 Dec before the protocol (no transcription, no alignment). K_A1617_partial was built on image 18 only, never on 19.
- Measure 2: images 17 and 18 carry the same letter. The transcription of 18 and its gloss were read by the agent before K_A1618 was learned, so image 17 was held out from the learning of the key, not from the agent's knowledge of the text. Hand-set seeds (que, co, ta, n, to, la, re, clu, si, o, de, ese) coincide in part with values of K_A1617_partial; the learning used only 19 and 20. The same reference (gloss) was used to build K_A1617_partial and to score K_A1618 on 17.
- Freeze local only: the convention of PR #1014 (manifest out of the machine before the measure) was not respected; the hashes appear publicly only with this pull request.
- The transcriber is a model reading JPEG copies; no human has read the images; the 19/20 transcription is flagged as uncertain in places; segments written in clear between cipher groups are omitted.
- Not done: system B (image 21 vs 097R), the copy-book letters, 018 vs 096L as a second pair. DECODE not queried (no record cited in our files). Cryptiana and print editions not searched site by site.
- A second reader of the transcriptions would be a useful step.

## Replay

`python3 -I replay_osuna.py` checks the frozen hashes (`SHA256SUMS`) and re-runs `keytest.py` with 200 witnesses (seed 20261203) for both measures; it replays, it is not a new measure.

## Files

`K_A1617_partial.tsv`, `K_A1618.tsv` (key tables), `T_018_cipher.txt`, `T_018_gloss.txt`, `T_019_cipher.txt`, `T_020_clear.txt`, `T_017_cipher.txt` (transcriptions; `T_018_gloss.txt` and `T_020_clear.txt` are the plain texts of the time), `MESURE-1-A1617-on-019.txt`, `MESURE-2-A1618-on-017.txt` (raw outputs, with local dates), `keytest.py` (frozen scorer), `learn_A1618.py` (learning script; paths adapted for this folder, the frozen original had the hash `430b8d4a99783722ee41499f8cfc50173dca28dafce7f8b8d82ed02d92bcba6c`), `replay_osuna.py`, `profile.json`, `SHA256SUMS`.

## Remaining gaps

- system B (21 Dec 1618 or 1619, image 21 against copy-book image 97R) not transcribed - blocker: workable.
- the tables cover about 42% of the groups; many values are single-attestation or probable - blocker: workable (more pairs: copy-book 95R-97R).

## Escalation

- [ ] siblings: the copy-book letters (pairs 95R-97R, system B on image 21 against 97R) not yet used.
- [x] clear-pages: the decipherments of the time filed with the letters (gloss of image 18, clear of image 20) used.
- [x] known-keys: six keys tried.
- [ ] print: printed editions, DECODE and Cryptiana not searched.
- [x] key-rebuild: done twice (K_A1617_partial, K_A1618).
- [n/a] retry: by protocol, each measure is run once.

## Next

Second reader on images 17-20; extend the table on the copy-book pairs; transcribe system B.

Prepared with Claude agents.

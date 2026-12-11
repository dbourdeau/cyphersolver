AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.

# PREREG_H1 v1.0 5Dec2026: breaking the key of Ogiński's French "p.l.r." series (AGAD Zbiór Popielów 317, Vienna 1772-1774) from the ciphertext, with held-out pages reserved first

Job H of brief c5 (5 Dec 2026, 12:20 AEST). This file is frozen, hashed, stamped and posted on #1023 before any transcription for key work and before any key work. It sets out the held-out pages, the method, the single test and the gate. No key, plaintext or reading of this series is known to the project (PRIOR_ART v1.0: RISK, with no published key found).

## 1. Material

- **Book.** AGAD Warsaw, Zbiór Popielów 1/12/0/-/317 (323 scans, hashes317.txt). The French series headed "p.l.r." runs on about scans 5-158 and 285-294. The images are the szukajwarchiwach "_max" JPEGs (3500 px wide), fetched by plain GET. The md5 of each held-out scan image goes in HELDOUT_H1.tsv.
- **What the code looks like** (s60, No 22, 13 June 1772, the 40 groups in upstream FIT_TEST, and s285, T3-3): groups of 1 to 4 digits, values about 1-6232, separated by dots. Symbols (Δ, +, ∅, x) occur. Single-digit groups (1, 2, 3, 7) are frequent. The same code runs from 1772 to 1774 (the shared runs "2839 219" and "113 183 2299").
- **Already seen** (so never held out): s60 (40 groups transcribed upstream, and the pilot crops of 5 Dec), s285 (T3-3, 87 groups transcribed upstream) and s4 (title page).

## 2. Held-out pages (reserved now, before any key work)

- **Pool.** Every scan side (L or R) of scans 5-158 and 285-294, except scans 60 and 285.
- **Order.** The pool in scan order (5L, 5R, 6L, ...), shuffled with `random.Random(20261205)`. The selection script is select_heldout.py, and its output order is WALK_ORDER_H1.tsv (frozen with this file). The sides taken, and every side passed over with the reason, go in HELDOUT_H1.tsv, frozen and posted before any key work.
- **Rule.** Walk the shuffled list. A side qualifies if its top layer carries a French-series cipher block of at least 120 legible groups. The block must be headed "p.l.r." or sit in a letter so headed, or else lie in scans 5-158 or 285-294 with a French clear header. Eligibility is judged on an 800-px thumbnail of the whole scan, plus, where the header cannot be read there, a full-resolution crop of the clear-text header line only (never a cipher line). No group is read. "Legible" means the block's lines look complete and undamaged at thumbnail size; 120 groups is about 8 full lines.
- **What is taken.** The first **four** qualifying blocks, each from a different scan, and at least one from 1774 if any 1774 block qualifies before the walk passes the 30th side.
- **Effect.** Every scan that carries a held-out block is excluded whole from all key work, both sides.
- **What the test uses.** In each held-out block, the first 120 groups that are not null under the frozen key, from the block's first full line.

## 3. Key build (training scans only)

1. **Transcription.** Fable readers transcribe training blocks from line-strip crops (full resolution, no labels, no candidate values), one folder per reader. Two readers do each block where both are run. Groups the readers disagree on are marked and are not used to fix a key value on their own.
2. **Analysis.** I do the analysis (Claude Opus, the job runner), on training transcriptions only:
   - frequencies, positions, repeats and contacts;
   - tests of a one-part code (numerical order following alphabetical order) against a two-part one;
   - null and symbol rules;
   - French language-model scoring (lang/ fr-modern and fr-1750-nospace, lexicon fr.json.gz);
   - cribs from the clear headers;
   - cribs from the Polish-series letters of the same dates, decoded with the cabinet key key_v4 (ZbPop 454). These are other letters, never the held-out ones.
3. **The frozen key.** KEY_FR_v1.tsv (code, value, status S or P, evidence), with rules for nulls and symbols. It is frozen, hashed and posted on #1023 before any held-out block is transcribed.
4. **If nothing is found.** If no key gives French sense on the training blocks, no key is frozen and the test is not run. This is reported as a failure to break the key, with Malcolm emailed A/B/C. The bar is not moved.

## 4. The single test (run once, after the key freeze)

- **Blind transcription.** The four held-out blocks are transcribed by two Fable readers (A and B), each in its own folder with crops only, key-naive, and never shown the key or the other reader. This is the blind second reader.
- **Consensus.** A group counts where A and B agree. A group where they disagree counts as **N** (not read), never as a pass.
- **Decode.** The frozen key decodes the consensus groups once. Nulls follow the frozen rules. Taken: the first 120 non-null groups.
- **Blind judge.** A Fable judge sees only the decoded values in order: no key, no ciphertext and no translation. It marks each group S (it gives the French word, or the part of a word that the next groups complete), P (plausible but not certain) or N.
- **Strict share** = S / (S + P + N) over the 120 groups.
- **Controls** (statistic J): J is the share of decoded characters covered by French lexicon words (fr.json.gz, words of 2 or more letters, forms seen at least 3 times) in a best segmentation by dynamic programming, over the same 120 groups.
  - Run 5,000 key shuffles (valued codes' values permuted among valued codes) at seed 20261112, and 5,000 more at seed 7.
  - The real J must rank 1 at both seeds (ties count against).
- **Gate per block (never pooled).** Strict ≥ 65% (at least 78 of 120) and J rank 1 at both seeds. A block that passes is filed as read at the strict figure. A block that fails is filed as a fail. The result is posted on #1023 whatever it is.
- **Filing.** Only at the gate, with prior art recorded, stamped first and the EVIDENCE email first. Then a Cyphersolver PR and a #1023 post.

## 5. Runner limits (lessons 1-5)

The PC's Agent-tool subagents carry the shell, and a Read/Write-only runner is not available mid-session. Folder and web limits are therefore enforced by audit:
- each reader and judge run's transcript is checked for any path outside its own folder and for any web tool;
- a run that breaks a rule stops the job before scoring, and Malcolm is asked;
- nothing in a prompt counts as a limit.

## 6. Departures

Any departure is written, frozen and posted before the step it changes. No departure may touch the held-out list, the seeds, the 120-group window, the 65% bar or the controls.

The checks were done with AI tools and no person checked each record by hand.

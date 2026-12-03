# PREREG — LJS 51: shared sign alphabets per correspondent (piste 10, `ljs51-correspondants`)

Brice Dudout (with Claude), 29 Nov 2026. Written and frozen BEFORE any shape-to-letter concordance was computed.
Nothing in this folder has read Daniel's keys together with the tokens; the only pre-freeze runs were (a) token coverage on
the shape descriptions alone (`scripts/coverage.py`, no key read) and (b) a crash test of the measurement script on
synthetic random chains (no LJS 51 key).

## 1. Prior art (Daniel Bourdeau, dbourdeau/cyphersolver, origin/main ff183e6da8)
- `targets/ljs51corpus/keys_eye/REPORT.md`, "Shared alphabets?": NO for the five pilot chains 6v.11, 9r.7, 31r.2, 57v.4,
  13r.11 (by eye; the few agreements look like a habit of deriving a sign from the plain letter's shape).
- `targets/ljs51corpus/NOTES.md`, checklist "known-keys": "no shared alphabet between distinct pieces"; 30r.4 key does
  not read 30v.7 (nine shared shapes).
- `NOTES.md`, "People": the list of al-Mutarjim's chains used below as the primary group.
Those pilot chains are from different correspondents (only 6v.11 is al-Mutarjim's). What is new here is the question
"within ONE correspondent's pieces" across the whole keyed corpus, with a fixed statistic and a permutation null.

## 2. Data (frozen by hash, see MANIFEST)
- Daniel's `keys_eye/*.json` (210 files, commit ff183e6da8): `shapes[].description` and `key` (by-eye key from the
  compiler's plaintext, not independently confirmed). **Declared bias:** Daniel made the shape classes and wrote the
  descriptions knowing the plaintext.
- `CORRESPONDANTS.tsv`: groups fixed from the headings quoted in `chains_all.json` (`technique_note`).

## 3. Shape tokens (`tokens.py`, frozen)
Each description gets one coarse token from its text only: `[mnemonic …]` tags are removed first (their initials can echo
the plain letter); an Arabic-Indic digit glyph gives `A<d>`; otherwise the leftmost of a fixed list of geometric patterns
(ring, loop, triangle, comb, cross, arch, chevron, Latin letter, Latin digit, stroke, …). Descriptions whose leftmost match is
an Arabic letter name or glyph get a `LET:` token, used only in the secondary variant (letter-like shapes are the place
where a plaintext-informed description could leak the letter). Coverage before freeze: 4,144 shapes, 3,506 geometric,
441 letter-named, 197 untokenised.

For a chain, token t -> set of dominant letters (argmax of Daniel's count, ties kept) of the shapes carrying t.

## 4. Statistic
- Pair score (chains a, b): mean over shared tokens of Jaccard(letters_a(t), letters_b(t)); the pair counts only if they
  share >= 3 tokens.
- Pool: every keys_eye chain with a key and >= 1 token, minus the `EXCL` rows of CORRESPONDANTS.tsv (headings naming a
  Shihab al-Din who may be al-Mutarjim but is outside the primary list; the taṣḥīfī 14v.7; the tree rule 63v.trees).
- Group statistic: Δ = mean(within-group pair scores) − mean(group × rest-of-pool pair scores).
- Null: 2,000 random subsets of the pool of the group's size, `random.Random(1010)`; p = (1 + #{Δ_null >= Δ}) / (1 + 2000).

## 5. Hypothesis, test, criterion (fixed now)
- **Primary (decisive)**: group MUT10 (Daniel's ten al-Mutarjim chains: 6v.11, 10v.13, 11v.11, 12v.8, 37r.11, 40v.5, 64r.3,
  65r.5, 73r.5, 78r.12; 12v.8 has no key and drops out, so 9 chains), geometric tokens.
  - "shared alphabet(s) within al-Mutarjim's correspondence": p <= 0.01 AND within-group mean >= 0.50;
  - "resemblance only (habit, not a shared key)": p <= 0.01 AND within-group mean < 0.50;
  - otherwise "no evidence": Daniel's NO extends to the correspondent level for this corpus.
- **Secondary (reported, not decisive)**: the same test for JAWL (al-Jawlānī, 7), ALAI (al-ʿAlāʾī as encipherer, 9),
  COMP2ALAI (compiler to al-ʿAlāʾī, 9), NUR (Nūr al-Dīn al-Baghdādī, 3); ALL_GROUPS (label permutation, 2,000 shuffles,
  seed 1010, same-label vs different-label pairs among labelled chains); variant with letter tokens; variant with pairs
  at least 10 pages apart (controls the "run of chains on one folio" effect).
- One measurement only. No re-tokenising, no regrouping, no threshold change after the result. A negative result is a result.

## 6. Limits declared in advance
- No positive control: Daniel describes each chain on its own, so even one alphabet used twice could get different words;
  the test is coarse and has low power. A "no evidence" verdict means "not detectable with Daniel's descriptions", not
  proof of absence.
- Groups are "correspondence" groups (sender or addressee), not always the encipherer: the primary list is Daniel's.
- Short chains share few tokens; pairs below 3 shared tokens are dropped.

## 7. Command (after the manifest hash is posted on issue #1023)
    python3 -I gel/measure_correspondants.py gel/data gel > mesure/RESULT.json

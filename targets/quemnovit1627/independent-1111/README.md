# Independent key for the "Quem novit" letters (11 Nov 2026) and its held-out test

This folder is an independent check of the key used for the "Quem novit" letters, filed as invited on #450.
It is not a competing reading, and it makes no priority claim.

**Credit comes first to others.**
- **Mark Vladimir Prizmic** (@markvp-ucla) found and read the 465-466 letter. He also read its cipher date (25 July 1627) and published the reading (#450; Zenodo doi:10.5281/zenodo.24213402).
- **Malcolm McBratney** (@mmcbratney) broke key B and read the 443 letter (#450, PR #483, PR #588).

The reading of this target is theirs. Nothing here changes `profile.json` or the readings.

## What this folder adds

On 11 Nov 2026 we were paging images 425-475 of Rigsarkivet TKUA Nederlandene B.41 (unit 261377) for catalogue 2541. We came across the same letters, in the same hand, without knowing of #450. We built a key on them and tested it once on a portion kept back. Our timeline, in local time (CET, UTC+1):

| Time | Step |
|---|---|
| 15:22 | Protocol amendment frozen. The key is to be built on 443 right + 465 only. The held-out portion is image 466, left page, from line 1, whole lines, until 300 cipher letters are passed. |
| 15:37 | Key H2 frozen (`KEY-H2.txt`), with the protocol (`PROTOCOLE-B.md`) and the measurement script (`mesure_B.frozen.py`). |
| 15:40 | Held-out lines transcribed sign by sign from 466 left and frozen, before any decoding (`reserveB_466.txt`). Line 17 is the one that passes 300 letters, not line 18. So line 18 was cut mechanically, also before decoding (`reserveB_466_L01-17.txt`). Line 18 was never measured. |
| 15:41 | One measurement, run once (`MESURE-B.out`). |

The result is a character coverage of 0.875 against a best of 200 shuffled-key controls of 0.548. The margin is 0.327, over 303 cipher letters. The pass criterion was frozen beforehand: at least 0.85, at least the best control + 0.30, and at least 300 letters. Key H2 passes.

**Limits.**
- The SHA-256 values were logged locally only. They have no RFC 3161 or OpenTimestamps token.
- Key H2 and the coverage metric were tuned on the same construction data (443 right + 465); the protocol says so. Only the 466 portion is held out.
- The construction transcriptions (443 right, 465; rough, made at 2-3× zoom) are not included here. They are available on request.
- No images are included.

## Agreements and differences with key B

- **Agreements.** 16 sign labels are shared with key B, and all 16 values are identical: a=l, b=m, c=n, d=o, e=w, f=r, h=k, i=u, k=e, l=s, m=t, o=p, p=a, r=f, t=i, P=g. Our other entries use labels that key B labels differently or not at all. They were not compared.
- **g / y.** Our key leaves both g and y ambiguous (`d/c`, read by sense). Key B settles g = c, and gives y (the closed bowl with a tail) = d. We defer to key B.
- **n = z.** Key B had no value for this sign. We give n = z. As Dan noted on #450, this fits "zwantzigk" on image 466. It is offered for what it is worth.
- **Date.** Our working guess was summer 1626. It was wrong. Prizmic's cipher date, 25 July 1627 (Old Style), is right. It also fits Wake to Conway, 4 Nov 1627: "signior Scultetus, the deputed commissary of the Silesian army" (Roe, *Negotiations*, 1740).

## Files

| File | What it is |
|---|---|
| `KEY-H2.txt` | Frozen key H2. It keeps its original French comments, so that the hash still matches. The header explains our sign labels: P = Π, S = long s, q = θ, R = looped capital k, x = x/ä. |
| `PROTOCOLE-B.md` | Frozen protocol of the held-out test (French, unchanged). |
| `reserveB_466.txt` | Held-out transcription of 466 left, lines 1-18, frozen before decoding. Words in brackets are plain-text words, numbers or signs, and are not counted. `?` means illegible. |
| `reserveB_466_L01-17.txt` | The measured file: the same file without line 18. |
| `RESERVE-B.sha256` | Original hashes of the two held-out files. |
| `PROTOCOLE.sha256.excerpt` | Original hash lines for the key, the protocol, the script, the gazetteer and the word sources. See below. |
| `GAZETTEER.txt` | Frozen list of expected proper names, written before the held-out portion was transcribed. The script reads it. |
| `MESURE-B.out` | The single original run (French labels). |
| `mesure_B.frozen.py` | The script exactly as frozen. Its hash matches the excerpt. It needs the pickle `lm_de.pkl`, which we do not ship. |
| `mesure_B.py` | A standard-library port, explained below. |
| `merian_1655_words.tsv` | Word counts (count ≥ 2) from Merian, *Topographia Hassiae* (1655), taken from the de.wikisource transcription (public domain). They are the same counts the frozen pickle held, exported unchanged. |
| `MESURE-B.rerun.out` | Output of the port. |

**About the original hashes.** `PROTOCOLE.sha256.excerpt` and `RESERVE-B.sha256` are copied unchanged from our frozen log. Their paths are those of our working folder:
- `protocole/X` and `scripts/X` are the files of the same name here, except `scripts/mesure_B.py`, which is `mesure_B.frozen.py`.
- `working/transcr/X` is `X` here.
- The `de.json.gz` line is our local copy of this repository's `lang/lexicons/de.json.gz`. It is byte-identical: same SHA-256 `2f4b4152…`, same git blob `f847ac47…` on main.
- `lm_de.pkl` and `lm_de.py` are listed for completeness. They are not shipped.

To check, run `sha256sum` on the files here and compare with the excerpt.

## Re-running

```
python3 mesure_B.py KEY-H2.txt reserveB_466_L01-17.txt 3 5
```

Run this from this folder in a clone of the repository. It reads `../../../lang/lexicons/de.json.gz`, or the path set in `CS_LEXICON`.

The port changes nothing in the method:
- the normalisation, the coverage rule, the seed (1626) and the 200 controls are the same;
- the only change is that the Merian words are read from the TSV instead of the pickle.

It prints the same figures and the same decoded text as the original run: 46 cipher words, 303 letters, 2 unknown signs; coverage 0.875; words 0.500; best control 0.548; mean control 0.334; margin 0.327.

---
Drafted by an AI model (Claude Opus 5.5) for Brice Dudout.

# Deep dig — shape atlas and class transcription (Piccolomini 1646, inv. 24874 and 24876)

Background: Pass 1 (the stated system, no nulls) and Pass 2 (the full Vlnas key on the Pass 1 transcriptions) confirmed the key, but the letters did not read continuously; the limitation lay in our transcription, where ambiguous shapes had been committed to single signs. This run: (1) a shape atlas built from the same pages' cleartext, (2) a new transcription in **classes**, frozen, (3) the full key with systematic class resolution + control + comparison. Blindness: Phases 1–2 used the image and the atlas only; the target's transcriptions/readings were opened only in Phase 3 (the comparison).

Frozen class files:

- `transcription_24874_CLASS_FROZEN.txt` — sha256 `0cf9b7526d99354d2afe3dd0a0a01e58a49257d7884b35e4b190d1e1bbdf747d`
- `transcription_24876_CLASS_FROZEN.txt` — sha256 `7186871a4fa3e924db8c7f0a532f7088ed0534b41af086184eb30a75ac2d3e16`
- The key `key_frozen.tsv` verified in-script: sha256 `25978815…` (unchanged).
- The Pass 1 files are untouched.

Status words: SÄKER (certain), TROLIG (probable), ÖPPEN (open); comparison deviations are marked OSÄKER (uncertain).

## Phase 1 — the shape atlas (30 exemplar crops from the pages' own cleartext)

The calibration material is the pages' own cleartext (24876 L5–L13, L19–L21; 24874 L23–L26). The hand's secure forms:

- **Long s (ſ):** a tall narrow stroke at ascender height, slight leftward hook at the top, NO crossbar, no bowl, on the baseline — the hand's normal initial/medial s.
- **Round s:** short, x-height, usually final. Unmistakable against 5.
- **f:** as tall as ſ but WITH a cross-stroke/hook at the top (in the soft reproduction often faint — hence the class FS).
- **g:** round bowl at x-height + a descender that CLOSES IN A LOOP below the baseline. **q:** the same bowl + a descender going fairly STRAIGHT DOWN with a leftward flick at the bottom, no loop. The loop vs. the flick is the diagnostic.
- **z:** ʒ-form with a tail BELOW the baseline (separates z from r and 2). **r:** a small shoulder stroke at x-height, NEVER goes below the baseline.
- **b:** tall stem with a heavy wedge/loop-shaped top + a small bowl at the baseline. **l:** tall stem with a clear loop. **i:** short stroke, usually with a dot (the dots are visible in the cleartext but often NOT in the cipher lines).
- **Digits — an honest calibration gap:** the writer's cleartext contains NO secure digits. The only handwritten numerals on the pages are in a later archivist's hand (24876 L2–L3, pencil "401" on 24874) and cannot calibrate the writer's digit forms. Digit identification in the cipher rests on cipher-internal ductus: compact signs at x-height on the baseline; **5 with a flat top + bowl at x-height, never a tall narrow stroke** (the carrying discriminator against ſ); **9 bowl at x-height + a SHORT tail (no loop below the line, unlike g)**.

### The classes the hand actually forces

| Class | Members | Why |
|---|---|---|
| S | {ſ (=s), 5 (=i)} | A sign is committed as 5 only at a flat top + bowl in pure x-height; as s only at round s or a crystal-clear tall stroke without a bowl. In the cipher ductus most tall strokes are neither. |
| FS | {f (=f), ſ (=s), 5 (=i)} | Where f's cross-stroke is also undecidable. f is committed only at a clear crossbar/hook. |
| G | {g, q, 9 (=u/v)} | Bowl + descender: loop (g) vs. straight flick (q) vs. short tail (9) is in the cipher ductus almost never decidable — both passes report this as the atlas's weakest criterion. |
| Q4 | {4 (=null), q} | Angled open form (4) vs. bowl + straight descender (q). |
| R2 | {2 (=null), r, z} | z is committed only at a clear tail below the baseline; r at a pure shoulder form; 2 at a pure digit form with a base stroke. The cipher's ʒ/3-forms rarely show either. |
| B6 | {6 (=null), b} | b is committed only at a clear wedge top + basal bowl. |
| O0 | {0 (=null), o (=null)} | Decoding-neutral (both null in the key) but indistinguishable as shapes. |
| I1 | {1 (=a), i (=null), l} | l is committed at a tall looped stroke; i at a short stroke with a visible dot; 1 at a pure slanted stroke in a digit context. In the cipher the dots are usually invisible. |

The remaining letters (a c d e h m n p t u v) and the digits 3 7 8 are committed singly when they are clear; other uncertainty as [x/y] (class names allowed inside the bracket).

## Phase 2 — class transcription, frozen

Two independent image passes per letter, then adjudication against the image line by line — the segmentation checked against enlarged strips. Merge rule: a sign stands committed only where both passes commit the same sign or the image confirms it; otherwise the covering class applies; a direct conflict became [x/y]. Both passes independently report the same thing: the cipher ductus is systematically weaker than the cleartext forms on exactly the atlas's diagnostic features (descenders reduced to flicks, crossbars and dots invisible) — the classes are therefore used more often than the cleartext calibration suggests. Two shapes have no atlas counterpart: the large flourished sign in 24876 L22 (transcribed [swash]) and the heart-shaped filled sign in 24876 L24 ([blot] — possibly a deliberately filled sign).

The segmentation differs from Pass 1 (it is part of the uncertainty): 24874 has 115 cipher tokens in the class decode against Pass 1's 121; 24876 has 48 against Pass 1's 39 (among other things, 24876 L14's closing "57" stands as its own token, and L16's "dS" as its own token).

## Phase 3 — class decode (analyze_class.py; attestation v2.1 unchanged)

The key applied unchanged; every class token enumerated over all its resolutions; a word accepted only if attested under the Pass 2 attestation test (v2.1); per-class consistency enforced and contradictions printed. Control: the identical pipeline on the same sign stream shuffled (seed 2358).

**Inv. 24874** (115 cipher words): **SÄKER 1, TROLIG 44, ÖPPEN 70.**
Control: **45 accepted in the real reading against 34 in the shuffled control**, of 104 comparable tokens.

**Inv. 24876** (48 cipher words): **SÄKER 0, TROLIG 15, ÖPPEN 33.**
Control: **15 against 12**, of 45 comparable tokens.

**Agreement progression** (matching in sequence against the target's marked November reading): 24874: Pass 1 **8 of 82** → Pass 2 **15 of 82** → class decode **6 of 82**. 24876: **1** → **3** → **2 of 36**. (Against the second reading, lettura: 4 of 100 and 2 of 46 respectively for the class decode.)

Diagnosis in numbers: the median is 1 attested resolution per token, but 19 tokens in 24874 have ≥ 5 (max 28), and the longest tokens exceed the enumeration ceiling (4,096 to ~11.2 million combinations — exactly the content-bearing tokens). The accepted words are dominated by 1–3-letter fragments (di, et, in, ii, iiii, ne, ti…); Pass 2's content words (governo, mentre, meglio, oltre) do not recur as chosen resolutions. The TROLIG layer rests on majorities from only 20 and 8 uniquely resolved tokens respectively and is weak. No hard contradictions: no class is resolved two ways in the same context; the recurring higri token resolves identically (hagra, ÖPPEN) in all three occurrences; in uniquely resolved tokens S is always i (=5), never s, and 3/R2 is always e — consistent with the key, but a tendency, not a reading. The only longer content word in 24876 is *risponde* (L17, TROLIG) — it occurs in their reading of the passage but not sequence-matched, hence an OSÄKER deviation, not counted as agreement. Content from SÄKER/TROLIG gives no continuous sentences in either letter; the content is still carried by the cleartext passages (as in Pass 1).

## Verdict — readability

**The letters do NOT read on the class transcription — no cipher line in either letter reads continuously, and the class decode does not pass the protocol's own falsification gate** (the control reaches 34 against the real 45, and 12 against 15; in Pass 2 the margins were 34:17 and 13:4). The bottleneck is now exactly localised: the key is confirmed (Pass 2), the method is the same — but the 2200×1650 reproduction does not preserve the features (loops, crossbars, i-dots) that would let an honest transcription decide the classes S/G/R2/I1 in the cipher ductus, and a transcription that honestly records the uncertainty no longer determines the text. What would decide it is a clean archive scan of the two pages (the same needs list as Pass 1, section 8 of `CHECK_REPORT.md`) — or working from a class transcription made at the original, which is the target's own method and then no longer an independent check.

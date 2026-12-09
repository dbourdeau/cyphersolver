# A2 — Cardinal Gil de Albornoz, Rome, early 1646 (AHN Estado 1153, image 075) (working notes)

**We could not get further; we share everything so anyone can finish it. Not read by the 95 % rule.**

Transcriptions, keys and readings were made by AI agents (Claude) run by Brice Dudout; no person has checked them.

## Source
- Archivo Histórico Nacional, ESTADO, 1153 (PARES 2210540): letters of Cardinals de la Cueva and Albornoz to the marqués de Castel-Rodrigo, Rome 1646-1647.
- Target: image 075, a letter of Albornoz from Rome, January-February 1646 (flight of Cardinal Barberini and don Taddeo to France, "la noche de San Antonio", 17 Jan 1646).
- No image is included. The images are on PARES.

## What is in cipher
- Image 075: 4 lines, about 50 tokens, **no gloss**. Ink from the back shows through, which makes some signs hard to read.
- Images 125 (Rome, 21 April 1646) and 133-134 (Rome, 28 April 1646): 5 and 6 lines in the same cipher, **with a contemporary marginal decipherment** (existing). We used them to identify the key.
- The letters of de la Cueva in the bundle are in clear.
- System: Spanish royal cipher of the 1640s: single letters with homophones, numbered syllables in series of five (a e i o u), two-letter syllable signs (vowel + c = l+vowel, vowel + p = s+vowel, etc.), and a small alphabetical nomenclator (100-313).

## What we did
1. We transcribed the glossed blocks (images 125, 133-134) and copied the marginal glosses. The transcription was not blind (the gloss was visible).
2. Pre-registration (`PREREG-identification.md`), hash time-stamped (RFC 3161, DigiCert) on 3 Dec 2026, 09:31:54 GMT. Question: is the 1646 cipher the 1648-49 embassy key K2, or the 1644-45 royal family K1/K3?
3. One run: mechanical decode of the glossed blocks (163 tokens, 250 gloss letters) with each key; score = longest common subsequence with the gloss / gloss length; 200 control keys with permuted values.
4. After the test, we added 29 values taken from the glosses (`key_K1646_additions.tsv`) and read image 075 with K1 + K3 + these additions.

## The test (numbers)
| key | score | controls median | p99 | max | family bar (>= p99 and >= max + 0.10) |
|---|---|---|---|---|---|
| K1 (1644-45) | 0.640 | 0.408 | 0.516 | 0.536 | **met (+0.104)** |
| K3 (K1 + OSUNA D.15) | 0.644 | 0.456 | 0.560 | 0.564 | not met (+0.080) |
| K2 (1648-49 embassy) | 0.208 | 0.220 | 0.284 | 0.292 | not met: K2 does not read these letters |

- So the 1646 cipher is the royal K1/K3 family, with the number series shifted by one step (as in OSUNA CT.2 D.20 of 1645: 29 = de, 20 = n, 26 = que). It is not the 1648 key.
- The key-validation bar we use for a full key (>= 0.85 and >= best control + 0.30) was **not met** by any key. The 1646 key is therefore not validated, and no glossed text is left to test it on. The reading of image 075 below is not validated.

## What we read (partial, image 075)
Cipher (`transcr_v075.txt`):

    ꝑ 264 oc θ 15 ep 20 37 29÷ | 34 ʟo? m 25+ y 55 121 43? ep 56 hu y e ha x | 14 35 ℓ ϖ? 58 29 30 ae 30 41 55 hi y 20 28÷ 99 | 15 u ho R ∇ R ϰ 20 167 569+ # w

Reading (**sure** / {probable} / [restored] / ‹unresolved›):

> **Su Santidad lo ha sentido mu**{cho} ‹m› **quiera** [Dios] **no se rebuelbe** ‹14› ta ‹ℓ› ‹ϖ› ro **de mala manera, biendo** ‹99› **ambos** ‹∇› s ‹ϰ› n ‹167› ‹569+› ‹# w›

- About 22 words: 14 sure, 1 probable, 1 restored, about 6 unresolved: **about 64 % sure**. Under 300 characters.
- Evidence: 264 = su Santidad (K1); oc = lo, θ = h, ep = se, 37 = ti, 30 = ma, 41 = ne, 55 = ra, hi = bi, ho = bo (K1); 29÷ / 28÷ = do, 20 = n, y = e, 25+ = qui (glosses); 43 = no (K1, digit partly erased: probable).
- 121 is a nomenclator code between 100 (Conde) and 203 (orden); [Dios] is restored from "quiera … no" only.

## What we did not try / what could unlock it
- Unknown signs in image 075: codes 121, 167, 569+, 99, 14 (here), and signs ℓ (= auiendo in image 133; left unresolved here), ϖ, ∇, ϰ, #.
- More glossed Albornoz letters of 1646 in the same cipher would give these values: other AHN Estado legajos near 1153, and AHN Nobleza OSUNA C.1978-1979 (Castel-Rodrigo papers). We did not search them.
- Image 146 of the bundle refers to "la cifra referida en otras": a key or a copy may be filed elsewhere.
- A clear copy or a summary of this letter in the Consejo de Estado consultas (AGS Estado, Roma) could also settle it.

## Files
French or Spanish text; tokens as in the original.

| File | What it is |
|---|---|
| `transcr_v075.txt` | Image 075: the 4 unglossed cipher lines (target). |
| `transcr_v125.txt` | Image 125: 5 glossed cipher lines (token per token). |
| `transcr_v133_134.txt` | Images 133-134: 6 glossed cipher lines. |
| `gloss_v125.txt`, `gloss_v133.txt` | The contemporary marginal decipherments of those two blocks. |
| `key_K3.tsv` | Key K3: K1 (royal cipher 1644-45) strengthened by OSUNA CT.2 D.15 (10 Dec 1644). Frozen before this test. |
| `key_K1646_additions.tsv` | 29 values added from the 1646 glosses after the test, with the evidence for each. Not validated. |
| `PREREG-identification.md` | Pre-registration of the identification test. |
| `MESURE-identification.txt` | Output of the single run (scores and mechanical decodes). |
| `LECTURE-v075.md` | The partial reading of image 075 with its justification. |

Keys K1 and K2 are not copied here: they are already in your repository at `targets/albornoz1648/key_K1.tsv` and `key_K2.tsv`. Left out: the scoring script and hash and time-stamp files.

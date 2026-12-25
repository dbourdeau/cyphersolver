# Pass 2 — the full Vlnas key on the Pass 1 frozen transcriptions (Piccolomini 1646, inv. 24874 and 24876)

**Pass 2 is a separate, clearly labelled second pass.** Pass 1 stands untouched: its frozen transcriptions, counts and conclusions hold as reported in `CHECK_REPORT.md`. Here, instead, the **full Vlnas key** (catalogue 2358) is applied to our own blind, frozen transcriptions.

Frozen transcriptions (hash-verified before the run, never edited):

- `transcription_24874_FROZEN.txt` — sha256 `f830b341fbeeb44bb5c55a5b3af8cedc5c8e7d6150886110b2e414a990a1e347`
- `transcription_24876_FROZEN.txt` — sha256 `b519698a311ea1e6625bd7dc43589fca8fe74b13e71c5dbf00c50e37d9b57e7a`

Key file: the target's `key_frozen.tsv`. It is **byte-identical with `key.tsv`** (both sha256 `25978815d83559ad1992a255e82d18cde2bd5a1e6c9fa2eab195c00f0a49ec94`), so the frozen version was used. Script: `analyze_pass2.py`; raw data: `counts_pass2.json`, `pass2_compare.json`; line-by-line decryption: `decryption_pass2_24874.md`, `decryption_pass2_24876.md`. All numbers are script-counted.

Status words (the check's own terms, glossed once): SÄKER (certain), TROLIG (probable), ÖPPEN (open); deviations in comparisons are marked OSÄKER (uncertain).

---

## 1. The key as implemented (rows quoted from key_frozen.tsv)

```
sign	value	note
1	a	odd digit = vowel (Vlnas table 3)
3	e	odd digit = vowel
5	i	odd digit = vowel (only where the shape is read as a five; else class S)
7	o	odd digit = vowel
9	u	odd digit = vowel (u/v; when the shape is clearly a nine; else class G)
2		even digit = null
4		even digit = null
6		even digit = null
8		even digit = null
0		zero = null (our extension: not in Vlnas table 3)
a		plain vowel letter = null (Vlnas table 3: a e i o u w x y are dashes)
e		plain vowel letter = null
i		plain vowel letter = null (Vlnas table 3)
o		plain vowel letter = null
u		plain vowel letter = null
w		unused letter = null (Vlnas table 3)
x		unused letter = null (Vlnas table 3)
y		unused letter = null (Vlnas table 3)
S	S	class: letter s or digit 5 (= i); the reading chooses s or i
G	G	class: letter g, letter q or digit 9 (= u/v); the reading chooses g, q, u or v
f	s	long s
?	?	sign not made out
```

In addition, from the target's `SIGN_CONVENTIONS.md`: the consonants **b c d h k l m n p r t v z** pass through literally, and ordinary f is written **F** in the revised copies and passes through literally as f — the sign `f` in the key is the long s.

### Our copy's alphabet → the key (mechanically, as implemented)

Our frozen copy was written with letters as letters and digits as digits; it does not use the target's class signs S/G. The translation to the key's signs was made as follows:

- Digits as they stand: 1, 3, 5, 7, 9 → a, e, i, o, u; 0, 2, 4, 6, 8 → null.
- Vowel letters a e i o u ( capitals included) → null. w, x, y → null.
- **Judged letters stand as judged**, under the key's own provisos: our `5` is a judged five → i ("only where the shape is read as a five"); our `s` is a judged letter → s; our `9` is a clear nine → u ("when the shape is clearly a nine"); our `g` → g, our `q` → q. The class freedom of S and G is therefore triggered in our copy only where the transcribers themselves were uncertain:
- The bracket `[s/5]`/`[5/s]` = the class **S** {s, i}, resolved word by word by attestation. No bracket `[g/q/9]` occurs in our copy — class G is never triggered, and that is a deliberate consequence: Pass 2 tests the key against **our judgements**, not against a re-transcription (see the deviations in section 5).
- Our `f` = the class {f, s}: our copy does not distinguish ordinary f (the target's `F`, passing through as f) from long s (the target's `f`, value s). Resolved word by word by attestation.
- The remaining brackets (`[z/r]`, `[t/e]`, `[0/o]`, `[a/2]`, `[5/2]`, `[6/b]`, `[l/1]`, `[e/t]`, `[q/r]`, `[l/b]`, `[u/w]`, `[w/u]`, `[u/a]`, `[a/A]`, `[f/5]`) are the copy's own shape alternatives and are tested as in Pass 1. Several collapse under the key: `[0/o]`, `[a/2]`, `[u/w]`, `[w/u]`, `[u/a]` have null on both sides — the choice is without effect.
- `[...]`, `[blot]`, `[?]` = illegible → ÖPPEN. `[edge: …]` = the edge signs as written.

### Attestation v2.1 (Pass 1's lexicon flaw fixed)

Pass 1's lemma lexicon lacked inflected forms — `feci` and `conio` were false negatives. Attestation v2.1, **the same test for the real text and the control**:

- **Tier A** (curated Italian): `lex_italian.txt` (alderotti1431) plus Pass 1's name list (GAZ) and function-word list (FUNC), with Pass 1's spelling variants (j→i, optional initial h, u/v equivalence). Direct membership attests.
- **Tier B / the stem rule**: `audit_lexicon_cinquecento.txt` (ruggieri1543; 110,308 corpus-attested cinquecento forms, among them `feci` and `conio`). The corpus list also contains junk tokens (English words, abbreviations, fragments — e.g. `dells`, `bl`, `gn`, `pev`), so direct membership is **not** enough: the word's stem (after removal of a recognised Italian inflectional ending; stem ≥ 3 characters and containing a vowel) must be shared by at least one **other** word in the combined list set. The same stem rule covers inflections of listed lemmas that do not themselves stand in any list (the word then ≥ 4 characters).
- **Amherst's wordlist (Pass 1) is excluded**: it is an English wordlist for another target (Amherst 1759) and gave false attestations for English words (e.g. `spot`).
- Guards: an attested word must contain a vowel; one-letter words count only if they are a, e, o, à, è.
- Self-tests in the script: `feci` ✓, `conio` ✓ attested; `higri`, `sldogere`, `mingcame`, `fec`, `dells`, `spot`, `bl`, `gn`, `sec`, `ile`, `eii` ✗ not attested. Two borderline cases pass and are reported openly in section 5: `huo` (only via the h-variant `uo`, which stands in tier A) and `pev` (only via the u/v variant `peu`, which stands in tier A).

The status grades are the same as in Pass 1: **SÄKER** = no ambiguous signs and the decryption attested; **TROLIG** = exactly one attested reading among the alternatives; **ÖPPEN** = no attested reading, or several, or illegible.

---

## 2. Counts — cipher words (script-counted)

**Inv. 24874 — cipher words: total 121, SÄKER 32, TROLIG 2, ÖPPEN 87.**
Accepted (SÄKER+TROLIG): **34 of 121 (28.1 %)**. Pass 1 gave 26 of 121.
The whole letter (incl. cleartext): total 154, SÄKER 60, TROLIG 2, ÖPPEN 92.

**Inv. 24876 — cipher words: total 39, SÄKER 10, TROLIG 3, ÖPPEN 26.**
Accepted: **13 of 39 (33.3 %)**. Pass 1 gave 4 of 39.
The whole letter: total 163, SÄKER 125, TROLIG 5, ÖPPEN 33.

Strict sub-count, if the openly reported borderline attestations are removed (24874: `huo`, `pev`, `lano`, `cone`, `ii` ×2 = 6 words; 24876: `teru`, `ingai`, `derre` = 3 words): **28** and **10** accepted respectively — still above the control.

Notable: Pass 1's edge words in 24874 (`[e]`, `,et`, `mai`, `be`, then TROLIG) become ÖPPEN in Pass 2 — under the full key the vowel letters are nulls, so they reduce to a consonant or to nothing. That is a direct consequence of the key, not of new image findings. And 24876 L22 `Di3` is now read `de` (i is a null letter) against Pass 1's `Die`.

## 3. Control (same construction as Pass 1, seed 2358)

The same signs in shuffled order, re-segmented with the same token lengths, the same full key, the same attestation v2.1. (The control's decryptions get the f-class expanded both ways and count as attested if any expansion is attested — which makes the control somewhat generous, i.e. conservative against our own reading.)

| Letter | Real attested (SÄKER+TROLIG) | Shuffled attested | Comparable tokens |
|---|---|---|---|
| 24874 | **34** | **17** | 115 |
| 24876 | **13** | **4** | 37 |

- **24874:** the real reading is twice the control (34 against 17). The key captures real signal in our independent copy — but 87 of 121 words are still ÖPPEN.
- **24876:** 13 against 4 is now clearly above the chance level. Pass 1 ended undecided (4 against 2); with the nulls and the fixed attestation, the reading of the cipher passages is **proven as signal**, even though only a third of the words are read.

## 4. Class decisions and contradictions

- **Class S** (`[s/5]`): no such word became attested in either direction (among others `57r7n[s/5][s/5]a[s/5]m2p1` remains ÖPPEN). No decision was taken.
- **Class G**: never triggered from our copy (no `[g/q/9]` brackets; judged g/q/9 stand) — see section 5 for what that costs.
- **`[t/e]`** (24874): decided as `e` — i.e. null — in both accepted cases (L18 `[t/e]5467` → `io`; L18 `l1r52[t/e]i2` → `lari`). **Consistent**, no contradiction.
- **`[a/2]`** (24876): both alternatives are nulls under the key; the "choice" is without effect and is not counted as a decision.
- **`[5/2]`** (24876 L15 `cwh[5/2]` → `chi`): decided as 5 = i, once; the alternative (null) gives `ch`, unattested. Consistent.
- **The f-class** {f, s}: no accepted word depended on it. The only f-word that came close, `f3ci` (24874 L14), gives `fec`/`sec` — neither attested → ÖPPEN.
- **No contradiction to print**: no sign or bracket class was read in two different ways within the same letter among the accepted words.

## 5. Comparison with the target's readings (Step 5 for Pass 2)

The comparison is made word by word in sequence (normalised: lower case, accents removed, u/v and j/i merged) against (a) the November reading's marked text — the one behind the stated 76/116 and 32/50 — and (b) the second reading's continuous `lettura` text. Our recount of their marked reading gives 82 decoded words (76 verbatim + 6 repairs) for 24874 and 36 (32 + 4) for 24876 — their own figures check out.

| Letter | Their decoded (Nov.) | Our accepted | Matching in sequence (Nov.) | Matching against lettura |
|---|---|---|---|---|
| 24874 | 82 | 34 | **15** | 7 of their 100 |
| 24876 | 36 | 13 | **3** | 3 of their 46 |

- **24874:** agreement has nearly doubled against Pass 1 (8 → 15 of their 82). The matching words include `di`, `lei`, `come`, `governo`, `mentre`, `meglio`, `io`, `che`, `per`, `mio`, `oltre`, `ne` — the skeleton of their sentences ("mentre lei sa meglio", "modo et governo") is recovered, but as isolated words. That the lettura match is lower (7) although that reading is more complete is because lettura is an edited continuous text with context-completed words and different word segmentation; the marked November reading lies closer to the signs and is therefore the main comparison.
- **24876:** 3 matching (`di` ×2 and one more, in sequence). Their reading of the cipher blocks rests on their own sign copy with class resolution from context; our copy recovers almost only function words from them.

**Remaining deviations — all marked OSÄKER:**

1. **Judged g/q/9 in our copy against their class G.** Our copy has already chosen a letter for every such shape; where the judgement deviates from their contextual choice, the word falls. Clearest: `m5ngc1m3` (L9) → `mingcame` ✗ against their `minutamente` (G = u twice, S = i); `lgeE54` (L21) → `lgi` ✗ against their `l'utile` (G = u). This is the single largest remaining cause of the ÖPPEN mass in 24874 — a difference of **transcription alphabet**, not a key error.
2. **Judged s/5 in our copy against their class S.** `f3ci` (L14) gives `fec` with us: our last sign is the judged letter i (= null); their copy has the class sign S (→ i) and reads `feci`. OSÄKER.
3. **`h42i9e7`** (L6) → with us `huo` (borderline attestation, see section 1); their copy reads the same place as `hauto`. The shape judgements differ strongly here.
4. **Segmentation.** Our 121/39 tokens against their 116/50 words (November) and 110/47 (second reading): words split across line ends and long sign strings are divided differently. Individual accepted words of ours are probably fragments of longer words in their segmentation: `cone` (L10, attested only via the stem con-), `lano` (L8, only via the stem lan- of `lana`; the context — their `militia` in the same stretch — speaks against it), `lari` (L18; probably a fragment of the `particolari` complex).
5. **Borderline attestations in 24876:** `teru` (from `2t3ru9`), `ingai` (from `5n6g14a65`), `derre` (from `d3rir3`) are attested by the lexicon/stem rule but lack support in the context; they are counted in the 13 but are reported here as weak. Without them: 10 accepted, still above the control's 4.

**Our figures against their stated ones:** 24874 — we 34 accepted of 121 tokens (28.1 %); they 76 verbatim + 6 repairs = 82 of 116 (70.7 %). 24876 — we 13 of 39 (33.3 %); they 32 + 4 = 36 of 50 (72.0 %). The denominators are not the same (our tokenisation from the photograph's spacing, edge words counted; their words counted line by line with a different segmentation), and their figures rest on a sign copy in which the classes S and G are held open until the context decides — 77 class decisions in 24874, 29 in 24876, by their own account. The difference therefore measures to a large extent the copies' alphabets, not the key's validity.

## 6. Content (SÄKER/TROLIG only)

**24874:** From the cipher, our copy reads only scattered words, no continuous sentence: function words (`di`, `ne`, `che`, `per`, `come`, `non`, `io`, `lei`, `le`, `el`, `he`, `so`, `do`, `modo`) and single content words — `governo`, `mentre`, `meglio`, `oltre`, `mio`, `conio` (×2). That is consistent with their reading (a report on the government, "mentre lei sa meglio … oltre … che ne cavarà") but proves nothing beyond it; the cleartext tail's content stands as in Pass 1 (the arrival of Don Michele di Sala, etc.).

**24876:** From the cipher passages almost only function words are read: `di`, `io`, `chi`, `do`, `ie`, `e`, `de`, `in` — no secure content words. The letter's content is carried by the cleartext, as in Pass 1's summary (orders that fail to arrive, a piazza against Bavaria, lack of bread, departure from Vienna, Rome and peace).

## 7. Verdict — does the full key read the letters on our independent copy?

**Partly — the signal is proven, the reading is not.**

- The full key, applied mechanically to our blind copy, gives in both letters clearly more attested words than the shuffled control under the same test (24874: 34 against 17; 24876: 13 against 4) and nearly twice as many as Pass 1's system (26 and 4 accepted respectively). For 24876, Pass 2 turns Pass 1's undecided control into a clear result. The nulls in Vlnas table 3 are therefore real: they unblock exactly the words Pass 1 predicted would be blocked.
- But 87 of 121 (24874) and 26 of 39 (24876) cipher words remain ÖPPEN, and no continuous cipher sentence can be printed from our copy. The road to their 76/116 and 32/50 runs through their sign copy — the class signs S and G held open until the context decides, plus marked repairs — and that road our copy by construction cannot travel: our transcribers judged every shape to a letter or a digit, and where the judgement differs from the class resolution the word falls (deviations 1–2 in section 5).
- **Conclusion:** the key is confirmed as carrying on independent material; our copy is the limiting factor. The next step would not be a new key but a clean scan from the archive (see `CHECK_REPORT.md` section 8) that can decide the shape classes 5/long s and 9/g/q — or a re-transcription of our copy in the target's class alphabet, which would be a new, separate protocol decision.

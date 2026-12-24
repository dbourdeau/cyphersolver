# La Garde to William of Orange, 28 November 1577 (WVO nr. 6179)

**Shelfmark:** Koninklijk Huisarchief, The Hague, A 11/XIV C/G-1 (WVO nr. 6179; catalogue entry #11564).
**Outcome:** complete decipherment — **35 of 37 cipher words** given by the key with nothing supplied (94.6%; 186 cipher tokens across six passages on pp. 2–3). The two holes are words with a supplied letter, *d'occ[a]sion* and *lettre[s]*; the text has fewer than 40 cipher words, so the floor for short texts (at most 2 holes, README Conventions) is used. A third word is printed as the key gives it, *leitre* (for *lettre*). In standard spelling 34 of 37 words and 183 of 186 numbers are exact; the three places are documented below.
**Method:** key recovered from the ciphertext alone (ciphertext-only, blind-verified with `lang/lm.py` `fr-1600-letters`).
**Contributor:** Jakub Frąckiewicz (`kubafracek`), assisted by Gemini (model-assisted transcription from images, statistical analysis, decipherment, verification, and write-up; no independent human check of the manuscript images yet).

## What the letter says

Writing from Walhain (`Walheyn`, Brabant) on 28 November 1577, La Garde (described by WVO as *superintendent van Schoonhoven*) reports to William of Orange on the military situation near Namur and Dinant, the shortage of cavalry, and pay arrears of 4,000 florins. He inserts **six short cipher passages** — three on page 2 and three on page 3 — addressing the loyalty of the army's commanders and the distrust of Count Philippe de Lalaing:

| Passage | Location | Clear context before | Deciphered French (reading) | Tokens | Words |
|---|---|---|---|---:|---:|
| P1 | p. 2 | `Quant aux` | `seigneurs et chefz du camp` | 22 | 5 |
| P2 | p. 2 | `de bien faire la guerre et` | `n'y aperceoy poinct d'occ[a]sion de defiance` | 34 | 6 |
| P3 | p. 2 | `qu'il est necessaire qu'elle` | `continue a les entretenir des plus honnestes lettre[s] qu'elle pourra` | 57 | 10 |
| P4 | p. 3 | `que ung bon moyen de` | `lever la defiance audict sieur de Lalaing` | 35 | 7 |
| P5 | p. 3 | `seroit bon de luy escripre` | `de sa main quelque bonne leitre` | 26 | 6 |
| P6 | p. 3 | `ou il y eust quelque chose` | `qui luy gouste` | 12 | 3 |
| **Total** | pp. 2–3 | | | **186** | **37** |

Every passage integrates grammatically and semantically with the surrounding clear French:
- In P1–P3, La Garde assures Orange that among the *lords and commanders of the camp* he perceives no occasion for distrust, and recommends that Orange keep them engaged with courteous letters. The clear sentence immediately following P3 — *"Il ne s'est poinct encore offert d'entrer en propos avecq pas ung d'eulx"* ("not any one of them") — refers directly back to the *seigneurs et chefz du camp* of P1.
- In P4–P6, right after reporting in clear that Florent de Berlaymont, Sieur de Floyon, had written provocative letters to Monsieur de Florenne (governor of Philippeville) attacking the lords and especially Monsieur de Lalaing, La Garde advises Orange to remove Lalaing's distrust by writing *in your own hand some good letter* containing *something that pleases him* (*qui luy gouste*, standard Middle French for "suits / pleases him"), since ordinary letters lack that force.

## How the cipher works

This is a **period-7 bidirectional polyalphabetic substitution** using the Latin keyword **`DOMINUS`** on the standard 24-letter 16th-century French/Latin alphabet (`i/j` merged, `w` omitted; `u` and `v` have separate places, but the letter never uses `v`):

```
Alphabet (0..23):  a b c d e f g h i k l m n o p q r s t u v x y z
1-based value:     1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24
Keyword DOMINUS:   D(3) O(13) M(11) I(8) N(12) U(19) S(17)
```

*Note: the letter `v` in `lever` (P4) is enciphered as `u`; the place of `v` is never used.*

The keyword cycle **resets at the beginning of each cipher passage** (`pos = 0, 1, 2, ...` from the first number after the preceding clear French). Each plaintext letter is represented by a number `n` in `1..24`, optionally topped by a horizontal bar (**macron**, transcribed `n_`):

- **Bare `n`:** count `n - 1` steps **forward** from `K[pos mod 7]`:
  `P = (K[pos mod 7] + (n - 1)) mod 24`  (equivalently, `n = ((P - K[pos mod 7]) mod 24) + 1`).
- **Overlined `n_`:** count `n - 1` steps **backward** from `K[pos mod 7]`:
  `P = (K[pos mod 7] - (n - 1)) mod 24`  (equivalently, `n = ((K[pos mod 7] - P) mod 24) + 1`).

Thus `n = 1` always encodes the keyword letter itself (`offset = 0`), and `n = 13` always encodes the opposite letter (`offset = ±12`).

### Proof that the macron is a free directional choice (homophonic disguise)

The macron does **not** follow a deterministic rule of the plaintext, key, or word position — it is an optional sign choice used to break repetitions:

- **`n = 1` (`d = 0`, `P = K`):** 11 bare, **0 barred (0.0%)**. Forward and backward 0 coincide.
- **`n = 13` (`d = 12`, half-alphabet):** 4 bare, **0 barred (0.0%)**. Forward and backward 12 coincide.
- **All other distances `d = 1..11`:** **43 of 171 barred (25.1%)**, mixing bare and barred at every single distance `1..11`.
- **25 distinct `(key_letter, plain_letter)` pairs** appear in this same letter **both bare and barred** (for example, in P4 alone: `D → l` is `8` at pos 0 and `18_` at pos 28; `O → a` is `12` at pos 15 and `14_` at pos 29; `U → n` is `8_` at pos 12 and `18` at pos 33).

This behaves exactly like reading a 24-letter cipher wheel (or strip) aligned at `K[pos mod 7]` in either the clockwise (bare) or counterclockwise (macron) direction.

### Cycle-boundary separators

Tall vertical marks sit between complete 7-letter `DOMINUS` cycles (`|` in `transcription.txt`): simpler `;`, `/`, `†`, `||` marks on p. 2 (P1–P2), and an ornamental crossed-circle mark (circle atop a short crossbar and descending stem) in P3 and throughout p. 3 (P4–P6). Every mark in the manuscript falls strictly at a multiple of 7:
- P1 (22 tokens): after 7, 7 (remaining 8 = 7 + 1)
- P2 (34 tokens): after 7, 7, 7 (remaining 13 = 7 + 6)
- P3 (57 tokens): after 14 (2×7), 7 (remaining 36 = 5×7 + 1)
- P4 (35 tokens): after 7, 7, 7, 7, 7
- P5 (26 tokens): after 7, 7, 7 (remaining 5)
- P6 (12 tokens): after 7 (remaining 5)

## Transcription doubts

All image checks below are the contributor's. The project has not compared the numbers with the scan.

- **P1, token 10 (cycle 2, `M`)** - read: `18` (`e` in *et*); checked: image (1200 DPI crop, by the contributor's model), decode; The `8` is partially intersected by the descending loop of `q` in *harquebusiers* on the line above, making it resemble `10` at lower zoom. At 1200 DPI a dark curved loop rises right from the oval (matching `18` elsewhere), and `18` yields *et*, whereas bare `10` yields `v` (*vt chefz*).
- **P2, token 21 (cycle 3, `S`)** - read: `1` (`s`); checked: image (1200 DPI crop, by the contributor's model), decode; giving raw `doccsion` (*d'occ[a]sion*). The `1` is unambiguously clear on the scan; the writer omitted the vowel `a` before enciphering (or skipped its number when copying).
- **P3, token 7 (cycle 1, `S`)** - read: bare `3` (`u` in *continue*); checked: image (1200 DPI crop, by the contributor's model), decode; At lower zoom the dark stroke near the right margin looked like a macron, but at 1200 DPI `3` is bare and gives `u` cleanly (`3_` would give `q`).
- **P3, token 22 (cycle 4, `D`)** - read: `12_` (`r` in *entretenir*); checked: image (1200 DPI crop, by the contributor's model), decode; At 1200 DPI the horizontal crossbar of the preceding cycle-boundary mark runs directly above `12`, either doubling as or merging with the macron; `12_` decodes to `r` (identical to P3 token 43, `12_` → `r` in *lettres*), whereas bare `12` would decode to `p`.
- **P3, token 45 (cycle 7, `M`)** - read: `10_` (`c`); checked: image (1200 DPI crop, by the contributor's model), decode; giving raw `lettrec` (*lettre[s]*). At 1200 DPI `10_` is unambiguously a closed oval `0` under a macron — not `19_` (`s`). Genuine encipherer slip (or copyist error `10_` for `19_`).
- **P4, token 15 (cycle 3, `D`) and P5, token 15 (cycle 3, `D`)** - read: `2` (`e`); checked: image (1200 DPI crop, by the contributor's model), decode; both initially looked like `12`, but 1200 DPI crops prove the left vertical stroke is the descending stem of the preceding ornamental cycle-boundary mark sitting immediately before `2` (`e` in *defiance* and *quelque*).
- **P5, token 23 (cycle 4, `O`)** - read: `20` (`i`); checked: image (1200 DPI crop, by the contributor's model), decode; giving `leitre` (*lettre*), printed as it stands. At 1200 DPI `20` is unambiguous (whereas `e` would be `16` or `10_`). Either a scribal slip or a phonetic/dialectal spelling *leitre*.

Clear text crossing-out on p. 3: after *telle vigeur*, a word/phrase is heavily crossed out before *Et je ne doubte poinct*. Groen VI omits it silently; it is clear text, not cipher.

## Prior art and sibling keys

- **WVO nr. 6179** (`https://resources.huygens.knaw.nl/wvo/app/brief?nr=6179`): notes *"Gedeeltelijk in onopgelost cijferschrift"* (partially in unsolved cipher).
- **Groen van Prinsterer, *Archives*, 1st ser., VI (1839), pp. 249–251, no. DCCLXXXIX**: prints the clear French with ellipses for all six cipher passages and footnote 1 *"Les lacunes sont occasionnées par des passages chiffrés"*.
- **Repository sibling check:** `targets/nassau1574` (Louis of Nassau to William of Orange, 1573–1574, WVO 4610–4616) uses an unrelated homophonic 1–120 cipher plus a 151+ nomenclator. No target in this repository uses the `DOMINUS` bidirectional cipher.
- **Historical context of the keyword:** *DOMINUS* is a well-known Latin keyword attested in early modern European cryptography, though no published decipherment of WVO 6179 or description of this exact bidirectional macron rule for La Garde was found in WVO, Groen VI, Cryptiana, or web searches.

## Statistical validation

### 1. Matched equal-budget polyalphabetic control (`validate_dominus.py`)

Scored with the repository's shared character model `lang/lm.py` (`fr-1600-letters`, order 4, no spaces, natural log-probability per character):

| Test | Mean log-p (nats/char) | Notes |
|---|---:|---|
| **Real `DOMINUS` key (bidirectional)** | **-1.7946** | Native 16th-c. French range (~-1.6 to -2.0) |
| `DOMINUS` ignoring macrons (bare rule only) | -3.4884 | Δ = **+1.6938** nats/char worse |
| `DOMINUS` inverting macrons (swapped signs) | -4.9244 | Δ = **+3.1298** nats/char worse |
| Null 1: 200 random 7-letter keys (real text) | -5.5612 (sd 0.3497, max -4.5776) | **z = +10.77 sd** |
| Power test: blind coordinate ascent on real (`L = 7`) | **-1.7946** | Recovers exact `dominus` with zero cribs |
| **Null 2: 12 token-shuffled texts, equal-budget blind fit** | **-4.0933 (sd 0.1029, max -3.8725)** | **z = +22.35 sd** (beats max by +2.08 nats/char) |

Period sweep on the real ciphertext (blind coordinate ascent, 4 restarts per `L`):

| `L` | 1 | 2 | 3 | 4 | 5 | 6 | **7** | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Best mean log-p | -4.9436 | -4.6180 | -4.4738 | -4.4575 | -4.2611 | -4.0830 | **-1.7946** | -4.0103 | -3.9414 | -3.8851 |

**Verdict: PASS** (`z1 = 10.77`, `z2 = 22.35`, `real = -1.7946` vs `max_null2 = -3.8725`).

### 2. Reference run of `docs/_validate.py` (flattened compound tokens)

Running `python docs/_validate.py lagarde1577` on `validation.tsv` (which flattens the 7-letter bidirectional `DOMINUS` cipher into 117 independent `<key_letter><number>[_]` types, **1.59 tokens/type**) gives:
- Real reading: `-1.987` nats/char (`polyphony 0.0`, 186 read tokens, 5 `GAP` separators, 168 scored letters, model `fr-1600-letters`)
- Random keys (`n = 200`): mean `-4.859`, sd `0.214`, max `-4.313`, **`z = 13.4`**, `p = 0.005`
- Shuffled refit (`n = 6`): mean `-2.168`, sd `0.062`, max `-2.076`, **`z = 2.9`**, `p = 0.1429`
- Annealer power (real text, random start): `-2.072`
- Verdict: **`weak`** (just 0.1 sd shy of the 3.0 sd threshold, because 117 free token types over 186 occurrences let the monoalphabetic annealer overfit shuffled tokens; real still beats every shuffle and beats random keys by `z = 13.4`).

Because the cipher actually has only **7 key parameters** (not 117 independent signs), the matched equal-budget polyalphabetic control in `validate_dominus.py` (`z2 = +22.35 sd`, exact blind recovery of `DOMINUS`) is the proper overfitting test for this system.

## Files in this folder

- `transcription.txt` — line-by-line transcription of all six cipher passages with clear French anchors
- `key.tsv` — alphabet, `DOMINUS` keyword values, and bidirectional macron formulas
- `decode.py` — deterministic decoder generating `decryption.txt` and `validation.tsv`
- `decryption.txt` — unedited output of `decode.py` (uppercase = macron tokens, lowercase = bare)
- `validation.tsv` — aligned compound-token pairs for `docs/_validate.py`
- `validate_dominus.py` — matched equal-budget shuffled-control, macron-ablation, and period-sweep script
- `reading.md` — clean French reading inside clear-text `{...}` context
- `translation_en.md` — English translation
- `WORKLOG.md` — step-by-step solving log
- `profile.json` — machine-readable target record

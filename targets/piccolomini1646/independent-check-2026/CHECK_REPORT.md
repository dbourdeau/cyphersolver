# Independent check — Piccolomini 1646, inv. 24874 and 24876 (Cyphersolver catalogue 2358)

*Note of the maintainers, 25 December 2026: the figures 76/116 and 32/50 used below for comparison are those of the November 2026 edition of this target. The present edition is `../second-reading/` (143 of 159 words sure). The scripts were changed only in their paths.*

An independent, blind check of the two Italian cipher letters to Ottavio Piccolomini (SOA Zámrsk, Rodinný archiv Piccolominiů, inv. 24874 and inv. 24876, ca 1646), carried out under the cipher system **exactly as stated for the check**:

- Vowels are written as odd digits: **a=1, e=3, i=5, o=7, u=9**. Consonants are written in clear.
- The key was never modified. Where something did not fit, it is marked — never adapted.

**Images.** The reproductions in the appendix of Vlnas 2017 (*Počítačová analýza šifrované korespondence rodu Piccolomini*, via theses.cz), one page per letter, 2200×1650 px:

- `24874.jpg` — sha256 `4d2d44a7a6b8f8dc8690a0483f9cf8489244c2348ec5aaba7b524c83d4ed0cb4`
- `24876.jpg` — sha256 `3202240db2f9196c4603db0b1eb659c941f445374ef233456a3788680a154a2f`

Orientation was verified on the rotated working copies of both.

**Frozen transcriptions** (never edited after freezing):

- `transcription_24874_FROZEN.txt` — sha256 `f830b341fbeeb44bb5c55a5b3af8cedc5c8e7d6150886110b2e414a990a1e347`
- `transcription_24876_FROZEN.txt` — sha256 `b519698a311ea1e6625bd7dc43589fca8fe74b13e71c5dbf00c50e37d9b57e7a`

**Blindness.** Two independent transcription passes per letter (image only), followed by adjudication against enlarged bands. The target's own files in this repository were opened only at Step 5, after Steps 1–4 had been frozen and hashed.

**Status words used below** (the report's own terms, glossed once): SÄKER (certain), TROLIG (probable), ÖPPEN (open). Deviations in the Step-5 comparison are marked OSÄKER (uncertain) — never silently "corrected".

---

## 1. Frozen transcriptions

See the files above (numbered lines, line types A/K/C/M). The full plaintext with per-word status is in `decryption_24874.md` and `decryption_24876.md` (two columns: transcription | plaintext).

## 2. Plaintext with per-word status

See `decryption_24874.md` / `decryption_24876.md`. Markers: ⟨S⟩ SÄKER, ⟨T⟩ TROLIG, ⟨Ö⟩ ÖPPEN.

## 3. Ambiguous signs — decisions and contradictions

Full log: `counts.json` (key `ambiguous`). Main points:

- **No ambiguity was resolved globally.** Every `[x/y]` was tested word by word; where both alternatives yielded attested words, or neither did, the word stands as ÖPPEN. The only TROLIG decisions in the cipher text are edge words (24874 L6 `[e]`, L9 `[edge: ,et]`, L10 `[edge: mai]`, L14 `[edge: be]`), plus in the cleartext of 24876 L7 `[Stato]`, L19 `M[ons.]`, `[per]`, L20 `[Q]uesto`.
- **Contradiction 1 (system level):** even digits (0, 2, 4, 6, 8) stand throughout in vowel position in both letters, but the stated system gives them no value. In 24874, 43 of 115 cipher tokens contain at least one even digit; in 24876, 28 of 37. Marked, not adapted. This is the single largest cause of the ÖPPEN mass.
- **Contradiction 2 (sign forms):** the same shape classes were read differently by the two blind passes throughout: 5/long s, 9/g/q, 2/r/z, 4/q, 6/b, 0/o, 1/i/l. Adjudication kept brackets wherever the image did not decide. No global rule could be established from this reproduction.
- **Contradiction 3:** 24876 contains the letter **w** (L15 `cwh[5/2]`) — outside both the Italian alphabet and the stated system. Marked.
- **Contradiction 4:** 24876 L22 opens `Di3` — a digit inside a cleartext line. As cipher it yields "Die"; as a letter form it would be unintelligible. Marked; the word is counted as a cipher word.
- **Recurring unresolved token:** `higri` (24874 L4, L5 context, L22; cf. 24876 L26 `higr…`) yields no attested word under the key in any occurrence. Possibly a proper name or a systematically misread sign group — cannot be decided from here.

## 4. Counts (script-counted, `analyze.py`)

**Inv. 24874** — cipher words: **total 121, SÄKER 22, TROLIG 4, ÖPPEN 95.**
All words in the letter (incl. cleartext): total 154, SÄKER 50, TROLIG 5, ÖPPEN 99.

**Inv. 24876** — cipher words: **total 39, SÄKER 4, TROLIG 0, ÖPPEN 35.**
All words in the letter (incl. cleartext): total 163, SÄKER 119, TROLIG 4, ÖPPEN 40.

**Method note (lexicon caveat):** the attestation test used a generic Italian lemma lexicon (7,207 + 7,327 words, drawn from other targets in this repository — not Piccolomini material) plus a name list. The lexicon lacks inflected verb forms: `feci` (24874 L14, from `f3ci`) and `conio` (from `c7n57`, L7 and L22) are attested Italian words that fell out. With them, SÄKER for 24874 would be 25 instead of 22. The error affects the control equally (same lexicon), so the comparison below stands.

## 5. Control result (Step 4)

The same signs in shuffled order (seed 2358, documented in `analyze.py`), re-segmented with the same token lengths, the same key, the same attestation test:

| Letter | Real attested (SÄKER+TROLIG) | Shuffled attested | Comparable tokens |
|---|---|---|---|
| 24874 | 26 | 12 | 115 |
| 24876 | 4 | 2 | 37 |

- **24874:** the real reading lies above the shuffle level (26 against 12, just over double) — key + transcription capture real signal in a minority of the words (among them *mentre, come, per, di, che, mio, modo, li, si*). But 95 of 121 cipher words are ÖPPEN: **the reading as a whole is not proven.**
- **24876:** 4 against 2 is the same order of magnitude as chance: **the reading is not proven** for 24876's cipher passages, by the protocol's own criterion.

What would disprove the reading, and whether it occurred:

- A shuffle control at the level of the real reading → **occurred for 24876**, partly for 24874.
- A recurring token that never yields a word → **occurred** (`higri` and others).
- Cipher words in the immediate vicinity of the cleartext contradicting the cleartext → could not be tested (too little reads).
- No words have been invented to fill gaps; all gaps stand as ÖPPEN / `[...]`.

## 6. Content summary (SÄKER/TROLIG only)

**24874:** From the cipher, only isolated words can be read with certainty — no continuous sentence. The cleartext tail (L23–L26) is readable: news has arrived of the coming of Don Michele di Sala ("aviso dello Venuto del S.r Don Michele di Sala"); a Marco is arriving; a Sebastiano is mentioned; someone "dovea venir … di questo passo a V.E." — was to come this way to Your Excellency.

**24876:** The letter is mostly cleartext and readable: the writer finds himself without Your Excellency's usual favours and commands and hopes in time to receive them; the prisoners report that the enemy has free passes; a piazza is to be made against Bavaria ("facciamo piazza alla Bauiera"); the Marquis's conduct harms the arms ("ne pregiudichi all'armi questo Marchese"); bread has so far been lacking ("ci ha mancato il Pane"). From Vienna: His Majesty is to set out on the first of next month ("sij al Primo del mes' venturo [per] incaminarsi"); Rome and peace negotiations are mentioned ("à fati bona, et concluder"); many want much. From the cipher passages no content words can be read with certainty (only *io, di, ie, Die*).

## 7. Step 5 — comparison with Cyphersolver's reading (only after freezing)

Cyphersolver states **76/116** words read (24874) and **32/50** (24876). Their categories: 24874 = 76 verbatim decodings + 6 marked repairs + 7 context guesses + 27 gaps = 116. 24876 = 32 + 4 + 2 + 12 = 50. (A recount of their marked reading gives 114 and 47 units respectively; the difference is two-word units such as `[?la_prontezza]`, `e_noi_havremo` — their totals agree with their own accounting.)

**The denominators differ:** their counts cover cipher words only, line by line (words split across line ends counted once per line), cleartext excluded. Our 121 cipher words (24874) include 7 edge/illegibility words (`[...~2]`, `[e]`, `,et`, `mai`, `ae`, `be`, `GD.`) that they do not count as words; without them: 114 — close to their 116, the rest being segmentation of long sign strings. For 24876, their sign copies segment the long strings into more words (50 against our 39).

**Agreement:** of their 82 decoded words in 24874 (verbatim + repairs), exactly **8** match in sequence our 26 accepted cipher words. For 24876, **1** ("di") of their 37 decoded words matches our accepted cipher words (see `step5_compare.json`).

**OSÄKER deviations:**

1. **The main cause is systematic.** Their `key.tsv` — Vlnas table 3 in its full form — sets the even digits **and** the vowel letters a e i o u, as well as w/x/y, as **nulls**, and uses the class signs S (s/5) and G (g/q/9), resolved from context. The system as stated for this check had no nulls, so every such sign blocked a word for us (24874: 43/115 tokens contain an even digit; 24876: 28/37). This is recorded as a deviation; it was **not** applied retroactively — Steps 1–4 stand as performed.
2. **Cleartext 24874:** we read, line-faithfully, "di Sala" + "Marco"; they read the joined "di Salamanca". The joining is likely (their second reading also identifies Miguel de Salamanca) — flagged OSÄKER.
3. **Cleartext 24876, opening:** three word deviations — "notificatione prima de'" against their "privo di"; "con la penna" against "con la presente"; "ben vedo" against "spero però … godrò" — all OSÄKER.

## 8. What requires a clean scan from the archive

- **Both letters:** the shape classes 5/long s, 9/g/q, 2/r/z, 4/q, 6/b, 0/o, 1/i/l cannot be distinguished in this soft microfilm reproduction — and the decision whether the even digit forms are digits or letter forms is the key question for the whole reading.
- **24874:** the faint heading L3; the line-end edge words L6, L9–L15; the ink blots L15, L19, L21; `leve[n]` L23; the place word after "Sebastiano di" L25 and the illegible word after "con" L26.
- **24876:** the archive annotations L2–L4 and the faint heading; the blots L15 and L24; the over-thickened stretch L22; the faint cleartext tail L26 (~8 signs partly lost).

## Addenda

Two follow-up passes were run after this report was frozen. They do not change anything above; each is reported in full in its own file.

- **Pass 2 — `PASS2_REPORT.md`.** The full Vlnas key (`key_frozen.tsv`, with the nulls) applied unchanged to the frozen transcriptions above: 24874 → 32 certain / 2 probable / 87 open of 121 cipher words, control 34 attested against 17 shuffled; 24876 → 10 / 3 / 26 of 39, control 13 against 4. The key is confirmed as carrying on independent transcriptions, but the letters still do not read continuously on them.
- **Class deep dig — `CLASS_REPORT.md`.** A shape atlas from the same pages' cleartext, new frozen class transcriptions, and the full key with systematic class resolution: 24874 → 1 / 44 / 70 of 115, control 45 real against 34 shuffled; 24876 → 0 / 15 / 33 of 48, control 15 against 12. The falsification gate is not passed; the bottleneck is localised to the 2200×1650 reproduction, which does not preserve the class-deciding features in the cipher ductus — a clean archive scan is what would decide it.

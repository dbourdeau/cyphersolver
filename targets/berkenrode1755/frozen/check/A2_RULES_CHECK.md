# Check of the A2 test rules, script and key (25 Dec 2026)

Checked by an independent checking agent (Opus 5.5) that did not build either key. 1.01.02 inv. 11787 was not opened, searched or read, and neither was its machine text. A2 was not decoded. The only A2 look-ups were: (a) whether some flagged groups occur in A2, and at which positions (no values); (b) the key values of the 21 opening groups listed in `DISCLOSURE_11787_seen_before_A2.md` (groups 0-20, the part that is not blind), looked up while judging the disclosure. Nothing after group 20 was looked up.

## Result
The script now does what the rules say. The builder's script had two real departures from the rules and two smaller defects; all are fixed (listed below). None of them raised the score. The key is exactly what the build script produces. Of the B3 entries I spot-checked, none is wrong. Three are doubtful, and two of those occur in A2.

## 1. Rules against script

| Rule | What I checked | Finding |
|---|---|---|
| 1 Tested groups | `tested()`: s-groups out; groups not in the key out; affix-only values out; value needs a word of 2+ letters | **Departure:** `om` was in the affix list, so b374 (the word *om*: B2 "om op het andre point", B3 "zien om aan het Hof", "Scrupel om aan haar") was never tested. Rule 1 leaves `om` out only as a syllable. **Fixed:** b374 is tested; b372 (the syllable in *Pompadour*, B3 alignment index 22) stays out. **In A2:** b374 occurs at groups 155 and 262 (blind part), so 2 more tested groups. b372 is at group 42 (still not tested). |
| 2 Spelling | `norm()`: lower case, ij=y, ae=a, ph=f, th=t, ck=k, c=k, f=v, s=z, doubled letter once, final d/dt = t. All five rule-2 examples come out as stated (antwoort, ontfangen, Haaring, zeekere match; Majt does not match majesteit) | Agrees. **Defect:** an accented letter (è, ë) was deleted rather than read as its plain letter (`Compiègne` became `kompigne`). **Fixed:** accents are now dropped from the letter (`kompiegne`). No B3 or B2 clear word is affected. |
| 3 Match | Ran `norm`, `stem`, `word_match`, `alternatives` and `value_spans` on every worked example | All examples give the result the protocol states. verzoeken/verzogt MISS; informeren/geinformeert match (stem `invormer` after rule 2); gelijk/insgelijks match (contains); hebbende/hebbende match; vinden/gevonden MISS; leven/geleeft match (`gelevt`); in/insgelijks MISS; te/tegen MISS; van het = van het; zolang = zo lang; daar bij = daarbij; zes and dertig both match 36; een does not match 1; heb/hebbe, (zijne) majesteit and dat (de) give both forms. **Departure:** the number-word table held hand-typed spellings that `norm()` never produces, so **twee, vijf, acht, vijftien, achttien, vijftig, tachtig and honderd could never match a figure** (for example, `norm('twee')` is `twe`, but the table had `twee`). **Fixed:** the table is now built by passing each number word through `norm()`. **In A2: no effect.** The only number words in either key are v677 zes, v683 twaalf and v692 dertig, which already worked, and none of those groups occurs in A2. |
| 4 Order | `align` (row DP) against `align_path` (full table with traceback) and against an exhaustive search, on 3,000 random small cases (1-9 clear words, 1-8 groups, spans of 1 or 2 words) | All 3,000 agree: same score in all three, and the traceback is a valid matching (increasing in both texts, no clear word used twice, one place per group). No distance window. |
| 5 Score | matched / tested within the part | Agrees. |
| 6 Opening apart | `first_blind=30`; blind part is i >= 30, opening is i < 30, 0-based | Agrees. A2 reads as 325 groups. |
| 7 Controls | 1,000 shuffles with seed 17560808. The values of the tested group types found in A2 are dealt again among those same types, then scored by the same `align` and the same spans | Agrees. The tested set (and so n) is the same for the real key and every control in the judged line. One random stream is drawn once, and every part uses the same shuffles. |
| 8 Mark | PASS only if the blind score is at least 60% and strictly greater than the highest control | Agrees: `s/n >= 0.60 and s > cs[-1]`. **Presentation fix:** lines other than "blind, all tested groups" now say `[reported, not judged]`. In the content-word lines, each control picks its own groups of 4+ letters, so its n differs from the key's (which is how a control can show "160%"). Those lines cannot be compared with the mark and are not judged. |

Comment labels in the script carried the wrong rule numbers; they are corrected. The builder's version is kept as `code/a2_test_before_check.py`.

### Readings of the rules that I left as they are (none of them inflates the score)
- **Four letters or more** is counted after rule 2, so heer, meer, zeer, daar, naar, voor, haar, waar, alle, tijd and zijn (3 letters after rule 2) match only the same word. I read rule 2 ("before comparing") as allowing this, and the worked example uses the rule-2 form `gelevt`. It is the stricter reading.
- **Each part is lined up on its own** against the whole clear copy. Taking one best matching of the whole letter and counting the blind groups in it is not well defined, because there can be several best matchings. The difference falls equally on the key and the controls. On the B3 plant both ways give 275.
- **Two words written together:** the halves are normalised one at a time and then joined. Pairs such as *wellicht* / *wel licht* therefore miss. I tried normalising after joining instead, but on B3 it made `behouden` match "behoud een", so I put it back. Recorded in the script.
- **Parts of a figure** of 100 or more: only the figure itself. The rule's example is two-digit only. There are no number words in A2's tested groups, so this has no effect.

## 2. DISCLOSURE file and rule 6
- **Covered by rule 6:** the opening sentence, which the builder matched to groups 0-20 (21 groups, down to "opbouwen"), with a margin up to group 29. The heading ("Ambassadeur van Berkenroode...") and the date line ("Compiegne den 8e Augustus 1756") are outside the clear text by the protocol.
- **Not covered:**
  - (a) **The closing formula** "Ik heb de Eer met zeer veel respect te zijn" was seen. It will most likely be enciphered at the end of A2, in the blind part. The protocol says the clear text runs "to the closing formula", which does not say whether the formula itself is included. *This should be settled before any decode is hashed.* My suggestion: include it, and also report the blind score without it. The risk is small, because its words are common function words whose values come from B2 and B3.
  - (b) The file itself says the machine text was printed on screen and more may have been seen. No group range can cover that.
- **What limits the risk:** every one of the 284 entries comes from K_B2_v2 or the B3 alignment (shown by the rebuild). All 331 B3 alignment rows point to the right group in `B3_settled.txt`. A2 was transcribed twice, the second time blind. The one key change that touches the seen sentence is b155 `nader` (seen as "nadere" at A2 group 14). It is justified on B2 alone: B2 has `v438 b155 2915 1794 c296 v481`, and the clear copy reads "zal naderhand de tijd zien", which is two code groups for one clear word. B3 confirms 2915 = hand ("van goeder hand"). It falls in the opening, so it is not scored.

## 3. Key K_B2B3
- **Rebuild:** I ran `code/build_key_b2b3.py` on copies of `K_B2_v2.tsv` and `B3_words_from_alignment.tsv` in scratch space. The output is byte-identical to `keys/K_B2B3.tsv` (sha256 5c5a82be...; 284 entries).
- **All 331 rows** of `B3_words_from_alignment.tsv`: the group at the stated index of `B3_settled.txt` is the stated group. No mismatch.
- **Spot check, 25 entries** (random, seed 20261225, taken from the entries whose source includes B3). Each was checked in its cipher context against `B3_clear.txt`:
  - b128, t725 (2 places), 1798, 320 (3 places), v154, 2648, 3463, v495, n530, 1795, 3836 (2 places), c925, 319 (2 places), n503, 1130, b274, b431, v346 (2 places), b233, 1890, 2970, c946, t914, v503, s324 (2 places).
  - All 25 stand at the right place in the clear copy. **None is wrong.**
- **Doubtful entries** (from the spot check and a read of all B3 rows):
  - **1798 `de`:** rests on a group marked doubtful in B3 (`1798?`). **In A2: once, group 182.**
  - **1890 `der`:** seen only as a syllable (*On-der-tusschen*). The value is a real word, so the group is tested. **In A2: once, group 143.**
  - **3911 `men`:** seen only as a syllable (*aparte-men-t*). 3910 is the word *men*. **In A2: groups 32 and 106.**
  - **n195 `absolutie`:** an unmarked group below 240, which is the letter section. That section is out of alphabetical order for *absolutie*, which would fall between n277 and n429. It is probably a syllable or letter group that starts the spelled-out word (it is followed by 2-3 unread groups both times). **Not in A2: no effect.**
  - 3223 and 3224 `in`, and 3646 `leed`, are also syllable readings. Not in A2.
  - v572 `zoude` (B3; in B2 the same group stands for "Zoute") is consistent and occurs in A2 at group 125.
  - Not edited.

## 4. Calibration (B3_settled against B3_clear, 200 controls, seed 17560808)

| | builder's script | corrected script |
|---|---|---|
| K_B2B3, whole letter | **283/315 = 89.8%**, control max 65 (20.6%) | 285/317 = 89.9%, control max 62 (19.6%) |
| K_B2_v2, whole letter | **74/81 = 91.4%**, control max 38 (46.9%) | 76/83 = 91.6%, control max 39 (47.0%) |

The builder's script reproduces the protocol's calibration figures exactly. The corrected script adds the two b374 *om* groups in B3, and both match. The control values move because the set of shuffled types now includes b374.

## 5. Hashes
`HASHES_A2_test.txt` (written 25 Dec 2026, 14:44 EST, after this check) covers the protocol, the corrected `code/a2_test.py`, `code/build_key_b2b3.py`, both keys, the B3 alignment file, `transcripts/A2_settled.txt`, and the builder's script version. K_B2_v2 and A2_settled have the same hashes as in `HASHES.txt` from earlier in the day.

OPEN:
- Settle whether the closing formula is part of the clear text (2a) before the decodes are hashed. If the protocol is changed, write the hashes again.

# Ottoman Foreign Ministry four-figure code (1904, 1915-18): structure and the 1904 alignment (2026-12-20)

Research by Muthana03 with Claude Code (Anthropic Opus 5.5 coordinating, a Fable agent for the analysis). No person has checked it. Data: the WWI Cipher Repository transcriptions (ww1ciphers.com, Turkish diplomatic codes; PAAA RZ 201), fetched at one request per 3 s; the raw pages and derived corpora are not included here (re-create them with `scripts/harvest.py`, `scripts/parse2.py`, `scripts/segment.py`).

**Summary.** (1) The 1904 telegram of 19 October 1904 (Ahmed Tevfik to the Ottoman Foreign Minister, PAAA RZ 201/14166, contemporary French decipherment; repository alignment 0%) is aligned group by group: a one-part French alphabetical code, group = line (2 figures) + page (2 figures), about 58 of 70 groups identified, 0 alphabetical inversions among 50 distinct confident groups against at least 353 in 2,000 page shuffles (`y1904_table.txt`). (2) The 1915-18 code (catalogue entries of the PAAA Ottoman series) is **not read**: the corpus is re-parsed (two half-year numberings, the same every year; 13 telegrams listed as Turkish diplomatic code belong to other systems), simple relations between the two numberings are excluded with positive controls, and the day-of-month slot of the H1 opening formula is proven (p < 0.00005). What is left is in section 7: one aligned plaintext of any 1915-18 telegram is the missing piece.

## 1. The 1904 telegram of 19 October 1904 (Ahmed Tevfik, Berlin → Constantinople) — aligned

Source: `y1904/b.html` (PAAA RZ 201/14166), 56 five-figure groups = 280 figures = 70 four-figure groups.
Script: `y1904_align.py` → `y1904_table.txt` (full table, every group).

**Result (proven):** the 1904 code is a one-part (alphabetical) French code in which a group is
`LLPP` = two figures of *line* followed by two figures of *page*. The pages run in alphabetical order,
cyclically, the alphabet beginning at about page 73 (`a`, `à`, `à la`, `a été` are all on page 73) and
ending at about page 69–71 (`un`, `v` on 69; a comma-like group on 71).

Evidence:
* Repeats fix the skeleton independently of any alphabetical assumption: 4806 (pos. 5, 24) = *Empereur*,
  4609 (7, 30) = *et*, 8496 (27, 37) = *de*, 3404 (12, 50, 53) = letter *e* (Mus-é-**e**; Ch-**e**-v-k-**e**-t),
  5449 (13, 57) = *qui*, 6744 (21, 60) = *pour/par*, 8071 (29, 56) = a comma.
* `de` 8496, `de la` 9096, `de l'` 9296, `d` 3496, `dans` 6996 all end in 96; `soir` 9961, `solennité` 3461,
  `son` 6461 all end in 61; `porte` 3944, `pour` 6744 end in 44; `et` 4609, `était` 5509 end in 09;
  `arrivé` 1380, `assister` 7280 end in 80; `a` 8373, `à` 2773, `à la` 5373, `a été` 3273 end in 73.
* Taking the last two figures as a page number, the 50 distinct words/letters of confidence A/B are in
  perfect alphabetical order (0 inversions out of 1,225 pairs) for an alphabet start at page 70–73.
  Control: shuffling the pages among the same words (2,000 shuffles, best cyclic start each time) never
  gives fewer than 353 inversions. Taking the first two figures as the page gives 505 inversions (chance level).
* Within a page the line numbers also rise with the alphabet, cyclically (each page seems to start its
  numbering at its own point): page 96 d 34 < dans 69 < de 84 < de la 90 < de l' 92; page 61 soir 99 → solennité 34 → son 64;
  page 44 porte 39 < pour 67; page 09 et 46 < était 55; page 80 arrivé 13 < assister 72; page 16 grand 14 < h 24.
* Names are spelled with letter/syllable entries placed at their alphabetical position
  (Mahmoud = ma 4929 + h 2416 + mou 4634 + d 3496; Chevket = c(h) 4085 + e 3404 + v 2469 + k 602? + e 3404 + t 9965).
* One transcription variant is settled by the model: the site reads 90493 "or 90498"; 0498 (page 98, *dé-*) = *délégué*,
  while 0493 (page 93, *co-*) would not fit.

Honest caveats: (i) for a minority of groups the alphabetical fit itself was used to choose between adjacent
readings (e.g. which of two neighbouring groups is "porte" and which is "qui"), so the 0-inversion figure is
partly circular; the skeleton from repeats (about 40 groups) is not. (ii) The contemporary French decipherment
is not word-for-word: at least "hier", "même", "l'" and "au" do not sit where the groups put them
(groups 9, 15, 20, 23, 32, 42 are marked ?/C in the table). (iii) 8369/8469 (after *Palais* and at the very end)
lie on page 69 between `un` (line 80) and `v`; they behave like full stops but may be words.

Approximate page ranges of the 1904 book (from the table): a 73–82, b 83–84, c 85–95, d 96–03, e 04–12, f ~13–15,
g/h 16–19, i 20–2?, k 2?, l 27–28, m 29–34, n 35–3?, p 39–48, q 49, r 50–56, s 57–64, t 65–68, u/v 69, end ≤72.
These proportions are those of an ordinary French dictionary laid over 100 pages of ~100 lines.

The 1904 telegram a (24 Sep 1904, Turkish, to Yildiz Palace) is not read: it is 100+20+150(+2)+20 figures between Turkish
words in clear, i.e. a different (Turkish-language) system; only a German translation survives.

---

## 2. The 1915–18 corpus: repair and clean segmentation

* The earlier parser (`parse.py` → `corpus.json`, `fours.json`) is **wrong and must not be used**: footnote markers
  (`<sup>`) broke the figure runs, so groups were dropped or shifted (e.g. the first group of 7362 and 4124).
  `parse2.py` → `corpus2.json` re-parses the `<pre class="ciphertext">` blocks; `segment.py` → `clean.json` cuts the
  figure stream into fours with a slip-tolerant dynamic programme. After the repair **no slip is needed in any good
  telegram**: the fours start at the first figure everywhere. The fifth figure of the transmitted five-figure groups
  is therefore not a null; the stream is simply re-cut 5→4, and the left-over at the end is padding
  (72 telegrams none; otherwise `0`, `01`, `001`, `00`, `2`, `1` …).
* Two numberings, confirmed: H1 (January–June) and H2 (July–December), the same in every year 1915–18
  (positive control in `samepage.py`: page-mass correlation of H1-1915 with H1-1916/18 is 0.735, null sd 0.10).
  * H1: 74 telegrams, 4,539 groups, 1,420 different groups, 782 seen once.
  * H2: 59 telegrams, 3,384 groups, 1,160 different groups, 680 seen once.
* 4057 (13 Jan 1917) is mixed: an H1 opening, then H2 code after the group 4995 (a sender still using the
  old book). It is counted under H1 and should be split in future work.
* Six telegrams (7330, 7334, 7338, 7339, 7341, 7347) are a code preamble followed by Hakki Pasha's two-figure
  Ottoman letter cipher (read by Johansson); only the preamble is kept (`corp.py: cut_letter`).
* Thirteen telegrams are **not in this code** and are excluded (`corp.py: BAD`). They are not one system:
  7368/4090/4093 share groups with each other (7 and 5 shared, 0.6 and 1.4 expected by chance; 1799, 8025 frequent),
  and 4129/4130/4131/4089 (Jan–May 1918) share groups (8, 8, 4, 5 shared against ≤0.4 expected; 3421 frequent).
  4092 (24 Jul 1918, 926 figures) repeats heavily at every offset and looks like a figure cipher, not a code.

## 3. Structure tests on 1915–18 — all negative, with controls

Every test below compares the real data with a shuffle null; where a positive control is given, it is a synthetic
case built from the real H1 data (1915 against 1916–18) with the tested relation imposed.

| Question | Script | Result | Power |
|---|---|---|---|
| Is the 1904 book the same book (same in-page line offsets of de / de la / de l' etc.)? | `link1904.py` | no; p 0.2–0.9, one uncorrected 0.011 | — |
| Which two figures are the page (type-count χ² per page)? | (inline) | no signal either way | — |
| H2 = H1 with constant page shift + per-page cyclic line shift (16 conventions) | `pagelink.py` | max z 2–3.7 = noise | control recovered at z≈9.5, 5/5 (`pagelink_power.py`) |
| H2 = H1 with any page permutation + cyclic line shift | `pagelink2.py` | 0.610–0.617 against null 0.612–0.616 | control 0.678 against 0.644 (+11 sd) |
| H2 = H1 + constant (mod 10000, or figure by figure) | `additive.py` | z≈4, best constant 0 = noise | control z = 51.7 |
| Same page kept, lines renumbered freely | `samepage.py` | corr 0.10, −0.10, 0.04, 0.00 (null sd 0.10); best cyclic shift p≥0.10 | control 0.735 |
| Order kept in blocks of 100 numbers | `blockshift.py` | no signal | **no power**: control not separable from null |
| Order kept overall (both numberings alphabetical; weighted LCS) | `monotone.py` | z −0.4 / +0.3 | **no power**: control z = 0.96 |
| Do numeral values sit on one page? (≈30 single-group numbers) | (inline) | 4 coincident pairs against 4.35 expected | — |
| Neighbouring numbers used more than chance | `adjacency.py` | z 1–3 along the last two figures, inconclusive | confounded by misreadings |

What this proves: H1 and H2 are **not** related by any simple transformation (shift, additive, page permutation
with line shift, or lines reshuffled inside kept pages). What it does not decide: whether each numbering is
alphabetical inside itself (one-part) — the two tests that address order have no power on this amount of text.
Only 189 groups occur in both halves (165 expected by chance), so the books share nothing visible at group level.

A qualitative hint, **not** a result: the groups that stand before the "title" group form small numeric families,
H1 before 9333: 3050, 3058, 3060, 3077, 3087; H2 before 4004: 8100, 8104, 8116, 8129, 8134. If the first two figures
are the page, these are neighbouring lines of one page (syllables or name endings). The 1904 book was the other
way round (last two figures = page). This is the best lead for the internal structure and it is untested.

## 4. The opening formula (hypotheses, with the evidence for each)

Nothing in this section is a proven reading. Evidence is position, repetition and consistency with telegram dates.

### 4.1 Skeleton — firm as *structure*, values are conjectures
| Role | H1 | H2 | Evidence |
|---|---|---|---|
| first group of the telegram | 3801 (52 of 74) | 6460 (28 of 59) | position |
| 2nd ("votre"?) | 6757 | 1026 | "3801 6757 2953" in 25 telegrams; "6460 1026 7862" in 7 |
| 3rd ("télégramme"?) | 2953 | 7862 | same |
| before the day slot ("du"?) | 9261 | 6114 | "3801 6757 2953 9261" in 15 telegrams |
| after the day slot ("courant"?) | 2239 | 6890 | see 4.2 |
| end of the preamble | 4995 (58× in 56 telegrams) | 9071 | 9071 stands directly before the Turkish letter-cipher text in the six mixed telegrams |
| after the terminator | 2371 (28× after 4995; 60 % of its successors are sentence-initial groups, `stops.py`) | — | |
| "No"? | 8570 (followed by number groups; "6757 2953 8570" in 9) | 1191? ("6460 1026 1191" in 11) | |
| final stop | 8453 (26 of 28 occurrences are in the last three groups) | 8421 (9 of 9) | `phrases.py` |
| filler after the stop | 6627, 0010, 0100, 0001, 0012 | 6601 | |

### 4.2 The day slot — statistically supported
In "9261 X 2239" (H1) the group X depends on the day of the month on which the telegram was sent
(`dates.py`): 29 instances, 14 different X; telegrams sharing an X differ by a total of 34 days, against 216 expected
when the days are shuffled among the instances (**p < 0.00005**, 20,000 permutations, none as small).

| X (H1) | telegram days | | X (H1) | telegram days |
|---|---|---|---|---|
| 3879 | 1 | | 5969 | 21 |
| 5550 | 2 | | 4637 | 22, 22 |
| 3603 | 6 | | 8589 | 23 |
| 3381 | 12, 14 | | 9913 | 25, 25 |
| 1669 | 15, 15, 15, 16, 16 | | 5454 | 26, 26, 26 |
| 9907 | 16, 17, 19 | | 3929 | 28 |
| 4720 | 18, 18, 18, 24 | | 7509 | 29, 31 |

So X is a day number, and the formula is a reference to a telegram of that day of the same month
("votre télégramme du X courant" is the natural French, hence the conjectured values in 4.1). X is the day of the
telegram *answered*, so it is at most the telegram's own day: e.g. 1669 ≤ 15, 9907 ≤ 16, 4720 ≤ 18, 5454 ≤ 26,
3879 = 1 (answer sent on the 1st — or the reference is to the previous month and 2239 is wrong there).
The exact values are not fixed: the lag between a telegram and its answer is unknown (0–8 days seen).
The day groups show no numeric order at all (3879, 5550, 3603, 3381, 1669, 9907 …), which argues that this
numbering is **not** a simple ascending numeral table — consistent with section 3.
H2 "6114 X 6890": 8 instances only (9894 day 9; 8566 day 10; 9701 day 13; 9433 day 15; 8608 days 24 and 25;
4389 day 29; 3015 day 30); same pattern, not significant alone (p = 0.11).

### 4.3 Months and other weaker candidates (`months.py`; uncorrected p≈0.02 each out of 346 groups tested — suggestive only)
8759 only in June telegrams (16 Jun 1916, 12 and 28 Jun 1917) → "juin"?; 8443 only February to mid-March → "février"?;
7150 → "mars"?; H2 4429 only in October 1915 and October 1916. 1212 "daté / en date"?, 4618 ≈ "de ce mois"?,
6796 N = a numbered document of the sender; "9261 8165 5024", "9261 2022 5024", "9261 7824" = "du <office>"?;
0121, 0155 behave like tens before a day group.
7298 (8 Mar 1915) and 7300 (15 Mar 1915) carry the same message under different preambles
("6796 1669 9261 2022 5024" against "6796 1669 9261 1669 2239 9261 7824"). One open conflict: 4063 dates a
telegram "du 1669 courant" and 4127 dates what looks like the same reference "du 0121 7150 courant".

## 5. Recurrent name-like sequences (observation only)

H1: "(3161) 1494 4796 3058 9333" in 19 telegrams (9333 behaves like a title; 3161 like "à / pour");
"7231 8248 3058 5686" (9), usually as "9595 4461 7231 8248 3058 5686"; "2273 5050 7188" (5); "7217 7231 2364 …" (4).
H2: "(8931) 5880 2269 8104 4004" in 16 telegrams (4004 title-like; 8931 like 3161); "1026 1191 9116 4791 3144 8129 4004 9071";
"4429 8355 8134 4791 3144 4662 8498"; "6701 1025 2269 4662 5941 9098 4004" (5); "2820 0378 5880" (7).
The Turkish texts that follow these preambles (Johansson) are relays from Constantinople to Ottoman officers and
agents in Madrid, and a German note on 4054 says "für Mil. Att."; so the sequences are most probably the
addressee ("pour le … attaché militaire …") and the originating office, spelled or coded. The H1 addressee
"1494 4796 3058 9333" and the H2 addressee "5880 2269 8104 4004" have the same shape (three groups + title)
and are presumably the same person in the two numberings. **No name is read**; proposing letters for these
groups would be a guess.
Full list of repeated sequences: `phrases_H1.txt` (220), `phrases_H2.txt` (96).

## 6. Reading attempts

* 1904 telegram b: read (section 1) — about 58 of 70 groups identified, 50 different groups at confidence A/B.
* 1915–18: **no running text read.** What is established is the shape of the preamble and the day slot;
  about 10 groups per numbering have a role (not a proven word), 14 H1 groups are day numbers with bounds.
* A French language-model attack was not run: with 1,420 different groups, 55 % seen once, and no usable order
  constraint (section 3), a substitution search over words has no chance of a unique answer, and the only French
  corpus to hand (a 466 KB novel) does not match diplomatic telegram language. Running it would have produced
  text that looks like a reading and is not.

## 7. What is left / next steps

1. **A plaintext is the missing piece.** None exists in the material held here: the only decrypts on the 146 pages
   are Johansson's six Turkish letter-cipher texts, which begin *after* the code preamble (checked: `decr` field and
   all notes of `corpus2.json`). The German files that hold the intercepts (note verbale leaves, "Tel. i. Z." margins)
   are the place to look for a French or German text of any one telegram; one aligned telegram would do for
   1915–18 what the Empereur telegram did for 1904. The pair 7298/7300 (same message, two preambles) and the
   six preambles standing before known Turkish texts (addressees İsmet, Nuri, Remzi) are the best internal handles.
2. Fix day values: collect the answered telegrams' own dates (German intercept logs) to pin X exactly; a table of
   ~15 fixed numbers per numbering then tests whether numerals are ordered.
3. Test the 30xx / 81xx families (section 3) as one page of syllables once any one member is known.
4. Split 4057; re-examine the 13 excluded telegrams as two further codes (clusters given in section 2).
5. Only after 1–3: an order-constrained dictionary fit with a diplomatic French corpus.

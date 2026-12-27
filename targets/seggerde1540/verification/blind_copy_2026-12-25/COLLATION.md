# Collation of the blind second copy, 25 December 2026

**What was compared.** The first copy of the cipher passages is `../../frozen/transcription-juillet.tsv` (July letter,
runs R01-R19, images 41-47) and `../../frozen/transcription-mai.tsv` (May passage M1-M2, image 35). It was made by the
AI agent that knew the key; its later image rereads of R11 *bur[g]er*, R19 *[J]ost* and the May signs of
*a[n][g]elegen* were made after the decode and changed no count. On 25 December 2026 an AI agent with no access to the
repository, the key, the readings or the decodes copied the cipher stretches of images 35, 46 and 47 in sign labels of
its own (S1-S25), with a verbal description of each label (`SIGNS.md`) and its notes (`README.txt`). Those files are
not edited. Its image-47 lines 26-28 are our lines 28-30. It covers R11-R19 (images 46-47) and the May passage; R01-R10
(images 41-44) have no second copy.

`collate.py` (output `result_collation.txt`) cuts each blind line into stretches at its bracketed clear words, assigns
each stretch to a run by its place on the page, drops S1 (the "+" reference mark before the May passage, which the
first copy does not transcribe) and S23 (free dots, which the copyist doubts are signs and the first copy treats as
part of a sign or as points), and aligns each run with ours: one sign to one label, one sign to two labels (only S10
followed by S17 or S22, the two labels the copy writes only after S10), or a sign missing on one side. The label
mapping is re-estimated from the alignments until it is stable, starting from the four runs whose lengths agree
(R13, R14, R15, R19).

## The mapping (its label -> our sign)

Built only from places that are not next to a sign one copy lacks and that neither copy doubts (the first copy's
doubts are those in its frozen headers and in NOTES "Transcription doubts": bur[g]er signs 3-4, R19 sign 1, the May
signs of the three holes). Every label stands for one sign of ours, with these exceptions:

| Its label | Our sign (key) | Places | Verdict |
|---|---|---|---|
| S5 (tall S-shape) | Kk (k) 4, xi (w) 2, th (h) 1 | 7 | **merge**: the copy has no other label for w; it does not keep w and k apart, so S5 confirms neither (its h is a difference, h has S13) |
| S10+S17 (2 + e-loop) | Hg (g) 10, Hz (z) 1 | 11 | g; the one z (*zerung*) is a difference |
| S10 (2) | 2 (r) 12, Hg (g) 1 | 13 | r; the one g (*gar*) is a difference |
| S4 (long f-like) | phi (m) 6, beta (l) 1 | 7 | m; the one l (*holen*) is a difference |

All the others are one to one: S2 d, S3 e, S7 a, S8 i, S9 s, S11 n, S12 c, S13 h, S14 t, S15 o, S16 f, S18 l, S19 b,
S20 u, S24 v.

**Splits.** Our g (Hg) is two labels in the copy, S10+S17 (and S10+S22 at the two disputed places). **Merges.** S5
covers our w and k (and once h). **Many-to-one where SIGNS.md says "maybe same":** S10+S22 is counted as S10+S17 (S22
"maybe same as S17 or S19") and S25 as S24 (S25 "maybe same as S24 [blot?]"); both stand for one sign of ours. The
copy's other "maybe same" pairs, S8/S19 (our i/b), S11/S12 (our n/c) and S9/S20 (our s/u), are kept apart by the
copy at every undoubted place and stand for different signs of ours; they are not merged, but where the decision
between the two is the point at issue they count as a doubt (below). **Extra in the blind copy:** one S19 in
*widerabgreiffung* (46/7), between the b and the g. **Missing in the blind copy:** none.

## Places (236 signs of ours in the covered runs)

| | Places |
|---|---|
| Agree, undoubted, under a one-to-one label | 213 |
| Differ (the label stands for another sign of ours) | 10 |
| Doubted in the blind copy ("?" or "a/b?") | 6 |
| Under the merged label S5 | 7 |
| Next to the extra S19 | 2 |

(A place can be in two rows: the S9/S20? of *furstentumb* differs and is doubted.)

**Differences (10).** *holen*: S5 S15 S4 S3 S11, read through the mapping **(k/w)omen**, where the first copy has
th Fo beta Qe En, *holen*: the h and the l differ (*sie komen gar wenig* would also give sense). *gar*: S10 S7 S10 = r a r (S10 alone, without the S17 of its g). *zerung*: S10+S17 = g
for the first copy's z. *furstentumb*: the u is S9/S20? (s or u, doubted). *bur[g]er* sign 4: S10+S22 (the g compound)
for the first copy's 2, as the look after the decode. *[J]ost* sign 1: S8 (i) for the first copy's b, as the look.
*[n]icht* sign 1: S11 (n) for the first copy's 7 (c). *a[n][g]elegen* signs 2-3: S11 (n) and S10+S22 (g) for the first
copy's 7 and Hz, as the look. *aig[en]* sign 5: S3 (e) for the first copy's 9 (t): the blind copy reads **aigne**.

**Doubt marks of the blind copy (7 in its README).** 46/7 S22? and S10? (in *bur[g]er*); 46/10 S9/S20? (*furstentumb*)
and S19/S8? (*betretten*); 46/11 S25? (*vberfeld*); 46/17 S3? (*stetten*); 47/28 the clear word before the cipher (no
cipher sign). Its general doubts: S8 vs S19 and S11 vs S12 hard to separate at this resolution, and whether the S23 dots
are signs.

## Words

Rule (as servin1923 and trevino1878): a cipher word is sure only if it was read in the first count, every sign of it
is confirmed by the same sign in the blind copy (under the mapping above), and neither copy doubts any of its signs. A
word that was a hole because its letter came from a look at the image after the decode becomes sure only if the blind
copy shows the sign of that look, confirmed and undoubted; the copy's own "maybe same" note on the very pair at issue
(the look's sign against the first copy's) counts as a doubt there. Nothing was settled by a look at the image.

**Became holes (13).** July (12): *widerabgreiffung* (S5 merge, extra S19), *holen* (blind *komen*), *gar* (blind
*rar*), *wenig* (S5), *furstentumb* (u differs, doubted), *betretten* (b doubted), *knecht* (S5), *vberfeld* (v
doubted), *stetten* (e doubted), *kuntschafft* (S5), *zerung* (blind g), *schencken* (S5). May (1): *kaiser* (S5).

**Stay holes, with the blind reading recorded (5).** *bur[g]er*: the blind copy shows the g compound (S10+S22) as the
look, but doubts S22 and the last r. *[J]ost*: the blind copy has S8 = i, as the look, but its SIGNS.md gives S19 (the
first copy's b) as "maybe same as S8" and its README calls S8 vs S19 hard to separate: it cannot settle i against b.
*[n]icht*: the blind copy has S11 = n (so *nicht*); the copies differ, and S11 vs S12 is the pair the copyist could not
separate. *a[n][g]elegen*: the blind copy gives *angelegen* (S11 = n, S10+S22 = g, as the look), with the same S11/S12
doubt on the n. *aig[en]*: the blind copy reads *aigne* (S3 = e for the first copy's 9); the copies differ.

**Stay sure (20).** July (14): *sie, vor, die, stat, im, ire, darinnen, bleiben, vmbligenden, vf, gebhart, von,
monnichhausen, amelongsen*. May (6): *dem, so, hefftig, als, seine, sachen*.

## Counts

| | Before | After |
|---|---|---|
| July, R11-R19 (two copies) | 26 of 28 | 14 of 28 |
| July, R01-R10 (one copy) | 28 of 32 | 28 of 32 (unchanged) |
| **July letter** | **54 of 60 (0.900)** | **42 of 60 (0.700)** |
| **May passage** | **7 of 10 (0.700)** | **6 of 10 (0.600)** |
| **Both** | **61 of 70 (0.871)** | **48 of 70 (0.686)** |

R01-R10 (images 41-44, 32 words) rest on the one key-aware copy; README Conventions carry no rule that a word needs
two copies, so their count is unchanged and the limitation is stated in NOTES. A milder reading of the mapping, with
S5 taken as k and only its two w places and the h of *holen* counted as differences, would give July 45 of 60 and May
7 of 10 (52 of 70, 0.743); it is not used, because the copy never gives w a label of its own. Either way the overall
figure is under the 80% of the "read in part, open avenues" tier.

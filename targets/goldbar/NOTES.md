# Chinese "gold bar" cryptograms, Shanghai 1933 — not an encryption

Source: Kevin McCurley's 1996 IACR page, <https://www.iacr.org/misc/china/> and its
<https://www.iacr.org/misc/china/cryptograms.html>. Seven bars allegedly issued to a "General Wang" in
Shanghai in 1933, said to certify a bank deposit of over $300,000,000. Sixteen distinct strings of Latin
letters, 8 to 25 characters, 263 letters in all, reused across the bars. Listed by Elonka Dunin among the
famous unsolved ciphers.

## Result

**The inscriptions are not enciphered text of any kind.** The corpus is a deliberately constructed uniform
letter multiset: *ten of every letter of the alphabet*, give or take a few. Twenty-one of the twenty-six
letters land on exactly ten in McCurley's transcription; the deviations (E, S +1; O, T -1; I +3) are not all
transcription noise, see the photograph check below.

```
A10 B10 C10 D10 E11 F10 G10 H10 I13 J10 K10 L10 M10 N10
O 9 P10 Q10 R10 S11 T 9 U10 V10 W10 X10 Y10 Z10
```

Twenty-one of the twenty-six letters occur exactly ten times. Ten of each would be 260 letters; the
transcription has 263.

| test | value |
|---|---|
| index of coincidence | 0.0350 (English 0.0667, random 0.0385) |
| chi-squared against uniform, 25 df | **1.251** |
| P(chi-squared <= 1.251) | **9.3 x 10^-13**, about 1 in a trillion |
| chi-squared against English letter frequencies | 1488 |
| Monte Carlo, 200 000 random 263-letter strings reaching this uniformity | **0** |

A chi-squared of 1.25 where chance predicts 25 means the text is twenty times *more* uniform than random
sampling permits. That rules out every encryption of a natural-language plaintext:

* simple substitution and any transposition preserve the plaintext's frequency skew (IC about 0.066);
* a short-key Vigenere flattens only part way (IC about 0.045);
* a long key or a one-time pad reaches IC 0.0385 **with the variance of random sampling** — chi-squared
  near 25, not near 1.

Only someone laying out ten of each letter and arranging them produces this. The arrangement *within* the
sixteen strings is then consistent with random dealing from that pool: 71 within-string repeated letters
observed against 65.6 expected when the same pool is shuffled into the same lengths.

## Reading

The inscriptions are decorative filler made to look like cryptograms. This sits with the other objections
already raised against the bars: the aircraft depicted on them is a model that did not fly until 1934-35,
after the claimed 1933 date; the banks rejected the deposit claim in the 1990s; and the attorney's file was
closed. There is no message to recover, so the item should be reclassified from "unsolved cipher" to
"constructed, not a cipher".

Reproduce: `python analyse.py` (corpus is in `corpus.py`; needs numpy/scipy). `python readings.py` gives the
same statistics for each defensible reading of the two doubtful strings.

## Independent corroboration, added 2026-09-15

Checking Schmeh's Top 50 list (entry 49) turned up the documentary case against the bars in fuller form
than we had it, and it agrees with the statistics from a completely different direction:

* the aircraft depicted is a **Boeing 247 class**, in service from 1934, after the claimed 1933 date
* **"General Wang Jialie"** was only promoted Lieutenant-General in 1936
* the year is given in the **Gregorian** calendar rather than the Republican (Minguo) reckoning a 1933
  Chinese document would use
* some characters are **simplified forms** not made official until 1955-56
* one bar references **1948** (doubtful: no source found, see the end of this note)

Nick Pelling's reading is that they are a post-war fake, probably early-to-mid 1950s, produced in the
context of a live legal dispute over a claimed $300 million bank deposit - that is, with a fraud motive
behind the objects.

Two independent lines now agree. The letter distribution says the inscriptions were constructed rather
than enciphered (21 of 26 letters exactly ten times; chi-squared 1.251 on 25 df; P = 9.3e-13). The
objects themselves cannot date from 1933. Neither argument depends on the other.

Also worth recording: Pelling and Bret Bowen independently found the same flat letter distribution we did,
so the statistical result is reproduced. What this repo adds is the calibration - the Monte Carlo null that
turns "looks flat" into a p-value, and the demonstration that 0 of 200,000 random strings are this uniform.

## Transcription checked against the photographs (2026-09-15)

The statistics above were computed on McCurley's transcription as published, and the first version of this
note waved the five deviations away by quoting his caveat. That was an assumption. It has now been checked.

McCurley's page carries fifteen photographs (images 5.1 to 13.2; the four already in this directory are
`bar9.1`, `bar10.1`, `bar11.1`, `bar12.1`). Seven carry Latin lettering: 5.1, 7.2, 9.1, 10.2, 11.1, 12.1 and
13.1. The other eight show only the cursive signatures and portraits. Every text block on the seven was cut out,
enlarged three to four times and contrast-stretched, and read against the sixteen strings. The bars are casts
with raised lettering about 12 px high in the 1152 px scans, so a letter is legible when the cast is clean and
not otherwise; most strings appear on three or more bars, which is what makes the check possible.

| string | letters | bars where read | result |
|---|---|---|---|
| SKCDKJCDJCYQSZKTZJPXPWIRN | 25 | 5, 10 (three times), 13 | matches on the first pass; **corrected 15 Dec 2026: position 13 is an O, not an S, on bar 13.1** (issue #2183, see the section below) |
| MQOLCSJTLGAJOKBSSBOMUPCE | 24 | 9, 10 (three times), 11, 13 | matches |
| RHZVIYQIYSXVNQXQWIOVWPJO | 24 | 9, 10 (twice), 13 | matches |
| FEWGDRHDDEEUMFFTEEMJXZR | 23 | 9 (twice), 10 (twice), 11, 13 (twice) | matches |
| XLYPISNANIRUSFTFWMIY | 20 | 5, 11, 13 | matches |
| HFXPCQYZVATXAWIZPVE | 19 | 5, 9, 11, 13 | matches |
| YQHUDTABGALLOWLS | 16 | 5, 7, 9, 13 (twice) | matches |
| **UGMNCBXCFLDBEY** | 14 | 5, 7, 12 | **13 letters on all three bars.** Bar 12 (the largest, clearest cast) and bar 5 read `UGMNCBXCFLDEY`; bar 7 could be read `UGMNCBXCFLDBY`. McCurley evidently kept both candidate letters |
| ABRYCTUGVZXUPB | 14 | 5, 7, 11, 13 | matches; the V is clear on bar 5, but the same position on bar 11 is cast as a Y-shaped glyph |
| JKGFIJPMCWSAEK | 14 | 5, 7, 10, 13 | matches |
| **KOWVRSRKWTMLDH** | 14 | 5, 7, 9, 13 | the K after RSR is not visible on bars 5, 7 or 13, which read more like `KOWVRSRWTMLDH` (13); the casts are too coarse there to be sure either way. Unresolved |
| HLMTAHGBGFNIV | 13 | 7, 9, 11 (twice), 13 | matches |
| MVERZRLQDBHQ | 12 | 7, 9, 11 | matches |
| VIOHIKNNGUAB | 12 | 5, 7, 9, 11 | matches |
| GKJFHYXODIE | 11 | 5 (twice), 7, 11 | matches |
| ZUQUPNZN | 8 | 5, 7, 9, 11, 13 (twice) | matches |

So fourteen of sixteen strings are confirmed letter for letter, one is a letter shorter than published, and one
has a single letter in doubt. The three "extra" letters over 260 are not, as the first draft of this note
assumed, five independent misreadings that would vanish on a better scan. Some of the deviations are on the
bars. I is 13 on every reading; the I-heavy strings (RHZVIYQIY..., XLYPISNANI...) are clear on bars 10 and 13.

Counts under each defensible reading (`python readings.py`):

| reading | letters | exactly ten | off by | chi-squared (25 df) | P |
|---|---|---|---|---|---|
| McCurley 1996 as published | 263 | 21 | E+1 I+3 O-1 S+1 T-1 | 1.251 | 9.3e-13 |
| H = UGMNCBXCFLDEY | 262 | 20 | B-1 E+1 I+3 O-1 S+1 T-1 | 1.374 | 2.8e-12 |
| H = UGMNCBXCFLDBY | 262 | 22 | I+3 O-1 S+1 T-1 | 1.176 | 4.4e-13 |
| H = ..DEY, K without second K | 261 | 19 | B-1 E+1 I+3 K-1 O-1 S+1 T-1 | 1.490 | 7.4e-12 |
| H = ..DBY, K without second K | 261 | 21 | I+3 K-1 O-1 S+1 T-1 | 1.291 | 1.4e-12 |

The conclusion does not move. Under every reading the chi-squared sits between 1.2 and 1.5 where random
sampling predicts 25, and the probability of a random 261 to 263 letter string being this flat stays near one
in a trillion. What changes is the wording: the bars carry *about* ten of each letter, with a few letters
genuinely one off and I genuinely three over, not *exactly* ten with a noisy transcription. That is still
something only a hand laying out letters produces; a person counting out ten of each and losing track by one
or two is exactly the pattern.

Working files: the fifteen downloaded images and the crops are in `work/` (ignored by git); the four bars
already tracked are enough to re-check H (bar 12) and the confirmed strings.

## Corrections and additions from issue #2183 (Luxia, 15 Dec 2026)

**String A, position 13 is O, not S (bar 13.1).** Luxia reported that the thirteenth letter of String A,
SKCDKJCDJCY**Q**SZ..., reads O on `images/13.1.jpg`. We enlarged line 2 of that photograph: the glyph after YQ is round,
like an O and not like an S, so the first-pass line "matches" for String A above was wrong at that one place. Only the
one bar was opened; the S may stand on the other bars that carry String A (5.1, 10.1, 10.2), which were not re-read.
Our recount from `corpus.py` with the reading changed (`python readings.py`; Luxia's table gives the same figures):

| reading | letters | exactly ten | off by | chi-squared (25 df) | P |
|---|---|---|---|---|---|
| McCurley 1996 as published | 263 | 21 | E+1 I+3 O-1 S+1 T-1 | 1.251 | 9.3e-13 |
| A[12] = O | 263 | 23 | E+1 I+3 T-1 | 1.053 | 1.2e-13 |
| A[12] = O, H = UGMNCBXCFLDEY | 262 | 22 | B-1 E+1 I+3 T-1 | 1.176 | 4.4e-13 |
| A[12] = O, H = UGMNCBXCFLDBY | 262 | 24 | I+3 T-1 | 0.977 | 4.8e-14 |

The two readings of H stay both listed: `..DEY` is on bars 5.1 and 12.1, `..DBY` on bar 7.2 (Luxia confirms this), and
the 24 of 26 figure holds only with the second. The conclusion does not move (chi-squared about 1 where random sampling
predicts 25, the same constructed-filler result); what changes is that the letters off ten shrink to I and T.

**Three more IACR photographs**, in addition to the fifteen listed above, all under
`https://www.iacr.org/misc/china/images/`: `5.2.jpg`, `6.1.jpg`, `8.1.jpg` (each also as `.half.jpg`). Luxia
reports all six return HTTP 200; we have not downloaded them. Luxia states that `10.2.jpg` and `5.2.jpg` carry the same inscription.

**Provenance pointers from the same issue, not checked by us** (listed so a reader can follow them, not as findings):
Luxia reports that the Chinese site `xys.org` archived, in May 2005, a 9 May 2005 article by a PRC claimant group that
quotes the `10.2.jpg` inscription and links to the IACR page (`http://www.xys.org/xys/ebooks/others/science/dajia6/jindi59.txt`),
and a 10-11 May 2005 discussion that already noted the Gregorian-style year and simplified characters
(`.../jindi60.txt`), and a Beijing court judgment of 20 Dec 2005, (2005) Xicheng Minchu no. 2181
(`.../jindi71.txt`). On the US side the IACR page's 1996 contact, Bin-Jiang Tao, litigated against Citibank, N.A.: *Bin-Jiang Tao v.
Citibank, N.A.*, 445 F. App'x 951 (9th Cir. 2011), cert. denied, 565 U.S. 1200 (2012), 9th Cir. No. 09-56992
(docket: `https://dockets.justia.com/docket/circuit-courts/ca9/09-56992`). The citation and the claim that the PRC
article predates Pelling's by ten years have not been checked here.

**Withdrawn by the contributor, not recorded:** the dating "no earlier than 1976" from a Citicorp logo on `6.2.jpg`, the
reading of a four-character header on `12.1.jpg`, and the remark about Enigma-K. The post-1956 terminus above (simplified
characters on `10.2.jpg`) stays as the bound.

**Source check on the list above.** Luxia could not find a source for the bullet "one bar references 1948" in
Schmeh (2017), Pelling (2015) or the IACR page text. It is **not confirmed by any bar we have read** and we cannot say where the bullet came from; treat
it as doubtful until someone finds it on a photograph or in a source.

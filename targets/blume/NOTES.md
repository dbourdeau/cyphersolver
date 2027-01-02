# "BLUME SALAMANCA" telegrams, Zurich → London, 8 January 1937 — attempted, not solved (third session, 15–16 Sept 2026)

Two telegrams were sent from Zurich via London (one annotated *via Angleterre Eastern*) to Spain on 8 January
1937. Both begin *BLUME SALAMANCA*, most likely a telegraphic address (Blume, Salamanca) followed by five-letter
groups. The historian Regula Bochsler found them in the Swiss Federal Police files on Werner Oswald, founder of
the Emser Werke (*Nylon und Napalm*, 2022), and Klaus Schmeh posted them on Facebook. Oswald told the police
they concerned "wool business" in Spain; Bochsler doubts that, given his ties to Franco's side. Salamanca was
Franco's headquarters in January 1937.

**Status: attempted, open (relabelled 7 Dec 2026 from "in progress": not being worked) (11 Oct 2026).** The second telegram (160 letters) is now in hand and transcribed (below). The
archive file has been read in full (no key), and a key-phrase dictionary attack on both telegrams found nothing
(Fourth session, below). The rest of this section is the state after the September sessions.

**Before 30 Sept: not solved, and set aside.** No plaintext has been recovered. The cipher is a transposition of what
looks like telegraphic Spanish. Every transposition family that a single 615-letter message can be tested for
with methods proven on planted controls has been excluded. What remains is the family the evidence points to
anyway, a double columnar transposition with two keys of eleven letters or more, and a single message of this
length is below what any method known to us can break without a crib or a second message in the same key.

## Transcription

The first telegram's photograph was retrieved from Schmeh's Facebook post at 1,134 × 1,012 px (`telegram1.jpg`);
the second telegram is not in the post's public preview (it was found on 30 Sept 2026, below). `tg.py` holds
**123 groups, 615 letters** (`ct1.txt`). The transcription checks against the form: 123 groups + BLUME +
SALAMANCA = **125 words**, the figure written in the *Wörter* box, with the pencilled (50) and (100) at the
right groups. Group 113 (`RBEEP`, word 115) has a red stroke through it but is counted. (Earlier versions of these
notes said group 121: the form's own count, with (50) at ACCEL and (100) at TNCEN, puts RBEEP at 113.)

**Corrected 30 Sept 2026 (GitHub issue 14, Richard Bean).** Three letters were misread as I where the typewriter
has L (its L carries a serif only at the foot, its I at both ends): groups 38, 48 and 122 are **SOLRS**, **ACCEL**
and **FTULX**, not SOIRS, ACCEI and FTUIX. All three are clear on the photograph, and a re-reading of all 123 groups
at twice the size found no other difference. With the correction, the SHA-256 of the 615 letters (upper case, no
spaces) is `e266615d92019276513c1b7656f10c4f1a3d1e8eb739d28fd481ae337a434c55`, the value Bean gives, so his
transcription and ours now agree letter for letter. His issue also gives the SHA-256 of a 160-letter text,
`8fd5cfb82fc3c39fe0ee007b19ada7e74b4ae7747cd9b794d36dce101e17a644`, which matches no 160-letter stretch of this
telegram, with or without BLUME SALAMANCA; it is the second telegram (next paragraph).

**The second telegram (30 Sept 2026).** Bean then pointed to the full image of Schmeh's post, which the public
preview crops, at a Facebook image-server address that needs no login (saved as `telegram2.jpg`, 2,048 × 1,376 px;
the address expires on 5 Oct 2026). He adds that the top comment on the post, by William Higinbotham, carries a
transcription matching his hash (not seen here: the comments need a login). Form: stamp "I A* 14.00z – 1486 –
8 JAN 37", office 910 Zurich, *via angleterre Eastern* in pencil, fee 14 fr, "Cde" stamp, handed in 17 34, passed
to London Mcl. at 17 40; sender "Dr ing. W. E. Oswald, Bureau Bahnhofstr 12, Zürich". So it went the same afternoon
(no. 1, serial 1381, fee 49.90, went at 11 31 / 11 42). BLUME SALAMANCA and **32 groups, 160 letters** (`tg.py`
T2, `ct2.txt`), read from the image; the SHA-256 of the 160 letters is Bean's value exactly, so the transcription
agrees with his letter for letter. Index of coincidence 0.071 (no. 1: 0.0695), top letters a 23, e 19, r 15, n 14,
o 11, i 11, no q, k, w or x: another transposition of Spanish-like text.

```
NOCUO APMOE PMFZC EEOVO ONRTI  PEFIC ACFCL GRNLN DNSDA RTGUL  ANAIA EAROA ITISI TNUNS LRSNA
AAOUD EASRG SJTRS PIRED BUSNR  ROEMI FRNVE AUMIA GREEE AAATI  LFARA EAETT NOAIS EERNA FHEEN  SATOB REFUD
```

The statistics and searches below were run on the uncorrected text. The errors are substitutions, so no letter moved
and every transposition test stands. Re-run on the corrected text, the lag scan's maximum is z = 3.4 (was 3.3), at
the same lags (129 and 50); the index of coincidence is 0.0695 (was 0.0699); i falls from 46 to 43 and l rises from
17 to 20. The other letter counts quoted below and the 45 doubled letters are unchanged; the chi-squared, bigram and
log-likelihood figures move by amounts too small to matter (three letters in 615).

## What the letters say

**It is a transposition.** The index of coincidence is **0.0699**, the value of a natural language (random
letters give 0.038; codes and polyalphabetic ciphers much less). The ciphertext has no bigram structure of its
own: the bigram-repeat statistic is 1,956 against 1,832 ± 63 for the same letters shuffled and 3,522 for
Spanish prose of the same length, so it is not a substitution; the letters are the plaintext's letters,
reordered. Forty-five doubled letters in 614 adjacent pairs is exactly the shuffled expectation.

**The language is most likely Spanish, but telegraphic Spanish, not prose.** This session re-checked the
claim of the earlier notes and found it weaker than stated. Against seven corpora the letter counts fit no
literary language well:

| corpus | chi-squared of the 615 letters | chi-squared of real 615-letter windows of that corpus |
|---|---|---|
| Spanish (sp53 corpus) | 129 | 52 |
| Latin | 131 | 40 |
| French | 136 | 41 |
| Italian | 161 | 32 |
| Spanish (Gutenberg novels) | 178 | 25 |
| English | 212 | 32 |
| German | 403 | 57 |

Spanish still has the best log-likelihood per letter (−2.89 against −2.91 Latin, −2.92 French), and only the
Iberian and Italian profiles allow **o at 11.2 %**, which rules out French, German and English. But the text has
only **2 q** where Spanish prose expects 12, half the expected **l, u and a**, and too many **p (35), t, i, n,
c, m, x (6) and k (2)**. That is the profile of a commercial telegram: articles and *que* dropped, figures
spelled out (*mil, ciento, cinco, treinta, pesetas*), and trade words such as *punto, precio, kilos, textil,
exportación*. It matters for the search: a quadgram model trained on novels will score the true plaintext
nearer −4.5 per quadgram than the −3.9 of prose. Anything below about −4.8 is still unmistakable against the
−5.6 to −6.3 that wrong keys produce, so nothing below has been missed on that account.

## Excluded

Each search was first shown to recover planted Spanish of the same length.

### Single transpositions (all excluded)

| family | search | planted control | real telegram |
|---|---|---|---|
| rail fence, 2–60 rails, all offsets | exhaustive (`families.py`) | found exactly | best −6.34 per quadgram (Spanish −4.1, shuffled −6.3) |
| skip / decimation, every step and start | exhaustive | found exactly | at shuffle level |
| route transpositions, grids 2–60 wide: columns up/down/snake, rows reversed/snake, diagonals, spirals | exhaustive, both directions | found exactly | at shuffle level |
| single columnar, widths 4–20 | annealing (`trans.py`) | recovers widths 9, 14, 19 | best −6.03 |
| single columnar, widths 21–61 | annealing (`dt/st.exe`, 20 restarts × 2 M steps) | **fails** a planted width 41 (15 rows): a wrong key scores −4.18 against the true key's −3.90, so this run proves nothing on its own | best −5.27 at width 61, rising smoothly with width, i.e. spurious |
| **lag scan** (see below) | exhaustive over lags 1–599 | z = 11–22 at the expected lag | **max z 3.3**, no lag stands out |

107,594 fixed-pattern readings were scored in the first session.

### The lag scan, which settles three families at once

In any single columnar transposition, letters that were adjacent in the plaintext sit a fixed distance apart
in the ciphertext (the column length in one direction, the width in the other). The same is true of the
**reversed-direction double transposition** (plaintext written into the columns and read off by rows, twice):
neighbours land exactly **w1 × w2** positions apart, apart from the pairs that straddle a column end. So a
single scan scoring the Spanish bigram probability of every pair of letters at each lag from 1 to 599, in
both orders, tests every one of these keyed systems for every width, with no key search at all (`lagscan.py`).

Planted controls (reversed-direction double transposition, 19 × 8, 23 × 9, 17 × 29) light up at exactly
lag w1 × w2 with **z = 22.0, 21.0 and 11.1**. The real telegram never exceeds **z = 3.3** at any lag, which is
what the maximum of 1,198 noise values looks like. This excludes reversed-direction single columnar at any
width and reversed-direction double columnar for every width pair with w1 × w2 below about 560. (**Corrected
11 Oct 2026:** it does *not* exclude forward single columnar, rows written and columns read, at wide widths;
see the correction below.) (The
two-key reversed-direction annealing run that was in progress when the session opened was stopped as
redundant once this was seen.) The two mixed conventions (rows then columns, columns then rows) do not put
neighbours at one fixed lag; they are covered by the exhaustive searches below.

The scan says something about the forward direction too, though less than one would like. Forward double
columnar transposition scatters plaintext neighbours over many lags, yet in **40 of 40 plants of Spanish
prose** at random widths 15–30 × 15–30 the strongest lag still reached **z = 5.5 to 9.1** (median 6.9),
because every column pair of the second rectangle collects its share of neighbours at one lag. On a
telegraphese proxy (the same prose with articles, *que*, *y*, *de* and the like removed and spelled numbers
and trade words sprinkled in, lag-1 bigram score −2.28 against −2.23 for prose) the median was 7.2, but one
plant in 40 fell to 1.4. The telegram's 3.3 therefore sits at about the 3rd to 5th percentile of what a
forward double transposition of Spanish at those widths produces: mild evidence, not proof, that either the
plaintext is further from Spanish prose than our proxy or the system is not a plain double columnar
transposition at all.

**Correction (11 Oct 2026): the previous paragraph is an artefact.** `lagscan.py` takes its baseline (mean and
spread of the lag-1 score) from shuffles of *the telegram's* letters and applies it to every plant. A plant made
from different prose has a different letter mix, so its z measures that mix, not transposition structure: a
**random permutation** of Spanish prose scores median 6.5 (5.0–8.6) on the same scale, as high as the double
transpositions. With each text's baseline taken from its own shuffles (`lagdist2.py`), the peaks are:

| system (Spanish prose plants) | max z, min–median–max |
|---|---|
| random permutation | 3.0 – 4.4 – 5.2 |
| forward double, 13–25 × 13–25 | 2.9 – 4.1 – 5.1 |
| columns-then-rows, 13–25 | 3.2 – 4.3 – 6.3 |
| rows-then-columns, 13–25 | 3.2 – 3.9 – 4.8 |
| forward single columnar, 13–25 | 3.5 – 4.9 – 7.5 |
| forward single columnar, 26–61 | 3.3 – 4.0 – 4.4 |
| reversed single columnar, 13–61 | **22.0** – 23.5 – 26.3 |
| reversed double, 13–25 × 13–25 | **8.9** – 15.0 – 18.5 |
| **telegram** | **3.9** |

So the scan does exclude the reversed-direction systems, as stated, but it says nothing for or against forward
double columnar or the mixed conventions: their peaks are indistinguishable from a shuffle. It also cannot see
forward single columnar at wide widths. That family had rested on the scan above width 20 (the annealer failed its
width-41 plant), so it was open until the direct search of 11 Oct (Fourth session).

### Double columnar, forward direction (rows written, columns read, twice), the German *Doppelwürfel*

This is the family to expect from a firm in Franco's German-linked orbit in 1937, and it is the one that
cannot be reduced to a lag test: neighbours are scattered over w2 × (w1 − 1) different distances.

**Full-key annealing** (`dt/dt.exe`, Spanish quadgrams, multithreaded). Planted power: same key to width 17,
two keys to about 11 × 14; beyond that it fails on plants. On the real telegram: same key widths 2–30 in both
directions, two keys 2–16 × 2–16 forward. Best −5.65 per quadgram (reversed, width 29), with the best score
rising smoothly with width, the signature of a spurious fit. Nothing.

**Divide and conquer after Lasry, Kopal and Wacker (2014).** Undo a candidate second key; if it is right,
the intermediate text is the column readout of the plaintext rectangle, and its columns pair off row by row
into good Spanish bigrams. That pairing score (IDP) depends only on the second key and the first width, so the
second key can be searched alone and the first key then solved as a single columnar transposition.
`dt/Idp2.cs` implements it with an exact sliding-window score (0.16 ms per evaluation at 19 × 23), an
optional one-to-one column assignment instead of best-partner, and three search modes.

*Local search fails, and the reason is measured.* On a planted 19 × 23 message the true second key scores
−2.19 and a random key −2.46. One random swap away from the true key already averages −2.36; five swaps,
−2.44; there is no gradient beyond three or four swaps out of 23! keys. Annealing and full-neighbourhood hill
climbing (6–10 restarts of 300 k–1 M evaluations) stall at −2.30 (best-partner) or −2.40 (assignment).
Clipping the bigram log-probabilities at −4 or −3 and a complete first rectangle (15 × 23, where the score is
exact) change nothing. On 615 letters with keys near 20, the IDP landscape is a needle, so the published
method's success on the 599-letter challenge must rest on far more compute than a workstation evening,
or on details we could not retrieve (the paper and thesis are behind 403s from here).

*Exhaustive enumeration of the second key works.* For w2 ≤ 10 every permutation can be scored (10! = 3.6 M
at up to 0.3 ms each) and the twelve best carried into the first-key stage. Planted proofs:

| plant | second key rank among all w2! | plaintext read |
|---|---|---|
| 19 × 8 | **1 of 40,320** | yes, −3.88 per quadgram (*…cosas en verdad harto buenas donde se da cuenta quienes eran maese pedro y su mono…*) |
| 23 × 9 | **1 of 362,880** | partly, −4.51 (first-key annealing at width 23 not fully converged; the signal is unmistakable) |
| 30 × 10 | **1 of 3,628,800** | yes, −4.40 (*…pagadle luego…*) |
| 35 × 9 | **1** | yes, −4.24 (*…compañero eterno mío en todos mis caminos y carreras, luego volvía dici…*) |
| 41 × 8 | **1** | yes, −4.41 (*…lugar y muere en… los muros de la fam…*) |
| 45 × 9 | 13th | first-key stage fails at 12 rows |
| 50 × 8, 61 × 9 | 1 | first-key stage fails at 12 and 10 rows |

So the proven region is **w2 ≤ 10 with w1 ≤ 41** (columns of at least 15 letters).

*Real telegram, forward direction, w2 = 2–10 × w1 = 2–41 (360 width pairs, every second key, 5.2 h on ten
threads):* **nothing.** Best pairing score −2.21 (at 40 × 10 and 39 × 10, the geometries with the most
alignment freedom and so the highest noise ceiling; the twelve best keys of every pair went on to the
first-key stage); best first-key reading −5.51 per quadgram, at width 41, where wrong keys always score
highest. Every reading is at the level wrong keys produce on plants (`dt/exhaust_fwd_w2_2-10_w1_2-41.txt`).

*Real telegram, columns-then-rows mixed convention (first key written into columns and read by rows, second
written in rows and read by columns; `IDP_INV=2`, plant 19 × 8 read at −3.87), w2 = 2–10 × w1 = 2–61:*
nothing. 540 width pairs, every second key enumerated; best stride score −2.69 (planted true keys score about
−2.20) and best first-key reading −5.85 per quadgram, both at noise level (`dt/exhaust_mixed_w2_2-10_w1_2-61.txt`).

*Real telegram, rows-then-columns mixed convention (`IDP_INV=3`, plant 19 × 8 read at −3.88), w2 = 2–10 ×
w1 = 2–41:* **nothing.** 360 width pairs; best pairing score −2.24, best first-key reading −5.49 per quadgram at width 41,
noise level (`dt/exhaust_mixed3_w2_2-10_w1_2-41.txt`, 4.9 h on five threads).

## Fourth session (11 Oct 2026): the archive file and a key-phrase dictionary

**Prior work.** Javier Fuentes's public repository `jfuentesibanez/sentinel-blume-salamanca` (last pushed
3 Oct 2026) reports no plaintext or key after eighteen phases of synthetic IDP experiments. It supplies the
archival source: Swiss Federal Archives **E4320B#1974/47#277** (*Spanische Revolution (Passvisas etc.)*),
subdossier 0000066, digitised and public (IIIF manifest
`recherche.bar.admin.ch/recherche/files/manifests/0000/0357/8609/3578609.json`). Bochsler's note 44 records a
failed 2020 decipherment attempt by Peter Heinzmann, Carlo Matteotti, Patrick Liniger and Kandiah Viveksanth;
their report was not found online.

**The dossier (all 42 images read).** Cover "Hunziker Hans, Osswald Viktor u. Werner (Super-Beton-Rohr f.
Fliegerbomben f. Spanien)"; the PTT covering letter of 15 Jan 1937 sending "2 Abschriften von chiffrierten
Telegrammen von Zürich nach Salamanca"; the two telegrams (canvases 9 and 13 of Unterlagen 0000072; the red
note on no. 1 names Viktor Oswald, b. 15.11.1909, Burgos); Werner Oswald's interrogation of 28 Apr 1937;
Hans Hunziker's of 12 May 1937; Hunziker's letter to Oswald in Burgos (20 Apr 1937) and his bomb-casing
brochure and photographs. Werner says the telegrams were sent and signed by his brother **Viktor M. Oswald**,
then passing through Zurich, about reopening an office in Nationalist Spain and a **wool** deal to unfreeze
Swiss export credits, kept from **Hisma** (Seville) until it had been put to the authorities in **Burgos**; he
says he does not know the content and does not hold the key ("da ich selbst mit meinem Bruder nicht chiffriert
verkehre"). The Hunziker bomb business dates from April–May 1937, after the telegrams. **No key, no
decipherment and no third ciphertext are in the dossier.**

**Context key phrases.** 95 names and words from the file and the period (BLUME, SALAMANCA, OSWALD,
VIKTOROSWALD, PATVAG, HOVAG, HUNZIKER, BURGOS, HISMA, SANSEBASTIAN, ARRIBAESPANA, BAHNHOFSTRASSE …) as every
ordered (K1, K2) pair in all four conventions, on both telegrams: best −6.30 per quadgram, noise.

**Dictionary attack on the second key** (`dt/Dict.cs`, `dict2.exe dictk2`). A phrase fixes K2 and w2; undo it,
score the intermediate by IDP (by the lag-w1 bigram score for the columns-then-rows convention) for every
w1 from 8 to 40, and express that as a z-score against 300 random keys of the same geometry; T2's z is added at
half weight. Unlike local search, this needs no gradient, so it reaches the long keys. Plants (`mkplant.py`):

| plant | K2 | z (T1) | next best of 30,000 phrases |
|---|---|---|---|
| forward, 13 × 21 | UNAGRANDEYLIBREPATRIA | **21.2** | 5.2 |
| rows-then-columns, 14 × 17 | CIELOAZULDEMADRID | **14.3** | 5.1 |
| columns-then-rows, 25 × 12 | PUERTADELSOL | **11.0** | 4.6 |

With K2 known, K1 annealing read the first plant at −3.99 per quadgram. Real telegrams:

* 2,650,989 words and 1–3-word phrases from the Spanish, German, French, Italian, English, Latin and Portuguese
  corpora (`keys_big.txt`, rebuilt by `dt/mkkeys.py`), three conventions: best z = 7.4
  (`dictk2_big_real.txt`, `dictk2_big_conv2_real.txt`).
* 3,980,982 Spanish and German 3–5-word phrases of 12–26 letters (`keys_phr45.txt`), three conventions:
  best z = 7.9 (`dictk2_phr45_real.txt`).
* K1 annealed under the nine best candidates: −5.67 to −6.39 per quadgram, all noise.

So the second key is not a dictionary word or a common phrase from these corpora, in any of the three
conventions the lag scan leaves open.

**Forward single columnar at wide widths, which the lag scan never covered** (see the correction under "The lag
scan"). `colpath.py` treats a complete rectangle as a path through its columns: at width 41 (615 = 15 × 41) a
plant reads at −4.44 with long correct runs, the telegram at −5.76. `dict3.exe single` anneals the key on the
bigram score of the whole decryption, then ranks by quadgrams, at every width 21–80 (16 restarts × 1.5 M steps).
Plants: width 25 read in full (−3.92), 33 at −4.57, 38 at −4.18, 41 at −4.58, 45 at −4.56 (partial readings);
57 and 72 fail (−4.99, −5.16). Telegram (`single_21-80_real.txt`): best −5.62 for widths 21–45, rising
smoothly to −5.25 at width 78 (spurious). **Excluded for widths 21–45**; 46 and above are not reachable with
this search, but a key phrase of 46 letters or more is improbable.

**Forward double columnar, w2 = 11, exhaustive** (`dict2.exe exhaust ../ct1.txt 2 41 11 11 12 21 1`, 7.6 h on
21 threads). Planted 30 × 11 control (`exhaustplant_30x11.txt`): true second key **rank 1 of 39,916,800**, read at
−4.34 per quadgram (*…llamada por otro rodrigo…*). Real telegram (`exhaust_fwd_w2_11_w1_2-41.txt`): best
pairing score −2.23, best first-key reading −5.51 per quadgram at width 41, noise. **Nothing.**

## What is left, and why it stops here

| region | status |
|---|---|
| forward double columnar, w2 ≤ 10, w1 ≤ 41 | excluded by exhaustive second-key search |
| forward double columnar, w2 = 11, w1 ≤ 41 | excluded by exhaustive second-key search (11 Oct 2026) |
| second key a word or common 1–5-word phrase, w1 8–40, all three open conventions | excluded by the dictionary attack (11 Oct 2026) |
| forward double columnar, both keys ≥ 12, second key not a dictionary phrase | **open**; no method proven on plants at 615 letters (w2 = 12 by enumeration would take ~90 h here) |
| forward, w1 ≥ 42 | open; the first-key stage fails on plants with fewer than 15 rows |
| all reversed-direction systems | excluded by the lag scan (still valid after the 11 Oct correction) |
| forward single columnar | excluded to width 45 (annealing to 20, direct search 21–45, 11 Oct); 46+ unproven |

The table says what is excluded, not what the system is. Double columnar with two long keys is open, not
likely: no evidence points to it rather than to other transpositions that have not been tested. (An earlier
version of this paragraph claimed that German-trained users of the *Doppelwürfel* took two key phrases of 15 to
25 letters and that the firm would have been handed such a system. That had no source and was removed on 21 Oct
2026 after Richard Bean's issue #37.) Bean also points out that the two telegrams share more repeated strings than
double transposition would leave: a quick count gives 9 distinct shared 4-grams against 2.0 expected from shuffles
(at most 10 in 200 shuffles), 2 shared 5-grams against 0.12, and one 6-gram, APMOEP. That is a modest excess and
an open lead (below), not yet a diagnosis. If the system is a double columnar with two long keys, a single
615-letter message is at or beyond the frontier of published ciphertext-only attacks (Lasry's challenge solution needed 599 letters,
keys of 20 and 25, and hours of computation with a method whose landscape we found to be a needle at this
length). It is not a matter of another evening's compute.

What would break it:

0. **The repeats between the two telegrams** (Bean, issue #37): locate the shared 4- to 6-grams in both texts,
   compare their positions and spacings, and test which transposition families keep plaintext strings intact
   across two messages in the same keys. Not done yet.

1. **The second telegram**, sent the same day by the same firm, probably in the same keys. **In hand since
   30 Sept 2026** (see Transcription): Schmeh's post ("Can anyone decipher these two telegrams…") shows both,
   but only the first is in its public preview, and Richard Bean (issue 14) pointed to the full image. It has
   160 letters against 615, so the two are not the equal-length depth that the classical joint anagramming of a
   double transposition needs. Under the same keys, though, any candidate key pair must make both read at once.
2. **A crib.** The letter counts promise *pesetas*, *kilos*, *punto*, spelled numbers, and the firm's own
   names (*HOVAG*, the Holzverzuckerungs-AG at Ems, fits the letters; *Oswald* does not: there is no w).
   With a known 8–10-letter word and known widths the two keys can be pinned by hand.
3. **The key phrases themselves.** The Federal Police file does not record them (dossier read in full,
   11 Oct 2026), and they are not words or common phrases (dictionary attack, same day). Viktor Oswald's own
   papers, or the recipient's in Salamanca, are the only places left where the key could survive.

## Files

* `ct1.txt`, `tg.py` — the transcription (three letters corrected 30 Sept 2026, issue 14). `telegram1.jpg` — the photograph.
* `ct2.txt`, `tg.py` (T2, CT2) — the second telegram, 160 letters (30 Sept 2026). `telegram2.jpg` — its photograph.
* `families.py`, `trans.py`, `double.py` — first-session Python searches.
* `dt/Dt.cs`, `dt/Dt2.cs`, `dt/St.cs` — C# annealers: double (forward), double (reversed), single columnar.
* `dt/Idp2.cs` — divide-and-conquer solver: `sa` / `hc` local search, `exhaust` enumeration, `IDP_INV=0|1|2`
  for the three conventions, `bench`, `plant`, `exhaustplant`. Build with .NET Framework
  `csc.exe -o+ -out:idp6.exe Idp2.cs`; needs `../q4_es.bin` (from `export_q4.py`).
* `dt/Dict.cs` (`dict2.exe`) — key-phrase attack: `dictk2 LIST CT1 CT2 W1MIN W1MAX THREADS ZMIN CONVS`, `dictpair`
  (all keyword pairs, full decrypt), `k1 CT KEY2 W1 CONV` (anneal K1 under a phrase K2); otherwise the `Idp2` modes.
  `dt/mkplant.py` makes plants in conventions 0, 2, 3; `dt/mkkeys.py` rebuilds the phrase lists (not committed, ~90 MB);
  `dt/keys_small.txt` the context words; `dt/dictk2_*_real.txt` the results.
* `dt/probe.py`, `dt/probe2.py` — the landscape probe (score against number of swaps from the true key).
* `dt/run_*.txt`, `dt/idp*_plant*.txt`, `dt/plant_*.txt`, `dt/exhaust_*.txt` — run logs.

Reproduce the controls: `dt/idp6.exe exhaustplant dt/plain_es.txt 5000 615 19 8 12 1 11` (from `dt/`), and
the lag scan with the Python block recorded in the session (statistics against `corpus/es_2000.txt`).

## Fifth session (1–2 Jan 2027): GPU double-columnar extensions, boundary/concatenation tests, alternative families, and statistical audit

*Contributed by Álvaro Lozano Murciego (`elloza`), using five local NVIDIA GPUs (2× RTX 4090, 3× RTX 3090) with CUDA kernels (`exhaust2`, `exhaust2b`, `exhaust2_mix`, `dt_k1`), CPU solvers, and multi-model review (Gemini Neon, Claude Opus 5.5, local Qwen via OpenCode, Crux-Alpha). Still **not solved**; brute-force search is stopped here in favour of archival leads.*

### 1. Calibration and extra-group blindness (why length matters)

Both telegrams end in a group beginning `REF`: T1 `...FTULX REFLX`, T2 `...SATOB REFUD` (three aligned letters agreeing by chance roughly once in 1,000–3,000). On `telegram1.jpg`, group 113 (`RBEEP`, positions `560..564`) also carries a red ink stroke from the marginal `Aufgeber:` annotation. If an external group sits outside the transposition, column lengths of the second rectangle shift and an IDP search at `n = 615` loses power completely.

Before claiming exclusions, power was calibrated directly against 40 Spanish prose plants per cell across 9 representative first-key widths (`w1 = 15..41`) at `w2 = 12` and `w2 = 13` (power = fraction of planted true keys beating the real telegram's best IDP score across all `w2!` permutations):

| `w1` | `n=615` `w2=12` real / plant med (power) | `n=615` `w2=13` real / plant med (power) | `n=610` `w2=12` real / plant med (power) | `n=610` `w2=13` real / plant med (power) | `n=615` extra-group `w2=12` / `w2=13` power |
|---:|---|---|---|---|---|
| 15 | 2.9 / 235.4 (**1.000**) | 5.1 / 259.2 (**1.000**) | 8.2 / 216.3 (**1.000**) | 9.7 / 235.0 (**1.000**) | **0.000** / **0.000** |
| 20 | 44.4 / 203.5 (**1.000**) | 50.0 / 213.7 (**1.000**) | 47.4 / 178.8 (**1.000**) | 53.0 / 216.6 (**1.000**) | **0.000** / **0.000** |
| 25 | 83.8 / 192.4 (**0.950**) | 88.2 / 172.7 (**0.975**) | 86.8 / 199.3 (**1.000**) | 89.8 / 200.8 (**1.000**) | **0.000** / **0.000** |
| 28 | 110.1 / 242.0 (**0.975**) | 113.0 / 240.8 (**1.000**) | 108.2 / 202.2 (**1.000**) | 119.6 / 161.7 (**0.875**) | **0.000** / **0.000** |
| 31 | 129.0 / 223.5 (**1.000**) | 130.0 / 220.3 (**0.975**) | 127.2 / 196.0 (**0.950**) | 132.8 / 216.9 (**0.975**) | **0.000** / **0.000** |
| 34 | 141.4 / 226.1 (**0.975**) | 153.4 / 228.9 (**0.975**) | 147.6 / 228.5 (**0.975**) | 156.5 / 226.6 (**0.900**) | **0.000** / **0.000** |
| 37 | 163.7 / 178.7 (**0.675**) | 171.5 / 208.9 (**0.775**) | 167.0 / 216.2 (**0.850**) | 170.5 / 190.0 (**0.700**) | **0.000** / **0.000** |
| 39 | 178.7 / 199.9 (**0.800**) | 183.9 / 204.5 (**0.750**) | 180.0 / 197.1 (**0.625**) | 181.8 / 197.5 (**0.700**) | **0.000** / **0.000** |
| 41 | 190.9 / 257.9 (**0.950**) | 191.3 / 252.3 (**1.000**) | 187.1 / 211.4 (**0.825**) | 193.6 / 213.4 (**0.750**) | **0.000** / **0.000** |

Two consequences follow directly from the calibration:
1. **Extra-group plants (610-letter plant + 5 random letters, scored at 615) had `0.000` power in all 18 sampled cells (0/40 everywhere).** Earlier `n = 615` runs would have been completely blind if a trailing or interior five-letter group was outside the transposition.
2. **At `w1 = 37–41`, wrong keys approach the true-key IDP band** (power drops to `0.625–0.850`, and in `n = 615` at the complete `15 × 41` rectangle a wrong key scored 267.4 against a plant's 271.3). Accordingly, exclusions at large `w1` are probabilistic with the per-cell power above, not absolute.

### 2. Exhaustive GPU second-key searches (over 19,200 width/length/convention cells, 0 hits)

All CUDA kernels match `dt/Idp2.cs` conventions: `MODE 0` = forward double columnar (`F.F`), `MODE 2` = columns-then-rows (`G.F`), `MODE 3` = rows-then-columns (`F.G`). Every variant passed planted controls (`rank 0 FOUND`) before sweeping:

- **Controls (`w1 = 20, w2 = 11` unless noted):**
  - `n = 610` `MODE 0` (`20 × 12`): `TOP 0 = 168.12`, next `87.86`, `rank 0 FOUND`.
  - `n = 605` `MODE 0`: `223.55` (gap `62.44`); `n = 610` `MODE 2`: `252.45` (gap `3.59`, a near-duplicate key, so `MODE 2` detection relies on absolute score); `n = 610` `MODE 3`: `226.77` (gap `4.92`) — all `rank 0 FOUND`.
  - `RBEEP` control: 610-letter plant + 5-letter insert at position 560 fails at `n = 615` (`TOP 0 = 46.85`, truth `rank −1`) and recovers at `n = 610` with pos `560..564` deleted (`TOP 0 = 207.00`, gap `90.25`, `rank 0 FOUND`).
  - Concatenation control: 775-letter plant truncated to its 615-letter prefix fails (`TOP 0 = 37.75`, truth `rank 941,218`), and recovers on the full 775 letters in `MODE 0` (`272.98`, gap `107.71`), `MODE 2` (`340.40`, gap `179.45`), and `MODE 3` (`346.76`, gap `52.01`), all `rank 0 FOUND`.

| Sweep | Ciphertext variant(s) | Convention / language | Coverage | Cells | Result |
|---|---|---|---|---:|---|
| Forward `n = 615` | `ct1.txt` (615) | `MODE 0`, Spanish | `w2 = 12–13 × w1 = 2–41` | 80 | No plant-like IDP score (`TOP 0` 190.9 / 191.3 at `w1 = 41`, smooth growth with `w1`). |
| Forward `n = 610` (no `REFLX`) | `t1m5` (610) | `MODE 0`, Spanish | `w2 = 2–13 × w1 = 2–41` | 480 | No hit; max gap for `w2 ≥ 5` is 19.81 (`5 × 5`, `TOP 0 = −167.11`). |
| Mixed `MODE 2` (`G.F`) | 615, 610 (`−REFLX`), 605 (`−FTULX REFLX`) | `MODE 2`, Spanish | `w2 = 2–13 × w1 = 2–61` | 2,160 | All `TOP 0 ≤ −126.6` (vs plant `+252.45`); flagged small-`w2` keys rank 18–555 on `T2`. |
| Trimmed `MODE 0` (`F.F`) | 605 (`−FTULX REFLX`), 600 (groups 1, 3, 5 deleted) | `MODE 0`, Spanish | `w2 = 2–12 × w1 = 2–41` | 880 | Max gap 23.21 (`cat600 11 × 8`); `dt_k1` triage `perq ≤ −5.68`. |
| Mixed `MODE 3` (`F.G`) | 610 (`w2 = 2–12`), 615 (`w2 = 11–12`) | `MODE 3`, Spanish | `w1 = 2–41` | 520 | Max gap 18.71 (`11 × 8`), max `TOP 0 = 182.77` (`41 × 12`). |
| Romance languages | 615 and 610 | `MODE 0`, Italian, French, Portuguese, Latin (`lang/lexicons/`) | `w2 = 2–11 × w1 = 2–41` | 3,200 | Max gap 33.94 (`4 × 8`, Latin); `dt_k1` triage `perq ≤ −6.41`. |
| Group 113 (`RBEEP`) deleted | `t1_norbeep` (610), `t1_norbeep_m5` (605) | `MODE 0/3` (`w2 = 2–12`, `w1 = 2–41`), `MODE 2` (`w2 = 2–13`, `w1 = 2–61`) | Full grid | 3,200 | At `20 × 11`: `33.2–38.3` (`MODE 0/3`), `−183.4/−212.7` (`MODE 2`) vs controls `207.0/252.5/226.8`; triage `perq ≤ −5.51`. |
| `T1`/`T2` concatenations | `T1‖T2` and `T2‖T1` at 775 and 765 (without `REF..`) | `MODE 0/3` (`w2 = 2–12`, `w1 = 2–41`), `MODE 2` (`w2 = 2–13`, `w1 = 2–61`) | Full grid | 6,400 | At `20 × 11`: `−7.6..+12.0` (`MODE 0/3`), `−250.6..−229.2` (`MODE 2`) vs controls `273.0/340.4/346.8`; triage `perq ≤ −5.77`. |
| `T2` head stripped | `T2[10:]` (150), `T2[12:]` (148), `T2[10:-5]` (145) | `MODE 0, 2, 3`, Spanish | `w2 = 2–10 × w1 = 2–30` | 2,349 | Max gap `≤ 10.17`; `TOP 0` follows short-column noise floor (`≤ 100.8` at 5 rows). |

**First-key annealing on high-`w1` `TOP 5` `K2` candidates (`dt_k1.cu`).** A streaming GPU annealer with post-annealing cyclic-rotation scan and swap polish recovered planted `K1` at 100 % exact accuracy on `big35` (`−4.002`, `1M × 2`), `big38` (`−4.048`, `1M × 2`), and `big41` (`−4.087`, `2M × 1`). At the faster sweep budget (`100k × 2`), `big41` scored `perq = −4.371` without recovering the exact `K1` (`rank −1`), still >1.0 perq above noise. Across 893 `TOP 5 K2` candidates (`798` at `n = 610`, `w2 = 2–13 × w1 = 28–41`; `95` at `n = 615`, `w2 = 12 × w1 = 28–41` and `w2 = 13 × w1 = 37–41`), no candidate reached the `−4.90` re-run bar: best `perq = −5.425` (`n = 610`) and `−5.460` (`n = 615`). Because `big41` did not recover exact `K1` at `100k × 2`, this records **no plant-like quadgram score among the `TOP 5` `K2` sets**, rather than a universal `K1` exclusion.

### 3. Additional non-double-columnar families tested on CPU (all with planted controls, 0 hits)

- **Multi-language diagonal/lag checks:** Spanish, Italian, French, Portuguese, Latin, and Catalan (`z = −0.7..+1.4`); indicator-group trims (`a = 0..4` from start × `b = 0..4` from end, `max lag z ≤ 3.83`); `T2` head trims and regular periodic null deletions (`every k-th letter`, `k = 2..12`, all phases) — all noise.
- **Polyalphabetic (`p = 2..30`) and monoalphabetic substitution + reversed columnar (`d = 1..300`):** flat column IC and alphabet-invariant bigram mutual information at shuffle level.
- **Alternative transpositions (all validated on planted Spanish controls):**
  - *Boustrophedon and disrupted single columnar* (`w ≤ 25`): noise.
  - *Keyed Redefence* (`r = 3..15`): plant `+0.383`, real `−0.33..−0.61`.
  - *Myszkowski with ties* (`w = 6..16`): plant `+0.383`, real `−0.33..−0.47`.
  - *Turning Grille* (joint `T1 + T2`, sizes `6 × 6..14 × 14`): plant `+0.13..+0.40`, real `−0.21..−0.45`.
  - *Nihilist transposition* (joint `T1 + T2`, `5 × 5..12 × 12`, both read orders): plant `+0.16..+0.40`, real `−0.36..−0.53`.
  - *AMSCO* (`w = 5..15`, both 1-2 / 2-1 cell phases): plant `+0.10..+0.38`, real `−0.37..−0.57`.
  - *Lane/parity pre-transforms* (273 inverse decimation `d = 2, 3, 4`, rail `3, 4`, width-`2/4` column transforms and segmented cuts across `T1`): none restores Spanish CV alternation or yields a columnar signal.

### 4. Statistical audit of the two telegrams and codebook ruling

- **Shared strings between `T1` and `T2` (Bean, issue #37) are the only solid statistical anomaly, and they are confined to the opening 12 letters of `T2`.** Against shuffles of the telegrams' own letters, ≥9 shared 4-grams has `p = 0.0017` and a shared 6-gram (`APMOEP`) has `p = 0.0077` (the two shared 5-grams lie inside `APMOEP` and are not independent). The seven independent anchors are `NOCU` (`T1[17]` / `T2[0]`), `OEPM` (`42` / `8`), `RAEA` (`164` / `128`), `APMOEP` (`263` / `5`), `TRSP` (`274` / `87`), `ISEE` (`464` / `138`), and `LNDN` (`569` / `38`). Three of them (`NOCU`, `APMOEP`, `OEPM`) pack into `T2[0:12] = NOCUOAPMOEPM` (`0/300` in stratified shuffles). **Once `T2[0:12]` is removed, only 4 shared 4-grams remain (`p = 0.15`, shuffle level).** No constant or affine modular alignment links the positions in `T1` and `T2`.
- **Exploratory patterns that do not survive multiple-testing correction:**
  - A local vowel/consonant period-4 alternation in `T1[56:272]` (including 15/15 vowels at stride 4 in `T1[91..147]`) has `p < 1/300` when testing mod 4 alone, but **`p ≈ 0.09` (27/300)** against shuffles when accounting for searching moduli `m = 2..12` across windows `W = 104, 156, 208`. It should not be treated as a proven structural feature.
  - All 6 `X`s in `T1` fall in `T1[362..614]` (`~0.5 %` uncorrected), which is unremarkable once other letters and cut points are accounted for.
- **Commercial codebooks (1937) are ruled out by the letter statistics:** superenciphered codes drop IC to `0.04–0.05` (observed `0.0695–0.071`); artificial 5-letter codewords produce flat consonants (~15 `W`s expected in 775 letters, observed **0 `W`**); English dictionary codes (ABC, Lieber) contradict `O = 11.2 %`; and unenciphered Spanish dictionary words would score as Spanish under the solvers already run.

### 5. Updated status and archival next steps

Exhaustive GPU search is concluded. Double columnar transposition with `w2 ≥ 14` (and non-dictionary keys) remains beyond practical ciphertext-only reach on 615 letters without depth or a crib (`w2 = 14` alone would take roughly two weeks on 5 GPUs while wrong-key IDP scores already approach the true band at large `w1`). The highest-value next steps are archival rather than computational:

1. **The 2020 decipherment attempt** by Peter Heinzmann, Carlo Matteotti, Patrick Liniger, and Kandiah Viveksanth (cited in Bochsler, *Nylon und Napalm*, note 44) — contact Bochsler or the authors to check what methods or background material they had.
2. **Additional Swiss Federal Archives (`E4320B`) dossiers** on Viktor/Werner Oswald, Hovag, or Emser Werke (the PTT routinely copied suspicious cables; a third ciphertext or parallel clear telegram could exist in a sibling file).
3. **Nationalist headquarters telegram registers (Salamanca, January 1937)** at the Archivo General Militar de Ávila, and commercial registries identifying the holder of the telegraphic address **`BLUME` in Salamanca**.
4. **William Higinbotham's transcription/comment** on Klaus Schmeh's Facebook post (confirming whether any context or notes accompany the transcription).

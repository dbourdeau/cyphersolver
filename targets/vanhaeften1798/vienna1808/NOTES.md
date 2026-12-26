# D. van Hogendorp at Vienna, 1808-1809 (Nationaal Archief 2.01.08 inv. 249-250)

Contributed by Team CIARA (issue #3908, PR #4100, 25 December 2026). Part of `targets/vanhaeften1798`.

**Maintainer's note (26 December 2026).** This is the code of `vanhaeften1798`, so the folder stands inside that one: one
key, one entry. The record of the five letters is in `../profile.json`. The text below is Team CIARA's, unchanged except for the
title and this status. Three things are newer than it: `no48-decipher.txt` and `translation_no48.md` (the slip
of No 48, read from the scan at the review, so where the text below says that it is not typed here, it now is);
`coverage_v4.py` (table v4 of `../key.tsv` on the five letters: 55 to 69 percent of the groups have a sure value); and
two places looked at again on scan 239R of No 55: L09.4, typed `88:`, stands as 88 with a ring, and L08.14, typed `93+`,
may be `83+`. The transcription is left as typed, because the alignment and the key depend on it.

Dispatches of the Dutch envoy at Vienna, in a Croiset-style marked numerical code. Every coded letter found in the
two volumes has a decipherment of the time filed with it, so the texts are not new: the class proposed is **already
solved**, method **read from existing decipherment**. What this folder adds: the cipher and the decipherment of four
letters (inv. 249 Nos 13, 55 and 62; inv. 250 No 27), a partial key of 122 values rebuilt from the first three, the
place in the letters each value comes from, and a hold-out test of that key on No 27, which was typed after the key
was fixed. English translations of the four decipherments are included.

A fifth letter, inv. 249 No 48, is here as its cipher only. Our submission described its decipherment of the time as
a French extract. That was wrong: it is a full Dutch decipherment. We corrected it ourselves (see "No 48" below).

All of it was done by Claude Code (Claude Opus 5.5), an AI agent from Anthropic, for Team CIARA, from the archive's
public scans viewed in a browser. No person has checked the transcriptions, the alignments or the key.

## Hold-out test: how far the key carries to a fresh letter

The key does not decipher a new letter on its own. Each row aligns one letter with a key built without it (same
aligner and seed weights for every row: `tools/probe.py`):

| Held out | Key built from | Values | Direct | Letter for letter | Token reuse |
|---|---|---|---|---|---|
| No 62 | No 13 + No 55, 554 groups | 90 | 17.0% | 12.1% | 16% |
| No 13 | No 55 + No 62, 934 groups | 108 | 15.3% | 10.7% | 14% |
| No 55 | No 13 + No 62, 1,098 groups | 101 | 39.1% | 31.2% | 32% |
| No 27 | all three, 1,293 groups | 122 | 17.0% | 12.4% | 15% |

- **Direct**: share of the letter's words where a group in the word's span carries a key value that fits the word.
- **Letter for letter**: share of words where every group has a key value and the values joined spell the word exactly.
  Words given by sound or only in part (on No 27: verzekeren = zeker + en, weinig = wei + in + ig) are not counted.
- **Token reuse**: share of the letter's groups whose value is already in the key. It needs no alignment.

A fresh letter gets about 11 to 12 percent of its words letter for letter (10.7 to 12.4), whatever the key size, from
554 to 1,293 groups. No 55 is the exception because it shares its subject with No 62 (the Hope loan, Voute, Feltz):
32 percent of its groups already have a value, against 14 to 16 percent for the others. Common words carry over from
letter to letter; content words do not. The code book is large, and more text buys little per group.

**No 27 in detail** (inv. 250, 1 Apr 1809, 228 groups, 153 words): direct 26 words (17.0%), letter for letter 19
(12.4%), token reuse 35 of 228 groups (15%). Chance control: the same run on 5 shuffles of No 27's own groups gives
8, 10, 7, 10 and 9 words direct, mean 5.8%. Hits include 109# "in" and 515# 406# 444# "Oostenryks" (groups 17-20),
474: 515# 412# "Oostenrykse" (groups 68-70), and 803v "men" and 837v 109# 715+ "weinig" (groups 99 and 101-103). The
alignment is `no27-align-probe.tsv`.

**The bar, set before the run** (on the direct share of No 27): 18 percent or more, go on to the rest of inv. 250;
under 10 percent, stop at inv. 249 and report a partial key; 10 to 18 percent, report and then decide. The reasoning:
the in-sample direct share was 29 percent (below), so a small, reused book should give a fresh letter near that, and a
large one near zero. The result, 17.0 percent, fell in the middle band. It is reported here; the rest of inv. 250 has
not been done.

**What these figures rest on.**

- Only No 27 is a true hold-out. The bar and the method were committed in our local repository (commit 591b2ab,
  25 Dec 2026 04:30 ET) before No 27's files were; its transcription, decipherment, alignment and result went in
  together at 04:37 (6fb3eae). The key used is `key-stage1.tsv` as committed at 04:27 (9953e50), values unchanged
  here. That repository is private and local, with no public timestamp, so this order rests on our own record. Git
  shows the order of the commits; that No 27 was typed after the bar is our working record.
- No 48 (below) is not a test of any kind. Its cipher was typed after its decipherment had been read.
- The three leave-one-out rows are not blind. The key was built with all three letters in view. For each row, values
  that occur only in the held-out letter were dropped; values that occur in it and elsewhere keep the class, and so
  the seed weight, they got from all three letters.
- The aligner in `tools/probe.py` is `tools/align.py` with a free start and a free end and no bootstrapping. The key
  values are its seed: weight 1.0 for class X, 0.7 for classes X- and S.
- The working note that set the bar (PROBE-27.md, named in the header of `no27-align-probe.tsv` and in `tools/probe.py`)
  is not included; the bar, the method and the results it records are all given above.

**In-sample, for comparison (not a test).** On the three letters the key was built from, on the stage-one alignments:
direct 258 of 876 words (29%), letter for letter 204 (23%). By letter: No 13 56 (21%) and 49 (19%) of 261 words;
No 55 69 (54%) and 60 (47%) of 128; No 62 133 (27%) and 95 (20%) of 487. `tools/probe.py` also prints each held-out
letter's shares with the full key, which are in-sample too: No 62 27.5% direct and 19.9% letter for letter, No 13 22.2%
and 19.2%, No 55 53.9% and 46.9%.

## The letters

| Letter | Date (receipt) | Cipher: inv., scans | Groups | Words | Decipherment of the time | Use here |
|---|---|---|---|---|---|---|
| No 13 | Vienna 16 Apr 1808 (Exh 28 Apr 1808, 1101) | 249: 91R (L01-L15), 92L (L16-L24) | 359 | 261 | 92R-93L, Dutch | key |
| No 55 | 15 Oct 1808 (Exh 29 Oct 1808, 2845) | 249: 239R | 195 | 128 | 238R, Dutch ("ont Cyffert") | key |
| No 62 | Vienna 26 Nov 1808 (Exh 9 Dec 1808, 3215) | 249: 268R (L01-L14), 269L (L15-L32), 272R (L33-L49) | 739 | 487 | 269R-270R, Dutch ("Getrokken uit het Cyffer") | key |
| No 27 | Vienna 1 Apr 1809 (Exh 13 Grasmaand 1809, 908) | 250: 127R | 228 | 153 | 128R-129L, Dutch | hold-out |
| No 48 | Vienna 10 Sep 1808 (Exh 22 Sep 1808, 2469) | 249: 191R | 155 | 84 | 192R, Dutch, a slip pasted over a French translation; not typed here | none: typed after its decipherment was read (see "No 48") |

Groups are counted on our transcriptions; words are the words of the clerk's decipherment as the aligner counts them,
except for No 48, whose 84 words were counted on the slip by eye.
Heading, salutation ("Hoog Edele Gestrenge Heer"), closing and signature are in clear Dutch and are not in the
transcriptions. The closings are signed D. van Hogendorp; our first survey read No 13's signature only as "J. van H..."
(doubtful), and no later reading of it is recorded in our notes.

**249/272R is No 62's second sheet, not a separate letter** (an earlier listing of ours had it as a separate extract of
26 Nov). No 62's first two sheets (485 groups) stop mid-sentence, at about word 320 of 487. On 272R eight values
already in the key fall in exactly the order of the rest of the text: 80# zeker, 754+ zo, 594o zyn, 448o nog, 98o meer,
417+ geld, 529o nu, 586v tot ("Het is zeker gevaarlyk ... zo trouwloos zyn woord ... nog meer geld ... die nu reeds
tot ..."). The signed closing is in clear at its foot.

**What the letters are about** (from the decipherments; translations in `translation_noNN.md`; names as the clerk
spells them): No 13, Napoleon's demand that the court at Vienna recall Count van Meerfeld from St Petersburg, after a
dinner Meerfeld gave for Ambassador Caullincourt to which the Comte de Lille's agent was also invited, and who is to be
the King of Westphalia's minister at Vienna; No 55 and No 62, the envoy's negotiation with the Austrian court over the
interest payments on its loans from Dutch lenders (Hope & Co., the offers made through Voute and Feltz); No 27, the
Austrian troops moving to the borders of West Galicia, and the confusion in the army, with war expected. No 48, from
the first and last lines of its decipherment only: the envoy has heard, fairly surely, that a courier arrived at
Vienna the day before, and there is little enthusiasm among the magnates for arming, and above all for financial
sacrifices.

## No 48: a fifth letter, and our correction

**We described this letter wrongly in our original submission and corrected it ourselves.** Our submission in #3908
said that No 48 (10 Sep 1808) has only a French extract of the time, in its table and again in its text. In fact it
has a full Dutch decipherment:
- **The slip.** At 192R, a slip is pasted over the French page, headed "Ontcijfferde brief van den Minister v.
  Hogendorp, Weenen 10 September 1808". It has two paragraphs and 84 words.
- **The French page beneath** is headed "Traduction d'une lettre en chiffre", with "Traduction tirée du Chiffre"
  struck out above it. Our survey of 24 Dec misread "Traduction" as "Extrait".
- **The group count.** Our count for this letter was a machine estimate, 154. Typed, it has 155.

The correction was posted on the issue on 26 Dec 2026 at 02:21 UTC, before this folder was changed:
https://github.com/dbourdeau/cyphersolver/issues/3908#issuecomment-8082332682

What is here and who made it:
- **The cipher.** `no48-cipher.txt` holds 155 groups in 10 lines, from scan 191R; the closing is in clear and not
  typed. It is copied unchanged from the folder of the Claude Code session that typed it, on 25 Dec 2026 at about
  21:00-21:15 EST, from the scans in a browser.
- **The slip.** That session also read the slip on the scan. Its text is not typed in this folder. The heading, the
  first words ("Ik heb vrij zeker vernomen dat een courier gisteren hier aangekomen ...") and the last words ("...
  doch enthousiasmus tot wapening en vooral tot financiële opofferingen is er bij de magnaten weinig.") are quoted
  from that reading.
- **No person has checked any of it.**

**No 48's cipher was typed after its decipherment had been read, so it is not blind and it is not a held-out test.**
With that said, the key's values (from Nos 13, 55 and 62, fixed before No 48 was typed) give these groups words that
stand in the slip in the same order, from its fourth word to its 84th and last:

| Group (counted from 1) | Line.position | Number | Value in the key | Word of the slip (its number) |
|---:|---|---|---|---|
| 9 | L01.9 | 80# | zeker | zeker (4) |
| 17 | L01.17 | 621+ | hier | hier (10) |
| 98 | L07.1 | 227+ | der | der (59) |
| 100 | L07.3 | 831+ | en | en (61) |
| 110 | L07.13 | 756v | veel | veel (66) |
| 125 | L08.13 | 586v | tot | tot (72) |
| 130 | L09.3 | 586v | tot | tot (76) |
| 144-146 | L10.2-4 | 837v 109+ 715+ | wei-, none, -ig | weinig (84) |

Notes on the table:
- **109+ has no value in the key.** No 27 and No 62 write weinig as 837v 109# 715+, and the key reads 109# as "in".
- **Groups outside the slip's span:** 8 groups stand before "zeker" and must also hold "Ik heb vrij"; 9 stand after
  "weinig".
- **What the table does not cover.** The key gives a value to 19 of No 48's 155 groups (`decryption.txt`). Nine of
  them are in the table, placed in the slip by the reading session; the table's tenth group, 109+, has no value. The
  other ten were not compared with the slip in what that session recorded: 57: ambr, 73# wordt, 564v voor-, 240v stel,
  800+ -ing- (twice), 831+ en, 351v en, 108# en, 22+ meer-. With the slip not typed here, they are not checked.
- **The key is unchanged.** No 48 was not used to build it, and it was not changed after No 48 was typed.
- **How it is counted.** Until the slip is typed and lined up, No 48 is not counted as a reading. In `profile.json`
  the document is "read in part" and its text entry "decoded, not read". The share of words read is counted on the
  four typed letters only.

## Files

- `noNN-cipher.txt`: the numbers as typed, one manuscript line per line (L01, L02 ...). Marks are written after the
  number: `o` ring, `+` cross, `#` double cross, `v`, `:` two dots, `~` tilde; `?` = mark not seen. Line-end fillers
  are left out. `no48-cipher.txt` also has one `.` dot (see "Transcription doubts").
- `noNN-decipher.txt`: our transcription of the ministry's decipherment, spelling as written. No 55 is line by line
  (D01 ...); the others are paragraphs. Closing formulas are not transcribed. There is none for No 48: its
  decipherment is not typed here.
- `translation_noNN.md`: English translations of those decipherments (Claude Code; not checked by a person).
- `no13-align.tsv`, `no55-align.tsv`, `no62-align.tsv`: the stage-one alignments, word by word. Columns: first group
  (0-based index), groups, the clerk's word(s), flag: `K` a group carries a key value that fits the word, `c` placed by
  count between such words, `n` null (no word), `s` word with no group (a clerk's addition, or a phrase group not
  split). `no55-align.tsv` is the file our working folder calls `no55-align-v2.tsv` (renamed here; the older version,
  from the first language test on No 55, is not included).
- `no27-align-probe.tsv`: No 27 aligned with the fixed key, the hold-out run (written by `tools/probe.py`).
- `key-stage1.tsv`: the 122 values: value, key, class, evidence (letter:word at each place).
- `key-places.tsv`: the same 122 values with every place each comes from: letter, scan, line and position in our
  transcription, the clerk's word there, and `+` where the value fits it or `-` where it clashes (309 places).
- `decryption.txt`: the key applied to all five transcriptions, group by group, unedited (`decode.py`). The key gives a
  value to 77 of No 13's 359 groups (21%), 84 of No 55's 195 (43%), 184 of No 62's 739 (25%), 35 of No 27's 228
  (15%) and 19 of No 48's 155 (12%). It is the key's output, not a reading: the text of each letter is the
  decipherment.
- `tools/align.py`: the aligner. `tools/seed-stage1.tsv`: the seed of the last stage-one round. `tools/realign.py`:
  re-runs the aligner with that seed. `tools/places.py`: writes `key-places.tsv` and checks it against the key.
  `tools/probe.py`: the hold-out and leave-one-out runs. `decode.py`: writes `decryption.txt`.

To repeat the checks: `python decode.py` in this folder, then `python realign.py`, `python places.py` and
`python probe.py` in `tools/` (Python 3, standard library only). They print, in turn: the shares above; "identical"
for the three alignments; "evidence and class as in key-stage1.tsv for 122 of 122"; and the hold-out figures above
(the shuffles use fixed seeds). `probe.py` also rewrites `no27-align-probe.tsv` (byte for byte the same) and leaves
two seed files in `tools/` (`seed-probe.tsv`, `seed-loo.tsv`) that are not part of the folder.

Changes from our working files: `tools/align.py` takes the folder from its own location (line 2) instead of a path
on our machine; the class line in the header of `key-stage1.tsv` said X- values clash "once" and now says "at least
once" (two clash more often, below), with no value changed. Everything else was copied as it was. Added after the
correction on No 48: `no48-cipher.txt`, copied unchanged from the folder of the session that typed it, and No 48 in
`decode.py`, so `decryption.txt` now ends with it; the four other letters' output is unchanged.

## The code

- Numbers 1 to about 1,000, each written with one of six marks: ring, cross, double cross, v, two dots, tilde. The
  mark is part of the group. The same number under two marks gave the same word in 2 of the 4 testable cases (22o and
  22+ meer; 640v and 640: voor), as if the series were parallel pages.
- Mostly whole words, with syllables for long words and names (29 of the 122 values carry a hyphen). Common words have
  several groups: en 108#, 831+, 351v; het 54:, 194v, 859:; voor 564v, 640v, 716v, 640:.
- Plain side Dutch. The decipherments are Dutch, and the code itself spells Dutch: het = 194v three times in No 55.
- The cipher has groups that the clerk did not render, at the start or end of letters (see Edges, below). What they
  hold (nulls, a date line) is open.

**The book's order checks a value but cannot generate one.** For the same word under the same mark, 5 of the 9
testable pairs of values are exact multiples of 76 apart: voor 564v / 640v / 716v (three pairs), meer 22o / 98o,
niet 369o / 445o. The pairs give 8 independent differences with 4 hits: about 2 in a million by chance, about 5 in
100,000 after trying every period from 66 to 87. No other period in that range gives more than one pair (75 gives one,
zeker 80# / 155#). So the book seems to be laid out in columns of 76 rows, the construction found in Croiset's 1803
book with columns of 77 (issue #3907). In the v and o series the higher of two values is the later word in 73 and 76
percent of pairs, but within a column the order in what we have is too rough to place a word not yet seen. The order
confirms a value 76 away from a known one; it does not fill gaps.

## How the letters were lined up

- **Aligner** (`tools/align.py`): dynamic programming over the cipher groups and the clerk's words. A word may take 1
  to 7 groups; one group may stand for 2 or 3 words (phrase codes); a group may be a null; a short function word may be
  skipped. Each seed value adds a bonus where it fits the word and a penalty where it does not; a prior favours about
  one group per short word. Words and groups are compared after lower-casing, removing accents and writing ij as y.
- **Growing the key.** The aligner was run in rounds. After each round new values were proposed by two rules: values
  that repeat consistently or sit in one-to-one stretches between fixed values; and repeated groups whose every
  occurrence lies near the same uncommon word, scored against chance. Values of the second kind were checked one by one
  by the agent against the letters before they went in. The round scripts are not included. `tools/seed-stage1.tsv` is
  the last round's seed (125 values with weights; 109# is listed twice, and the aligner keeps the second line);
  `tools/realign.py` shows that it gives the three alignments in this folder row for row.
- **Class rule** (recomputed by `tools/places.py` from the alignments). A value fits a word if, alone against the word,
  it is the word (or, two letters or more, inside it); as the first group of a word, the word starts with it; as the
  last, the word ends with it; in between, it is inside the word. **X**: fits at every place, two or more (67 values).
  **X-**: fits at two or more places and clashes at least once (9). **S**: one place, fixed between key values (46).
  Three seed values (489+ geven, 271: veel, 740+ tot) fall only on groups the alignments make nulls, so they have no
  evidence and are not in the key. By mark the 122 are: v 34, cross 32, two dots 22, ring 18, double cross 15, tilde 1.
- **Clashes.** Seven X- values clash once. 687: -deel- fits twice and clashes twice (No 55 239R L10.7 voordelig,
  No 62 268R L07.7 voordeliger). 831+ en fits nine times and clashes four times: twice at "heeren", once at
  "rentbetaling", and once at "willen" (No 62 272R L48.8), which lies among No 62's last groups, where the alignment is
  forced (next point).
- **Edges.** By where the first and last key values fall, the cipher has groups with no counterpart in the
  decipherment: 9 at the start of No 13 (the text begins at 902+ 594o, "er zyn"), 12 at the start of No 55 (before
  106: 163: 800+ 831+, "aanbiedingen", its second word), 12 at the end of No 55, and about 15 at the end of No 62.
  The stage-one aligner has no free start, and the free end it used for No 62 frees words, not groups, so it had to
  place these groups: the first rows of `no13-align.tsv` and `no55-align.tsv` and the last rows of `no55-align.tsv`
  and `no62-align.tsv` are forced placements, not readings (for example "er" over seven groups at the start of No 13,
  with 902+ made a null). The last rows of `no13-align.tsv` look forced too ("gelegen" and "is" get five groups each);
  how many groups end No 13 unrendered was not established. Inside these stretches two groups carry key values: 754+
  (zo), made a null, and 831+ (en), placed in "willen", where it clashes. Just before No 55's end stretch the forcing
  also cost the key a value: 489+ stands at group 182 of No 55, the last group before the 12 unrendered ones, and No 55's last word
  is "geven", the value the seed gave 489+; the forced alignment put "geven" on the unrendered groups and made 489+ a
  null. The hold-out runs use a free start and end; `no27-align-probe.tsv` starts at group 10.

## Prior solution and known keys

Checked 24-25 Dec 2026, reading online only: this ledger (CATALOGUE.md, SOLVED_CATALOGUE.md, docs/keys.json and a code
search), its issues, DECODE, and HistoCrypt and Cryptologia by web search. No publication of this code or of a key for
it was found; the nearest work, on the Six van Oterleek codebook (St Petersburg 1806-1810; Van Kampen, HistoCrypt
2026), was seen only as an abstract. The five letters here have the ministry's decipherments of the time (No 48's not
typed here), so their texts were never unknown.

- Not Croiset's 1803 St Petersburg key (NA 2.21.045 inv. 34313; its partial key is in `targets/toulon1803`): No 55
  shares 13 numbers with it, and none agrees in meaning (194v het here, 194^ "over" there; 80# zeker here, 80
  "vriendschap" there; 756v zyn here, 756^ "dat" there).
- Not the codebook R1035 of 5 Aug 1803: none of its start controls (404~, 27", 847", 713^, 325, 17+) occurs in No 55's
  first 48 groups, and it has seven series to Vienna's six marks.

## Other letters in this code

Eight coded letters are known in this code, all in inv. 249-250: the five above (No 48 as its cipher only) and these
three, not transcribed.

| Letter | Scans | Groups | Decipherment of the time |
|---|---|---|---|
| 250 No 10, 18 Feb 1809 | 48R-52L | 1,031 (machine count) | Dutch |
| 250 No 17, 4 Mar 1809 | 62R-63L | 465 (machine count) | Dutch, 63R on |
| 250 No 19, 11 Mar 1809 | 77R-81L | 834 (machine count) | Dutch |

Machine counts run about 10 percent low on left-hand pages. Every coded letter found has a decipherment of the time.
No letter in this code without a decipherment has been found in inv. 249-250.

The French page at 249/271R-272L, dated 26 Nov 1808, is probably a translation or an extract of No 62 (not read). Our
24 Dec survey read its heading as "Extrait du Chiffre". The same survey misread "Traduction" as "Extrait" on No 48's
French page, so this label is not reliable until the page is looked at again. No 62's own Dutch decipherment (269R-270R)
is complete either way.

## Transcription doubts

The transcriptions are single readings by the agent from the scans. None of these places was looked at again, except
the No 48 marks noted below.

- 53? (No 13, 91R L13.15) - read: 53, mark not seen; checked: not on the image again; not a key value.
- 418: (No 27, 127R L05.5), 407v (L06.3), 104: (L09.7), 162v (L09.10) - read: as typed, mark unsure; checked: not on
  the image again; none is a key value.
- 144o (No 62, 272R L33) - read: as typed, mark unsure; 144o occurs twice in that line (L33.10, L33.16) and the note
  does not say which; checked: not on the image again; not a key value.
- 800+ (No 62, 272R L34.10) - read: 800+, or 900; checked: decode: as 800+ it is one of the seven places of
  800+ = -ing-, at "mislukking", where it fits; not on the image again.
- 800o (No 62, 272R L42.11) - read: as typed, unsure; not a key value.
- 881v (No 62, 272R L45.6) - read: 881v, or 081; not a key value.
- No 55: no doubtful group was noted; where each mark sits on the number was not recorded.
- No 48 (typed by another session of ours, header of `no48-cipher.txt`):
  - Four groups were typed with no mark seen: L05.1 828?, L05.11 10?, L06.6 140? and L10.1 587?.
  - One group has a dot, L09.15 435.. The other four letters show only the six marks under "The code"; whether the
    dot is a seventh or a misreading is not checked.
  - Marks were re-checked at higher zoom at L01 708o, 641+, 818v and 80#, and at L10 109+ (a cross, not a double
    cross).
  - None of these groups is a key value.
- Decipherments: no word is marked doubtful. "(door)" in No 13 is the clerk's own insertion in the margin.

## Remaining gaps

- Inv. 250 Nos 10, 17 and 19 (about 2,330 groups by machine count), each with a Dutch decipherment - blocker: workable.
  Not transcribed or aligned. By the hold-out, each would share about 15 percent of its groups with the key and add
  values of its own.
- Inv. 249 No 48's decipherment (the Dutch slip on 192R, 84 words) - blocker: workable. Not typed here. Its cipher
  (155 groups, typed) is lined up with the slip only at the eight words in the table in "No 48" (nine groups with key
  values). Ten more groups with key values were not compared with the slip.
- Groups the clerk did not render at the edges of the letters - blocker: open-codes. What they hold is open.
- The 46 class-S values rest on one place each, and the 9 class-X- values clash at least once - blocker: workable.
  More letters would test them.
- Transcriptions - blocker: workable. Single AI readings, no second reading, no check by a person.

## Escalation

- [x] siblings: inv. 248-250 surveyed; eight coded letters in this code; four transcribed with their decipherments,
  No 48's cipher typed (its decipherment not typed), Nos 10, 17 and 19 not
- [x] clear-pages: every coded letter found has a decipherment of the time. No 48's is a full Dutch decipherment; we
  first misread it as a French extract only, and corrected that on 26 Dec
- [x] known-keys: Croiset's 1803 St Petersburg key (item 34313) and the codebook R1035 compared: neither is this key
- [ ] print: HistoCrypt and Cryptologia searched; no edition of the dispatches searched
- [x] key-rebuild: 122 values from Nos 13, 55 and 62; hold-out on No 27 (12.4 percent letter for letter)
- [ ] retry: the rest of inv. 250 not aligned (the hold-out fell in the "report, then decide" band)

## Images and conditions of use

The transcriptions were made from the Nationaal Archief's public scans of 2.01.08 inv. 249 and 250, viewed in a
browser as IIIF crops. Nothing was downloaded, no reproduction was ordered, and no conditions of use were accepted by
anyone. No image is in this folder.

## Credit and licence

Credit: Team CIARA. The transcriptions, alignments, key, tests, translations, scripts and these notes were made by
Claude Code (Claude Opus 5.5) for Team CIARA on 24-25 Dec 2026, and no person has checked them. Licence: CC BY 4.0.
The letters and their decipherments are documents of 1808-1809 in the Nationaal Archief, The Hague.

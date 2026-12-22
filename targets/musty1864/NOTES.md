# musty1864: Peter H. Musty's diary, 25 June - 16 September 1864, in a figure code (catalogue 765)

Status: read. The 21 coded entries of the diary are read in full: 822 of 828 coded words read (0.993), 6 doubtful (819 and 9 before the doubt review of 20 December 2026).
The key, figures 1-9 = a e i o u l m n r with every other letter written plain, was recovered from the ciphertext
alone. The system, and seven of its nine values, were published by the William L. Clements Library in 2018 from two
words in Musty's letters (Jakob Dopp's blog post, below); our key agrees with every one of those values. The reading
of the diary is the addition here. A held-out test (key recovered from the entries of June and July only, measured on
those of August and September) passed.

Contributed by Andrew Beling, with AI agents. AI agents did all of this work on Wednesday 2 Dec 2026. No person has checked any of it: not the transcription, the key, the reading or the
counts.
- Two helper agents (Claude Opus 5.5) transcribed every page blind: without the key, without each other's files.
- An orchestrating agent (Claude Opus 5.5) aligned the two transcriptions, recovered the key from the tokens to
  which both gave the same first reading, and made a first settlement of the differences.
- A settling agent (Claude Opus 5.5) looked at every doubtful word on enlarged crops of the scans, with the key in
  view, and corrected the settlement (`transcription_musty1864.tsv`, columns `basis`, `checked_on_image`, `note`).
- An agent (Claude Opus 5.5) built this folder and ran the held-out test.

## The document

- **Holder.** William L. Clements Library, University of Michigan, Peter H. Musty papers, 1859-1865 (M-4646.1).
  Finding aid: https://findingaids.lib.umich.edu/catalog/umich-wcl-M-4646.1mus
- **Images.** Scans supplied by the library (13 PDF pages: the cover, eleven diary pages of coded entries, PDF
  pages 2-12, and one page of plain entries of 17-18 Sept 1864). They are not online. No image is in this folder.
  Page and line numbers below are those of the PDF pages and of the diary lines on them.
- **The entries.** 21 dated entries, from "Sat. June 25th 1864" (page 2) to "Sat. Sept. 16 1864" (page 12). The
  finding aid and catalogue 765 give the coded run as 2 July to 16 September; the first coded entry is a week
  earlier, 25 June (the month is clear on the image, and 25 June 1864 was a Saturday, as the heading says). The
  entries of 17-18 Sept on page 13 are plain, and their figures are dates and times.
- **The writer.** Peter Henry "Hank" Musty of Greensburg, Stark County, Ohio. The catalogue entry and the finding aid
  call him a musician of the 61st Ohio Infantry; that is from them and is not checked here.

## The system and the key

| figure | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| letter | a | e | i | o | u | l | m | n | r |

The five vowels in order, then l m n r. Every other letter is written plain, and word division is kept. The writer
has three forms of s: plain, a 2-like form, and "ş" (an s with a tick above and a dot below); none of them is a
figure. Capitals are written as letters (H1tt32 = Hattie). `key.tsv` gives the table, with a column for the values the
2018 blog post shows.

**How the key was found.** `scripts/solve.py` takes the 591 words that hold a figure and to which both blind
readers gave the same first reading, and hill-climbs a letter for each figure 1-9 (letters as written) to maximise the number of
decoded words found in an English word list (/usr/share/dict/words, Webster's Second, "web2"). All 40 random starts
reach the same key, with 527 of 591 words in the list. Giving any one figure its best other letter costs 22 to 149
words (1 = a: 443 with i; 2 = e: 378 with o; 3 = i: 483; 4 = o: 474; 5 = u: 481; 6 = l: 498; 7 = m: 505;
8 = n: 438; 9 = r: 448). The hill-climb was given no values. The system was not unknown beforehand, though: catalogue
765 already quotes the blog's system and five of its values, and our collision check read that catalogue row before
the solve; whether the agent that ran the solve saw those values is not recorded. The blog post itself was read after
the key was found.

**Confirmed by an independent source.** Jakob Dopp's post decodes "719y 298sb59829" as Mary Ernsburger and "74th29"
as mother, from Musty's letters of 1863. Those two words give 1 a, 2 e, 4 o, 5 u, 7 m, 8 n, 9 r; our key has the
same seven values. The post does not show 3 or 6.

## Held-out test H1: validated (registered result)

Files in `verification/`. The protocol (`PROTOCOL_H1_v1.md`, `.json`) states that it was written before the training
run; that order rests on the building agent's account only, since protocol, token files and key were all written in
the minute before the freeze. The protocol's "about 22:10 Eastern" is a slip: it is in the manifest frozen at 22:05
Eastern. The freeze itself, before the measurement, is shown by the RFC 3161 token. The
answer was already known (from the whole diary, and in part from the blog), so this test shows only that the same
mechanical search, run on part of the diary, gives a key that reads the rest; it is not a blind solution.

- Tokens: words holding a figure to which both blind readers gave the same first reading (no bias towards the key; some are misread,
  which can only lower the score). Training: pages 2-6 (25 June - 31 July), 271 tokens. Held out: pages 7-12
  (6 Aug - 16 Sept), 320 tokens.
- Training: `heldout_musty.py train`, the hill-climb above on the training tokens only. All 40 starts gave
  a e i o u l m n r (237 of 271 in the word list).
- Freeze: `tools/holdout/freeze.py` wrote `MANIFEST_H1_v1.sha256` at 03:05:21 UTC on 3 Dec 2026 (22:05 Eastern,
  2 Dec); its SHA-256 (e2de0b21...9601d66) was stamped by FreeTSA (RFC 3161) at 03:05:21 UTC
  (`MANIFEST_H1_v1.sha256.tsr`, verified against FreeTSA's certificates, which are in the folder). Frozen files:
  protocol, token files, key and script. Committed before the run.
- Measurement, once: 290 of the 320 held-out tokens decode to a word in the list (0.906). The null is every other
  assignment of the nine frozen letters to the nine figures, 362,879 in all, scored exactly: the best of them reads
  253 (0.791), the median 61 (0.191), and none reaches the key's score. Pass mark (fixed first): at least 0.75 and no
  other assignment as high. **Validated** (`RESULT_H1_v1.json`).
- Why not `tools/holdout/measure.py`: its controls shuffle the values of every code in the passage. Here most letters
  are plain and only nine figures are substituted, so the fair null permutes the nine figure values and leaves the
  plain letters alone. The freeze and the timestamp follow `tools/holdout/README.md`.

## Statistical validation

`python docs/_validate.py musty1864` over `validation.tsv` (written by `scripts/mk_validation.py`: one sign per line,
figures with their key letter and plain letters as themselves, doubtful words as unread): 3,447 signs, model
en-modern, order 4. Reading -2.184 per letter; random keys -7.210 (z 7.5); keys annealed onto shuffled text at best
-4.251; the annealer on the real text -2.208. Verdict: pass. Its random keys permute the plain letters as well as the
figures, so this test is weaker evidence for the nine figure values than the held-out test above, which permutes the
figures alone. The model was built from the repository's 24 Gutenberg texts (`lang/sources.json`, en-gutenberg).

## Transcription

- Two blind AI transcriptions of pages 2-12, aligned word by word: 914 positions (one later found to be an
  alignment duplicate and dropped), 913 tokens: 828 coded words, 56 plain words, 23 clock times, 6 number figures.
- The coded words, by the agreement of the two blind readers: 718 with the same first reading, 32 compatible through a
  bracketed alternative, 71 different, 7 read by one reader only (a word split). (The first count, before two tokens
  were reclassified, was 719 of 830.) "Same first reading" compares each reader's first choice where they
  bracketed alternatives, with ṣ taken as ş and trailing punctuation dropped: 84 of the 718 are written differently in
  a noted alternative or in the form of s. The frozen `PROTOCOL_H1_v1.md` says "identically" in this sense.
- How the settled form of each coded word rests (`basis`): 657 with the same first reading and not changed; 58 a reader's
  alternative; 75 on the image; 38 by context.
- 43 coded words with the same first reading from both readers were changed on the image (42 by `scripts/count.py` since the doubt review of 20 Dec 2026). 21 are the name Hattie (below). The
  others come mostly from the writer's 2-like s, read as the figure 2; his g and q, read as 9; his capitals E, L and
  N, read as 3, f and 3; and his unlooped t, read as l. Examples: J918d is G918d (Grand), fs9şt is f39şt (first),
  31şt f3b29ty is E1şt L3b29ty (East Liberty), 3t4t is N4t (Not), g53t2 is q53t2 (quite). The first letters of East and quite rest on the sense as much as
  on the shape.
- **Hattie.** The readers wrote H1lt32 at most places. On the image the two stems are straight and unlooped, the
  writer's t, with one bar set to the right; his l is looped. 16 instances were looked at, 3 of them letter by
  letter; 10 more were changed by the same rule without a separate look (`checked_on_image` "no").
- Figures used as numbers inside coded entries are not marked by the writer. Hattie's age is written "an", the code
  letters for 18 ("this being her birthday age an years"); "at a o'clock" (p4 l4) is probably the hour 1 written the
  same way. Clock times written with "O^c" are kept as figures.

## The reading

`reading_musty1864.txt`, line by line as in the diary, with the writer's spellings kept and the intended word in
square brackets (croweded [crowded], hame [home], pramiseto [promise to]). `decryption_musty1864.txt` is the
unedited output of `scripts/decode.py`, which also lists the 38 tokens where the reading supplies or corrects something.

What it says. A young man at home in Stark County, Ohio, through the summer of 1864, courting Hattie. Rides and walks
to Uniontown, Greentown, East Liberty, Manchester and Massillon; the Fourth of July at Massillon with the
streets full of boys firing cannons and pistols, and old soldiers; an album bought for Hattie and given on her
birthday ("age an [18] years"); singing school, grove and woods meetings and a Sunday school celebration; "Curly arrive
from camp Chace [Chase]"; "National Guards return from the war" (entry of 28 Aug); Hattie "confined to the bed with
fever" (3 Sept); a war meeting at Hunsberger's school house. Most entries end with the hour he got home.

## Counts

`python scripts/count.py`: 913 tokens; 828 coded; 6 coded words doubtful, so 822 of 828 read (0.993; 819 before 20 December 2026). The four doubtful
figures outside the code (two "0", "a", "al", all before "o'clock") and one unread squiggle are not coded words and
are not counted.

## Which readings rest on one model reader

- Every settlement on the image (75 coded words) and by context (38) rests on one AI agent with the key in view.
- Seven coded words were read by one blind reader only (word splits).
- The identification of East Liberty, Camp Chase and the "Albrights" (in the settling agent's notes) is not checked.

## Transcription doubts

- le19st (p2 l4) - read: Learst [?]; checked: image, decode, both transcriptions; letters clear; a surname after "miss"? Not identified.
- P59d52ş (p2 l9) - read: Purdues [Purdue's]; checked: image (20 Dec 2026, see the doubt review below), decode; the first sign is Musty's capital P, with a faint loop at the top opening to the right. Was t59d52ş, turdues [Purdue's?]. Settled.
- 8y (p3 l7) - read: my; checked: image (20 Dec 2026, two further readers, one blind), decode; a complete 8 whose lower loop is lighter ink, with no other figure under it. Settled.
- 0 (p3 l21, p4 l7) - read: 0 [?]; checked: image, decode, both transcriptions; a bold 0 or letter O before "o'clock"; the hour is not clear.
- a (p4 l4) - read: a [1?]; checked: image, decode, both transcriptions; probably the hour 1 written as its code letter.
- al (p4 l16) - read: al [?]; checked: image, decode, both transcriptions; before "O^c"; not explained.
- B26tzş (p7 l10) - read: Beltzs [Beltz's]; checked: image (20 Dec 2026, two further readers, one blind, against an exemplar sheet), decode; the fifth sign has a long looped descender below the line, a cursive z; Musty's 3 never descends. Was B26t3ş, Beltis [?]. Settled.
- f928ch (p8 l15) - read: french [?]; checked: image, decode, both transcriptions; "Curly arrive from camp Chace on a french"; sense not settled.
- 1t (p9 l4) - read: at [all?]; checked: image, decode, both transcriptions (A [1c/uc], B 1t); "Do nothing at day".
- S22p (p9 l21) - read: Seep [?]; checked: image, decode, both transcriptions; last word of the entry; perhaps Sleep.
- G19718ş (p10 l2) - read: Garmans [?]; checked: image, decode, both transcriptions (A G197182, B f19718s); first letter G or F.
- C162st (p11 l13) - read: Calest [?]; checked: image, decode, both transcriptions; "Maggie & Calest", perhaps Celeste.
- mmm: (p12 l2) - read: [...]; checked: image, decode, both transcriptions; a wavy squiggle, "find. her in [...]".
- H1lt32 and H1lt (Hattie, 24 tokens) - read: H1tt32, H1tt; checked: image (16), decode; see Transcription above.

## Remaining gaps

None that blocks the reading. The nine doubtful coded words and the doubtful figures are listed under Transcription
doubts; each is a name, a single word or an hour, and each could be settled by a person reading the scans.

## Escalation

- [x] siblings: only the second diary (July-Sept 1864) was scanned. The finding aid says personal names are coded in both diaries and that a letter to his brother codes a girl's name; not seen here.
- [x] clear-pages: page 13 (17-18 Sept 1864) is plain and continues the diary; it is not a decipherment.
- [x] known-keys: the Clements Library blog post of 2018 gives seven values from Musty's letters; all agree.
- [x] print: no edition of the diary found; the finding aid and catalogue 765 note no decipherment.
- [x] key-rebuild: the key was recovered from the ciphertext alone and tested on held-out entries (above).
- [x] retry: every doubtful word was looked at again on the image with the final key.

## Untried

- The first diary, in which the finding aid says personal names are coded, and Musty's letters (the blog post quotes
  two coded words from a letter of 1863). Neither was scanned for this work.
- Heading dates that do not match the weekday: "Satd. 21st" (21 Aug 1864 was a Sunday, and the entry ends "monday
  morning"), "Sat. Aug. 28" (a Sunday), "Sat. Sept. 16" (a Friday). The page 10 heading, read "13d" by both blind
  readers, is taken as "3d": the ordinal, the weekday (3 Sept was a Saturday) and the next entry (Wednesday 7 Sept)
  agree; on the image alone the first stroke could be a 1.

## Prior work

- Jakob Dopp, "Civil War-Era Valentine's Day Print in the Peter H. Musty Papers", William L. Clements Library blog,
  14 Feb 2018, https://clements.umich.edu/civil-war-era-valentines-day-print-in-the-peter-h-musty-papers/ (read in the
  Internet Archive copy of 16 Sep 2024). It says Musty used "a simple substitution code in which numbers 1 through 9
  corresponded to letters of the alphabet" in his letters, and decodes two words of a letter of 1863. It does not
  discuss the diary.
- Catalogue 765 (Daniel Bourdeau's Clements Library sweep, `research/us_clements/`, October 2026) records the diary
  from the finding aid ("No decipherment noted"), links the blog post, and quotes in its vetting block the system and
  five values (1 = a, 2 = e, 4 = o, 7 = m, 9 = r).
- No other decipherment of the diary was found.

## Images

Scans supplied by the William L. Clements Library, University of Michigan, Peter H. Musty papers. No image is in this
folder.

## Files

- `key.tsv`: the nine values, with those shown in the 2018 blog post.
- `transcription_musty1864.tsv`: every token of pages 2-12: both blind readings, their agreement, the settled form,
  the reading, the kind of token, the basis of the settlement, whether it was checked on the image, and a note.
- `decryption_musty1864.txt`: unedited output of `scripts/decode.py`.
- `reading_musty1864.txt`: the reading, entry by entry.
- `validation.tsv`: the signs and their values for `docs/_validate.py`.
- `scripts/solve.py` (ciphertext-only key recovery), `scripts/decode.py`, `scripts/count.py`,
  `scripts/mk_validation.py`: run from this folder with `python scripts/<name>.py`. `solve.py` needs
  /usr/share/dict/words.
- `verification/`: held-out test H1 (protocol, frozen files, manifest, FreeTSA request and reply, certificates,
  result). Run once; do not rerun `measure`. `tools/holdout/check.py` does not read this result format; the order
  rests on the `.tsr`, which verifies with `openssl ts -verify` against the certificates in the folder.

## Doubt review, 20 December 2026

The fourteen doubtful places listed under Transcription doubts were reviewed on the full Clements scans (native resolution, about 4,000 pixels wide). A blind AI reader of ours (Claude Opus 5.5), given only crops with the place boxed and no transcription, key or reading, built an exemplar sheet of Musty's own signs from clear places and called each place sign by sign; the comparing agent (Claude Opus 5.5) called each place too; both sets of calls were frozen by sha256 before they were compared. No person has looked at them.

- **Settled, count changes:** 8y (p3 l7) is a complete 8 (my); the fifth sign of B26tzş (p7 l10) is a cursive z (Beltz's); the first sign of P59d52ş (p2 l9) is Musty's capital P (Purdue's). 819 -> 822 of 828.
- **Settled signs, sense still open (no change to the count):** le19st (p2 l4: Learst, a name after "miss", not identified; the t has its bar), f928ch (p8 l15: french, "on a french", meaning not settled), a (p4 l4) and al (p4 l16), legible but not explained, and the wavy line of p12 l2 (minims, not code).
- **Image-limited (the deciding stroke is not on the scan):** the blotted 0 of p3 l21; 1t (p9 l4) and S22p (p9 l21) on the faint page 9; the first sign of G19718ş (p10 l2), whose top is crossed by a descender from the line above; the last signs of C162st (p11 l13), which touch the margin rule. Better images (or the diary itself) would decide them, not a person looking at these scans.
- **p2 l9, first sign:** the first two readers disagreed (the blind reader: l or t; the comparing agent: t, no loop). An independent checking agent then matched it to Musty's capital P in Pr21ch38g (p7 l13), and a fresh blind reader, shown only the crop and an exemplar sheet of his P, t and l, also called P (medium): a faint loop at the top opens to the right and returns to the stem, as in his P; there is no t-bar, and his l loops to the left. Two agreeing calls, so it is settled as P (Purdue's). No place in this review is left for a person. The calls of all the readers are in `verification/doubt_review_2026-12-20/`.
- Both readers call the last sign of P59d52ş and of G19718ş the hand's flat-based s, as filed.

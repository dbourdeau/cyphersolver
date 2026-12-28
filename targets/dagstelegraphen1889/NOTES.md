# E— and D.: enciphered love notices in Dags-Telegraphen, Copenhagen, May and June 1889

Status: read in part (28 Dec 2026): 10 May, 30 May and 7 June are read, 4 May in part (11 of 16 words). Four notices in one key, 89 cipher words. From the scan alone 80 of 89 words (89.9%) are
exactly what the key gives. With six doubtful signs read in context (the rule below) 86 of 89 (96.6%). The other 3
words have a clear slip of the print and are holes. Key state: recovered from the ciphertext alone. The 7 June verse
was read first in 1889: the paper printed a subscriber's solution two days later. Our reading of it agrees word for
word, and we credit that reader.

## The notices

All four stand in the same place: page 4, column 5, at the foot, just above the imprint ("Redaktør og Ansvarshavende").

| Issue | Type | Words | From the scan alone | With doubtful signs in context | Clear slips (holes) | Read before us |
|---|---|---|---|---|---|---|
| Saturday 4 May 1889 | Fraktur, 2 lines | 16 | 11 (68.8%) | 14 (87.5%), floor | 2 | no |
| Friday 10 May 1889 | roman, 3 lines | 18 | 18 (100%) | 18 (100%) | 0 | no |
| Thursday 30 May 1889 | Fraktur, 2 lines | 10 | 9 (90.0%) | 10 (100%) | 0 | no |
| Friday 7 June 1889 | Fraktur, verse of 8 lines | 45 | 42 (93.3%) | 44 (97.8%) | 1 | yes, 9 June 1889 |
| All four | | 89 | 80 (89.9%) | 86 (96.6%) | 3 | |

Not counted: the heading of 7 June, printed in clear ("Nei ikke Skrive D. men Tale."), and the closing initial "d." of
4 May and 30 May (it cannot be told whether it is in clear or in cipher; by the key it would be c.). The 4 May notice has
5 holes in 16 words and is read in part; the other three are read (see "Doubtful signs read in context").

## How the cipher works

Each letter is printed one place further on in the Danish alphabet of the time without w and without å, 27 letters:
a b c d e f g h i j k l m n o p q r s t u v x y z æ ø. Plain ø wraps round to a. To read, go one place back. `key.tsv`
has the table. Word division, stops, capitals and the line breaks of the verse are kept. Plain aa (the old spelling of
å) is written bb.

A worked line (10 May, line 1), sign by sign:

    H p e n p s h f o    m j m m f    l k ø s f t u f    h p e n p s h f o    t a e f
    G o d m o r g e n    l i l l e    k j æ r e s t e    g o d m o r g e n    s ø d e

"Godmorgen lille Kjæreste, Godmorgen søde": "Good morning, little sweetheart, good morning, sweet". In *taef* = søde the
printed a is plain ø (the wrap); in *lkøsftuf* = kjæreste printed ø is plain æ.

## What was happening

- **The paper.** *Dags-Telegraphen* was a Copenhagen daily (Mediestream lists it for 1864-1891). The four notices sat at
  the foot of the last page, where short paid notices ended (sources.tsv).
- **The notices** (Danish with the marks: `reading_<date>.md`; English: `translation_<date>.md`):
  - *4 May* (a Saturday): "Dear E, we are invited to Mrs L.'s on Sunday evening. Go up there today; there is a letter. D."
  - *10 May* (a Friday): "Good morning, little sweetheart, good morning, sweet and gracious one! Oh, if only today were
    Sunday, I would wish for nothing more. Beck."
  - *30 May* (Ascension Day; Easter Day 1889 was 21 April): "I greet you, my love, good morning (from Axel and
    Valborg). D." *Axel og Valborg* is Adam Oehlenschläger's tragedy (1810) about two lovers kept apart; whether the
    words cite it or the two sign as Axel and Valborg cannot be told (our reading).
  - *7 June* (a Friday), under the clear heading "No, not writing, D., but talking": a verse. The writer must travel
    for eight days from "my E—, my rose, my spring"; eight days seem as long as the longest year; "I shall not hear your
    voice naming me dear by name. I must travel, but my heart stays with you in Copenhagen."
- **The paper read the verse.** On Sunday 9 June 1889 (p. 3, "Et og Andet") *Dags-Telegraphen* reprinted the cipher,
  called it apparently "Volapük", and said that one of its subscribers had been "indiscreet" and had used his gift for
  reading to make it say the verse it then printed (`period_solution_1889-06-09.txt`). Its text and ours agree word for
  word; it spells *reise*, *Ei*, *Hjerte* where the key gives *rejse*, *Ej*, *hjærte*. Its reprint of the cipher has
  the same *kjh* as the notice (a slip, below).
- **Who.** Nobody is identified. "E" is the person addressed on 4 May and in the verse of 7 June. "d." closes 4 May and
  30 May, and the 7 June heading names "D."; that these are one writer is our inference. The 10 May notice ends "Beck";
  that it is a name or signature is also our inference, and whether it is the same writer is not known.

## The key

One rule for the whole alphabet, with no free choices. It was found from the cipher itself (see "How it was found"). In
the words read, 22 of the 27 cipher letters occur. Cipher c (plain b) occurs; cipher d, q, w and z (plain c, p, v, y)
are rare or absent, as the clear text has few of those letters. Their values follow from the rule.

**Precedent.** The same kind of notice, one step on in the national alphabet, was found in Swedish papers by Luca Di
Santo (GitHub: Zelozzzz) in *Aftonbladet*, 4 December 1873 (`targets/aftonbladet1873`), and by us in the weekly
*Karlshamn*, 1881-1882 (`targets/karlshamn1881`, which follows his find). His issue #3456 lists coded love notices in
Dutch and Austrian papers. The Danish writers drop w and å and wrap ø to a.

## Slips of the print

Every slip is what the paper prints; whether the writer or the compositor made it cannot be told. All are in `slips.tsv`.

| Notice | Printed | Key gives | Reading | What is wrong |
|---|---|---|---|---|
| 4 May | Lkosf | Kjnre | Kj[ær]e | o printed for ø; no stroke through the o on either image |
| 4 May | xi | vh | v[i] | i printed for j; no descender on either image |
| 7 June | kjh | jig | j[e]g | j printed for f; j on both copies, on the sharper image, and in the paper's own reprint of 9 June |

In *Kj[ær]e* only the æ departs from the key. The mark covers "ær" because `docs/_replay.py` folds away æ and ø, so a
mark on æ alone would show as unmarked.

## Doubtful signs read in context

Andrew Beling's rule of 26 Dec 2026: a doubtful sign counts as read when (1) the image limits it to a few shapes,
written down before decoding, (2) the key was established independently of the passage, and (3) only one shape makes
sense. Each is marked and listed in `slips.tsv` with kind "doubtful sign". The count from the scan alone is given first,
everywhere. Two of the six (mjhhjs, Lkaefoibxo) were moved here by the cold check ("How it was found", step 5). The repository's Conventions support this in part ("Doubtful signs are checked, not carried", 20 Nov 2026:
image, decoded text in context, independent transcription) and point the other way in part ("Only sure words count as
read", 19 Nov 2026; a second value chosen for a sign is a hole, 16 Nov 2026). The maintainers' decision
(review of #4610, 28 Dec 2026): a marked letter is a hole unless a text of the time confirms the word. The solution of 1889
confirms the two words of 7 June, so they count (44 of 45). The four words of May do not: 4 May is 11 of 16 (read in part),
30 May 9 of 10 (read, one hole, short-text floor). Together 82 of 89 (92.1%); from the scan alone 80 of 89 (89.9%).

| Notice | Printed | Shapes the image allows | Key gives | Read |
|---|---|---|---|---|
| 4 May | joxjufsfn | last letter n or u (they differ by where a hairline joins) | inviterem | invitere[t] (u) |
| 4 May | bgufø | last letter a dark blot: ø, o or e | afteæ | afte[n] (o): "søndag aften", Sunday evening |
| 4 May | mjhhjs | fifth letter j or f (a knot at x-height, a stem below, faint ink above) | liggir | ligg[e]r (f) |
| 30 May | Kjh | second letter j or f: a short stem to the first copy, a faint stem nearly as tall as an ascender to the blind copy | Jig | J[e]g (f) |
| 7 June | Døxofoef | capital D or O (in this Fraktur they differ only in the curl at the top left; the image leans to D, like the D of "Damer" on the same page) | Cævnende | [N]ævnende (O) |
| 7 June | Lkaefoibxo | fourth letter c or e (open on the sharper image, but so is the e of ejh in the same line) | Kjødenhavn | Kjø[b]enhavn (c) |

The key was fixed on the other words of the four notices, and for 7 June also by the period solution; in each place the
other shapes give no Danish word.

## How it was found

1. An AI agent of ours searched the full text of Danish newspapers in Mediestream (Royal Danish Library) for pairs of
   common Danish words enciphered by shifts and other simple rules (e.g. *kfh AND ejh* = jeg and dig one step on),
   27-28 Dec 2026. It found the 7 June verse, and the paper's solution of 9 June beside it, and the 10 May notice. It
   typed 10 May from the image and hashed it before applying the key; it typed 7 June after seeing the 1889 solution.
2. A second agent searched for single cipher words (*taoebh* = søndag, *hpenpshfo* = godmorgen, *jebh* = idag) and found
   4, 6 and 30 May in the same place on the page. It typed 4 and 30 May from the images and hashed them before
   applying the key (6 May: "Remaining gaps").
3. A third agent copied every notice from the images without the key, the sense or the first copies, and listed every
   letter it was unsure of with the shapes the image allows.
4. The copies were compared and every difference was settled on enlarged crops of the PDF scans and on the sharper
   image the Mediestream viewer serves (about 1.5 times the size of the PDF page). Settled for the blind copy: the
   capitals of 7 June (the first copy had capitalised nouns from the sense; the print has *sptf*, *xbbs*, *ebhf*, *bbs*,
   *ejo*, *satu*, *obxo*, *ikøsuf*, *ejh* in lower case), *csfx* (not esfx), *byfm* (not bhfm), *ph* (not xh), the
   commas in 10 May. Settled for the first copy: *Puuf* (P, not B: the capital hangs below the line, as P does and B in
   "Billet" on the same page does not), *uzllft* (ll, not d), *lkøsmjhife* (i, not j), long s in *hpenpshfo* and
   *xbmcpsh* (no cross-stroke). Left doubtful: the six signs above. The counts were then made again by script
   (`decode.py --check`).
5. The blind copyist then checked the finished count cold against the images. It moved *mjhhjs* and *Lkaefoibxo* from
   "settled" to doubtful signs (f/j and c/e cannot be told on either image); this was adopted, and the transcriptions
   now give the blind copy's shapes there, with the reading marked. Its count and ours now agree: 80 of 89 from the
   scan alone, 86 with context.

## Checks

- `decode.py --check`: the decryptions and counts are made again from the transcriptions and `key.tsv`; every difference
  between the key's output and the readings is marked and listed in `slips.tsv`.
- `docs/_replay.py dagstelegraphen1889 --check`: reproduces, every difference marked (80 of 89 words exact).
- `docs/_validate.py dagstelegraphen1889` (model da-modern, 364 letters, key output with the slips left in): reading
  -2.385 per letter; random keys -6.720 (z 8.8); keys fitted to shuffled text -4.174 (z 19.1); verdict pass.
- The 7 June verse agrees word for word with the solution printed in 1889 (an independent reading of the time).
- `docs/_check_reading.py dagstelegraphen1889`: clean share 0.255 (worst 4 May, 0.0). Its Danish word list is modern
  and does not know the spellings of 1889 (kjæreste, kjærlighed, skulde, faar, aar, Kjøbenhavn), the notices have
  few stops to cut sentences at, and the [ ] marks split the corrected words. We take this as a limit of the word list,
  not of the sense; the translations show the sense.

## Transcription doubts

- e/c, b/d, n/u and f/long s throughout the Fraktur notices - read: as given in the transcriptions; checked: image, decode, transcription (two copies and the sharper viewer image); at about 8 px for a short letter these pairs differ by one or two pixels. The blind reader listed them as doubtful everywhere but chose the same letter as the first copy except in the places named under "How it was found", and the key gives a word with each choice.
- long s in hpenpshfo and xbmcpsh (30 May) - read: s; checked: image, decode, transcription; written s, as all long s are; told from f by its missing cross-stroke on the sharper image (the blind copy wrote f, which gives no word).
- Puuf (7 June) - read: P; checked: image, decode, transcription; the capital hangs below the line, as P does and B in "Billet" on the same page does not; the blind copy offered B, V or P.
- uzllft (7 June) - read: ll; checked: image, decode, transcription; two tall stems on the sharper image; the blind copy read d.
- Lkaefoibxo (7 June) - read: Kjø[b]enhavn (c or e); checked: image, decode, transcription; written e as in the blind copy; open on the sharper image, but so is the e of ejh in the same line; doubtful sign read in context.
- mjhhjs (4 May) - read: ligg[e]r (j or f); checked: image, decode, transcription; written j as in the blind copy; f and j cannot be told on either image; doubtful sign read in context.
- Lkosf, xi (4 May) and kjh (7 June) - read: as printed (slips); checked: image, decode, transcription; the letters are clear on both scans and in both copies; they are slips of the print, not misreadings.
- joxjufsfn (4 May) - read: invitere[t] (n or u); checked: image, decode, transcription; doubtful sign read in context (table above).
- bgufø (4 May) - read: afte[n] (ø, o or e); checked: image, decode, transcription; doubtful sign read in context.
- Kjh (30 May) - read: J[e]g (j or f); checked: image, decode, transcription; a short stem to the first copy, a faint stem nearly as tall as an ascender to the blind copy, on both images; doubtful sign read in context.
- Døxofoef (7 June) - read: [N]ævnende (D or O); checked: image, decode, transcription; doubtful sign read in context.

## Remaining gaps

- Kj[ær]e, v[i] (4 May), j[e]g (7 June): 3 words - blocker: needs-physical-access; slips of the print, clear on both
  scans. Only the slip handed in at the newspaper office could show what was written, and none is known.
- invitere[t], afte[n], ligg[e]r (4 May), J[e]g (30 May), [N]ævnende, Kjø[b]enhavn (7 June) - blocker: needs-physical-access;
  6 words read in context; the image allows two or three shapes. A look at a paper copy of the issue (Royal Danish
  Library), or a new scan of it, could settle them on the image.

## A fifth notice, not in this folder

A fifth notice in the same place, Monday 6 May 1889, roman type, 20 words (two copies agree: *Dsix kr ea lbhgiohdmj
tü iobe ujm nfo mj m / taoebh bolgu qee sfecs f vönvaana iflsugd vated / jebhhbdj eotötalk*), is not in this folder.
This key gives Danish for three of its words only (*ujm* til, *nfo* men, *taoebh* søndag) and nothing
for the rest; no other shift does better. It may be in another key, or set from a hand the compositor could not read.
Not read; not counted here.

## Escalation

- [x] siblings: Mediestream full-text search for this cipher and its neighbours (pairs of common words under shifts of
  1-5 either way in three Danish alphabets and a-z, atbash, a vowel/consonant step and reversal; single cipher words of
  the notices), 27-28 Dec 2026. It found the five notices of 4 May - 7 June 1889 and nothing else. The library's
  machine text of Fraktur is poor, so short notices may be missed: the 4 May and 30 May notices were found only through
  one word each.
- [x] clear-pages: the paper's own solution of 9 June 1889 was found and compared with the verse. The issues of April-July 1889 were not read page by page for more notices of the series; only the
  pages named in `sources.tsv` were seen whole. This is the most likely place to find more (D. wrote on 4 and 30 May;
  the verse says the writer would be away eight days from about 7 June).
- [n/a] known-keys: no key needed; the rule was found from the letters.
- [x] print: two web searches at the write-up (28 Dec 2026) for the paper, the verse and Danish notices in cipher found nothing on
  these notices; Danish histories of the press were not searched. Only the microfilm scans were seen (PDF and viewer); a paper copy would settle the doubtful signs.
- [x] key-rebuild: complete; one rule, no free choices.
- [x] retry: each slip and doubtful sign was looked at again on the sharper viewer image.
- [ ] 6 May: tried every single shift of the 27-letter alphabet word by word; not read.

## Prior art

Searches of 28 Dec 2026: this repository's code, issues and pull requests for Dags-Telegraphen, Mediestream, Danish
notices and words of the cipher (no hit for these notices; Mediestream is cited in `targets/benedictsson1887` for other
items; issue #3456 covers Dutch and Austrian notices). The 7 June verse was read in 1889 by a subscriber of the paper
(above). Not exhaustive; Danish histories of the press were not searched.

## Sources and licence

`sources.tsv` lists the Mediestream page of each issue, its permanent id and the SHA-256 of the issue PDF used. The
Royal Danish Library shows newspapers more than 100 years old openly in Mediestream, without an account. Its page on
newspaper copyright (https://www2.statsbiblioteket.dk/mediestream/info/ophavsret-paa-aviser, read 28 Dec 2026) says that
material out of copyright may be copied, sent and shared freely, and that the user is responsible for making sure it is
out of copyright. These issues are from 1889. No image is stored in this folder, following the repository's practice;
the links in `sources.tsv` open the pages.

## Files

For each notice (`<date>` = 1889-05-04, 1889-05-10, 1889-05-30, 1889-06-07): `transcription_<date>.txt`,
`decryption_<date>.txt` (the key's output, not corrected), `reading_<date>.md`, `translation_<date>.md`. For all:
`key.tsv`, `slips.tsv`, `sources.tsv`, `period_solution_1889-06-09.txt` (the paper's 1889 solution of the verse, kept as
printed), `decode.py`, `replay.py` with `replay.tsv` and `replay.json`, `validation.tsv`, `SHA256SUMS.txt`.

## Credit

The 7 June verse: first read by an unnamed subscriber of *Dags-Telegraphen*, whose solution the paper printed on 9 June
1889. Andrew Beling, with AI agents, 27-28 December 2026: finding of the four notices, transcriptions, key, readings of
the three May notices, the second reading of the verse, translations and notes. The first copies, the searches and the
readings are by Claude Opus 5.5 agents; the blind second copy and the recount by a Claude Opus 5.5 agent that had not
seen them. No person has compared the letters with the scans. The search method and the cipher family follow Luca Di
Santo's Aftonbladet notice of 1873.

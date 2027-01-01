# malen1615: Jean-Baptiste van Male, London, to his brother Abraham: two letters partly in cipher, 1615

Status: **read**
Key state: recovered
Method: key recovered from ciphertext-only.

Catalogue: 2532. Until now this entry had the drost of Steenbergen as the writer. The writer is Jean-Baptiste van Male, agent of the Archdukes in London, and the recipient his brother Abraham, drost of Steenbergen; the identification is Mark Vladimir Prizmic's ([preprint](https://zenodo.org/records/24182494)). The folder keeps its name. The new files end in `_full`; those of November 2026 keep their names, among them `key_frozen.tsv`. No scans are in the repository.

- Letter 1, 28 December, no year, Gelders Archief, Arnhem, 0372 Huis Ammerzoden, inv. 52, scans 1-3: 159 of 167 cipher words, read
- Letter 2, 21 October 1615, Gelders Archief, Arnhem, 0372 Huis Ammerzoden, inv. 52, scans 5-7: 92 of 93 cipher words, read

251 of 260 cipher words (96.5%), 1245 signs. A word with a supplied, corrected or doubtful letter is a hole.

## The key

`key_full.tsv`: the 23 signs of `key.tsv` and two more. B, like the v but with curled arms and no bar on top, is w (*Wesel, wel, wachten, wonder*). J, a long slanting stroke between two short ones, is z (*voz, demanderez*).

## What changes in letter 1

60 and 59 do not let themselves be *couyonner* (made fools of), not *couronner* (crowned), by 68. The town is Wesel, not Rees. *Anhot* is Anholt and *chieges* are sieges; the spelling is his. The two heavy signs taken for codes in November are a blot and a crossing-out.

## The code numbers

59, 60 and 68 are open. The contributor suggests the King of Spain for 59 ("sa Mageste 59", with an ambassador) and the Dutch States for 68. Suggestions only.

## Dates

Letter 2 is dated 21 October 1615, but says that the brother's letter came "le 27e". That fits only with two calendars, or if 27 is a wrong reading of the clear script. Letter 1 has no year; the contributor thinks of December 1614.

## Checked in the review (31 December 2026)

The key with the two new signs was applied to the new copy: the output is the contributor's on every line. The code numbers count as holes; without them letter 1 has 159 of 163 and letter 2 all 92. `python decode.py` applies `key_full.tsv` to `transcription_full.txt`; `docs/_replay.py` compares the result with the reading.

Not checked: the scans, so his changes to the first copy stand as his readings; the calendar of Venetian papers that he quotes. No person has checked the signs or the reading.

## Transcription doubts

- *fai[c]t*, *differen[t] [n]e*, *d'[a]rmes* (letter 1, foot of page 1) - read: holes; checked: image (contributor), decode; evidence: too faint
- the single w of *Wesel* (letter 1) - read: w; checked: image (contributor), decode; evidence: it could be the v with its bar left out

## Remaining gaps

- the code numbers 59, 60 and 68 - blocker: open-codes; five places
- four faint signs - blocker: illegible; foot of page 1 of letter 1
- year of letter 1 - blocker: workable; the news in the letter against dated events

## Escalation

- [x] siblings: all scans of inv. 52
- [x] clear-pages: the clear script read by the contributor
- [x] known-keys: none known
- [x] print: Prizmic's preprint; no edition found
- [x] key-rebuild: 25 signs
- [x] retry: both letters copied and read again

## Credit

jairemanuels, with an AI agent: new copies of both letters, two signs added to the key, the full reading and the translation. Issue [#5686](https://github.com/dbourdeau/cyphersolver/issues/5686), CC BY 4.0.

## Earlier record

The notes of 12 to 24 November 2026, kept as written. They have writer and recipient the wrong way round, and the readings named under "What changes in letter 1" are out of date.

Gelders Archief (Arnhem), 0372 Huis Ammerzoden, inv. nr. 52: two letters, 8 scans (NL-AhGldA_0372_52-0001 to -0008).
Permalink: https://proxy.archieven.nl/0/69A9B00BC5F844C596AD986F5A60678C (archieven.nl viewer). No scans in git.

Status then: in progress (not yet written up). Letter 1 read in part, letter 2 decoded, not read (12-13 Nov 2026); the
Dutch passages of letter 2 are not transcribed and escalation steps remain open (see the end of this file).
Next step (24 Nov 2026 write-up pass, no page): transcribe the Dutch cipher passages of letter 2 (scans 5-6, archieven.nl tiles) in two passes and read them with key.tsv.

### Documents

| doc | scans | date | language | cipher | state |
|---|---|---|---|---|---|
| malen1 | 1-3 | "28e de Xbre" (no year; the inventory gives 1615-1619) | French | opening word, 3 lines at the foot of p. 1, 26 lines on p. 2 (clear words between), place name on p. 3 | read in part |
| malen2 | 5-8 | 21 October (from the catalogue entry, not checked on the scan) | French opening, then Dutch | about 14 lines on p. 1 and 5 on p. 2 | decoded, not read |

The two letters have the same writer, the same recipient and the same key, so they go in one target folder.

### System

Letters are replaced by invented signs (Greek-like letters and figure-like signs), with a few homophones. Word breaks
are mostly kept. We found 23 signs: a L; b F, U; c W; d Z; e D, O; f N; g M (two joined o's); h Q; i/j P;
l C (cursive x); m I; n E; o Y; p G; q K; r T, V; s X (straight x); t H; u/v A; y R. We did not find k, w, x or z.
Some numbers are written as figures inside the cipher: 3 distinct numbers with 4 occurrences in letter 1 (60 once,
59 twice, 68 once) and, in the part of letter 2 transcribed so far, 59 once. They look like code numbers for persons
or powers and are not identified (`de la mageste 59`, `l'ambassadeur de 59`). Letter 1 has 781 cipher signs
(5 unread, 2 `&`), letter 2 so far 179 (`scripts/signs.py`).

### Key source

There is no key, no gloss and no clear copy on any of the 8 scans. We found the key ciphertext-only on letter 1,
p. 2. The clear word `Monsieur` comes before a 12-sign word with the pattern of `lambassadeur`: one sign at
positions 2, 5 and 8, and a doubled sign at 6-7. That gave a, s, d, e, u, r, m and b. The words `aultre`, `faict`,
`qu'ils`, `laisseront` and `nous` gave the rest. The key was frozen as `key_frozen.tsv` after p. 2 (L05-L32).
`key_frozen.tsv` has 23 entries, one per sign, under two comment lines; `key.tsv` is the same file, because no value
was changed after the freeze.

### Held-out test

See `heldout.md`. Letter 1 pp. 1 and 3 and the first eight cipher lines of letter 2 were transcribed after the
freeze. With the frozen key, 54 of their 58 words come out as French words that fit the context. One is wrong
(`voy` for `vos`) and 3 are holes from faint signs, so 54 of the 55 legible words (98%) decrypt correctly.

### Transcription

Pass 1 of p. 2 (`transcription_malen1_pass1.txt`) was made from 1.5x crops before any value was tried. It merged the
straight and the cursive x, the two hooks, and the single o and the joined oo. Pass 2 (`transcription_malen1_pass2.txt`,
reconciled as `transcription_malen1.txt`) separates them by shape on fresh 1.5x-1.6x crops. Pass 2 was made after
the first key hypothesis, so that separation is not blind. Pages 1 and 3 have one pass only. An independent blind
transcription is still needed.

### Reading (letter 1)

The reading is in `reading_malen1.md` and the English in `translation_malen1.md`. `scripts/check_marks.py` rebuilds
the decryptions from the transcriptions and the frozen key and checks that every departure is marked: PASS.

Letter 1 has 165 cipher words. 154 are verbatim from the signs (93.3%). 3 have a marked repair (`d'{i/h}ollande`,
`donnera{+i}en{+t}`, `{-m}aultres`), 3 are guesses (Rees, Anholt, sieges) and 5 are holes (faint signs and the two
`&` signs). No word comes from a gloss. The share is below 95%, so the state is `read in part`.

We ran Dan's checker (`docs/_check_reading.py --file`, origin/main of 12 Nov 2026). On the running text of letter 1,
13 of 17 sentences are clean (0.765). The whole reading file scores 0.606, because its marked block counts the line
ids and the marks. `decryption_malen1.txt` scores 0.531, because its words run together.

Content: Van Malen thanks his brother for good news. He thinks the Jülich dispute will be settled only by arms. He
calls it a mistake to think that 60 or 59 will let themselves be crowned by 68 out of regard for their
confederation. "They" threaten to break the truce, but "we" do not tremble: let them begin, our camp waits for
nothing else. He expects little difficulty over the restitution of the town of [Rees]. He calls the reports of the
embassies of the baron [Anholt] inventions of "those gentlemen of Holland", and says the [sieges] are indeed made in
the name of His Majesty 59. He also mentions the league of the marquis of Brandenburg and others, errands done with
the Spanish ambassador, and a safe-conduct and letters of recommendation. The date line reads "De Londres le 28e de
Xbre": the place name is in cipher and decrypts as `londres`. No historian has checked this reading, and we do not
date the letter more closely here.

### Letter 2

Only the first eight cipher lines (scan 5, the French opening) are transcribed, in one pass from 1x crops, and
decrypted: "... laquelle j'ay communicque a monsieur l'ambassadeur de 59, qui a este aussi fort aise d'avoir vo{y/s}
bonnes nouvelles. ... 12 florins par mois a la personne que dictes, pourveu qu'il nous chasque huict face avoir ses
nouvelles. Voire il promet de luy bailler ... jours". `reading_malen2_partial.md` gives this as a working text, not as
a reading. The Dutch cipher passages (lower on scan 5 and on scan 6) are not transcribed. A first look at them shows
Dutch words (`dat`, `hem adviseren dat hy`), so the same key applies.

### Decrypt audit, 16 Nov 2026

The decrypt audit (`research/decrypt_audit/`) re-applied `key.tsv` to the transcriptions and compared the result with
the published texts. It reported 51 of 229 words departing (letter 1: 45 of 197; letter 2: 6 of 32), with the commonest
replacement "the key gives a, the reading has l" (8 times in letter 1, 4 in letter 2).

All the departures it lists come from how the audit script read the files, not from the key or the reading:

- The line labels. Each transcription line starts with `L01:`, `L02:` ... and `L` is also the code of the sign valued
  a. The script decrypted the label as a sign (a) and met the same label, folded to l, in the reading. Every one of the
  "a for l" cases sits at the start of a line (example: `confederation[a]cestungabus` against `confederation[l]cestungabus`
  at L07).
- The clear script. The clear words kept in `<...>` in the transcription (`<quasi vero>`, `<de>`, `<60 ou 59.>`) were
  run through the key tables letter by letter (example: `<de>` gives `en`, `<quasi vero>` gives `hbumrnie`). The longer
  mismatches in the samples are all of this kind.

Check made with a separate read-only decoder written for this audit (23 signs from `key.tsv`, labels and `<...>` left
alone): it reproduces `decryption_malen1.txt` on 31 of 33 lines and `decryption_malen2.txt` on all 8 lines; the two
differing lines (L22, L29) differ only in that the decryption file prints `?` for the `&` sign. With the marks of the
marked block of `reading_malen1.md` undone ({x/y}, {+a}, {-a}, [?guess=mech], [...]), the block gives the same letters
as the decrypt on all 33 lines. So no sign value is missing from `key.tsv` and no letter of the marked block departs
from the key without a mark.

One point outside the marked block: the running text of `reading_malen1.md` prints `d'Hollande` without a mark, where
the signs give `diollande` and the marked block has `d'{i/h}ollande`. The other repairs are bracketed in the running
text (`donnera[i]en[t]`, `fai[c]t`); the dropped letter of `{-m}aultres` is not shown there. Reading files were not
changed.

Nothing was changed in the key, the transcriptions or the profile's file list. The audit figures are therefore the
same after as before (51 of 229), and they will stay so until the audit script skips line labels and `<...>` clear
script. Not checked here: the signs against the images.

Marked on 16 Nov 2026. One place in `reading_malen1.md`, running text: `d'Hollande` is now `d'[H]ollande` (the signs
give `diollande`); no letter of the text was changed. One header line was added above the running text saying what
`[x]` and `[...]` mean there and that the `m` dropped in L14 is not shown in it; that dropped letter is left unmarked
in the running text because a bracket would have to print a letter the reading omits (it is marked `{-m}` in the
marked block). The marked block was already complete and was not touched. `research/reading_audit/v2_score.py` (fr):
hole rate 0.068 before, 0.070 after; explicit holes 0.833 (55/66) before, 0.843 (59/70) after (the added header line
is counted as text). With the audit script's later change (line labels skipped) it reports 8 of 162 words departing
for letter 1, one unmarked gap, which is clear script (`<sans>`, `<Et m'a>`) run through the key.

### Remaining gaps

- Letter 2 Dutch passages (scans 5, 6) - blocker: not-attempted; to be transcribed in two passes and read with the
  same key.
- Letter 1: an independent blind transcription - blocker: not-attempted; the X/C, Y/R and O/M splits were made with
  the key in mind.
- Letter 1: faint signs at the right edge of p. 1 (L02-L04) - blocker: illegible; faint on the image at full size.
- Letter 1: the two heavy `&` signs (L22, L29) - blocker: open-codes; not in the alphabet, may be code signs.
- Letter 1: the guesses `reses` (Rees?), `aneot` (Anholt?) and `ciieges` (sieges?) - blocker: not-attempted; not
  checked against other sources.
- The code numbers 59, 60 and 68 - blocker: open-codes; not identified.
- The year of either letter - blocker: not-attempted; the inventory gives 1615-1619.
- Clear script of letter 1 - blocker: not-attempted; read only to place the cipher. Points raised at the
  independent review, not yet checked on the image: `je pense qu'il n'aurat de la difficulte` is translated "there will be no
  difficulty", which depends on the clear words; `Et m'a faictes la moindre doubte` may be `Et n'en faictes ...`;
  `practiques des de ces messieurs` has a doubled article (clear `des` before cipher `de ces`).

### Independent review (13 Nov 2026)

An AI language-model agent that had not worked on the solve checked the files. It copied seven lines (L03, L04, L07,
L14, L18, L19, L33; about 200 signs) from the scans by shape before opening the transcription and found no
value-changing disagreement (one D/O doubt in L07, both e). It reproduced `check_marks.py`, the held-out result and
the reading checker (13 of 17 sentences clean on the running text), and read the reading against the translation.
It graded letter 1 B, `read in part`, and kept letter 2 at `decoded, not read`. It found one error, fixed here: the
header of `key_frozen.tsv` named the wrong freeze range (L05-L14). This is not a second blind transcription.

### Prior art (checked 12 Nov 2026)

We ran two web searches: "van Malen" Bautersem Steenbergen drossaard 1615, and Huis Ammerzoden archief "van Malen"
brieven geheimschrift. Neither found an edition, study or decipherment of these letters. The catalogue vetting of
11 Nov 2026 found nothing in DECODE, Cryptiana or the HistoCrypt papers. We did not check printed inventories of the
Ammerzoden archive beyond the online inventory note.

### Images

The scans were fetched on 12 Nov 2026 through the archieven.nl viewer in headless Chromium (`scripts/fetch_scans.py`).
The viewer loads Zoomify tiles from preserve2.archieven.nl. We fetched those tiles one request at a time and stitched
them at full size (2904x4080 and 3000x4097). The IIIF image URLs in the manifest answer "Geen rechten", and we did not
use that route.

### Method and credits

WAINUT (lccompany) set the task. AI language-model agents transcribed the letters, found and froze the key, ran the
held-out test and made the reading. No human palaeographer or historian has checked the text.

### Escalation

- [x] siblings: all 8 scans of inv. 52 opened; letter 2 uses the same key; other inventory numbers of 0372 not opened
- [x] clear-pages: all 8 scans viewed; no decipherment, gloss or clear copy of the cipher passages on them
- [x] known-keys: no known key of this writer or archive; DECODE and Cryptiana searched in the vetting of 11 Nov 2026
- [ ] print: two web searches only; printed inventories of the Ammerzoden archive not checked
- [x] key-rebuild: key rebuilt ciphertext-only, all 23 signs valued; the code numbers 59, 60, 68 and the `&` sign open
- [ ] retry: faint signs of L02-L04 not retried beyond the first crops; letter 2 Dutch passages not transcribed

### Integration check (13 Nov 2026)

- Reproduced: `scripts/check_marks.py` PASS (154 of 165 words verbatim, 3 repairs, 3 guesses, 5 holes), `signs.py`
  (781 and 179 signs), `_check_profile.py` valid, `_check_reading.py` as quoted in the PR. An independent decoder written
  from `key_frozen.tsv` reproduces `decryption_malen1.txt` on all 33 lines.
- Images: scan 2 fetched on 13 Nov 2026 (Zoomify tiles, one request at a time). The line layout, the word counts and the
  clear words of L07-L10 agree with the transcription; signs are not separable by eye at that scale between the paired
  shapes (X/C, Y/R, D/O), so no sign-by-sign blind comparison was made. The X/C, Y/R and O/M splits stay the open gap.
- Strict share: 154 of 165 = 93.3% (the contributor already counted strictly). With the 4 unresolved code-number
  occurrences (60, 59 twice, 68) counted as holes it is 154 of 169 = 91.1%. Letter 2 has 8 of about 19 cipher lines
  transcribed, so the whole target is lower. Class: read in part.
- The held-out test is ordered by the contributor's record (single commit); the freeze header names L05-L32, and the
  X/C split in the held-out lines was made with the key in mind (stated in `heldout.md`).
- Duplicates: no other target covers Gelders Archief 0372 inv. 52 or the Van Malen letters.
- The Dutch cipher passages of letter 2 and a blind transcription are workable, so the target stays in progress with
  no page.

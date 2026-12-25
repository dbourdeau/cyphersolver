# Gustav III to Duke Karl, Camp at Likala, 6 July 1789: field apostille in a three- and four-digit nomenclator, with its decipherment and the king's cipher memorandum (Riksarkivet K 368)

Stockholm, Riksarkivet, *Kungliga arkiv, Hertig Karl d.y.*, SE/RA/710003/03/010/K 368 (image series A0073763, Public
Domain Mark), fols 316-321 (images 00322-00327):

| fol. | image | what |
|---|---|---|
| 316-317 | 00322-00323 | Ex. 1 of the apostille, signed *Gustaf*, eight cipher blocks C1-C8 in clear text (pencil segmentation) |
| 318 | 00324 | Duke Karl's chancery decipherment of the eight blocks, numbered 1-8 |
| 319 | 00325 | the king's *Promemoria* on the cipher (3, 7, 37, 73 are blind; do not begin or end a ciphered span with a word guessable from the clear text; the words stand in alphabetical order) |
| 320-321 | 00326-00327 | Ex. 2, the duplicate original, unsegmented |

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1557, 9 Dec 2026**, Zenodo 10.5281/zenodo.25002859
(downloaded 9 Dec 2026, SHA256SUMS checked; PDF report not copied). Files in `contributor_kvant/`; `transcription.txt`,
`reading.txt` (decipherment of fol. 318 inside ⟦ ⟧ with the clear text around it), `translation.txt` (his) and
`contemporary_318.txt` are built from them.

## What was checked here (round 28, 9 Dec 2026)

- Fol. 318 opened on the IIIF image: the eight numbered blocks read as he transcribes them, including in block 2 the struck
  *även debarquerat i lictet hamnar en någre* and the replacement *även debarquera i Simva hamn en någre troupper*.
- 343 groups in his transcription (291 three-digit, 52 four-digit 0xxx); no key is in the file or the deposit, so nothing
  can be replayed.
- His correction of block 2 to *i sielfva hamnen* ("in the harbour itself") from 125 466 231 614 974 233: 125 = i is
  confirmed by C7 (*i ryggen*) and C8 (*i porkala*), 974 = hamn by C1 (*Fredicshamn*); 466 = si fits C6 (*sin station*); 231
  and 614 occur only here. The reading makes sense where the clerk's does not, but it rests on values attested once, so the
  two words are marked as supplied in `reading.txt` (holes).
- Read share 0.979: 145 cipher words, 142 of them read, 3 holes (`research/reading_audit/v10_relabel.py`); his figure 142/142 counts the corrected
  words as read.

- Originals spot-checked on the IIIF images (round 28, full-resolution crops): Ex. 1 (00322) C1 and the first two
  continuation lines of C2, including 125 466 231 614 974 233 (the last figure of 231 sits under a pencil stroke), and Ex. 2
  (00326) C1 and the C2 line with 125466231614974233 written unbroken: every group agrees with `transcription.txt`.

Outcome: **read from existing decipherment**, class read, key none.

## The key, rebuilt by Jacob Houtrouw (issue #3821, 25 Dec 2026)

Both originals copied blind: 343 of 343 groups the same. Set beside the words of fol. 318 they give 154 numbers (`key.tsv`), and every number that comes back has the same value each time; the review checked this by script against `transcription.txt`. The list is alphabetical inside each class: signs 102-112, letters 117-148, syllables 154-499 and 610-649, endings 659-690, syllables with å, ä, ö 808-838, words 859-993 and on from 0006 to 0097, then 0503-0520. 81 numbers occur once; there the order is the only control.

- **C2.** 231 stands two places before 233 *en* (236 *er*, 238 *ett*), so it is *el*; 614 stands between 610 *up* and 616 *vi*, 617 *vo*, so it is *va*. That gives *i si-el-va hamn-en*, as Viktor Kvant read it. The words stay marked as supplied and the count is unchanged.
- **C6.** The code has 212 139 238 917 137 298 128 164, *de-t ett detachement s-ki-ck-as*, without the plural sign 109: one detachment, where the clerk wrote "dett Detachements".
- **46? in C5** is *sv*, 468 or 469 by the order.
- No group begins with 3, 5 or 7, which fits the blinds that the memorandum describes.

## Prior art

The decipherment on fol. 318 is of the time. No edition of Gustav III's apostilles to Duke Karl (1789) was searched; his
DECODE check (no hit) is his record. The historical setting (Svensksund, Porkkala, Rayalin) is from his notes and not
checked here.

## Remaining gaps

- block C2: *i sielfva hamnen* against the clerk's *i Simva hamn en*; 231 and 614 occur nowhere else - blocker:
  no-key-material; the rebuilt key supports *sielfva hamnen* by its order only; no key of the time in the file
- the third digit of 46? in C5 (in the binding on both originals) - blocker: illegible; the decipherment gives the word

## Escalation

- [x] siblings: both originals and the decipherment used; K 368 not searched further for a key.
- [x] clear-pages: fol. 318 is the decipherment.
- [ ] known-keys: a key of Gustav III's field nomenclator of 1788-1790 (Riksarkivet chiffer collections) not looked for.
- [ ] print: not searched.
- [n/a] key-rebuild: needs more text in the same key.
- [n/a] retry: nothing unread apart from C2.

## Transcription doubts

- 46? (C5) - read: 46?; checked: image (Ex. 1, image 00323, here: 165 then 4 at the gutter, the rest in the binding), decode (the decipherment gives *Svälta*), transcription (both originals, his record)
- block 2 of fol. 318 - read: as transcribed; checked: image (here), decode (the replacement reads with the code except *Simva hamn en*, see 231); struck words and replacement as he gives them
- the two originals (1,080 digits) - read: as transcribed; checked: transcription (his comparison of Ex. 1 and Ex. 2, 0 differences), image (C1 and three lines of C2 on Ex. 1 and Ex. 2, here), decode (the decipherment of fol. 318 matches the blocks); the rest not checked on the image here
- 231 (C2) - read: 231; checked: image, decode, transcription (both originals); on Ex. 1 the last figure sits under the pencil stroke, Ex. 2 has 231 unbroken; the clerk read *Simva* here

## Credits

Viktor Kvant (Precatio), with AI agents: found the file; transcription of both originals, the decipherment and the
memorandum; the reading of block 2; translation.

## Sources

- Riksarkivet A0073763, images 00322-00327: `https://lbiiif.riksarkivet.se/arkis!A0073763_00324/full/max/0/default.jpg`
- Viktor Kvant, *King Gustav III's Field Apostille at Likala (6 July 1789) and Autograph Cipher Promemoria*, Zenodo,
  9 Dec 2026, doi:10.5281/zenodo.25002859.
- Issue #1557: https://github.com/dbourdeau/cyphersolver/issues/1557

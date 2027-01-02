# Catalogue 9565 · Nikolaev to Sevastopol, radiogram of 28 December 1920, keyword ДУБИНУШКА

Status: no write-up. The Polish bureau deciphered this message and translated it on 3 January 1921 (I.301.8.632/9 p. 26).
Here 13 of 22 cipher words read as the figures stand (59%), measured on `reading.md`.

## The document

Handwritten Hughes copy no. 673 of 29 December 1920, CAW-WBH I.301.8.665, part 1, PDF p. 114 (folio 53), taken down by
Station 5 at 08.00. 49 groups of six figures between Russian words in clear. The catalogue reads the message number as
447, the contributor as 477; not settled here.

## The bureau's translation (issue #5400, 30 December 2026)

Craig Vander Galien, with Google Gemini and Claude, found the bureau's Polish translation no. 1245, dated 3 January 1921 and
signed Kowalewski: CAW-WBH I.301.8.632, part 9, [PDF p. 26](https://web.archive.org/web/20200703164713id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_632_9.pdf#page=26). The review did not see this scan (on 30 December 2026 the archive's site did not resolve and the Internet Archive refused requests); the Polish text is quoted from the issue.

- The message went from Nikolaev to Sevastopol. The clear word at the start is the address, not the place of sending.
- "Icebreaker" is right: *statek do łamania lodu "Hajdamak"*. So are есть, доставки, марганцевой and пароходе.
- The sender asks whether the ship can be sent to Nikolaev at once.
- The number is 3303/op/948/sz. It is signed for the head of the administrative section by Stiepanow, and by the military
  commissar Mostyka (Polish spellings).
- The bureau's text leaves out Одесском and "by water to Odessa". Both rest on the cipher here; в Одессу is exact.

A Polish translation does not give the Russian word letter by letter, so the damaged words stay holes in the count.

## Key

Subtract the additive given for each group in `transcription.tsv` (whole six-figure numbers); the remainder is three
pairs 01-29, read in the table of `key.json`, built from the keyword ДУБИНУШКА by the Polish cipher bureau’s rule (see
`targets/moskva1920`). The additives 128732 and 237821 are those of catalogue 12220 (`moskva1920`, keyword МОСКВА, five
days earlier); they start again after every passage in clear. A group ending in 3333 carries one letter: its first two
figures minus the first two of the additive. `python decode.py` writes `decryption.txt`, the unedited output.

## Control

The review (25 December 2026) rebuilt the table and got the contributor’s letters for all 49 groups. 134 of 141 pairs
fall in 01-29. It tried 7,146 other Russian words as the keyword with its own four-letter model: ДУБИНУШКА comes first
(-1.430; next прапорщик -1.515; mean -1.720, sd 0.084). The contributor’s larger search (505,930 words) gives the same
first place with a wider margin; it was not run again.

## Reading

`reading.md` and `translation.md`. The cipher runs on from the clear words: сведениям | Одеском | окружном отделении;
для | доставки. “Icebreaker” rests on a garbled stretch (лб·чкол); the bureau's translation confirms it.

## Remaining gaps

- Nine garbled words - blocker: workable; the figures have not been compared with the scan by a second reader, and no
  second reception was searched for.
- Some clear words, among them прошу ... на ли срочна - blocker: workable; the sense is known from the bureau's translation.

## Escalation

- [x] siblings - additives shared with catalogue 12220; the bureau's Polish translation found (issue #5400).
- [x] clear-pages - clear words on the sheet read in part; no decipherment on it.
- [x] known-keys - the table of `moskva1920` does not read it.
- [ ] print - not searched.
- [x] key-rebuild - keyword search, repeated by the review.
- [ ] retry - scan check of the garbled groups.

## Credit

Tarruck Wheeler (issue #3617, CC BY 4.0 for the transcription, reading and translation): keyword, transcription and
reading, with Claude (Anthropic). Craig Vander Galien (issue #5400): the bureau's translation. The Polish cipher bureau of 1920: the additive 128732 and the table rule. CAW-WBH: the
scan (not licensed with this folder).

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Sevastopol, CAW-WBH, I.301.8.665/1, p. 114, 28 December 1920](https://www.ww1ciphers.com/m/4018) (his count: 48 of 49 (deciphered)). 73% of his words stand without brackets; our key on our transcription gives 32% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (read in part).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Sevastopol, CAW-WBH, I.301.8.665/1, p. 114, 28 December 1920](https://www.ww1ciphers.com/m/4018). 69% of the words of his text stand without brackets. Our own key on our own transcription gives 33% letter for letter. State kept.

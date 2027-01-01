# calles1927: eight telegrams in the "clave Relaciones", President Calles's office to Arturo M. Elías, New York, January to March 1927

Status: read in part. The telegram of 29 January (catalogue 11831) has its clear draft in the same file. Seven more telegrams of the same key had no reading: 246 of 272 words are read (90.4%); a word with a supplied letter counts as a hole.
Key state: recovered, one table of ten rows ([table.tsv](table.tsv)).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The seven telegrams of issue #3651

Archivo Plutarco Elías Calles, file "Elías, Arturo M. (1926-1927)", scans at El Colegio de México: [CFCE_2141](https://repositorio.colmex.mx/concern/archival_documents/ht24wp618), [CFCE_2142](https://repositorio.colmex.mx/concern/archival_documents/m613n2563), [CFCE_2143](https://repositorio.colmex.mx/concern/archival_documents/vx021j773). The file name gives the number of the scan file and the PDF page.

| Telegram | Date | Key word | Letters | Words read | State | Texts |
|---|---|---|---|---|---|---|
| [cfce-2141-p05](transcriptions/cfce-2141-p05.txt) | 18 January 1927 | KARENO | 81 | 11 of 12 | read | [Spanish](readings/cfce-2141-p05.md), [English](translations/cfce-2141-p05.md) |
| [cfce-2141-p28](transcriptions/cfce-2141-p28.txt) | 29 January 1927 | KARETO | 75 | 11 of 14 | read in part | [Spanish](readings/cfce-2141-p28.md), [English](translations/cfce-2141-p28.md) |
| [cfce-2142-p10](transcriptions/cfce-2142-p10.txt) | 15 February 1927 | KAROTE | 55 | 7 of 7 | read | [Spanish](readings/cfce-2142-p10.md), [English](translations/cfce-2142-p10.md) |
| [cfce-2143-p24](transcriptions/cfce-2143-p24.txt) | 9 March 1927 | AKRETO | 195 | 29 of 29 | read | [Spanish](readings/cfce-2143-p24.md), [English](translations/cfce-2143-p24.md) |
| [cfce-2143-p25](transcriptions/cfce-2143-p25.txt) | 9 March 1927 | IKATRE | 85 | 13 of 13 | read | [Spanish](readings/cfce-2143-p25.md), [English](translations/cfce-2143-p25.md) |
| [cfce-2143-p33](transcriptions/cfce-2143-p33.txt) | 19 March 1927 | LITORA | 61 | 10 of 11 | read | [Spanish](readings/cfce-2143-p33.md), [English](translations/cfce-2143-p33.md) |
| [cfce-2143-p35](transcriptions/cfce-2143-p35.txt) | 19 March 1927 | ORTALI | 898 | 165 of 186 | read in part | [Spanish](readings/cfce-2143-p35.md), [English](translations/cfce-2143-p35.md) |

`python decode.py --check` deciphers them again with the table.

### The table

A telegram ends with a six-letter word sent twice. Its first letter names the row of the clear letters; the other five name the rows from which the five letters of each group are taken, in the same column. In TOKAXI the clear row is T and the cipher rows are O, K, A, X, I: these are the five alphabets below, and all 67 cells agree. The ten rows are one mixed sequence, `DWLCSXKJOUHYZFVMBPIENRTGQA`, slid to ten places; row A has two pairs exchanged and row T has exchanges among thirteen letters. Feng-Yi (Hamilton) Wang found this structure first, from five alphabets only (issue #3557); the 63 cells predicted there are all right.

### How the table was found

By Jacob Houtrouw with Claude, from sixteen other telegrams of January to March 1927 whose office decipherments survive in the same files. A first version, sealed before the test, gave 113 of 116, 103 of 105, 133 of 134 and 237 of 244 letters of four glossed telegrams it had not seen. One of the four (ROTAKE) replaced KARETO, which the sealed plan had named and which has no clear text. The seven telegrams above were not used.

### Doubts

- 31 letters differ from what the word needs; the contributor checked each on the enlarged scan. Most look like misread handwriting (U or G for Q) in the typed copy.
- The review counts 272 cipher words, the issue 274; the 26 words with a supplied letter are the same.
- 2143, p. 33: a pencil note on p. 31 gives the text in abbreviations. The contributor saw it after the reading.
- 2143, p. 35: the group FJNMZ (PARAJ) is typed twice and read once.

## The telegram of 29 January to New York (catalogue 11831)

FAPECFT, Archivo Fernando Torreblanca, Fondo Álvaro Obregón, [UNM item 7084, PDF p. 21](https://econtent.unm.edu/digital/api/collection/fapecft/id/7084/download#page=21) (catalogue 11831). File copy of telegram SPA-1027. The scans are linked, not copied.

[Transcription](transcription.txt) · [draft](period_draft.txt) · [key](key.tsv) · [key output](decryption.txt) · [Spanish](reading.md) · [English](translation.md) · [check](verify.py)

## What it says
Elías is to send the lawyer Frueauff to San Francisco for 4 February, to get in touch with General Obregón, in absolute secrecy. Elías answered in clear on 31 January (p. 35): Frueauff leaves the next day and will be in San Francisco on the evening of the fourth.

## The draft
Page 18 is Obregón's telegram of 28 January. The draft is written in pencil under it. Blue strokes stand over the letters and red strokes cut the text into fives. The contributor counts 121 blue strokes for 121 letters, and 21 of the 24 red strokes exactly at the group ends of the telegram; the review looked at the marks but did not count them.

## Key
Five alphabets in turn: letter n uses alphabet ((n - 1) mod 5) + 1. The telegram shows 67 cells of them ([key.tsv](key.tsv)); the rest came with the table of issue #3651. By the contributor's tests it is not the 1921 square of [otalora1921](../otalora1921/NOTES.md), and no single pair of mixed alphabets slides through all five rows. Issue #3557 (Feng-Yi (Hamilton) Wang, 24 Dec 2026, with Gemini) found that four rows fit one pair exactly: a plain-side order P and a cipher-side order C with cipher = C^-1(P(clear) + s) mod 26, shifts s = 0, 2, 10, 5 for alphabets 1, 2, 4, 5 (51 of 51 cells). Alphabet 3, left out of that fit, gives the same difference mod 13 in all 13 cells it can be tested on (9 at shift 25, 4 at 25 + 13: clear F, G, T, U). Reproduced in the review of #3557 with the issue's script on this key.tsv. It describes the cells the telegram shows; it adds no letter to the reading. Issue #3651 confirmed the further cells the issue proposed and explained TOKAXI (above).

## Test
`python verify.py`. The draft fits all 121 letters without a conflict. With the alphabets built from letters 1 to 96 only, 18 of the last 25 letters decipher and all 18 agree with the draft. In the review, the draft set against the same 24 groups in random order gave at least 63 conflicts in 2,000 trials. The contributor sealed three plans before running them; the first two failed and the third is this one.

This proves that the draft is the text of the telegram. It is not an independent reading: the key comes from the draft, so the key output repeats it.

## Transcription doubts
- 4th letter of PHAMT - read: M; checked: image, decode; could be N
- 2nd letter of GFTHO - read: F; checked: image, decode; could be J
- 3rd and 4th letters of RLWML - read: WM; checked: image, decode; heavy ink
- 4th letter of PZAIL - read: I; checked: image, decode; could be T

## Limits
- All readers are AI models. No person has compared the groups with the scan.
- The lines of the draft were read with the telegram at hand.

## Remaining gaps
- cfce-2141-p05: {+n}o - blocker: illegible; letters typed wrongly in the file copy; the table gives another letter and the word supplies the one in { }. The handwritten cipher behind the copy is not known.
- cfce-2141-p28: {+r}egistro, {+M}éxico, s{+u} - blocker: illegible; letters typed wrongly in the file copy; the table gives another letter and the word supplies the one in { }. The handwritten cipher behind the copy is not known.
- cfce-2143-p33: H{+a}cien{+da} - blocker: illegible; letters typed wrongly in the file copy; the table gives another letter and the word supplies the one in { }. The handwritten cipher behind the copy is not known.
- cfce-2143-p35: {+e}sto, p{+u}es, co{+m}o, pre{+n}sa, teng{+o}, anunci{+o}, p{+o}r, asun{+t}os, pa{+r}tida, m{+o}mento, c{+r}eí, s{+e}, hec{+h}a, {+ú}ltimo, us{+t}ed, trab{+aj}o, s{+e}, h{+a}cer, pr{+o}pag{+a}nda, opin{+io}n, fo{+r}mado - blocker: illegible; letters typed wrongly in the file copy; the table gives another letter and the word supplies the one in { }. The handwritten cipher behind the copy is not known.

## Escalation
- [x] siblings - the 1921 square of catalogue 11828 does not fit
- [x] clear-pages - draft on p. 18, answer on p. 35
- [x] known-keys - no key in the repository fits
- [x] print - two web searches on 25 December 2026 (Calles, Elías, Frueauff, "clave Relaciones", 1927): no edition and no reading; the printed or official table was not found. Narváez, *Criptografía diplomática, política y militar en México, 1813-1926* (2019), not seen; its title ends before these telegrams
- [x] key-rebuild - all ten rows, 260 cells
- [x] retry - every differing letter was looked at again on the enlarged scan (contributor)

## Prior work
None found by the contributor in a web search on 23 December 2026, nor when the catalogue entry was made on 21 December 2026.

## Credit
Jacob Houtrouw (writing as Jake Tschakka), issue #3420: found the draft; transcription, key, reading and translation, made with Claude (Anthropic), CC BY 4.0. Lead: catalogue 11831.

Issue #3651, Jacob Houtrouw with Claude Fable 5.2 (rule, first table) and Claude Opus 5.6 (copies, table, readings, translations), CC BY 4.0: the seven telegrams and the whole table. Issue #3557, Feng-Yi (Hamilton) Wang: the sliding sequence.

# Sir Henry Percy to Cecil, Norham, 23 July 1559 (`percy1559`, catalogue 87, BL Add MS 4136 f. 172, DECODE R9256)

Status: read in part. 7 of 12 cipher words (58%) by the key alone; the other five are clear by sense, but have a slip on the tracing. Only the original letter (TNA SP 52/1, not online) can settle them.
Key state: recovered. Every sign on the tracing has a value.

[Signs](transcription.txt) · [key](key.tsv) · [script](decode.py) · [key output](decryption.txt) · [reading](reading.md) · [modern English](translation.md)

## What the record is

The single DECODE image (IMG_R9256_I43281_P.jpg, git-ignored) is a page of the Forbes Papers volume, not
the original letter. The top half has a tracing of four short cipher passages numbered (1)-(4), with Percy's
signature traced between (3) and (4), headed "Sr Hen: Percy to Sr Wm Cecill from Norham 23 July 1559". A second
heading, "...from Norham 22 July 1559 · A", has only the signature. The bottom half is an unrelated key, "Sturmius's
Cipher 4 March 1562" (DECODE R9257).

The four passages have 63 signs: 51 letter signs, one name sign (a house) and 11 nulls. They make 12 words.

## What the passages say

1. frome [Knox] by worde of mouthe
2. of Whietlawe
3. lorde pryor
4. lorde pryor

The sense is not new: Cecil deciphered the words in 1559, and the calendars give their gist (Knox by word of mouth, Whytlaw, the Lord Prior twice, in the same order). New are the alphabet, which words stand in cipher, and their spelling. The Lord Prior is taken to be Lord James Stewart, Prior of St Andrews, and Whitelaw to be Alexander Whitelaw (contributor; not checked at a source).

## Key

Nine box shapes in one fixed order give the alphabet three times: without a mark a-i, underlined k-s, with one or two dots t, u (v, w), x, y, z.

| shape | A | C | I | G | E | F | (not used) | B | h |
|---|---|---|---|---|---|---|---|---|---|
| plain | a | b | c | d | e | f | g | h | i |
| underlined | k | l | m | n | o | p | q | r | s |
| dotted | t | u | x | y | z | | | | |

Y, X, P and 6 are nulls at the end of words and lines. The house sign is a name; the calendar gives Knox. The letters c, g, k, n, q, x and z do not occur here; their places follow from the order only.

## How it was read

Andrew Sabo, with Claude, issue #4214 (26 December 2026), from the transcription in this folder: "lorde" and "pryor", names of the calendar, were tried on the pair that is repeated in passages 3 and 4, with the mark taken as the row of the table. The order of the shapes then showed itself. Contributor's control: of all 2,177,280 keys of this kind, scored against period word forms without cribs, this one shares the best score with one other, which swaps the unused box and the box for i, s (not repeated here).

## What was checked

The review of 26 December 2026 (an AI agent) compared all four passages with the DECODE image:

- *worde of* has no mark on any of its seven signs. The dot in our transcription was an error; it is corrected.
- The I-bar (`Ii`) also begins the first *pryor*, underlined. It is another form of F. So `E Ii` in passage 2 is *of* without its mark, as in passage 1.
- The lost dot in *Whietlawe* and the wrong shape in the first *pryor* are on the tracing.
- 44 of 51 letter signs give the letter of the reading; 5,000 other orders of the nine shapes reach 36 at best, 5 on average (`python decode.py --check`).

No person has checked the reading.

## Prior art and context

- CSP Foreign I no. 1051 and Bain, CSP Scotland I no. 501 (downloaded to `sources/cspscot1.txt`, git-ignored)
  calendar the letter: "1 p. A few words in cipher, deciphered by Cecill." The calendared text mentions Mr Knox,
  Whytlaw, the Lord Prior, Lord Hume, Merse and Tevedale, the Dowager ("Dyogre"), the Congregation and Haddington;
  which of these were in cipher is not said. So the content was read at the time and is in print in summary;
  the cipher system itself is not described anywhere we found.
- CSP Foreign no. 1045 (Percy, 22 July): "Knox" is "expressed by a cipher" — a name sign.
- Bain no. 480: Kirkcaldy's 1 July letter to Percy has a cipher postscript deciphered by Percy.
- Laing, *Works of John Knox* VI (1864), pp. 33–35, prints Percy's 1 July 1559 postscript (Bain no. 480 says it
  was in cipher, deciphered by Percy): "The letter that Knoxe wrythe to you is by the meanes of the hole
  Congregatione, the names of whome I sende yowe here inclosed." So Percy's cipher spelled out whole sentences;
  the ciphered form of that postscript is on the TNA original only. Laing does not print the 23 July letter.
  His p. 61 prints Percy (4 Aug) telling Cecil he sent the Lord Prior "a cipher".
- No key in the sibling key records R9257, R9260–R9262 (Throckmorton, Smith, Sturmius) matches the box script.
  Not on Tomokiyo's pages or GL.htm as far as a search showed.

## Earlier attempts (21 Sept 2026), all without a result

1. Pattern search of each cipher word against a Sadler/Forbes vocabulary plus the calendar's names
   (`pattern_search.py`): many words fit individually (e.g. "C E B G. E" = prior/merse, (1) w1 = answer/lordes).
2. Rosicrucian hypothesis (each shape a cell of three consecutive letters, marks choose the letter), all cell
   layouts and mark orders, 24- and 26-letter alphabets (`rosi.py`): no layout gives any dictionary word. Ruled out.
3. Joint constraint search for one consistent substitution over all 13 words (`csp.py`, `csp2.py`), with marks
   significant, dots ignored, underlines ignored, marks ignored, homophones allowed: no consistent solution.
4. Trigram annealing (`anneal.py`): only noise; 63 signs over 19 symbols is far below the unicity distance.
5. Cribs tried by hand: "prior"/"lord prior", "knox", "whytlaw", "norham castle", "castel/castell"; none gives a
   consistent alphabet across all four lines.

6. Word-level annealing against a vocabulary of the period (Sadler, Laing) plus the calendar's names, homophones
   allowed (`anneal_w.py`); reversed reading direction (`csp_rev.py`); constraint search leaving up to six words
   free as name codes (`csp3.py`, timed out). All noise or nothing.


They failed because the marks were not taken as rows of one alphabet, and because the tracing has slips in five of the twelve words.

## Remaining gaps

- the marks of *worde of* (1), *of* (2) and *Whietlawe* (2), and one shape in *pryor* (3) - blocker: needs-physical-access (slips of Percy or of the 18th-century tracer; the original, TNA SP 52/1, has Cecil's decipherment and is not online)
- [Knox] - blocker: no-key-material (a name sign; the calendar, CSP Foreign I no. 1045, says that Percy wrote the name with a sign)

## Escalation

- [x] siblings: Percy's postscript of 1 July 1559 is in cipher on the original only (Laing VI, pp. 33-35, prints the clear text)
- [x] clear-pages: the calendars, nos. 1045, 1051 and 501
- [x] known-keys: R9257, R9260-R9262 do not fit
- [x] print: no description of the alphabet found
- [x] key-rebuild: complete for the signs on the tracing
- [x] retry: all four passages decoded again and compared with the image

## Provenance and licence

Key and reading: Andrew Sabo, with Claude, issue #4214, CC BY 4.0. `decode.py` was written by the review. The DECODE image is not published here.

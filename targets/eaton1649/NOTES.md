# “Tho. White” to John Evelyn, 1649

**Status: read in part.** On 6 September, immediately after discussing the
import of French wines, White writes: “if ⟦wee doe our busenes⟧, in ⟦[133]
[?the] souldiery⟧, say ⟦your turne⟧, will be ⟦next⟧, to be ⟦swalowed⟧”. Only the words in
double brackets come from cipher. **20 August (A20) is decoded, not read** (8 of 16 words):
“money will [?help]” buy “some of the good townes in [?mounster]”.
Seven words were added on 26 Dec 2026 from issue #3994 (warrofua). No person has checked them.

| Letter and source | Groups with values | Strict words | Holes | Words accepted in order |
|---|---:|---:|---:|---|
| [20 August](https://archive.org/details/memorialsofcivil02belluoft/page/97/mode/1up) | 58/67 | 8/16 | 8 | money, will, of, of, the, good, townes, in |
| [6 September](https://archive.org/details/memorialsofcivil02belluoft/page/101/mode/1up) | 70/80 | 11/17 | 6 | wee, doe, our, busenes, souldiery, your, turne, next, swalowed, chaualier, persons |

Only [6 September (S06)](S06_reading.md) counts as read in part, with
**11 of 17** estimated cipher words. Clear prose and the
[August frame](A20_reading.md) are excluded. The full printed texts are [A20](A20.txt)
and [S06](S06.txt). The literal decryptions
([August](A20_decryption.txt), [September](S06_decryption.txt)) retain
every unvalued group in braces, with no corrections or supplied letters.

## Source and identity

A search for runs of figures in the Internet Archive’s OCR of printed
correspondence led to the three White letters in volume II of Bell.
We checked the numbers against the page scans and found the clear
parallel to 16 August on the next page. The two later passages had
no entries in the Cyphersolver catalogue. Its related entry 8837
concerns a different collection, Add MS 78221.

Robert Bell, ed., *Memorials of the Civil War* (London, 1849), II,
pp. 93–98 and 100–102, supplies the print throughout. Bell
[guessed Sir Richard Browne](https://archive.org/details/memorialsofcivil02belluoft/page/91/mode/1up)
as recipient. The [British Library catalogue](https://searcharchives.bl.uk/catalog/040-002093650)
describes thirteen letters in Add MS 15948, ff. 38–52, dated 30 July 1649
to 27 January 1649/50, from Peter Eaton as “Tho. White” to John Evelyn
as “Mons. Smyth”. The dates and signature connect Bell's series with this
entry. The folio range refers to the series.

The first name is disputed. [E. S. de Beer, ed., *The Diary of John
Evelyn* II (1955), p. 558 n. 4](https://web.english.upenn.edu/~cavitch/pdf-library/Evelyn_Diary_vol2.pdf#page=571)
cites Evelyn's note on f. 42v and suggests Kenrick Eyton. Chambers and
Galbraith, eds., [*The Letterbooks of John Evelyn*](https://books.google.com/books?id=WUNRBQAAQBAJ)
(2014), I, letters 8 and 14, identify both “Kendric Eaton” and “Thomas
White” as Eyton. The originals were not inspected. Evelyn may have
written decipherments on them. [Search record and limits](PRIOR_ART.md).

## How the key was obtained

Bell prints a [cipher sentence on p. 95](https://archive.org/details/memorialsofcivil02belluoft/page/95/mode/1up)
and, after the signature, [its clear counterpart on p. 96](https://archive.org/details/memorialsofcivil02belluoft/page/96/mode/1up).
The [16 August letter](A16.txt) and [literal output](A16_decryption.txt)
are evidence for the key only. Bell already published the sentence.
The isolated 246 on p. 94 has no gloss.

The initial search fitted a substitution to the two August ciphertexts
using character frequencies and sequences from the *Hamilton Papers*
and *Nicholas Papers* I. A more flexible fit scored slightly better on
the training objective, but broke the alphabetical order and gave
*rour* in September. September was set aside for that first comparison.
The record is local. There is no registered holdout. Bell's OCR was
available then, so prior exposure to p. 96 cannot be excluded.

The verifiable route uses only the 16 August sentence and an alphabet
assumption. The reviewer already knew the initial result. The following
alignment can be checked without either later letter.

1. Align 53 groups with 50 letters. Omit group positions 7 and 31
   (the extra *e* in *noe* and sign 13) and clear letter 16 (the *h* in
   *Christendom*). At the end, skip one of positions 48–49 (71 or 36)
   and one of 52–53 (33 or 26). All four choices leave 49 pairs.
   Number 37 stands opposite *l* three times and *h* once. Its majority
   value makes the first word *tlat*. The print is left as it stands.
2. Keep only the 14 majority assignments shared by the four alignments
   (grade C in [key.tsv](key.tsv)). The runs for a–l and n–t have
   respectively seven and six anchors. Complete the runs in the alphabet
   `abcdefghiklmnopqrstuwxyz`, stopping at a conflicting assignment,
   sign 13 or the end of the alphabet. This selects 36 for *k* and 33
   for *g*. It also predicts 12 for *z*, which is unused and omitted.
   The other nine entries are inferences (I), including unused 4 for *q*.
3. The resulting 23 entries agree with the initial table. The common
   anchors alone give *the*, *in*, *doe* and *persons*. Both occurrences
   of *of* require 32 for *f*. The other six words require one or more
   of 8 for *u*, 9 for *w* and 11 for *y*. These depend on the alphabet
   assumption. Inserting *v* after *u* would change both *wee* and *your*.

## Counting and replay

Word divisions are editorial. Every ⟦ ⟧ span corresponds to one continuous
run of figures. Each […] marks one estimated word. Any supplied word
takes the form `[?word]` and counts as a hole. The proposals of issue #3994 are
shown in this way.
In particular the extent of an isolated code or of 238, 73, 37 is unknown.
The signs 26 and 71–74 have no letter. They stand right after a finished word in all the places where the word is known
(issue #3994), so the replay leaves them out at the end of a word. The true
word total could be higher. Labels in the replay give letter, run and
slot, numbered from one. Slot widths cover every group in order.

From the repository root run

```sh
python3 targets/eaton1649/replay.py
python3 docs/_replay.py eaton1649 --check
python3 docs/_validate.py eaton1649
python3 docs/_validate.py eaton1649 --pairs targets/eaton1649/separated.tsv
```

The first command checks the four specified alignments, the key, the
clear prose, the literal files and both validation inputs. Add `--write`
to regenerate the literal files and pairs. Replay expands each hole to
one mask character per group before comparison. Across both letters replay finds 19 exact
words, seven unread and seven classified as having no value. Only the six
September holes count against the reading share. Of 147 groups, 90 give letters in accepted
words, 38 give letters in masked slots and 19 have no assigned value.

Validation scores the whole later ciphertext under the key, including
letters in masked slots. The regular input has 147 data rows and omits clear
prose. The second input inserts 12 explicit breaks so no four-letter
sequence crosses an intervening stretch of clear print. Both pass.
The tests assess the key. They cannot establish the meaning of a code
or the boundaries of a word. The standard en-1640s model here used the
four histories in the checkout and the Gutenberg corpus. The optional
Simpson OCR was absent.

## Transcription doubts

- 1 (p. 95, end of second cipher line) - read: 1, checked: image, decode. OCR has a closing bracket. The print shows 1 after 31.
- 37 (p. 95, second group) - read: 37, checked: image, decode. It differs from the expected 34. The printed clear sentence does not justify changing the numeral.
- 9 (p. 97, fourth cipher line) - read: 9, checked: image, decode. The tail is visible in the sequence 7, 2, 9, 1, 31. OCR gives 0.
- Spacing (pp. 95 and 101) - read: variable spacing, checked: image, decode. A wide gap falls within *noe* and another within *swalowed*. Comma spacing is normalized. Cipher line breaks are retained, clear line-end hyphenation joined and typography simplified.

## Remaining gaps

- 95, 133, 173, 232, 236, 238, 250, 315 and the comparison's 246 - blocker: no-key-material. No matching code list or gloss was found. Only 236 recurs.
- 26, 71–74 and the comparison's 13 - blocker: too-short. They stand after a finished word and are taken as word-end marks (issue #3994). What each one means, if anything, is open.
- Broken forms on pp. 97 and 101, including the end of A20.1 and the two long strings in S06.7 - blocker: needs-physical-access. Only collation with the originals could distinguish errors of print from what the writer sent.

## Escalation

- [x] siblings — Checked the White sequence in Bell through January and Evelyn's replies in the *Letterbooks*. The BL records for Add MSS 15948 and 78221 describe different series.
- [x] clear-pages — Checked the signatures, postscripts and adjoining pages. Only 16 August has a clear parallel in Bell.
- [x] known-keys — Tried the published Charles I–Browne, Hyde–Browne, Nicholas–Ormonde and Ormonde–Rupert tables. None gave connected English. The Evelyn–Browne table cited in the *Letterbooks* at Add MS 15857 f. 150 and the Browne keys in Add MS 78204 were unavailable for comparison.
- [x] print — Checked Bell, de Beer II, the *Letterbooks*, Lasry, Tomokiyo and the catalogues listed in PRIOR_ART.md. Volume III of de Beer remains unchecked.
- [x] key-rebuild — Reconstructed the ordered runs from the printed parallel. The single-letter order cannot supply the high codes.
- [x] retry — Replayed all the runs with that table. Kept uncertain boundaries and apparent errors masked.

## Further reading, 26 December 2026 (issue #3994)

warrofua, with Anthropic Claude, read more words with the same key. The review decoded all runs again and counts only words that key.tsv gives whole:
money, good, townes (20 August); busenes, souldiery, next, chaualier (6 September). The other proposals need a changed or guessed sign and stay holes:
their, help, there, some, mounster, prouinciated; the, papists, and. By the sense, 173 may be Scotland, 133 Ireland, 236 the and 232 and.
The issue also counts "ther" on 20 August; its meaning (there or them) is not settled, so it is a hole here.

Support in the clear text (reported in the issue, Bell II pp. 98–99 and 110; not compared in the review): on 27 August White names Youghal, in Munster, as the place of a failed bargain.
S. R. Gardiner (Commonwealth and Protectorate I, p. 106 n. 2) knew that bargain from a newsbook.

## Credit and assistance

warrofua (GitHub), with Anthropic Claude: seven more words and the proposals (issue #3994, 25 Dec 2026; CC BY 4.0).

Craig Vander Galien’s review is pending. OpenAI Codex recovered
the initial key and prepared this edition. Google Gemini audited the print
and identified the parallel. Anthropic Claude Opus conducted an internal
review and reconstructed the key from Bell's parallel. Both model checks
were internal.

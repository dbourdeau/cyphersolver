# tittling1902: picture postcard from Tittling to Fräulein Cenzi in Passau, 1 October 1902 · catalogue 7263

Status: read in part. The writer swaps each vowel with one consonant and leaves every other letter as it is: **a↔m, e↔l, i↔f, o↔s, u↔h**. The card tells Cenzi that the writer arrived safely in Tittling at one in the afternoon. It sends greetings to *mein Liebchen*, asks whether she is missing the writer, says *I kimm schon wieder* and closes *Behüt dich Gott*. By the strict count, 29 of the 34 cipher words come out of the key with nothing supplied (`read_share` 0.853). Three more words read if three a-shaped signs are taken as o, which is the second listed reading of those signs (32 of 34, 0.941). Two words are holes: *[Uhr]*, supplied from context, and one word before the inserted *mein*, not read.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Document

- The card is a picture postcard, "Gruss aus Tittling", published by Josef Machhaus in Tittling, Lower Bavaria. It shows a view of the town with the church, the Gasthof zur Post and the market square. A pencil message runs down the right margin and across the bottom of the picture side. The date is written in clear: *1. 10. 02.*
- The local-history site Dreiburgenland-Tittling reproduces the picture side at 1600 × 1032 px. Its caption calls the text probably a love message in secret script from Tittling to a Fräulein Cenzi in Passau, whose letters were changed, "z. B. statt „i“ ein „b“". The address side is not reproduced. The addressee's name and the destination, Passau, come from that caption.
- The image is linked, not committed, apart from a crop of word 14 ([word14_crop.jpg](word14_crop.jpg), from the Dreiburgenland-Tittling image): [picture side](https://www.dreiburgenland-tittling.de/images/karten/tittling-ortsansichten/1902-Ortsansicht-mit-Detailbildern.jpg) (sha256 `a92e81e20aad203d618d8c7b613482854d452e1760c23de1b6d8d8fbea375b99`, fetched 11 Dec 2026) · [collection page and caption](https://www.dreiburgenland-tittling.de/index.php/tittling/ortsansichten-und-detailaufnahmen?catid=15&id=86%3Averschiedene-ansichten-von-tittling&view=article).
- The whole message is transcribed ([transcription.txt](transcription.txt)): the date, four salutation initials, six lines with 34 cipher words, and six closing initials. Nothing is left out.

## Key

| plain | a | e | i | o | u | m | l | f | s | h |
|---|---|---|---|---|---|---|---|---|---|---|
| cipher | m | l | f | s | h | a | e | i | o | u |

Each pair works both ways: the writer puts m for a and a for m, l for e and e for l, and so on. Every other letter stands for itself. Capitals follow the same rule: U for H, E for L, F for I, A for M. The writer puts ü as h with two dots (*Grh"ool* = *Grüsse*, *Bluh"t* = *Behüt*). The collector's example, b written for i, refers to the sign that the reader of this folder and both blind readers transcribe as f. Read in vowel order, the pairs spell "ma le fi so hu". No printed source for this phrase was found, and nothing is claimed about its origin. Key file: [key.tsv](key.tsv).

Evidence for each pair on the card:
- a↔m: *ha* um, *kfaa* kimm, *alfn* mein.
- e↔l: *lfn* ein, *Eflbculn* Liebchen.
- i↔f: *Bfn* Bin, *Tfttefng* Tittling.
- o↔s: *ocusn* schon, *olndl* sende, *Grh"ool* Grüsse.
- u↔h: *ulhtl* heute, *glut* geht, *dh* du.

## Reading

German ([reading_de.md](reading_de.md)):

> {1. 10. 02.} M. l. g. C.
> Bin heute Nachmittag[s] um ein [Uhr] in Tittling gut angekommen und sende dir […] \mein/ Liebchen die be[s]ten Grüsse. Wie geht es dir. Ha[s]t du recht Zeitlang. I kimm schon wieder. Behüt dich Gott.
> I. G. […] […]. […]. M.

English ([translation_en.md](translation_en.md)):

> 1 October 1902. M. l. g. C. (initials; perhaps "My dear good Cenzi")
> Arrived safely in Tittling today at one [o'clock] in the afternoon, and send you, […] my darling, the best greetings. How are you? Are you missing [me] a lot? I'll be back. God keep you.
> I. G. […] […]. […]. M. (initials, not expanded)

The line-by-line decryption is in [decryption.tsv](decryption.tsv). Each row gives a word's signs, the key output of the first listed signs, the outputs that the other listed signs allow, the reading, and a class: exact, second listed sign, context, unread, or initial.

Conventions:
- `[…]` marks a word that is not read. `[Uhr]` is a word supplied from context against the signs: under the key, the signs give *Hur* or *Hir*.
- A letter in [ ] inside a word (*Nachmittag[s]*, *be[s]ten*, *Ha[s]t*) is the second listed reading of a doubtful sign. In this hand a and o look alike. The first listed reading, a, decodes to m and makes no word. The second, o, decodes to s and does. These three words count as holes.
- `\mein/` is written above the line and underlined. It reads *mein*. The word before it may be a first attempt that *mein* replaces, or a separate word.
- Initials are decoded letter by letter under the key and not expanded. The salutation M. l. g. C. fits *Meine liebe gute Cenzi*, but the card shows initials only.
- The dialect is Bavarian. *Zeitlang haben* means to long for someone or to be lonesome, and *I kimm* is *ich komme*. *I kimm schon wieder* is translated "I'll be back" because the sentence names no time.

## How the key was found

Method: key recovered from ciphertext-only. A crib on the place name gave the first key, and a fit without the crib confirmed it. No text from outside the card was used for the key.

1. Two models transcribed the picture side blind, with no key and no reading: witness A was Google Gemini 4 Neon and witness B OpenAI GPT-6.2 Sol ([heldout/witness_A.txt](heldout/witness_A.txt), [heldout/witness_B.txt](heldout/witness_B.txt)). Their prompt is [heldout/prompt_v3.txt](heldout/prompt_v3.txt). It tells the transcriber to copy the signs and not to decipher or use any key. A first sweep by OpenAI Codex (GPT Astra) made a third inventory ([heldout/inventory.tsv](heldout/inventory.tsv)).
2. The collector's example, b for i, was tried as a crib and gave no connected text.
3. The crib: the eighth word, *Tfttefng*, has the length and the repeated letters of *Tittling*, the place printed on the card. That gives f = i and e = l. The words around it fit *um ein Uhr in … angekommen*, which suggested reciprocal swaps of each vowel with one consonant. The first sweep's key had o↔r, and its closing lines needed editorial changes.
4. Anthropic Claude Fable 5.2 re-read the card sign by sign on the full-size image and corrected o↔r to o↔s. Under o↔r, *ocusn* gives *rchsn* and *lo* gives *er*; under o↔s they give *schon* and *es*, and *Gstt* and *Grh"ool* give *Gott* and *Grüsse*. That transcription ([transcription.txt](transcription.txt)) is not blind.
5. The crib-free check is described below. An exhaustive fit on the lower half of each blind transcription, with no crib, returns the corrected key.

The label follows [turel7269](../turel7269/NOTES.md), where a guessed opening gave the first key and a fit without it confirmed the key. If the place name printed on the picture counts as adjacent plaintext, the other label would be "key recovered based on adjacent plaintext".

## Held-out test on the blind transcriptions

The key family has each of a, e, i, o, u swapped with a different consonant, with every other letter unchanged. That gives 21·20·19·18·17 = 2,441,880 keys, and all of them were scored. The scorer uses German letter 4-grams and a word list from five Project Gutenberg books (Fontane's *Effi Briest*, *Irrungen, Wirrungen*, *Frau Jenny Treibel* and *Der Stechlin*, and Nietzsche's *Zarathustra*). The halves split at the word beginning W (*Wie*): the upper half is the message words before it, and the lower half is the rest, without the closing initials. The key fitted on one half is frozen and then decodes the other half. The statistic is the number of decoded words of two or more letters that are in the word list.

| Blind witness | Fit → test | Fitted key | Test-half words in the list | Random keys reaching it (of 1,000) | Shuffled-training refits reaching it (of 20) |
|---|---|---|---|---|---|
| A (Gemini) | lower → upper | a↔m e↔l i↔f o↔s u↔h | 8 of 19 | 0 (max 7) | 0 (max 5) |
| B (GPT) | lower → upper | a↔m e↔l i↔f o↔s u↔h | 6 of 20 | 4 (max 6) | 1 (max 6) |
| A (Gemini) | upper → lower | a↔s e↔l i↔f o↔m u↔h | 5 of 14 | 0 (max 4) | 1 (max 5) |
| B (GPT) | upper → lower | a↔r e↔l i↔f o↔m u↔h | 2 of 13 | 27 (max 4) | 6 (max 2) |
| first-sweep inventory | upper → lower | a↔m e↔l i↔f o↔r u↔h | 1 of 12 | 395 | 9 |
| first-sweep inventory | lower → upper | a↔t e↔l i↔d o↔k u↔w | 2 of 19 | 236 | 6 |

What the test shows:
- Fitted on the lower half alone, both blind witnesses return exactly the key above. It ranks first of 2,441,880 by the 4-gram score in both.
- The frozen key reads 8 of 19 words of the held-out upper half for A and 6 of 20 for B. For A, no random key and no shuffled refit reaches 8. For B, four random keys and one shuffled refit reach 6, so on B the word statistic alone is weak.
- Fitted on the upper halves, every witness recovers e↔l, i↔f and u↔h but not the a and o pairs. The hand writes a and o alike and a small s like an r, and the blind readers cannot separate them. The full key transfers only from the lower half.
- The first sweep's inventory, with word breaks merged and many signs changed, fails in both directions.
- A planted control used independent German sentences, a random key of the family, 8% random letter errors and the same split. All five pairs were recovered in 10 of 10 fits.
- The strongest evidence is that the two blind lower-half fits agree on the key, and that the key turns the closing into connected German. The word statistics are small, 13 to 20 words a half, and the two blind witnesses agree on only about 75% of signs.

Files: [heldout/heldout_fit.py](heldout/heldout_fit.py) (run `python3 heldout/heldout_fit.py <folder with the five texts>`; it writes `heldout_result_rerun.json`) and its frozen output of 11 Dec 2026, [heldout/heldout_result.json](heldout/heldout_result.json). Corpus files, UTF-8, with their sha256:
- `pg1998_zarathustra.txt` 4f71adfeeb39e64055acc2fc3f58964cf39f03d27bf2264d25313bc45d8658ec
- `pg5323_effi_briest.txt` fc2cc841038004b845426452f808e6537045604d66d2878c7007a8909e9240df
- `pg5324_irrungen.txt` fd5b93ef6292506ba06370b9dd4eddfa55102b2f77044bc30de75fdd17d6f12c
- `pg5325_treibel.txt` 4b7d4274a9cc1d0feb4ff51d96c1b88974311d7aaf140f0ad294a5bd60864c97
- `pg5326_stechlin.txt` a637a718274e3ba66573953201ca9b44724c681bb69c4bba17128d1cbb833026

## Second-model review

OpenAI GPT-6.2 Sol reviewed the key and the reading on 11 Dec 2026. The reviewer belongs to the same toolchain, so this is not an independent verification. It inspected the full-size image and re-fitted the family on the two blind transcriptions with its own word-boundary-aware trigram scorer:
- Both lower-half fits gave the same five pairs. The held-out upper halves have 8 of 19 and 6 of 20 dictionary words.
- Fits on the upper halves gave other keys, with 5 of 14 and 1 of 13 held-out lower words.
- Its word audit agrees on 29 of 34 words with the first listed signs and on 32 of 34 with the listed alternatives. *Nachmittags*, *besten* and *Hast* need the second reading.

It flagged four points:
- *[Uhr]* is a contextual expansion. The reviewer sees a U and an ambiguous middle stroke, which give *Hur* or *Hir*.
- For the word before the inserted *mein*, keep the hole and mark the insertion.
- The c/o-shaped inside of *dfcu* and the second sign of *Gstt* are less clear than the translation suggests.
- The salutation and closing initials should stay initials.

This folder follows all four. A `reading_review` (grade A, PR #1975 review by an AI agent) is recorded in `profile.json`.

## Transcription doubts

- `[a|o]` (line 1, the lone sign after Nmcuafttmg) - read: o, giving Nachmittag[s]; checked: image, decode, transcription; an a-shaped letter standing alone at the line end, read a by both blind witnesses. The hand writes a and o alike, and context decides. Counted as a hole.
- `ulhtl` (line 1, word 2) - read: ulhtl, giving heute; checked: image, decode, transcription; two tall loops, a hump, a short crossed stem, a final loop. Witness A has ulltl and witness B ullh[t|l]l.
- `U[h|f]r` (line 2, word 6) - read: [Uhr] from context; checked: image, decode, transcription; a capital U, then a letter with an upper loop and a long descender (this hand's f and a Kurrent h look the same), then r. Under the key it gives Hur or Hir. Witness A has vfr and witness B wf. Open.
- `mnglksaaln` (line 3, sixth sign) - read: s, giving angekommen; checked: image, decode, transcription; a small pointed s with a short stroke above it. Both blind witnesses read r (lkra, lk[r|s]). Under the key r would give angekrmmen.
- `hn[d|r]` (line 3) - read: d, giving und; checked: image, decode, transcription; the small pointed bowl with a curl is this hand's d inside and at the end of a word (compare olndl). Witness A has lur and witness B lnr.
- `[mlin|nlih|nhr]` (line 3, word 14) - read: not read […]; checked: image, decode, transcription; pencil minims, one tall loop, and a bowl with a tall stem. Witness A has nhr, which would give nur under the key, and witness B nlih (nefu). Open. Proposed 20 Dec 2026 (Claude Opus 5.5, for review): the tall stem of the bowl is the descender of the g of `Tfttefng` on the line above, which runs down to the left into this word ([word14_crop.jpg](word14_crop.jpg), picture side x 1150-1450, y 700-880, enlarged 3x). Without it the word is n, a looped h and one short final sign: `nhn` (*nun*) or, with witness A, `nhr` (*nur*), giving "sende dir nun/nur mein Liebchen". A second AI reader (PR review of #2916, 23 Dec 2026) saw the same descender on the image and could not decide between n and r at the end. No person has checked it. It stays a hole in the count.
- `bl[a|o]tln` (line 4) - read: o, giving be[s]ten; checked: image, decode, transcription; witness A has blatln and witness B blalln. Context decides. Counted as a hole.
- `l[o|a]` (line 4) - read: o, giving es; checked: image, decode, transcription; both blind witnesses read lo. This is the first listed reading.
- `Um[a|o]t` (line 4, last word) - read: o, giving Ha[s]t; checked: image, decode, transcription; witness A has U^maf and witness B Umot (o). Context decides. Counted as a hole.
- `dh` (line 5) - read: h, giving du; checked: image, decode, transcription; the h ends in a loop below the line, a Kurrent form. Witness B took the loop for a separate z (dhzrlaut).
- `ocusn` (line 5) - read: ocusn, giving schon; checked: image, decode, transcription; both blind witnesses read ocusn, with a small bow above sn.
- `dfcu` (line 5) - read: c, giving dich; checked: image, decode, transcription; the c is closed like an o, and both blind witnesses read dfou. The second-model review calls it less clear than the translation suggests.
- `Gstt` (line 6) - read: s, giving Gott; checked: image, decode, transcription; the second sign is not clear. Witness A has Grtt and witness B Iztl. With r the word would be Grtt, which is not a word.
- Closing `[&|h] [N|M]. [H|X|K].` (line 6) - read: not expanded; checked: image, decode, transcription; witness A has & M H and witness B L N X. Initials, outside the count.

## Verification by Brice Dudout (issue #2589, 17 Dec 2026)

Blind transcription of the whole message from the 1600 x 1032 image (same file, sha256 a92e81e2...), then the key,
then this folder (with AI agents): 139 of 148 signs agree at first reading, 145 with the doubtful signs. The three raw
disagreements (an extra z-shaped sign in `mnglksaaln`, which is the ligature hook; `dfl` "die"; `kfaa` "kimm") were
resolved in favour of this reading on enlargement. Word 14 stays unread: the image fits `nlih`, not `nscu` ("noch").
Form remarks that change no word: the third sign of `Ef?bculn` (Liebchen) looks more like e than l (the writer may
have left it unenciphered), the same weaker doubt in `Wf?`; the a/o signs in Nachmittag, besten, Hast and es all
have the a-shape and only the sense gives o (= s); [Uhr] cannot be decided on the image; the inserted `alfn` fits a
caret insertion; the final initials' punctuation is confirmed, not the letters. No key value changed.

## Remaining gaps

- Word 6, U[h|f]r, given as [Uhr] - blocker: needs-physical-access; under the key the signs give Hur or Hir. The writer either wrote h, leaving *Uhr* in clear with a Kurrent h, or slipped. The middle sign is ambiguous in the only public image (1600 px). Only the original card or a better scan can settle it.
- Word 14, before the raised and underlined alfn (mein) - blocker: needs-physical-access; pencil minims at this resolution. The blind readings give aefn, nefu or nur under the key, and the word may be a first attempt at *mein*. A reading *nun* or *nur* is proposed (Transcription doubts, 20 Dec 2026), with the last letter undecided. It needs the original card or a better scan.
- Three a-shaped signs read as o (Nachmittag[s], be[s]ten, Ha[s]t) - blocker: illegible; in this hand a and o have the same form here. Context gives o in all three. A sharper image might separate them.
- Salutation initials A. e. g. C. (M. l. g. C. under the key) - blocker: too-short; initials only, and the expansion *Meine liebe gute Cenzi* is editorial. Outside the count.
- Closing initials F. G. [&|h] [N|M]. [H|X|K]. A. - blocker: too-short; initials only, three of them doubtful, and the sender is not identified. Outside the count.

## Escalation

- [x] siblings: the Dreiburgenland-Tittling gallery holds about 60 cards of Tittling from 1897 to 1939. Its page text mentions secret script only for this card (checked 12 Dec 2026). There is no DECODE record. The address side, which would name the sender and the addressee, is not reproduced online.
- [x] clear-pages: the picture side has only the date in clear and the publisher's printed captions. No clear copy or reply is known.
- [x] known-keys: the collector's example (b for i) was tried as a crib and does not read. Every key of the family "each vowel swapped with one consonant" (2,441,880 keys) was scored exhaustively on each half of the two blind transcriptions and of the first-sweep inventory.
- [x] print: searched the Google Books full-text feed with six queries, including "Hast du recht Zeitlang", "I kimm schon wieder" and "Machhaus Tittling Postkarte". Also checked Klaus Schmeh's blog posts on cipher postcards of the period, which cover other cards, and the DECODE public index, Lasry's lists and Cryptiana. None covers this card. Printed local history of Tittling and the Dreiburgenland was not reached; it needs a library.
- [x] key-rebuild: the key is complete. All five pairs are fixed, and every letter of the message has a value. The second-model review re-fitted it with an independent scorer.
- [x] retry: every doubtful sign was retried under the key on the full-size image (above, and [decryption.tsv](decryption.tsv)). The two holes and the three a/o signs remain.

## Sources and prior art

The source is the Dreiburgenland-Tittling local-history collection, which reproduces the card online with the caption quoted above. No earlier reading was found ([PRIOR_ART.md](PRIOR_ART.md), searched on 11 and 12 Dec 2026). `prior_solution.exists` stays "unknown" because printed local history on Tittling was not searched.

## Replay and checks

- `python docs/_replay.py tittling1902 --check` applies [key.tsv](key.tsv) to [transcription.txt](transcription.txt) and compares the output with [reading_de.md](reading_de.md).
- `python3 targets/tittling1902/replay.py` checks that [decryption.tsv](decryption.tsv) and [validation.tsv](validation.tsv) are the key's output, that the counts in profile.json are the decryption's, and the hashes in [SHA256SUMS.txt](SHA256SUMS.txt). Line ends are normalised.
- `python docs/_validate.py tittling1902` runs the letter-model test with de-modern.

## Credits and AI disclosure

Craig Vander Galien directed the work and takes responsibility for the submission. The AI tools did the following:
- Blind transcriptions: Google Gemini 4 Neon (witness A) and OpenAI GPT-6.2 Sol (witness B).
- First sweep (inventory, place-name crib, first key with o↔r): OpenAI Codex (GPT Astra).
- Re-reading of the image, corrected key, held-out fits and controls, reading and translation: Anthropic Claude Fable 5.2.
- Second-model review: OpenAI GPT-6.2 Sol.
- Prior-art check and this folder: Anthropic Claude Opus 5.5.

No person has checked the signs on the image. No reading review is recorded here; the maintainers add it.

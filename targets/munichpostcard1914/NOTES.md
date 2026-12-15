# Postcard to Vera Dosch, Munich, 9 June 1914 (catalogue 5475)

Status: read in part

The writer thanks Vera for a card, promises to write to “Mutti” tomorrow and complains of the cold. The news is of the Törring (or Dörring) children and of the Brunswick couple's arrival on Saturday. The writer mentions a *Herzneurose* of many years and signs with a nickname in quotation marks. Its article, *die*, suggests a woman. Every cipher group now has a reading. 101 of 111 are sure and ten are marked as doubtful.

**The card was already solved in public in May 2022.** Klaus Schmeh posted it on [Cipherbrain](https://scienceblogs.de/klausis-krypto-kolumne/2022/05/19/eine-verschluesselte-postkarte-aus-dem-jahr-1914/) on 19 May 2022. On 20 May Norbert found *viele Bussis* and *Mein Verl*, Armin Krauß gave nearly the whole text, and Thomas supplied *Einzug der Braunschweig's*. We found that page on 15 December 2026, after this reading was complete. The first version of this folder wrongly presented EINZUG and HERZNEUROSE as new.

Tobias Schrödel collection, [HCPortal 1080](https://crypto.hcportal.eu/dashboard/cryptograms/1080). Turn the left block of the [address side](https://api.hcportal.eu/media/3301/cpc_1914-06-09_DE_Munchen_CH_Bern__adr.jpg) a quarter turn clockwise. The last words run along the lower edge of the card under the photographer's imprint. The [portrait side](https://api.hcportal.eu/media/3300/cpc_1914-06-09_DE_Munchen_CH_Bern__pic.jpg) has no message. The scans are linked only. Republication terms have not been verified.

[German text](reading.md) · [English translation](translation.md) · [Transcription](transcription.txt) · [Literal output](decryption.txt) · [Word table](words.tsv)

## Key

The key is the partial table of [Tomáš Pavuk (JOPPA5), hcp-1080](https://github.com/JOPPA5/hcsolve/blob/48e850e25723f701fed87fd7fec1f8c95861aee6/ciphers/hcp-1080/NOTES.md), with its values unchanged. His [account](https://github.com/JOPPA5/hcsolve/blob/48e850e25723f701fed87fd7fec1f8c95861aee6/ciphers/hcp-1080/SOLUTION.md) credits SAMSTAG to an OpenAI GPT run on 19 October 2026, followed by a Claude Opus 5.5 reading on 30 October. His notes already had 65 of the 111 words, marked there as tentative. The word table shows which.

Vowels are the marks x e, : i, + a, - o, * u, with two dots above for an umlaut. Consonants are the ordinary digits, and several stand for a pair of letters. The clear date 14 shows that the sign labelled h is the writer's 4, and that the flagged 1 is an ordinary 1.

| Sign | Pavuk's value | Also read here | Where |
|---|---|---|---|
| 1 (flagged) | d | t, 4 times | tät, Tod, Mutti (rows 5–6), Törring. Pavuk suspected this in one word. |
| l (plain 1) | t, and c in ch and sch | d, 8 times; c in wacker | reden, Tod, Kinder, Mäderl, beide, Leide, fad, wieder |
| 0 | l | z, 8 times | reiz., zu (twice), dazu, Einzug, Herz, Zimmern, Zwirndli |
| 2 and n | v and n | 2 as n, 8 times | kann, nicht, nur (twice), Törring, Braunschweig, Eynatten, Zwirndli |
| 3 | m and w | w, 8 times | wenn, wohl, was, wir, Braunschweig, wieder, wacker, Zwirndli |
| 9 | g | k, 8 times | K., kann, komme, Kirchenkriegerl (twice), Kälte, Kinder, wacker |
| y | y in symbathisch, with a question mark | y, twice | Eynatten, symbathisch |

[values.tsv](values.tsv) lists every place by group number. Because 1 and l are the same digit, the d of *Leide* needs no correction, contrary to the first version. The merged card [landmann1913](../landmann1913/NOTES.md) pairs the same letters on 0, 1, 3 and 9.

A key with this many values could turn other text into words. [control.py](control.py) tests that. With the key, 50 of the 69 groups of four or more signs have a spelling in the repository's German word list. With the same value sets dealt at random among the signs, 2,000 keys averaged 5.8 and the best reached 24. The statistical test (`docs/_validate.py`) uses first values only and passes.

## Comparison with the 2022 solution

The reading was made from the scan with Pavuk's table before the 2022 comments were seen. The two agree except in these places.

| Group | Here | 2022 | What the scan shows |
|---|---|---|---|
| 13.6–13.7 | [Milli] Eynatten | willi'er(?) Natter | Row 13 ends e y =. The y has the form used in symbathisch, and row 14 ends in n. Eynatten is the name of a noble family. |
| 16.1 | Recht | Rasch | r e c h t, five separate signs |
| Margin | [Zwirndli] | Lmirnchi or Zwirnchi | After the flagged 1 stands one closed oval. An 8 would have a waist. |
| 03.5 | Val. | N/Val/z. | 2 + 0 and a full stop |

Krauß also writes reten, tot, sympathisch and Dörring Kinder, which are other spellings of the same words. We took *Kr.* from his text. Those two letters are ordinary handwriting.

## People and events

- [Die Presse, Thorn, 9 June 1914, p. 1](https://kpbc.umk.pl/Content/168681/KM_01427_1914_132.pdf#page=1) reports that the Duke and Duchess of Brunswick reached Munich on Saturday, 6 June. This fits *Samstag sahen wir den Einzug der Braunschweigs*. It cannot show that the writer was there.
- Count Törring-Jettenbach and [Duchess Sophie Adelheid in Bavaria](https://en.wikipedia.org/wiki/Duchess_Sophie_Adelheid_in_Bavaria) had one daughter and two sons, born 1900 to 1903. *Das Mäderl* in the singular would fit them. The sign for the first letter gives T or D, so Dörring remains possible.
- Val., Milli Eynatten and the writer have not been identified.

## Count

**101 of 111 cipher groups are sure (91.0%).** Ten are doubtful and none is left unread. A group is sure when every letter is a listed value of a sign seen on the scan and the sentence leaves one word. For 32 of them the German word list has more than one spelling (for example *mich* and *with*, or *mehr* and *wehr*), and the sentence decides. Of the 101, 59 need first values only and 42 need a second value of at least one sign.

`replay.py` and `docs/_replay.py` now both count 111. Before, `replay.py` gave 113 and `docs/_replay.py` 112, because the shared script left out the one group whose sign had no value (now read as the clear letters Kr.). The total also changed because 20, Kr. and 12° are clear writing and stay outside the count, *Kirchenkriegerl* is one word, and *Mutti* and *die* in row 18 are two, as are 12° and *in* in row 17.

Run `python targets/munichpostcard1914/replay.py` for the count and file checks, and `python docs/_replay.py munichpostcard1914 --check` for unmarked changes (none).

## AI disclosure

OpenAI GPT-6.3 Astra made the first copy and proposed the two passages of the first version. OpenAI Codex checked the image and prepared the first files. Anthropic Claude Opus 5.5 re-read every row on enlarged crops of the scan, corrected the transcription, completed the reading and translation, and found the 2022 solution. No human collation is claimed.

## Transcription doubts

- Last sign of kann (row 3) - read: n; checked: image, decode; smeared at the card's right edge. Left as _ in the transcription and marked in the reading. Thomas also read *kann* in 2022.
- Last sign of ungemütlich (row 16) - read: h; checked: image, decode; a blotted 8 at the right edge. Left as _ and marked.
- Letters after 20 (row 3) - read: Kr.; checked: image, decode; ordinary handwriting with a stray stroke before the full stop. The figures 20 give no word under the key. M. for Mark was considered. The long arm and the short leg of the first letter fit a K.
- 12 and raised dot (row 17) - read: 12°; checked: image, decode; the printed rule covers half of the dot. The 2022 solution has the same reading.
- Former T (row 2) - read: no sign; checked: image, decode, transcription; a heavy bar resting on the h of *freue*, level with the underline of *reiz.* in row 1. The word is complete without it.
- Former E (row 3) - read: plain 1; checked: image, decode, transcription; the extra stroke is the tail of the 7 in the row above.
- Former x after 1: (row 6) - read: no sign; checked: image, decode, transcription; it was the M of the printed *München*. Rows 5 and 6 give Mut=ti.
- Former 5 and 7 (row 8) - read: 3 in both *Was* and *macht*; checked: image, decode, transcription; the tail of a 9 runs into the first, and the printed rule covers part of the second.
- Former ? signs (rows 7, 8, 10, 14, 16–18) - read: as now transcribed; checked: image, decode, transcription; they lie under the printed rule, the postmark or the tails of signs above.
- Mark after Husti (row 9) - read: question mark; checked: image, decode; a hook with a separate dot below. It ends a question.
- Low and high marks around Kirchenkriegerl (row 7) and Zwirndli (margin) - read: quotation marks; checked: image, decode. The first pair encloses a single word without a slash.
- Last sign of den (row 17) - read: n; checked: image, decode, transcription; hooked top and two feet, not the straight stem of r.
- Mark after Milli (row 13) - read: an apostrophe or an exclamation mark without its dot; checked: image, decode; unresolved. The name is complete without it.
- Blot under Zwirndli (lower edge) - read: none; checked: image, decode; cut by the card's edge. All eight signs of the word stand clear of it.

## Remaining gaps

- Last letters of kann and ungemütlich - blocker: illegible. The signs are smeared at the right edge.
- I., d., f. and K. in row 1 - blocker: too-short. Single letters. The phrase *Ich danke für reizende Karte* decides them, and the 2022 solution expands them in the same way.
- Törring or Dörring - blocker: too-short. The flagged 1 gives d or t, and the name occurs once.
- wir or mir - blocker: too-short. The 3 gives both, and both mean “we” here.
- Milli, Willi or Mizzi - blocker: too-short. The signs allow all three. *Eine* asks for a woman's name, which leaves Milli or Mizzi.
- Zwirndli - blocker: too-short. The signs are clear, but this nickname occurs once and nothing else confirms it.
- Blot at the lower edge - blocker: needs-physical-access. The scan ends at the cut. It may be a stain.

## Escalation

- [x] siblings - Catalogue and public collection records gave no second letter in this hand.
- [x] clear-pages - The heading, address and portrait side give no decipherment.
- [x] known-keys - Applied JOPPA5's table throughout. Compared the digit pairs with landmann1913. Live DECODE requires a login.
- [x] print - The [prior-art search](PRIOR_ART.md) found the 2022 solution on Cipherbrain and the newspaper report.
- [x] key-rebuild - Listed every second value with its places and tested the pairs against 2,000 random keys.
- [x] retry - Re-read all 18 rows and the margin on the full-size scan. Compared the result with the 2022 solution word by word.

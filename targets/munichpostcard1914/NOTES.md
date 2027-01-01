# Postcard to Vera Dosch, Munich, 9 June 1914 (catalogue 5475)

Status: no write-up

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

The writer thanks Vera for a card, promises to write to “Mutti” tomorrow and complains of the cold. The news is of the Törring (or Dörring) children and of the Brunswick couple's arrival on Saturday. The writer mentions a *Herzneurose* of many years and signs with a nickname in quotation marks. Its article, *die*, suggests a woman. Every cipher group now has a reading. We count 95 of 111 as sure and mark 16 as doubtful.

**The card was already solved in public in May 2022.** Klaus Schmeh posted it on [Cipherbrain](https://scienceblogs.de/klausis-krypto-kolumne/2022/05/19/eine-verschluesselte-postkarte-aus-dem-jahr-1914/) on 19 May 2022. On 20 May Norbert found *viele Bussis* and *Mein Verl*, Armin Krauß gave nearly the whole text, and Thomas supplied *Einzug der Braunschweig's*. We found that page on 15 December 2026, after this reading was complete. The first version of this folder wrongly presented EINZUG and HERZNEUROSE as new.

Tobias Schrödel collection, [HCPortal 1080](https://crypto.hcportal.eu/dashboard/cryptograms/1080). Turn the left block of the [address side](https://api.hcportal.eu/media/3301/cpc_1914-06-09_DE_Munchen_CH_Bern__adr.jpg) a quarter turn clockwise. The last words run along the lower edge of the card under the photographer's imprint. The [portrait side](https://api.hcportal.eu/media/3300/cpc_1914-06-09_DE_Munchen_CH_Bern__pic.jpg) has no message. The scans are linked only. Republication terms have not been verified.

[German text](reading.md) · [English translation](translation.md) · [Transcription](transcription.txt) · [Literal output](decryption.txt) · [Word table](words.tsv)

## Key

We extended the partial table of [Tomáš Pavuk (JOPPA5), hcp-1080](https://github.com/JOPPA5/hcsolve/blob/48e850e25723f701fed87fd7fec1f8c95861aee6/ciphers/hcp-1080/NOTES.md). We grouped the long and short plain strokes under l, kept the flagged 1 separate for comparison and tested additional values in context. His [account](https://github.com/JOPPA5/hcsolve/blob/48e850e25723f701fed87fd7fec1f8c95861aee6/ciphers/hcp-1080/SOLUTION.md) credits SAMSTAG to an OpenAI GPT run on 19 October 2026, followed by a Claude Opus 5.5 reading on 30 October. His tentative readings correspond to 66 of the 111 groups, counting spelling variants and *Mutt=* in row 5. The word table includes *was* in row 8 even though his next word differs.

Vowels are the marks x e, : i, + a, - o, * u, with two dots above for an umlaut. Consonants are the ordinary digits, and several stand for a pair of letters. The clear date 14 shows that the sign labelled h is the writer's 4, and that the flagged 1 is an ordinary 1.

| Sign | Starting interpretation | Also read here | Where |
|---|---|---|---|
| 1 (flagged) | d | t, 4 times | tät, Tod, Mutti (rows 5–6), Törring. Pavuk suspected this in one word. |
| l (plain 1) | t, and c in ch and sch | d, 8 times; c in wacker | reden, Tod, Kinder, Mäderl, beide, Leide, fad, wieder |
| 0 | l | z, 8 times | reiz., zu (twice), dazu, Einzug, Herz, Zimmern, Zwirndli |
| 2 and n | v and n | 2 as n, 8 times | kann, nicht, nur (twice), Törring, Braunschweig, Eynatten, Zwirndli |
| 3 | m and w | w, 8 times | wenn, wohl, was, wir, Braunschweig, wieder, wacker, Zwirndli |
| 9 | g | k, 8 times | K., kann, komme, Kirchenkriegerl (twice), Kälte, Kinder, wacker |
| y | y in symbathisch, with a question mark | y, twice | Eynatten, symbathisch |

[values.tsv](values.tsv) lists every occurrence of the ambiguous signs by group number. The same plain stroke can give d in *Leide*, *beide* and *wieder*. The two shapes of 1 are recorded separately. The table lists choices, some of them doubtful. The merged card [landmann1913](../landmann1913/NOTES.md) pairs the same letters on 0, 1, 3 and 9.

[control.py](control.py) tests how often the value sets produce at least one spelling in the repository's German word list. The key gives a possible German word for 50 of 69 fully valued groups of four or more signs. Two more groups contain blots. With y fixed and vowel and consonant sets shuffled separately, 2,000 keys averaged 5.8 hits and reached at most 24. This tests the key overall. It cannot choose among the spellings of a name. The statistical test (`docs/_validate.py`) passes for the first value of each sign across the card. When given the letters actually chosen at each position, it reports “not applicable”. Too many signs take more than one value for its single-value test.

## Comparison with the 2022 solution

[The word table](words.tsv) compares the reading with Krauß's first attempt and the later amendments on Cipherbrain. It ignores punctuation and capitalization. We took the clear letters *Kr.* from the thread.

| Group | Proposed here | Earlier reading and evidence |
|---|---|---|
| 02.7–04.5 | wenn Mutti … erfreut … [Val.] kann man … reden | Thomas (#9) filled gaps and revised *erfreudt*, *war* and *reten* in #5. The final sign of `3+n` gives n, and *reden* fits `hxlxn`. Thomas left `2+0` uncertain. |
| 05.2 | [Tod] | Krauß's *tot* also fits `1-l`. The idiom favors the noun. |
| 07.4 | [Kirchenkriegerl] | Krauß tentatively split the expression after *Kirche*. A sign for n follows the e, with no separating slash. |
| 09.6 | [T]örringkinder | Krauß read *Dörring Kinder*. Both initials fit the flagged 1. There is no word separator before *Kinder*. |
| 12.2, 12.4 | Einzug, Braunschweigs | Thomas (#7) proposed both words. Krauß agreed in #8. The oval gives z in *Einzug* as in *zu*. |
| 13.6 | [Milli] | The slash after `3:00:` separates it from the next two signs. *Willi* and *Mizzi* also fit. Krauß's tentative *willi’er* takes those two signs with this group. |
| 13.7 | [Eynatten] | `xy=2+llxn` has the same second sign as *symbathisch* and ends in the two-footed n. *Natter* needs a final r, written h elsewhere. |
| 14.4 | symbathisch | Krauß wrote *sympathisch*. The fourth sign is 6, read b in this key. |
| 15.7 | Herzneurose | Krauß already proposed this compound, with a question mark on *Herz*. The word continues onto row 16 without a visible hyphen. |
| 16.1 | Recht | `hxl8l` gives r-e-c-h-t. *Rasch* would require `h+5l8`. |
| Margin | [Zwirndli] | Krauß offered *Lmirnchi* and then *Zwirnchi*. The flagged 1 and single oval favor d and l. An 8 for h would have a waist. |

## People and events

- [Die Presse, Thorn, 9 June 1914, p. 1](https://kpbc.umk.pl/Content/168681/KM_01427_1914_132.pdf#page=1) reports that the Duke and Duchess of Brunswick reached Munich on Saturday, 6 June. This fits *Samstag sahen wir den Einzug der Braunschweigs*. It cannot show that the writer was there.
- Count Törring-Jettenbach and [Duchess Sophie Adelheid in Bavaria](https://en.wikipedia.org/wiki/Duchess_Sophie_Adelheid_in_Bavaria) had one daughter and two sons, born 1900 to 1903. *Das Mäderl* in the singular would fit them. The sign for the first letter gives T or D, so Dörring remains possible.
- Val., Milli Eynatten and the writer have not been identified.

## Count

**We count 95 of 111 cipher groups as sure (85.6%).** Sixteen are doubtful and none is left unread. A group is sure when every letter is a listed value of a sign seen on the scan and the sentence leaves one word. For 29 of them the German word list has more than one spelling (for example *mich* and *with*, or *mehr* and *wehr*), and the sentence decides. Of the 95, 58 need first values only and 37 use at least one other value, including j for i.

`replay.py` and `docs/_replay.py` now both count 111. Before, `replay.py` gave 113 and `docs/_replay.py` 112, because the shared script left out the one group whose sign had no value (now read as the clear letters Kr.). Starting from 113, removing the two clear groups *20* and *Kr.* and joining the quoted compound in row 7 gives 110. Separating *Mutti* and *die* adds one. The old mixed group in row 17 now counts just *in*, with 12° in clear.

Run `python targets/munichpostcard1914/replay.py` for the count and file checks, and `python docs/_replay.py munichpostcard1914 --check` for unmarked changes (none).

## AI disclosure

OpenAI GPT-6.3 Astra made the first copy and proposed the two passages of the first version. OpenAI Codex checked the image and prepared the first files. Anthropic Claude Opus 5.5 re-read every row on enlarged crops of the scan, corrected the transcription, completed the reading and translation, and found the 2022 solution. OpenAI Codex checked the scan and the earlier solutions in an internal review and marked six more groups doubtful. No human collation is claimed.

## Transcription doubts

- Fourth sign of komme (row 6) - read: 3?; checked: image, decode, transcription. The upper stroke looks like a 5 but lacks the long top bar of the 5 in Stelle above it. The first copy has 5. Marked in the reading.
- First sign of Kirchenkriegerl (row 7) - read: 9?; checked: image, decode, transcription. The first copy has 7. The loop and the parallel with the second half favor 9.
- End of row 15 and start of row 16 - read: 8xh0 then nx*h-5x; checked: image, decode, transcription. No double stroke follows the oval. The broad foot of the next sign resembles 2, but it lacks the clear upper loop. Either shape allows n. The last tilted cross fits e.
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
- Low and high marks around Kirchenkriegerl (row 7) and Zwirndli (margin) - read: quotation marks; checked: image, decode. The first pair encloses one continuous group.
- Last sign of den (row 17) - read: n; checked: image, decode, transcription; hooked top and two feet, not the straight stem of r.
- Mark after Milli (row 13) - read: an apostrophe or an exclamation mark without its dot; checked: image, decode; unresolved. It stands before a slash.
- Blot under Zwirndli (lower edge) - read: none; checked: image, decode; cut by the card's edge. All eight signs of the word stand clear of it.

## Remaining gaps

- Val. - blocker: too-short. The three signs allow Val., Vaz., Nal. and Naz. It occurs once without an expansion.
- tät’ and Tod - blocker: too-short. The strokes also allow dialect dät’ and the spelling tot. Neither form recurs in the same phrase.
- Second m of komme - blocker: illegible. The fourth sign resembles both 3 and 5. The sentence favors komme.
- Kirchenkriegerl - blocker: too-short. One quoted expression. The initial resembles both 7 and 9. There is no parallel to settle the reading or the joke.
- Eynatten - blocker: too-short. The signs favor this surname over Natter, but the y occurs only twice, and 2 and both upright strokes have other values. The card gives no second occurrence.
- Last letters of kann and ungemütlich - blocker: illegible. The signs are smeared at the right edge.
- I., d., f. and K. in row 1 - blocker: too-short. Single letters. The phrase *Ich danke für reizende Karte* suggests them, and the 2022 solution expands them in the same way.
- Törring or Dörring - blocker: too-short. The flagged 1 gives d or t, and the name occurs once.
- wir or mir - blocker: too-short. The 3 gives both, and both mean “we” here.
- Milli, Willi or Mizzi - blocker: too-short. The signs permit all three. The phrase suggests a feminine name but cannot settle the spelling.
- Zwirndli - blocker: too-short. The ending favors dli. The fifth sign is heavy and no second occurrence confirms the nickname.
- Blot at the lower edge - blocker: needs-physical-access. The scan ends at the cut. It may be a stain.

## Escalation

- [x] siblings - Catalogue and public collection records gave no second letter in this hand.
- [x] clear-pages - The heading, address and portrait side give no decipherment.
- [x] known-keys - Applied JOPPA5's table throughout. Compared the digit pairs with landmann1913. Live DECODE requires a login.
- [x] print - The [prior-art search](PRIOR_ART.md) found the 2022 solution on Cipherbrain and the newspaper report.
- [x] key-rebuild - Listed every second value with its places and tested the pairs against 2,000 random keys.
- [x] retry - Re-read all 18 rows and the margin on the full-size scan. Compared the result with the 2022 solution word by word.

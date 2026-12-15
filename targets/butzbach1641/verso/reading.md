# Reading: verso of the sheet of view 13, HStAD D 4 Nr. 76/6 (a second letter in the same cipher)

Image: the colour scan of the verso sent by HStA Darmstadt on 25 Nov 2026 for private study (TIFF, about 5700 x 7700 px, received
as a mirror image and read flipped). It is not public and not included; nothing here can be checked against a public image. The
microfilm on Archivportal-D does not show this side.
Key: `../key.tsv` (the strip on view 11), frozen; 38 = o and 39 = u as on the recto; 37 = i deduced here (below). Decoded with
`python3 decode.py verso/transcription.txt` (`verso/decryption.txt`), then read for sense.
Marks: sure (no mark) / {probable} / [restored] / ‹unresolved›. Spelling of the cipher kept (v written u, j written i).

## Key check on the verso (pre-registered, 25 Nov 2026)
Before the verso was transcribed and decoded, the measures and thresholds were written down and hashed
(`verso/prereg_2026-11-25.md`, SHA-256 `fc38fe5cb6acc6a9750f1634bbc67077c2c1b712cb86056af8b5afc51e635a2f`; in French, as written).
Line 1 was excluded because it had been read while identifying the file. On lines 2-19 of the first pass (25 Nov):
- M1: 337 of 338 two-digit numbers below 40 fall in 11-34, 38 or 39 (99.7 %); the exception is a "10" written in clear;
- M2: 57 of 59 fully legible words made only of such numbers give a German word (96.6 %).
Both are above the thresholds set beforehand (M1 >= 90 %, M2 >= 60 %). One reader transcribed and judged the words, knowing the
key: a plausibility check on a text the key was not fitted to, not an independent measure. One of the two M2 failures, "ie"
(l. 5), is the word "je" ("da solches ie nit sein kone"), read in the second pass.

## Text (German)

```
 1 ‹85› ietzo schreibt herr ‹180› uon ‹53›
 2 uom {24} [struck] nouembris zusehen,
 3 das Philippsburg sich noch sechs
 4 {wochen} {halten} ‹…› [struck] da solches
 5 ie nit sein kone, soll man sehen,
 6 wie das {uolck} und ‹…› ‹…›
 7 an munition saluirt und das ubrig,
 8 dammit es {dem} feindt nit zu nutze
 9 komme, {uerwust} werde; bitte also {des-
10 halben} {umb} {nachricht} ‹…› ‹…ar-
11 beit?e›; ich {doch} wie ihnen {mitt} pro-
12 uiand {oder} {uolck} zu helfen, a-
13 ber mann stehet an, da mann ihnen sch-
14 on 10 oder 1200 mann zuschicken {mit}
15 etwan 150 pferden, ob solche bas-
16 {sant} sein werden {neben} ihnen
17 den feindt abzutreiben und den
18 ohrt zu prouiandiren. den {uier}
19 und zwantzigsten decembris
20 bit umb {eheste} {resolution} ‹398›
21 {pleibt} sein {diener} ‹…›
```
Below line 21 a few pale lines run to the torn edge and the seal; they are not transcribed and not counted.

## Count (repository rule: only sure words count as read)

| | lines 1-19 | lines 1-21 |
|---|---|---|
| words | 104 | 113 |
| sure | 79 | 82 |
| probable or restored | 17 | 21 |
| unresolved | 8 | 10 |
| read share (sure only) | 76.0 % | 72.6 % |

Plain numbers (10, 1200, 150) are counted sure; the nomenclator codes 85, 180, 53 and 398 unresolved; struck words not counted.
With probable words 103 / 113 = 91.2 %. **Read in part.** Before the blind shape check of 26 Nov 2026 (below) the count was
80 sure, 23 probable (70.8 %).

The first pass (25 Nov 2026, reported on PR #781) counted 63 sure of 117 words on lines 1-19 (53.8 %). The word count fell from
117 to 104 because that pass left line 10 unsegmented (counted as about 8 words) and split several groups; the second pass follows
the dots.

## Why the probable words are probable
{24}: a number, read as a date written in clear. {wochen}: the 5th number is 25 ("wochpn", confirmed by the blind check). {halten}: 3rd number in a fold.
{uolck} (l. 6, 12): a final mark after 20, number or flourish. {dem}: 1st number faded. {uerwust}: last number pale.
{deshalben}: "21 12" crowded at a line break. {umb}: the end of the group is doubtful (30 22 12 ??). {nachricht}: one stroke too many
at the start. {doch}, {mitt}: one number under a blot each. {oder}: 2nd number 13 ("ocer", confirmed by the blind check). {mit} (l. 14): at the edge, with
a stroke above. {sant} (bas|sant): the first number of l. 16 is 28 (confirmed by the blind check), giving "bassant"; "bastant" (sufficient) by sense.
{neben}: one stroke too many in the middle. {uier}: at the edge. {eheste}: crowded. {resolution}, {diener}: 37 = i deduced from these
two words only. {pleibt}: 36 has no value; "bleibt" by sense.

## Unresolved
‹85›, ‹180›, ‹53› (l. 1) and ‹398› (l. 20): nomenclator codes, no table found in the file. 398 is also on the recto ("meines ‹398›",
in the subscription), so it is probably a name or a title. The struck word in l. 4 and the group after it; two groups in l. 6
(under a fold); two groups in l. 10-11 (one hypothesis, "er|biete ich", does not fit the numbers read); the last group of l. 21
(the signature?, 22 22 36 29 29 37 …).

## Date
"den {uier} und zwantzigsten decembris": 24 December, two days after the recto (Hagenau, 22 December), with no year. The letter
cites one "vom 24 nouembris". The year is not read; 1633/34 is still only Brice Dudout's suggestion, not checked.

## Translation (English)
"‹85› now writes to (or: Herr ‹180› of ‹53› writes,) by letter of the 24th of November, that one should see whether Philippsburg can
hold out six weeks more; and if that cannot be at all, one should see how the troops and … … in munitions may be saved and the rest
destroyed, so that the enemy may have no use of it. I therefore ask for news … …; I [offer?] however how to help them with provisions
or troops. But one hesitates to send them 10[00?] or 1200 men with about 150 horses, [not knowing] whether these will be sufficient,
with them, to drive off the enemy and to provision the place. The 24th of December. I ask for a resolution as soon as may be. [I]
remain his servant …"

## Blind shape check (26 Nov 2026)
Brice Dudout answered a blind sheet of 8 boxed numbers on the verso: 5 targets and 3 hidden controls, in the format of the earlier
sheets (crops of sure numbers of the same hand as options, no letters or words shown). The selection rule, with what each answer
would change, was written and hashed before any crop (SHA-256 `2145703d07a218ce0d6547b8df44264aba0f3aa41a58b00022eded163cc8813d`).
Files: `../blind_check/*_2026-11-26.json` and `../blind_check/SHA256SUMS_2026-11-26`. No remark was given.
- Controls: 3 of 3 as expected (sechs 13, stehet 28, prouiandiren 25).
- decembris (l. 19), 6th number: 12, so the month is spelled out: **sure**.
- den (l. 17, last word), last number: 23: **sure**.
- wochen (l. 4), 5th number: 25 ("wochpn"); oder (l. 12), 2nd number: 13 ("ocer"); bas|sant (l. 16), first number: 28 ("bassant").
  The cipher has these spellings; the words stay probable, by sense.
Result: 80 -> 82 sure of 113 (72.6 %); lines 1-19, 77 -> 79 of 104 (76.0 %). Still read in part. Like the other checks, it was
answered by the contributor, on a private scan, and has fewer than 8 target signs: it is not `outcome.sign_check`.

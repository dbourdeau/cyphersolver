# Burja · radio 184, ATH to BAK, 11 February 1921

**Read in part · 19 literal words in an estimated 33.** The political section is sending Communists to the front on 12 February. The message to the communications commissar names Dmitriev, Bocharnikov and Kozlov. The purpose is damaged and the list may continue. A radio station is mentioned later. No secure signature.

[Station forms](wire.txt) · [Relay](collation.txt) · [Literal decryption](decode.tsv) · [Unshifted alternative](straight.tsv) · [Russian](ru.txt) · [English](en.txt) · [Word count](words.tsv) · [Key](key.tsv) · [Prior art](PRIOR_ART.md)

## The intercept

Catalogue 9606. [Warsaw, CAW-WBH I.301.8.658/3 pp.49–50](https://web.archive.org/web/20200703141616id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_658_3.pdf#page=49), Polish field station 24, log 220, forms 327 and 328. [Pages 133–135](https://web.archive.org/web/20200703141616id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_658_3.pdf#page=133) preserve a crossed duplicate, the Hughes tape and the duplicate close. Relay 1865. The same 134 visible cipher groups and terminal no. 59 identify one interception. The heading gives 144 groups and 11 February at 13:45. The handwritten receipt gives 11 February at 19:22, the relay footer 12 February at 19:22. The count difference cannot measure the loss at the interference note.

The calls are consistent with Astrakhan and Baku. [Bureau translation 1523, 632/7 p.45](https://web.archive.org/web/20200703141358id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_632_7.pdf#page=45) concerns mobilisation from Astrakhan. It goes to the fleet political department and gives no such list. It supports the setting only.

## Key and alignment

**Read with a key from the Bureau's key book.** The [Hughes tape, p.134](https://web.archive.org/web/20200703141616id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_658_3.pdf#page=134) spells the indicator burja. The Polish Cipher Bureau recorded the table in [631/4 p.59, fol.359](https://web.archive.org/web/20200703131815id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_4.pdf#page=59). Use that sheet, including its variants. Compare [631/2 p.98](https://web.archive.org/web/20200704062805id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_2.pdf#page=98), 631/4 pp.5 and 32 and [631/5 p.78](https://web.archive.org/web/20200704154922id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_5.pdf#page=78). The last describes three-figure groups. The units are pairs across those groups. No addition or fitted letter value.

Join the digits. Read row then column. The first seven pairs 29 02 38 06 43 27 22 give к о м и с са ру. The same setting reads both dates and the order. G73 is four digits, 78 85, giving ве то inside две точки. A first attempt masked it as three places and lost alignment. Pairs 113–119 are 12 38 06 63 53 75 01, д м и т ри е в. Then 24 26 63 gives зпт, comma. All three names come before the first dotted field.

In the [grid](decode.tsv) the endpoints are group.digit. At position 287, the dot in G96, show one unknown place on its own, then pair 07 85 30 … through G114. This editorial choice gives 30 64 02 43 03 61 90 06 06, радиостанции, exactly in G103–108. It is a retrospective reading. Keeping the dot in a pair instead produces .0 78 53 08 94 … and loses that word. Both grids resume at G115 after the recorded interference. Neither silently adds a digit to 00 or discards one from 0285.

## Limits of the reading

Angle brackets enclose clear matter. Square brackets enclose guesses and losses. The ledger divides the complete raw output, excluding the call АТХ and six punctuation instructions. The two ones and the one and two spell dates. The English joins them. The 14 holes include one for the interruption itself, of unknown extent. Divisions within the broken ending are estimates. Without the change of pairing there are 18 literal words before the damage.

- 22 gives ру, not на (33). The next word is фронт. The text has ликвидаци днд риледующие. Pair 53 → 43 would give следующие, but the division is uncertain. No object of ликвидации is supplied.
- After the last comma the raw output is ило пол[.]уторамылоуатнои радиостанции. The possible description полуторакиловаттнои needs 89 → 99 (мы → ки), 07 → 01 (у → в), the doubtful dot boundary and a second т in modern spelling. It earns no credit.
- The [interlinear fragment at 658/3 p.25](https://web.archive.org/web/20200703141616id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_658_3.pdf#page=25) has the older spelling перваго отделения. Compare its 72 56 15 31 40 08 55 35 00 with G122–128 here, 72 56 26 31 40 08 25 35 00. The actual output is перпго отдеания. Two holes. The other signature cannot be carried over.

## Checks

Run `python targets/burja1921/replay.py` to compare every digit, both alignments, the relay and the word ledger. The shared `python docs/_replay.py burja1921 --check` compares the cipher words using reversible ASCII for Cyrillic and holes for the uncertain stretches. The local check also verifies the punctuation and the call. The English is editorial.

`python targets/burja1921/ru_validate.py` runs the repository’s whole-wire Russian four-gram test before any emendations. The score is −3.025, best shuffled refit −2.994. With `--straight` the corresponding scores are −3.124 and −3.096. Both are underdetermined, as is the artificial `--control`. The language test cannot establish the reading. The evidence is the surviving named grid reading a continuous address, order and list without changing any digits. No registered holdout or statistical pass claimed.

## Transcription doubts

- Key book 51, 70, 81, 94, 97 - read: я, жи, се, ш, ет on p.59, checked: image, decode, transcription. 51 varies across copies, and 70 looks like жа in 631/5. Compare 94 with 45 ши. These cells do not determine the adopted text.
- G27–28 and G69 - read: 431 856 and 385, checked: image, decode, transcription. The Hughes strip resolves the weak strokes on p.49. Compare the long 7 in 527. The earlier 471 836 and 585 do not hold.
- G73, G82, G85 - read: 7885, 830, 920, checked: image, decode, transcription. On p.133 blue pencil crosses 920. The primary and tape agree.
- G96, G110, G116 - read: .07, 00, 5.1, checked: image, decode, transcription. Dotted places and the short group recur in the relay.
- G122 and G133 - read: 872 and 0285, checked: image, decode, transcription. G122 has a descending 7. The last four-place group is on pp.50, 134 and 135.
- Close after no.59 - read: bat ā [o?]th c, checked: image, decode, transcription. Compare ath on the relay. No name inferred.

## Remaining gaps

- Purpose and link before the names - blocker: too-short. The same damaged forms recur. Other orders do not settle the words.
- After Kozlov through the interference - blocker: illegible. Irregular and dotted groups obscure the boundary and the extent of the loss.
- Last twenty groups - blocker: illegible. The close has a second dot and a four-figure field. A parallel formula cannot decide the text or signature.

## Escalation

- [x] siblings — collated the manuscripts and relay, searched the worked sheets in 658/2–3 and nearby translations.
- [x] clear-pages — checked 632/7 including the two related political reports and the interlinear on 658/3 p.25.
- [x] known-keys — surveyed 631/1–5 and compared all five indexed copies of the table.
- [x] print — see PRIOR_ART.md for Russian and Polish searches and unexamined material.
- [n/a] key-rebuild — all 100 cells on the named sheet have entries. Changing them cannot restore missing figures.
- [x] retry — checked both pairings after the dot and the interference, the anomalous groups and the neighbouring office formula.

## Credit and AI disclosure

Craig Vander Galien is responsible for this reading. Google Gemini and OpenAI Codex transcribed and decoded the wire and reviewed the work internally. Daniel Bourdeau catalogued it. Credit the Polish intercept staff and Cipher Bureau for the record and key, CAW-WBH and the Internet Archive for the scans, Wikipedia contributors and tttzqw / Gemini 4 Carbon for the Stomoniakov Russian sample, and the Kurgan, Rewolucja and NATISK contributors for the validation adapter.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Station AVA to Station AZA, 13 January 1921](https://www.ww1ciphers.com/m/15884) (his count: partially deciphered). Not held here before. His reading, copied; it is not replayed here, not a document of profile.json and not in our counts.
- [Astrakhan to Baku, 11 February 1921](https://www.ww1ciphers.com/m/15889) (his count: 345 of 347 (deciphered)). Not held here before. His reading, copied; it is not replayed here, not a document of profile.json and not in our counts.
- [Astrakhan to Baku, 11 February 1921](https://www.ww1ciphers.com/m/15898) (his count: partially deciphered). Not held here before. His reading, copied; it is not replayed here, not a document of profile.json and not in our counts.
- [Station Baku to Astrakhan, 11 April 1921](https://www.ww1ciphers.com/m/15878) (his count: partially deciphered). Not held here before. His reading, copied; it is not replayed here, not a document of profile.json and not in our counts.
- [Station BAT to Station BAK, 21 January](https://www.ww1ciphers.com/m/15883) (his count: partially deciphered). Not held here before. His reading, copied; it is not replayed here, not a document of profile.json and not in our counts.

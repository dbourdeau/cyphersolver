# A request to bring Goncharov before a party court

**Catalogue 9617 · decoded, not read · 15 of 35 cipher words secure.** The writer asks that Goncharov face a party court and be punished severely. The front gives **Гончарова партийному суду** and, after a cancellation, **строго наказать за**. The verbs introducing the request need editorial help. There is no evidence here that a trial took place.

On the back, the same alphabet gives **неправомочним** (“unauthorized”) in full. The writer apparently declines to order a seal for lack of authority. That interpretation depends on three reconstructed endings. The proposed signature is П. Паш[к]о[в]ский? (P. Pash[k]o[v]skii?). The apparent addressees are comrades Rozan and Drobin, possibly Drobinets. The faint name on the back could also be Дробнису. None of the people is securely identified.

[TsDAHOU, Kyiv](https://e.tsdahou.archives.gov.ua/file-viewer/23797), f. 1, op. 18, spr. 48, f. 10 [recto](https://e.tsdahou.archives.gov.ua/static/files/106/1064570.jpg) and [verso](https://e.tsdahou.archives.gov.ua/static/files/106/1064571.jpg), images 17–18. This undated pencil letter belongs to a file of Bolshevik underground material from 1919–20. The date around 1919 comes from the file. The language is predominantly Russian. The spelling alone cannot identify a dialect.

[Transcription](transcription.txt) · [Second transcription](second.txt) · [Unedited output](decryption.tsv) · [Russian](reading.md) · [English](translation.md) · [Word decisions](words.tsv) · [Key](key.tsv) · [Prior work](PRIOR_ART.md)

## Key recovered from ciphertext-only

This is a proposed first break of the pencil cipher. The searches listed below turned up no earlier reading. The [ink dispatches on images 10–16](https://github.com/dbourdeau/cyphersolver/pull/2225) use a different key. For example, 24 is н there and ч here. No period key or parallel plaintext supplied the recto values. Short words in clear on the back help constrain later guesses.

Numbers descend from left to right within each row. The longest complete row is 19–11. For example, 13 09 12 29 19 36 15 14 16 28 gives партийному. The table below shows the base values supported on the front. Dots leave places open. The missing letters and the order near ц are uncertain.

```
09 08 07 06 05 04 03 02 01
 а  ·  в  г  д  е  ж  ·  з
19 18 17 16 15 14 13 12 11
 и  к  л  м  н  о  п  р  с
29 28 27 26 25 24 23 22 21
 т  у  ·  ц  ·  ч  ш  ·  ·
39 38 37 36
 ь  ю  я  й
```

The front also has 20 and 42 for а. Several homophones fall at the same distances from the base values.

| Difference | On the front | Proposed only after reading the back |
|---|---|---|
| +16 | 15→31 н, 28→44 у, 29→45 т | 38→54 ю, 39→55 ь |
| +35 | 12→47 р, 14→49 о | — |
| +45 | — | 29→74 т, 37→82 я, 39→84 ь |

These are local correspondences. Extending +35 uniformly would make 44 stand for а where it gives у. No rule predicting the limits of the runs was fixed. Every +45 example depends on a later guess.

## What the recto predicted

The [original table](recto.json) separates the 32 assignments seen among 137 recto pairs from four predictions for unseen signs. The input and split were recorded locally at 21:32, the table at 21:36 and the first saved verso score at 22:21 on 13 December 2026 (Chicago time). Both faces had already been transcribed. The original file headers describe the intended separation during fitting. The scoring metric was recorded with the result. Local history establishes the order of the saved files only. There was no public freeze of the protocol or scoring script before measurement. This comparison lacks the public timestamp required for a [registered Cyphersolver held-out test](../../CONTRIBUTING.md#held-out-tests-and-the-freeze-registry).

With the 32 values fixed and no refit, **88/100** verso pairs map. The only complete words counted as secure there are **т.** before a clear name and **неправомочним**, all thirteen pairs of which agree in both transcriptions. The latter includes 24 = ч, seen only once on the front, in Гончарова. The trial passage itself was used to reconstruct the key. No independent witness for it emerged.

* **Predicted separately** — 08 б, 27 ф, 46 с, 48 п. Only 08 occurs on the back, twice. It completes подробния. These values do not enter the 88 or the strict word count.
* **Added after the check** — 25 х, 54 ю, 55 ь, 65 з, 68 д, 74 т, 82 я, 84 ь, 88 ю. These nine guesses cover ten positions because 74 occurs twice. They enter neither the prediction score nor the strict reading. In the key, I means inferred, M uncertain. The stage column distinguishes the three sets.
* **Decoded, not read** — the join at the page turn, instructions, departure, seal and signature. The two first passes agree on рекоменнацию followed by дание and on подимав. No expansion of дание or interpretation of that verb is secure. The strict endings in заказа·· печа·· счита· require 74 and 84, 74 and 55, then 54. Only the adjective that follows is secure.

## Checks and counting

[Transfer scores](transfer.tsv) use the Russian Wikipedia text from [stomoniakov1921](../stomoniakov1921/). For each four-letter window, score log10(1 + 10 × corpus count), with zero for missing values. Fold ё, й and ъ to е, и and ь. Keep all 82 windows in the denominator. Clear text, rules and punctuation interrupt runs. The strict key scores 1.05397 over 50 complete windows. Permuting its letters on the same 32 codes 9,999 times gives mean 0.10309, population SD 0.06338 and maximum 0.51373. The observed difference is **z = +15.00**. No shuffle equals it. This is a descriptive distance, with no extrapolation into a normal tail. Stopping at each slash and dash gives +14.81. Masking all five verso disagreements gives +14.38.

None of the [five comparison maps](controls.tsv) fits directly. The single-letter values for the Kharkiv numbered text (8–9), Elena (23, 29–35, 38–39), Dub (52–53) and Chas (25–26) give scores at most 0.12083. The fifth map, Izium, was reconstructed from catalogue 9616. It yields no complete window. The columns give the values needed for the back only. A dot means no single letter, a question mark a tentative transcription used at face value. The file contains further tables.

The retrospective whole-letter test uses every active pair and the entire proposed key. It maps 236/237 positions, leaving 21 open. The validator reports ten gaps. One is the unresolved pair and nine are boundary markers for clear text, punctuation, rules and the turn. These markers are excluded from the pair count. The score of −2.899 exceeds the best random key (−5.185) and best of six shuffled refits (−3.460). The fabricated control is underdetermined. This test measures the overall fit and cannot certify the later additions.

The count follows estimated word boundaries, joining посилаем/ий and counting the abbreviation and surname. Clear writing, punctuation and cancelled 19 are excluded. Literal и for ы is accepted. Every repair, doubtful word or contextual guess counts as a hole, even if mechanically exact. In the ledger S means secure and H a hole. The front has 13 secure and 9 holes, the back 2 and 11. The replay checks changes against all proposals, so its exact matches include guesses. Only the strict tally measures sense.

From the repository root, run

```sh
python targets/pashkovskii1919/replay.py
python docs/_replay.py pashkovskii1919 --check
python targets/pashkovskii1919/transfer.py
python targets/pashkovskii1919/validate_ru.py
python targets/pashkovskii1919/validate_ru.py --control
```

## Transcription doubts

Positions count active pairs within lines. Both transcriptions are preserved as first passes. The rows below give the editorial judgement after comparison. The reading marks doubtful words even when the original figures stand.

- Names (heading and V01) - read: Розану? и Дробине?, Дробинцу?; checked: image, decode, transcription; faint endings, possibly Розане and Дробнису. The name follows cipher т.
- 17 (R01.5, R02.4) - read: 17; checked: image, decode, transcription; the narrow first stroke differs from rounded 0. The alternative 07 gives посиваемий and вповне.
- 04 and 37 (R02.6, R03.12, R04.1) - read: 04 and 37; checked: image, decode, transcription; faint but repeated forms agree in вполне, внимания and я.
- 13 (R02.10) - read: 17?; checked: image, decode, transcription; crossed 7, first digit uncertain. Second pass 07. Even 17 gives заслуживат, short of the proposed verb.
- 21 (R04.8) - read: 24?; checked: image, decode, transcription; compare the next 04 and the second pass. Очеред still lacks ь.
- 23 (R05.4) - read: 23?; checked: image, decode, transcription; 03 gives прожу. The first loop is unclear.
- 15 09 09 (R05.9–11) - read: 05? 09 09; checked: image, decode, transcription; the second pass supports 05, but предать needs another change to 29.
- 36 and 14 (R07.6, R07.8) - read: 36 and 14; checked: image, decode, transcription; the small angular 4 differs from the later 11. Compare й in the first adjective.
- Cancellation (R08 after pair 2) - read: cancelled 19?; checked: image, decode, transcription; slash through the isolated pair after суду. Excluded.
- 18 (R09.1) - read: 18; checked: image, decode, transcription; open stroke like R12.3, unlike 08 in V02. The result is наказать.
- 29 38 47 (R10.2–4) - read: 29? 38? 47; checked: image, decode, transcription; weak final loops also allow 20 30. Both passes give 47, proposed р in авантюру.
- 17 (R11.6) - read: 17; checked: image, decode, transcription; crossed final 7, giving л in слагаю. Its meaning here remains unclear.
- 15 15 (R12.7–8) - read: 15 15; checked: image, decode, transcription; both first passes agree. The proposed second 05 in рекомендацию is an emendation.
- Clear words (V02, V04) - read: могу при, дать; checked: image, decode, transcription; cursive initials are faint, with possible ш or з on the second pass. The syntax supports the first pass.
- 01 (V05.6) - read: 01?; checked: image, decode, transcription; final stroke may be 4. Указания also needs 82.
- 68 (V07.5) - read: 68?; checked: image, decode, transcription; fold crosses the pair, read as 01 on the second pass. Сегодня is conjectural.
- 88 (V08.7) - read: 38?; checked: image, decode, transcription; open double curve favours 38 = ю over positing 88. The locked input still has 88.
- 19 and 07 (V09.4, V09.7) - read: 19 and 07; checked: image, decode, transcription; both passes favour 07 over the catalogue’s 17 and give подимав. No change to подумав.
- 16 (V12.8) - read: 16; checked: image, decode, transcription; both passes agree on final м at the lower edge.
- 28 and 07 (V13.4, V13.6) - read: 18? and 07?; checked: image, decode, transcription; narrow stroke near x 575 and cramped 07 or 03 near x 790. The two passes give пашуовский and пашкожский. The clear П. stands at the right.

## Remaining gaps

- Address, V01, V13 - blocker: illegible. The salutation and second name are faint. The cramped surname has conflicting pairs at V13.4 and V13.6. No corroborating signature.
- R02–03, R05.4, R10.2–3 - blocker: illegible. The first digit in R02.10, the start of 23 and the ends of 29 and 38 are doubtful. The first verb also needs a letter.
- R04–05 - blocker: too-short. Своя and о·еред lack a clear parallel. The single 21 may be 24. The two 09s in пренааь leave a repair even if 15 is 05.
- R10–12 and V01 - blocker: too-short. Доповнение слагаю рекоменнацию and дание have no secure join or parallel. Both first passes give 15 twice in R12.
- V02–08 - blocker: no-key-material. Only a structural guess gives 08. Pairs 25, 82, 68, 65 and the disputed 88 have no secure second context. The fold obscures V07.5.
- V09.1–7 - blocker: too-short. Both transcribers give подимав. There is no parallel to establish the intended verb.
- V09.8–V11.6 - blocker: no-key-material. The proposed infinitive, noun and verb depend on 74, 84, 55 and 54. No matching table or second message confirms those endings.

## Escalation

- [x] siblings — Checked the neighbouring letters and telegrams in file 48. No second witness to this pencil letter was identified. See [other files and limits](PRIOR_ART.md).
- [x] clear-pages — Screened all 61 viewer images. The address lists and instructions do not supply the missing prose.
- [x] known-keys — Tested the five maps above. On other sheets, 13 = в on image 44, 13 = ч on 50 and 19 can give а on 59, conflicting with п or и here.
- [x] print — Checked the party bulletin, Ukrainian document collections, the Kharkiv collection and cipher bibliographies. OCR and partial access limit the search.
- [x] key-rebuild — Tested the structural predictions separately and tried nine contextual additions. A uniform shift fails. The single 21 remains open.
- [x] retry — Enlarged doubtful signs and compared two complete transcriptions. The second was made before opening the first transcription and key, with the proposed gist and names already known.

## Credit and AI disclosure

TsDAHOU, Kyiv, provides the scans. Daniel Bourdeau identified the leaf for the catalogue. The Russian corpus is due to Wikipedia contributors and tttzqw / Gemini 4 Carbon. The validator adapter follows kubaniec1920 and kwadrat1921. The replay uses the Cyrillic escapes of trud1920 via kwadrat1921.

Google Gemini found the key and proposed the first reading. OpenAI Codex transcribed the leaf again, reviewed the reading, reproduced the tests and prepared the files and translation. All model reviews were internal. Craig Vander Galien takes responsibility for the submission.

Human review: Craig Vander Galien reviewed this reading.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [P. Pashkovskii to Rozan and Drobin, 1919](https://www.ww1ciphers.com/m/4294) (his count: 238 of 238 (deciphered)). 98% of his words stand without brackets; our key on our transcription gives 71% letter for letter. This folder counts words in its own words.tsv, where a word on a rare or probable cell is a hole, and its replay holds the profile to that count. State kept.

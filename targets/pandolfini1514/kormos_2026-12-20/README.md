# pandolfini1514: a new reading of 307, 309, 310, 311 and 322

Attila Kormos (HDecode), 20 December 2026. Sent as asked by the maintainers in [issue #2902](https://github.com/dbourdeau/cyphersolver/issues/2902) (comment of 20 Dec 2026,
22:48 UTC): the transcriptions, the values with their sources, and the script that spells the readings as text. The system,
key v6 and the base readings are Brice Dudout's; Daniel Bourdeau found the letters. What is new is listed in the issue and,
sign by sign, in `values.tsv`. Nothing outside this folder is changed: `NOTES.md`, `profile.json` and the files of the target
stay as they are, for the maintainers to build the reading in.

## Files

| File | What it holds |
|---|---|
| `transcription_<doc>.txt` | the signs, line by line, one section per page (`# ===== c. … =====`); line labels follow `../transcription_<doc>.txt` |
| `reading_<doc>.md` | a summary of the letter, the counts, and the reading in Italian with its marks |
| `translation_<doc>.md` | the English translation, with the same marks and holes as the reading |
| `values.tsv` | every value `spell.py` uses, and four found only in the letter pairs (`T`, `B^~`, `.42.`, `.77.`): grade, who published it first, when we reached it, the key v6 value, the evidence |
| `spell.py` | matches each sign to the letters of the reading and writes the two files below (standard library only) |
| `decryption_<doc>.txt` | the unedited output: `values.tsv` applied to the transcription sign by sign; a sign with two values shows both (`c/b`), a code with no value is `[17]` |
| `spelled_<doc>.txt` | each transcription line, and under each sign the letters it gives in the reading; where the reading departs from the decryption it is marked (`?x/y`, `+abc`) |

## Counts

| Letter | Write-up: certain / all | This reading: certain / all | Probable | Open groups |
|---|---|---|---|---|
| 307 | 205 / 291 = 70.4% | 294 / 294 = **100.0%** | 0 | 0 |
| 309 | 59 / 83 = 71.1% | 86 / 89 = **96.6%** | 0 | 1 |
| 310 | 703 / 1,061 = 66.3% | 920 / 930 = **98.9%** | 10 | 0 |
| 311 | 424 / 664 = 63.9% | 543 / 549 = **98.9%** | 3 | 1 |
| 322 | 84 / 180 = 46.7% | 159 / 163 = **97.5%** | 4 | 0 |

Counted with the rule of the write-up (certain words alone; an open group counts as 3 words; text in clear not counted). 333 is unchanged.
Your recount from the issue differs from ours by a word or three in 310 and 311, from how elided forms are split; please use your count.

All but 322 were written in February and March 1515, between the accession of Francis I (1 January 1515) and the campaign that
ended at Marignano (13-14 September 1515), while the Emperor, the Catholic King, Milan and the Swiss formed a league against France.
A short summary of each letter heads its `reading_<doc>.md`.

## The script

```text
python spell.py                  per page: signs, signs that give the reading, signs that do not, letters with no sign
python spell.py --list           with every sign that does not fit and every letter that has no sign
python spell.py --where F^~ B^1  every place of these signs, with the reading around it
python spell.py --write          writes decryption_<doc>.txt and spelled_<doc>.txt
python spell.py --check          stops with an error if one of those files is not current
```

Each page of a transcription is matched to the letters of its reading by the alignment with the fewest faults: a sign
whose values do not give the next letters costs 1, and so does a letter of the reading that no sign gives. Where a sign
has two values (`2` = c or b, `9` = v or z, bare `r` = d or h on c. 380v), the alignment takes the one the reading has.
Result: **5,281 signs, 5,275 give the reading, 6 do not, 20 letters of the reading
have no sign.** All of them are listed under the doubts below (`python spell.py --list` shows each with its place). A good fit shows that the reading follows from the transcription and the
values. It does not show that the signs were transcribed right: for that the images are needed.

On the rule of 16 Nov 2026 (the decryption is the unedited output of the key): `decryption_<doc>.txt` is that output for
`values.tsv`, and `spelled_<doc>.txt` marks every place where the reading departs from it. Where `values.tsv` gives a sign
two values (`2` c/b, `9` v/z, bare `r` d/h on c. 380v, `.4.` cristianissimo/maestà), the reading takes the one that fits. Of
the words with a sign that does not fit or a letter with no sign, all are marked probable except five, which are plain as
on the write-up page: ambasciadore and insieme (310 A1), Suffort (310 A6, A10) and beneficio (310 C8). Counted as holes
under the rule of 19 Nov 2026, 310 would have 915 certain words of 930 instead of 920.

## Sign names

Sign names follow `../frozen/LEGENDE.md`, with these additions: `Γ` = the h sign, kept apart from bare `r` = d
(not kept apart on c. 380v) · `Δ` = small closed triangle, m · `A` = open A, ben · `dq` = small loop at the left foot of
a tall stem, b · `Φ` = tall stem through a double loop, x · `J#` = ss · `6#`, `c#`, `4#`, `r#`, `t#` = doubled bb, cc,
ll, rr, tt · `ff` = ff · bare `t` directly before `7` = f · `W` i, `O` o, `Q` e, `p` u (bare vowels) · `^~` = a broken
squiggle or bar above · `Ē` / `E` = square E with / without a long bar and second short stem · `v` = the small 4-like or
u-like sign, tanto; `v^0` tempo · `L^~` volere · `V^0` = closing mark, no value. A superscript stands with the sign it is
read with; on the page it is often written a little to the left or right. The flat and the looped 2 are both written `2`.

## Places to check on the images

The maintainers will check a sample of the new word signs and 310 D17. These are all their places in the five letters
("sign" = its number in the line of the transcription). Images on the MAP portal: [307](https://archiviodistatofirenze.cultura.gov.it/map/ricerca/ricerca-su-filza/?f=72&d=307&c=),
[309](https://archiviodistatofirenze.cultura.gov.it/map/ricerca/ricerca-su-filza/?f=72&d=309&c=), [310](https://archiviodistatofirenze.cultura.gov.it/map/ricerca/ricerca-su-filza/?f=72&d=310&c=), [311](https://archiviodistatofirenze.cultura.gov.it/map/ricerca/ricerca-su-filza/?f=72&d=311&c=), [322](https://archiviodistatofirenze.cultura.gov.it/map/ricerca/ricerca-su-filza/?f=72&d=322&c=); the pairs [315](https://archiviodistatofirenze.cultura.gov.it/map/ricerca/ricerca-su-filza/?f=72&d=315&c=),
[316](https://archiviodistatofirenze.cultura.gov.it/map/ricerca/ricerca-su-filza/?f=72&d=316&c=), [320](https://archiviodistatofirenze.cultura.gov.it/map/ricerca/ricerca-su-filza/?f=72&d=320&c=), [321](https://archiviodistatofirenze.cultura.gov.it/map/ricerca/ricerca-su-filza/?f=72&d=321&c=), [330](https://archiviodistatofirenze.cultura.gov.it/map/ricerca/ricerca-su-filza/?f=72&d=330&c=), [331](https://archiviodistatofirenze.cultura.gov.it/map/ricerca/ricerca-su-filza/?f=72&d=331&c=).

| Sign | Line | Page | Sign | Reading |
|---|---|---|---|---|
| `F^~` | 310 C3 | c. 380v | 37 | …* simil cosa, et **però [essere]** stato **a papa prefix… |
| `F^~` | 310 C8 | c. 380v | 18 | … non si trovassino in **[essere]** da posser fare {qualc… |
| `F^~` | 310 G3 | c. 381v | 9 | …* Cattolico si ritrae **[essere]** un gran sospecto et t… |
| `F^~` | 311 A7 | c. 382r-v | 9 | …ondamento, **ma** per **[essere] repugnante alla** ragio… |
| `F^~` | 311 B5 | c. 382r-v | 1 | …trovai questa notitia **[essere]** già **seminata nel** … |
| `F^~` | 311 B11 | c. 382r-v | 7 | …itia da Roma ritragho **[essere]** homo di qualità da po… |
| `F^~` | 311 C2 | c. 382r-v | 16 | …imo, per via di **Roma, [essere]** suto accertato la .2.… |
| `F^~` | 311 C3 | c. 382r-v | 1 | …on le Signorie vostre **[essere]** entrato nella legha, … |
| `F^~` | 322 L13 | c. 401r | 5 | … pensiamo che possino **[essere]** Monselice, Esti et Mo… |
| `B^1` | 307 L8 | c. 369r | 16 | …re trovato li Svizeri **[assai]** ostinati, havendoli l… |
| `B^1` | 310 C4 | c. 380v | 39 | …tà ha monstro restare **[assai]** satisfacta del papa, … |
| `A` | 307 L15 | c. 369r | 24 | …ad havere; ma accerto **[ben]** vostre Signorie, **pe… |
| `A` | 310 C8 | c. 380v | 32 | …ser fare {qualche} gran [ben]eficio alla sede apostol… |
| `A` | 310 D9 | c. 381r | 37 | …dreto** in Angliterra **[ben]** expedito, et che **me… |
| `A` | 310 D14 | c. 381r | 36 | …a frontiere **sarebbono [ben] fornite**, et che il pr… |
| `A` | 310 E4 | c. 381v | 12 | …Francia, et che saria **[ben]** gioioso che nascessi … |
| `A` | 310 E4 | c. 381v | 38 | … occasione di possere **[ben]ficare cotesta città**, … |
| `A` | 322 L13 | c. 401r | 27 | …nana, delle quali, **se [ben]** ci ricorda, crediamo … |
| `P` | 310 A7 | c. 380r | 3 | …e lo accordo seguirà ad [ogni] modo, et costoro dal ca… |
| `P` | 311 A2 | c. 382r-v | 24 | …**in brevi** sperano ad [ogni] modo. [clear: Per la mi… |
| `P` | 311 A4 | c. 382r-v | 25 | … biancha. Questa fama **[ogni]** dì cresce, et nel **p… |
| `P` | 322 L8 | c. 401r | 21 | …eglio indirizare** in **[ogni]** occasione **dalle ban… |
| `M^n` | 311 C9 | c. 382r-v | 22 | … **mal si possa fidare. [Nondimeno]** io **referisco tale n… |
| `T^t` | 310 D9 | c. 381r | 2 | …disse allo oratore **di [Sua Santità]** et a me come haveva r… |
| `T^t` | 311 C3 | c. 382r-v | 19 | …ella legha, et havere **[Sua Santità]** subscripti alcuni **c… |
| `.iij^m.` | 310 D17 | c. 381r | 15 | …cozeria** di presente **[3000]** lance **fra in Borgog… |

The letter pairs show the same signs with a decipherment of the time: `T^t` in 320 verso L3 (= 321 "lo animo di S. S.tà")
and 330 L10 twice and L12 (= 331 "S. S.tà"); `M^n` in 320 L3 (= 321 "nondimeno"); `A` in 320/321 ("ma pensiamo ben menati")
and 330/331 ("se bene sua Maestà"); `P` in 315/316 ("ad ogni modo"); `F^~` in 320/321 ("esser"). `B^1` has no clear copy:
it rests on five places in context (see `values.tsv`).

## Transcription doubts

- `y` (310 A1) - read: m in {a}mbasciadore; checked: image, decode; the sign wants n. 322 L2 also writes "anbasciadore", so it may be the writer's spelling.
- `S^2` (310 C7) - read: {monstrò}; checked: image, decode, transcription; the reading wants `5^2`. S and 5 are easily confused in this hand.
- `5^5` (310 C8, G2) - read: {qualche}, {qua}; checked: image, decode, transcription; the reading wants `S^5`.
- `5^4` (310 D5) - read: {questi}; checked: image, decode, transcription; the reading wants `S^4`.
- `5^4` (310 D10, first sign) - read: me in "mecteva"; checked: image, decode, transcription, drawing; both blind readers had `3^4`. The raised 4 runs into the sign, but it has the flag of a 5 and no upper hook of a 3. "Mectere" in 310 A10 is spelled the same way.
- `8^2` (310 D15) - read: {finito}; checked: image, decode; the 8 with a raised 2 is written over another sign, and the syllable ni has no sign.
- `.iij^m.` (310 D17) - read: 3000; checked: image, decode, transcription, drawing; three minims between the points, as the last three of `.xxiij.` in 311 B1, and a raised m. The write-up has `.uij.`.
- `5^4` (311 C13) - read: {modo}; checked: image, decode, drawing; the raised 4 is blotted, modo wants `5^2`.
- blot (311 C14, first sign) - read: {tale}; checked: image, decode, transcription, drawing; a clear raised 5 over a blot; one blind reader gives `8^5`, and the next sign is `x^4`.
- `A` (310 E4) - read: "benficare", as written; checked: image, decode; a vowel is missing.
- "sua" (322 L6) - read: "fra sua Sanseverino"; checked: image, decode; "sua" is clear on the image, perhaps for "sua signoria".
- `Γ` / `r` (c. 380v) - read: h or d by the sense; checked: image; the two shapes are not kept apart on this page.
- spelling (310 A1 insieme, A6 and A10 Suffort, C8 beneficio) - read: the full word; checked: image, decode; one letter has no sign, which we take for the writer's spelling or abbreviation.
- `N`, `q^e`, `q^oo`, `M^n`, `A^~`, `T^x`, `T^s` - one place each in these five letters, so each rests on that place and on the evidence in values.tsv.

## People and places named

The translations use these identifications. Only `.51.` and `.64.` are sign values (see `values.tsv`); the rest is
historical context, with the source and who made it.

| In the letter | Who or what | Source | Found by |
|---|---|---|---|
| madama di Angulem (309) | Louise of Savoy, the King's mother | her title as Duchess of Angoulême | HDecode notes, 16 Dec 2026 |
| la figlia del duca Valentino (309) | Louise Borgia, daughter of Cesare Borgia and Charlotte d'Albret | Sanuto, *I diarii* XX, May 1515: the Venetian ambassador's letters from Rome of 2, 3 and 5 May report that a marriage of "magnifico Lorenzin" with the daughter of Duke Valentino, who is with the King of Navarre, "monsignor de Libret", in France, was being negotiated | HDecode notes, 16 Dec 2026 |
| the league (310 C2, 311) | Pope, Emperor, Spain, Milan and the Swiss, without Florence | Sanuto, *I diarii* XX, August 1515: "in li capitoli è Papa, Imperador, Spagna, Milan et sguizari; non vi è fiorentini". Later than the letters, but it fits `.23.` = {duca di Milano} and Pandolfini's doubt that Florence had joined | HDecode notes, 16 Dec 2026 |
| the Anglo-French accord (310, 311) | the peace renewed with Henry VIII, dated 5 April 1515 | Guicciardini, *Storia d'Italia* XII.10 (Francis I confirmed his predecessor's agreement; Scotland given three years to join); *Recueil général des anciennes lois françaises* XII/1, p. 31, no. 24 and note 1 (the date; Scotland and, after Venice, Florence named on the French side) | OpenAI Codex, 20 Dec 2026 |
| il vescovo di Lancres (322) | the bishop of Langres: Michel Boudet, bishop from 1511 or 1512 | data.bnf.fr (Michel Boudet); catholic-hierarchy.org (bishop Boudet) | HDecode notes, 16 Dec 2026 |
| Rubertet `.51.`, Sanseverino `.64.` (322; Sanseverino also 311) | Florimond Robertet, secretary of the King; Cardinal Federico Sanseverino | the Medici's letter from Rome of 31 Oct 1514 (Desjardins-Canestrini II, pp. 667-668); Aymeloglu's 190/191 | Andrew Aymeloglu (values); HDecode, 20 Dec 2026 (322) |
| Nerbona (310 C7, probable) | the archbishopric of Narbonne, given to Cardinal Giulio de' Medici on 14 Feb 1515 | Cardinal Giulio's letters from Rome of January 1515 ask the King for it (Desjardins-Canestrini II, pp. 678-679, 686-688) | HDecode, 20 Dec 2026 |
| il duca di Suffort (310), di Sufort (311); la regina biancha (311) | Charles Brandon, Duke of Suffolk; Mary Tudor, widow of Louis XII | general history: the two married in secret in Paris in early March 1515; the rumour of 311 (4 March) is about that marriage | HDecode, 20 Dec 2026 |
| the Duke of Ferrara (322 L10-L14) | Alfonso I d'Este | general history | HDecode, 20 Dec 2026 |
| Mons.re della Ghiscia (310) | Monsieur de La Guiche, French envoy in England | not identified further: the calendar *Letters and Papers, Henry VIII* did not open on 21 Dec 2026 | - |

## Remaining gaps

- `.17.` (311 C6) and `.48.` (309 A1): the figures are clear, the values are open. Blocker: no decipherment of the time
  has been found for them. The other letters of the filza (281-350) could not be checked: the ASF image server did not
  answer on 20 Dec 2026.
- Probable words:
  - 310: Monstrasi, pure, forse, .23., Nerbona, Monstrò, qualche, questi, finito, qua
  - 311: forse, modo, tale
  - 322: Sua, Excellentia, Sua, Signoria
- 310 A (c. 380r) has no blind transcription.
- No palaeographer has checked the reading. "Certain" means that the signs are clear to us, the values are attested and
  the sentence is sound.

## Images and their conditions

We worked from the images of the Archivio di Stato di Firenze on its MAP portal (filza 72: docs 307, 309, 310, 311, 322
and the pairs 315/316, 320/321, 330/331, 338/339). No image and no cutting is in this folder or in the issue. The condition
we know of is the archive's rule for publishing its images (notification, the exact shelfmark and a set credit line); the
archive has not been notified, so nothing is published. No reproduction was ordered from the archive, so no order form
applies. We have not established whether the portal's terms say anything about reading the images with an AI assistant.
Attila Kormos chose to use the images this way.

## Who did what, and the tools

Attila Kormos directed the work and redrew disputed signs by hand: 310 C6-C9 on 17 Dec 2026, and 40 places in these letters
and in 320 on 20 Dec 2026 (310 D10 and D17, the two E signs, the shape of `N`). OpenAI GPT-6.3 Astra made the two blind
transcriptions of eight pages (20 Dec 2026). OpenAI Codex (GPT-6) checked our description of the letters against the
write-up and the archive (20 Dec 2026), and wrote the source note on the 1515 peace (see "People and places named").
An assistant in GitHub Copilot (VS Code), running DeepSeek V4.1 and GLM 5.3, took over the first results on 16-17 Dec
2026: the checks in Sanuto, the identifications marked "HDecode notes, 16 Dec 2026" above, and the OCR tests (no OCR
engine reads this hand). Anthropic Claude Opus 5.5 (Claude Code) made the other transcriptions, the letter pairs, the
comparison, the decoding, the image checks, the readings, the translations, `spell.py` and this folder. A general
image-reading model helped in a first pass on 16-17 Dec 2026; its version was not recorded. Every value and reading was
checked again on the images by Claude Opus 5.5 and, where marked, by Attila Kormos.

## Credit and licence

Please credit: Attila Kormos (aiasz), https://aiasz.hu/history/

Readings, transcriptions, translations, values and notes: CC BY 4.0. `spell.py`: MIT, as the code of this repository.

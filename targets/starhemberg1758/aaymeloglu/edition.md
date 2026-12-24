<!-- Copy, 23 Dec 2026, of starhemberg-1758/edition-2026-09-21/README.md in aaymeloglu/unsolved-ciphers. File names in it are that repository's. -->
# Starhemberg, Paris, 23 May 1758

## Result

**Deciphered: 182 of 190 cipher words (95.8%) read with the surviving 1752 key, with no digit of the letter changed** ([CONVENTIONS.md](https://github.com/aaymeloglu/unsolved-ciphers/blob/main/CONVENTIONS.md) section 7). The German below covers the whole cipher text; the eight holes are in square brackets.

The edition of 21 September 2026 changed thirteen digits at eleven places. A recheck of the key on 23 December 2026 removed all of them. The key book DECODE R1698 holds two kinds of table: numerical ones for deciphering, and alphabetical lists for enciphering. The alphabetical lists have copying errors, and the letter repeats four of them, so its author enciphered from the lists in this book or from a copy with the same errors. A copy is likelier: the letter has 31070 for *Bericht*, which the numerical table gives and the list in this book leaves out.

| Place | Letter | List in R1698 | List in R1695 | Numerical table | Reads |
|---|---|---|---|---|---|
| R2 | 31211 | es: **31211**, 31429 | es: 31221, 31429 | 31221 | *es* |
| R3, V10 | 31168 | s: 31154, 31447, **31168** | s: 31368 | 31368 | *Statssecretario*, *Beseres* |
| R4-R5 | 30073 | sich: **30073** | sich: 31073 | 31073 | *vorsichtig* |
| V6, V8 | 55 | en: **55**, 31158, 31275 | en: 95 | 95 | *entschließen*, *setzen* |

31211 is also *be* in the letter (*behändigte*, *behalten*) and 31168 is also *u* (*vergnüglichere*), their values in the numerical table. Both uses are what the faulty lists predict. The other September repairs came from misreadings of the key: 31389 is *Engelland* in every copy, and 31329 is *Ständen* (*itzigen Umständen*).

Two model readers were each given the list entries as 22 shuffled strips, without the key or the letter. Both read 31211, 30073, 31168 and 55 in R1698 and 31221, 31073, 31368 and 95 in R1695. Both marked three of the R1698 entries as less than certain: 30073 (or 30673), 31168 (or another digit for the 6) and 55 (or 95). On the enlarged page the 55 has the same two figures as the 55 of *Handlung* in the next column, and the letter has these numbers exactly where the text needs *sich*, *s* and *en*. Every other Secunda number in the letter was looked up in the list of R1698 and agrees with it, except 31070.

## The count

| Count | Words | Share |
|---|---|---|
| Read | 182 of 190 | **95.8%** |
| Read by the numerical tables alone, without the lists of R1698 | 176 of 190 | 92.6% |
| Read if 99 = g and 119 = *und* are accepted | 188 of 190 | 98.9% |

The holes:

- **Hoffnun[g]** twice, **vorsichti[g]**, **[g]schicktes**: the letter has 99, which the tables give as *man* (Prima) and *er* (Secunda). The G line of the lists begins with the doubled letter, *gg. 31114* and *gg 31004*, and that *gg* looks just like the number 99. The clerk probably took it for a code. No table gives 99 = g, so the words are not counted. In *Zi-n-er* (the courier Zinner) 99 is *er*, as the Secunda table has it.
- **[und]** twice: the letter has 119, which is not in the key. The key has 49 for *und*. The 4 in the list is open at the top, so the clerk may have read 49 as 119, but both blind readers saw 49 there, and the word is not counted.
- **ersp[rie]ßlichen**: the groups give *er-sp-s-lichen*.
- **gemacht[e]**: the groups give *ge-macht*. The key has 31403 as *Macht, -en*, with no *-e*, in the table and in the list.

Six words rest on the lists of R1698: the five in the table above and *gleicher*, whose ending *-er* the list gives for 02 (*che, -r, -s, -t*) and the numerical table does not (*ch, -t, -n, -e*).

The outside review asked whether the last digit of 31405 (*bey*, V5) is a 6. It is a 5: every 6 in the letter has a tall loop above the line, and this figure has none.

## German reading

### Cleartext opening

> Hochgebohrner Herr Graf!
>
> Ew. Hochgebohrn letztere an den Hof erstattete Bericht-Schreiben durch die Post, und jenes, so Dieselbe durch einen aus Cadix gekommenen französischen Courier abgehen lassen, habe richtig erhalten, und an des Herrn Hof-Canzlers Excellenz gehörig eingeschickt, und zumahlen das letztere noch den nämlichen Tag, als ich es überkommen, durch einen eben zur Abreise fertig gestandenen Courier ohne Verzug weiters expediert.

This is lightly normalized from the manuscript's cleartext. *Gehörig* and some minor endings are less secure than the substance: receipt of two communications and prompt forwarding to the court chancellor.

### Encrypted text

> So stattlich, als ich nun den Innhalt derselben gefunden, so große Hoffnun[g] mache mir, daß es deroselben annoch gelingen werde, die durch das dem Statssecretario Wall behändigte sehr treflich gefasste Memoir so geschickt als vorsichti[g] eingeleitete Handlung nunmehro immer offen zu behalten und dem spanischen Hof nach [und] nach zu solchen Resolutionen zu vermögen, die entweder dem Krieg eine vergnüglichere, als die dermahlige Gestalt ist, geben oder uns einen ersp[rie]ßlichen [und] honorablen Frieden verschaffen könnten;
>
> und gibt mir zumahlen die von dem **Farinelli gegen Euer Hochgebohrn** und von dem **Wall gegen den französischen Botschafter** fast zu gleicher Zeit gemacht[e], gäntzlich gleichförmige Äusserung sehr große Hoffnun[g], daß schon Minorca an Spanien überlassen würde, worzu sich Frankreich bey itzigen Umständen wohl leicht entschließen wird, alsdann dieser Hof an den Krieg mit Theil nehmen und andurch den engelländischen und preußischen Hof in sehr große Verlegenheit setzen würde.
>
> Da ich nun Euer Hochgebohrn durch den Courier Zinner zu erstattenden Berichten mit vielem Verlangen entgegensehe, so könte indessen nichts Beseres einrathen, als in dem bereits eingeschlagenen Weeg fortzufahren und den Wall so viel nur immer möglich durch dero [g]schicktes Benehmen zu weiteren Vertrauenausserungen zu vermögen.

Capitals, punctuation, word division, umlauts and doubled consonants are editorial, and so are three spellings: the key's syllables give *giebt*, *gänzlich* and *engelländschen*. The key gives many entries a choice of endings (*hand-lung/en*, *me-t/n/r*, *nicht-s*), and the writer leaves the choice to the reader. A word counts as read when the key lists its ending; `endings.tsv` gives the entry for each ending used. The Cyphersolver project's count of this letter lists none of these words as a hole either.

### Cleartext closing

> Ich beharre mit aller Hochachtung
>
> Ew. Hochgebohrn
>
> gehorsamster Diener
>
> Georg Graf und Herr von Starhemberg
>
> Paris den 23ten May 1758.

The recipient's name is not given. The identification with Rosenberg is contextual.

## English translation

> High-born Count,
>
> I have duly received Your Lordship's latest dispatch to the court, sent by post, and the one you sent through a French courier who had come from Cadiz. I forwarded them to His Excellency the Court Chancellor. In particular, I sent the latter onward without delay on the very day I received it, through a courier who was already ready to depart.
>
> As splendid as I found their contents, so great are my hopes that you will still succeed in keeping always open the negotiation, begun as skillfully as cautiously through the excellently drafted memorandum delivered to Secretary of State Wall, and in bringing the Spanish court little by little to resolutions that would either give the war a more favorable turn than its present one or secure for us an advantageous and honorable peace.
>
> In particular, the entirely matching statement made by **Farinelli to Your Lordship** and by **Wall to the French ambassador**, at nearly the same time, gives me very great hope that Minorca would indeed be ceded to Spain. In the present circumstances France will probably agree to this readily, and that this court would then join in the war and so put the English and Prussian courts in very great difficulty.
>
> As I now await with great eagerness the reports Your Lordship is to send through the courier Zinner, I could meanwhile advise nothing better than to continue along the course already taken and, through your skillful dealings, to move Wall as far as at all possible to further confidences.
>
> I remain, with the greatest respect, Your Lordship's most obedient servant,
>
> Georg, Count and Lord of Starhemberg
>
> Paris, 23 May 1758.

*Schon* before Minorca is rendered "indeed". The passage expresses a hope about Spain, not a Spanish promise. "This court" is the Spanish court; the author writes from Paris.

## Manuscript and key evidence

| Evidence | Reading | Note |
|---|---|---|
| V1 ends `…31466535` | *mahl / die / von / dem* | The final 5 is on the photograph and missing from the Cryptiana transcription. |
| V2 ends `…31315311` | with the next line *wa / l / gege / n* | The final 11 is on the photograph. |
| V9 ends `…311136231` | *en / t / gege / n / s / eh* | The final 31 is on the photograph. |
| Secunda 31183 | **Farinelli** in the central statement, *no* in *Minorca* | The key gives both values. |
| Prima 31115, Secunda 31010 and 31126 | *gegen* twice, *entgegensehe* | The key writes *ge - gege*. |
| 883 at the start and end | not read | It may frame the message. The surviving instructions do not mention it. Not counted as a word. |
| 854 on R2 | comma | The mark stands over the next digit. |

## Reproduction and sources

`python3 build.py` decodes the digits as they stand, checks the German against the groups letter by letter, writes the token files and makes the count; `--check` compares with the committed files. All 1,726 digits parse into 407 groups with no invalid group, and both table changes fall where the key puts them. By group: 398 H, 7 I (99 four times, 119 twice, the displaced comma), 2 M (883 twice).

- `manuscript-lines.json`, `collation.json`: the 21 cipher lines and what the photographs add to the Cryptiana transcription.
- `key-corrections.tsv`: every key value that differs from the older working tables in this folder's parent, with the page it was read on.
- `endings.tsv`: the endings the key lists for each entry that is used with one, and where.
- `manuscript-tokens.json`, `manuscript-roots.txt`, `alignment.tsv`: the key output, with line and digit positions.
- `passages.json`: the German and English. `verification.json`: the count.

Photographs supplied by **Satoshi Tomokiyo**, with **Alexandre Pillon's permission**, 21 September 2026. Neither they nor the DECODE images are redistributed.

Sources: [Cryptiana's transcription](https://cryptiana.web.fc2.com/code/variable2.htm#Starhemberg); [DECODE R1695](https://de-crypt.org/decrypt-web/RecordsView/1695) and [R1698](https://de-crypt.org/decrypt-web/RecordsView/1698), the two copies of the key; [R1696](https://de-crypt.org/decrypt-web/RecordsView/1696) and [R1697](https://de-crypt.org/decrypt-web/RecordsView/1697), instructions and worked example; [Antal, Mírka and Kováč](https://doi.org/10.1080/01611194.2025.2457096), a study of the cipher system; [Wille's journal](https://archive.org/stream/mmoiresetjournal01will/mmoiresetjournal01will_djvu.txt), 5 September 1759, vol. 1, p. 120, for a courier Zinner, possibly the same man.

Gemini (through Antigravity) and GPT (through Codex) reviewed this edition from the text files on 23 December 2026. Both questioned words whose endings the files did not show. Every ending was then looked up on the key images: one, in *gemacht[e]*, is not in the key and is now a hole, and the others are recorded in `endings.tsv` and `key-corrections.tsv`. The reviews also corrected *gäntzlich* and six places in the English.

Research and edition: Andy Aymeloglu with OpenAI Codex, 17-21 September 2026, and Claude (Opus 5.6), 23 December 2026. This is not a claim of a first decipherment.

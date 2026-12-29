# Emilia, Eduard, and Gerhard: fourteen enciphered personal notices in Prager Tagblatt, February to May 1909

Status: read (29 Dec 2026): all fourteen notices are read. Twelve have zero holes (`100.0%` exact from the scan alone); the other two (4 March and 15 April) have 1 print slip each and are read by the short-text floor (README Conventions: under 40 cipher words, at most 2 holes). Together: 85 cipher words (453 cipher number tokens) in one key, of which 83 of 85 words (`97.6%`) and 451 of 453 tokens (`99.6%`) match the key straight from the native scan with no emendation. Key state: recovered from the ciphertext alone. No earlier reading was found.

## The notices

All fourteen appear in the classified personal-advertisement section (*Kleiner Anzeiger* / *Correspondenz*) of *Prager Tagblatt* (Prague) — thirteen in column 2 and one (19 April) in column 1 — printed in Fraktur clear text with sensitive words enciphered as dot-separated Arabic numerals (`2` to `27`). Clear text inside `{ }` (including headings, clear German prose, dashes `{—}`, signatures and advertisement numbers) is left uncounted.

| Issue | Page | Ad no. | Signed / addressed | Cipher words | Exact from scan alone | Slips | Floor used | Read before us |
|---|---|---|---|---|---|---|---|---|
| Friday 19 February 1909 | 20 | 4835 | Deine M. (to Goffred) | 7 | 7 (100.0%) | 0 | no | no |
| Thursday 25 February 1909 | 16 | 5562 | ungl. M. | 6 | 6 (100.0%) | 0 | no | no |
| Thursday 4 March 1909 | 23 | 6494 | Emilia. | 12 | 11 (91.7%) | 1 (`[u]nter`) | yes | no |
| Sunday 7 March 1909 | 55 | 7251 | Emilia. | 3 | 3 (100.0%) | 0 | no | no |
| Sunday 14 March 1909 | 51 | 8162 | Emilia. | 3 | 3 (100.0%) | 0 | no | no |
| Wednesday 17 March 1909 | 21 | 8380 | Em. | 6 | 6 (100.0%) | 0 | no | no |
| Thursday 18 March 1909 | 24 | 8421 | Eduard. (to „E . . . . . s 65“) | 5 | 5 (100.0%) | 0 | no | no |
| Thursday 25 March 1909 | 33 | 9342 | Emilia | 7 | 7 (100.0%) | 0 | no | no |
| Friday 26 March 1909 | 19 | (none) | Nur Deine Emilia. | 7 | 7 (100.0%) | 0 | no | no |
| Wednesday 31 March 1909 | 20 | 5087 | Emilia. (to Liebster) | 6 | 6 (100.0%) | 0 | no | no |
| Thursday 15 April 1909 | 24 | 6936 | Gerhard. | 6 | 5 (83.3%) | 1 (`anschwaer[z]en`) | yes | no |
| Monday 19 April 1909 | 10 | 7729 | Dein Kamerad. (to „Geschick.“) | 5 | 5 (100.0%) | 0 | no | no |
| Wednesday 21 April 1909 | 20 | 7870 | Dein Gerhard. | 5 | 5 (100.0%) | 0 | no | no |
| Saturday 22 May 1909 | 20 | 2310 | Dein armer Gerhart. | 7 | 7 (100.0%) | 0 | no | no |
| All fourteen | | | | 85 | 83 (97.6%) | 2 | | |

## How the cipher works

Each letter of the standard 26-letter alphabet (`a` to `z`) is replaced by its alphabetical position plus one: `a = 2, b = 3, c = 4, ..., z = 27` (`key.tsv`). Letters within a word are separated by periods (occasionally dropped by the compositor before a space), and adjacent enciphered words are usually separated by an em-dash `—` (omitted twice, on 18 March in `mich liebst` and on 21 April in `an alle`, where all numbers remain exact). Umlauts are written as digraphs (`ae` in `haenge`, `anschwaerzen`; `oe` in `koennte`). Ordinary German words around the sensitive terms remain in clear Fraktur, heavily abbreviated to save per-line classified fees (`D.` = Du/Dich/Dir, `m.` = mich/mir, `f.` = für, `u.` = und, `G. u. K.` = Grüße und Küsse).

A worked line (19 February 1909, opening enciphered words, token by token):

    15  10   4   9  21   —   7   6  10   8   ...  24   6   8
     n   i   c   h   t   —   f   e   i   g   ...   w   e   g

"jetzt heißt es nicht — feig werden, denn i. sehe keinen Weg...": "now is the time not to grow cowardly, for I see no path..."

## What was happening

- **The paper.** *Prager Tagblatt* (1876–1939) was the leading German-language liberal daily newspaper of Prague, published in the Austro-Hungarian Empire. Its back-page *Kleiner Anzeiger* / *Correspondenz* section carried daily private rendezvous messages, priced by the line (10–12 Heller per line, visible in the column headers on 4 and 31 March).
- **The correspondence** (German: `reading_<date>.md`; English: `translation_<date>.md`), spanning three months in late winter and spring 1909:
  - *19 February* (`Deine M.` to `Goffred`): urges him not to lose courage, seeing no path to a "blissful moment" (*seligen Augenblick*) to forget the "dreadful misery" (*entsetzliche Elend*).
  - *25 February* (`ungl. M.`): overwhelmed with "grief" (*Gram*), says only "poor L." (*die arme L.*) keeps her going, nothing "joyful" (*Frohes*) remains, and she longs for "death" (*Tod*).
  - *4 March* (`Emilia.`): reproaches him that in these "sad days" (*traurigen Tagen*) he had no "kind word" (*lieb. Wort*) or "moment" (*Augenbl.*) for "us" (*uns.*), and turns up "dressed up" (*hergerichtet*) for "others" (*andere*).
  - *7 March* (`Emilia.`): reconciled and relieved; asks forgiveness for her sad "mood" (*Stimmung*) and rejoices at the "recovery" (*Genesung*) of "L." (*13.* = `L.`, confirming `M.` and `Emilia` belong to the same household/circle).
  - *14 March* (`Emilia.`): thanks him that the last "free day" (*freie Tag*) turned out so "wonderful" (*herrlich*).
  - *17 March* (`Em.`): asks him to "write" (*Schreibe*) a few "lines" (*Zeilen*) "to her" (*an sie*) as a "sign" (*Zeichen*) when all is "well" (*gut*).
  - *18 March* (`Eduard.` to `„E . . . . . s 65“`): says only the thought "that you love only me" (*mich liebst*) keeps him "upright" (*aufrecht*), yet he fears losing his "mind" (*Verstand*) seeing her with "her" (*ihr.*), and wishes her enjoyment at the *Neues Deutsches Theater* (Prague's German opera house).
  - *25 March* (`Emilia`): demands an unreserved "promise" (*Versprechen*) next time, or else strictly "friendship" (*Freundschaft*) — "better that and forever (*ewig*), than everything (*alles*) and then perhaps nothing (*nichts*)".
  - *26 March* (`Nur Deine Emilia.`): insists she has no "blame" (*Schuld*); tells him to send a "pneumatic-post card" (*pneumat. Karte*, Prague's *Rohrpost* service) on Saturday (*Samst*) to E., or "call" (*ruf*) by "telephone" (*telef.*) at "Ko.".
  - *31 March* (`Emilia.`): "How sad (*traurig*) it was today (*heute*). Get well (*gesund*) again (*wieder*) soon (*bald*)."
  - *15 April* (`Gerhard.`): writes that he is devoted (*haenge*) to N., people are trying to "slander" (*anschwaerzen*) him, urges striking back hard (*blutig*), and declares all his love (*L.*) belongs "only" (*nur*) to her.
  - *19 April* (`Dein Kamerad.` to `„Geschick.“`): asks whether the addressee is still "ill" (*bist noch krank?*), hopes (*hoffe*) to see them "soon" (*bald*), and sends "hearty" (*feste*) kisses (*K.*).
  - *21 April* (`Dein Gerhard.`): his "journey" (*Weg*) was "in vain" (*Umsonst*); wishes he could press her hand (*das H. dr.*), sending thanks and greetings "to all" (*an alle*).
  - *22 May* (`Dein armer Gerhart.`): distressed "in the highest degree" (*Grade*), does not know whether "she" (*sie*) will ever "forgive" (*vergeben*); "he" (*Er*) is completely crushed (*nieder gedrückt*) "by" (*durch*) this.
- **Who.** None of the real individuals is identified. The rotating pseudonyms (`M.` / `Em.` / `Emilia`; `Goffred` / `Eduard` / `Gerhard` / `Gerhart` / `Dein Kamerad`) share the exact same `A=2..Z=27` key and abbreviation style, with repeated references to `L.` and `E.`. A clear-text notice signed `dankbare Emilia.` also appeared in *Prager Tagblatt* on 2 February 1909 (p. 33, no. 8454), two weeks before the first coded notice.

## The key

One fixed arithmetic rule (`plain_index + 2`, standard 26-letter alphabet `a = 2` to `z = 27`) with no free choices (`derive_key.py` recovers it uniquely from the ciphertext alone, scoring `-2.2504` vs runner-up `-8.4986` on the `de-modern` order-4 character LM). Twenty-two of the 26 numbers appear in exact, unemended words (`2` through `27` except `11 = j`, `18 = q`, and `25 = x`, which do not occur in the German text, and `26 = y`, which occurs once as the print slip on 15 April; 23 distinct numbers appear in `validation.tsv`).

## Slips of the print

Every departure from `key.tsv` is listed in `slips.tsv` and marked `[ ]` in the readings; both count as holes in `read_share` and `fraction_read`.

| Notice | Printed | Key gives | Reading | Kind | Detail |
|---|---|---|---|---|---|
| 4 March 1909 | `2z 15.21.6.19.` | `2znter` | `[u]nter` | print slip | digit `2` + lowercase Fraktur `z` set for cipher `22` (`u`) |
| 15 April 1909 | `2. 15. 20. 4. 9. 24. 2. 6. 19. 26. 6. 15.` | `anschwaeryen` | `anschwaer[z]en` | print slip | cipher `26` (`y`) set for cipher `27` (`z`) |

## How it was found

1. A full-text search of Austrian Newspapers Online (ANNO, Österreichische Nationalbibliothek) for shifted numeric German words across 1860–1918 located the 4 March 1909 notice on 29 December 2026.
2. Targeted `A=2..Z=27` word and German-morpheme sweeps across *Prager Tagblatt* (1906–1912) located all fourteen notices from 19 February to 22 May 1909 in this key.
3. Full-resolution native ÖNB page scans (`~2830 x 4200` px) were downloaded for every notice and verified with a separate blind AI check (a second blind AI transcription given only the 14 image crops, with no key, plaintext, or first copy). Every digit agreed across both transcriptions.

## Checks

- `derive_key.py --check`: recovers `A=2..Z=27` uniquely from the ciphertext alone (`-2.2504` vs runner-up `-8.4986`) and reproduces `key.tsv`.
- `decode.py --check`: reproduces all fourteen `decryption_<date>.txt` files and `validation.tsv`, and confirms 83 of 85 cipher words (`97.6%`) and 451 of 453 cipher tokens (`99.6%`) exact from the native scans alone, with 2 print slips.
- `docs/_replay.py prager1909 --check`: reproduces with 0 silent differences (`83/85` words `97.6%`, `451/452` keyed units `99.8%`, `0` polyphony).
- `docs/_validate.py prager1909` (model `de-modern`): verdict `pass` (452 tokens, 23 types, score `-2.250`, random keys `z = 10.6`, shuffled refit `z = 24.7`; see `profile.json` `outcome.validation`).
- `docs/_check_reading.py prager1909`, `docs/_check_profile.py prager1909`, `docs/_check_terms.py prager1909`, `docs/_check_writeup.py --gate`: checked locally.

## Transcription doubts

- `2z 15.21.6.19.` (4 March, line 8) - read: literally printed `2z` (digit `2` followed by lowercase Fraktur `z`, identical to `z` in `zu` on the line below), decoded as `[u]nter`; checked: image (native scan and 3x zoom), decode, second blind AI transcription.
- `3.2.13.5.` (19 April, line 3) - read: `2` is heavily inked in its upper curve (allowing `2`, or remotely `8`/`9` if the lower base is ignored), confirmed as `2` by its flat horizontal base matching `20.` on line 4 and `2.` on line 2, decoding `bald`; checked: image (native scan and 3x zoom), decode, second blind AI transcription.
- `19, 8. 6. 3. 6. 15` (22 May, line 4) - read: comma printed after `19` instead of a period inside `vergeben`; checked: image, decode, second blind AI transcription.
- `14. 10. 4. 9. 13. 10. 6. 3. 20. 21.` (18 March) and `2. 15. 2. 13. 13. 6.` (21 April) - read: `mich liebst` and `an alle`, printed without the optional word-separator dash `—`; every digit matches `key.tsv` verbatim; checked: image, decode, second blind AI transcription.
- Ad number `8162` (14 March) - read: `8162` (clear metadata only, not cipher; final digit is battered, `2` or `3`); checked: image, decode (uncounted clear text).

## Remaining gaps

- `[u]nter` (4 March) and `anschwaer[z]en` (15 April): 2 words - blocker: needs-physical-access; clear single-character print slips on the ÖNB scans (`2z` for `22`, `26` for `27`). Only the original handwritten advertisement slips submitted to the *Prager Tagblatt* office (not known to survive) could distinguish writer from compositor error.

## Escalation

- [x] siblings: searched *Prager Tagblatt* across 1906–1912 using 70+ encoded words and common German morphemes in `A=2..Z=27`; found these fourteen notices and nothing further in this key.
- [x] clear-pages: no printed solution or editorial explanation found.
- [x] known-keys: no prior key needed; recovered from ciphertext alone.
- [x] print: web searches and repository checks on 29 December 2026 found no prior reading or mention of this series.
- [x] key-rebuild: complete (`derive_key.py`).
- [x] retry: every digit verified on native `~2830 x 4200` px ÖNB scans by two transcriptions, the second completely blind.

## Prior art

No earlier reading found in this repository (targets, issues, pull requests) or web searches on 29 December 2026.

## Provenance and licence

Scans: Österreichische Nationalbibliothek, ANNO (`anno.onb.ac.at`, public domain 1909 newspaper issues; exact page URLs and SHA-256 hashes in `sources.tsv`; no scan images committed). Transcriptions, key, scripts, readings, notes and translations by Andrew Beling (ajbeling), with AI agents, CC BY 4.0. No person has compared the transcriptions with the scans yet.

# Georg Adam Starhemberg (Paris) to the Austrian envoy at Madrid [Rosenberg?], 23 May 1758: NOTES

Status: read in part. 176 of 190 cipher words are sure (92.6%), with the surviving 1752 key and no digit of the letter changed; fourteen are holes. Six of the fourteen (*es*, *Statssecretario*, *gleicher*, *entschließen*, *setzen*, *Beseres*) are read by the contributor from the alphabetical lists of the key book DECODE R1698, which differ from its numerical tables. With them the count is 182 of 190 (95.8%), a complete reading. The project has not seen those list entries or the photographs, so on 23 December 2026 the maintainers entered the letter at the lower count; a person who opens R1698, pages 2 and 4, can settle it.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

[German](reading.md) · [English](translation.md) · [key output](decryption.txt)

## The document

A letter of Georg Adam, Count Starhemberg, imperial ambassador at Paris, dated "Paris den 23ten May 1758". German, with a clear
opening and closing and a numeric cipher passage between them. Satoshi Tomokiyo published it on Cryptiana ("Adam Starhemberg
(1758)", https://cryptiana.web.fc2.com/code/variable2.htm#Starhemberg, listed "Non-decrypted, German"). He had the image from
Alexandre Pillon and transcribed 1,721 digits. Tomokiyo noted that the figures are written without break, that 310-314 are very
frequent and look like groups of three, and that some digits may be missing at the right edge of his image. No archive shelfmark is known
(Pillon's collection). The address does not name the recipient. The contributor's reading is addressed to the envoy at
Madrid, which fits Count Rosenberg; that identification rests on context only.

Not in catalogue.json or research/leads.json; catalogue.json mentions the item only in passing (the Palm 1727 entry: "only an
unsolved Adam Starhemberg 1758"). Not the key of targets/starhemberg1721 (the Riva letters, 1720-27). No other target uses
the 1752 tables (R1695-R1698). One key, one entry: a new folder.

## 23 Dec 2026: key read again, digit repairs withdrawn (Andrew Aymeloglu)

The first version (170 of 188 words, 90.4%) needed eleven conjectural digit repairs. Every group was looked up again on the DECODE images, in the numerical tables and in the alphabetical lists. No repair was needed.

- **Values misread in September.** For example, B 31389 is *Engelland*, not a number to be repaired, and B 31329 is *Ständen* (*itzigen Umständen*). All corrections, with the page each was read on: [key-corrections.tsv](aaymeloglu/key-corrections.tsv).
- **The clerk enciphered from the lists.** R1698 has numerical tables for deciphering and alphabetical lists for enciphering. The lists have copying errors, and the letter repeats four of them:

| Line | Letter | List in R1698 | List in R1695 | Numerical table | Reads |
|---|---|---|---|---|---|
| R2 | A 31211 | es: **31211**, 31429 | es: 31221, 31429 | 31221 | *es* |
| R3, V10 | A 31168 | s: 31154, 31447, **31168** | s: 31368 | 31368 | *Statssecretario*, *Beseres* |
| R4-R5 | A 30073 | sich: **30073** | sich: 31073 | 31073 | *vorsichti[g]* |
| V6, V8 | B 55 | en: **55**, 31158, 31275 | en: 95 | 95 | *entschließen*, *setzen* |

A 31211 is also *be* and A 31168 is also *u*, their values in the numerical table. The letter uses both.

The six words that rest on the lists are *es*, *Statssecretario*, *entschließen*, *setzen*, *Beseres* and *gleicher* (ending *-er* of B 02).

**Endings.** The key gives many entries a choice of forms (*hand - lung/en*, *me - t/n/r*, *nicht - s*) and leaves the choice to the reader. A word counts as read when the key lists its form. [endings.tsv](aaymeloglu/endings.tsv) has the entries, except where `key.tsv` already gives every form (B 31300 *te/ten/ter*).

**Files.** `units.txt` holds the 407 groups; [groups.tsv](groups.tsv) adds the key value and the form used; [key.tsv](aaymeloglu/key.tsv) has every group that occurs. The September repair files are removed, as nothing uses them. The two `working-*.tsv` tables are the September transcriptions, which `key-corrections.tsv` corrects, so `own_check.py` now lists more differences from them.

`python docs/_replay.py starhemberg1758 --check`: 182 words are the key's output, 6 differ inside brackets, and 2 are the open code 119. None differs without a mark.

`python docs/_validate.py starhemberg1758`: the key scores far above random keys (z 13.6, p 0.005), but the verdict is "underdetermined". With 232 different codes in 365 groups, a key fitted freely to the text could score as well. The reading rests on the surviving key, not on this test.

**Models.** OpenAI Codex read the photographs and made the September edition. Claude (Opus 5.6) read the key images again and made this one. Gemini and GPT reviewed it from the text files alone.

## Transcription doubts

- `31211`, `31168`, `30073`, `55` (entries in the lists of R1698) - read: as given; checked: image, decode, transcription; two model readers, shown the entries as shuffled strips without the letter or the key, read all four as here. Both marked 30073 (or 30673), 31168 and 55 (or 95) as less than certain. No person has checked them blind.
- `99` for *g* (R2, R5, V4, V12) - read: 99; checked: image, decode; the G line of the lists begins *gg. 31114* and *gg 31004*, and that *gg* looks like 99. The words stay holes.
- `119` for *und* (R6, R7) - read: 119; checked: image, decode; the key has 49, and the 4 of the list is open at the top. The words stay holes.
- last digit of `31405` (*bey*, V5) - read: 5; checked: image, decode; a 6 in this hand has a tall loop above the line.
- five digits at the line ends of V1, V2 and V9 - read: 5, 11, 31; checked: image, decode; they are on the photographs and not in Tomokiyo's transcription.

## 14 Nov 2026: issue #555 (aaymeloglu), integration check

*This section describes the files as first filed in November: 413 units, eleven repairs, 170 of 188 words. The current files and counts are above.*

Claim (issue #555; the contributor's public repository aaymeloglu/unsolved-ciphers, folder starhemberg-1758, CC0). Copied into
`aaymeloglu/`: `manuscript-lines.json` (transcription), `manuscript-tokens.json` (graded parse), `alignment.tsv`,
`emendations.json`, `emended-tokens.json`, `key-evidence.json`, `working-prima-v4.tsv` and `working-secunda.tsv` (their excerpt
of the 1752 tables), `source-transcription.txt` (their copy of Tomokiyo's), and the edition as `edition.md` (German and English).
Their notes are in `NOTES_aaymeloglu.md`.
- Key: the surviving 1752 Austrian Clavis Prima / Secunda (DECODE R1695 and R1698, with the instructions and worked
  examples R1696/R1697), applied as it stands. There are two tables: 2-digit and 5-digit (31xxx) units, with switch and control units. No
  language model was used. Secunda 31183 is Farinelli in the key's proper-name section.
- Transcription: Tomokiyo's 1,721 digits plus five digits at line ends from the manuscript photographs. Tomokiyo sent the photographs to the
  contributor on 21 Sept 2026 with Pillon's permission. They are not redistributable, and the contributor asks that Pillon be approached
  for them.
- Parse: 413 units, 398 from the key, 12 uncertain, 3 inferred. Emended: 404 units, 378 / 8 / 18. Eleven conjectural digit repairs,
  four contextual readings of 99 as g, 883 at start and end read as framing, a defective 119 at the recto/verso join.
- Reading: Starhemberg praises the memorandum handed to Wall and hopes Spain can be brought into the war or towards an
  honourable peace. He reads the closely agreeing statements of Farinelli (to the recipient) and of Wall (to the French ambassador) as a sign
  that ceding Minorca would bring Spain in against England and Prussia. He tells the recipient to keep working on Wall while he
  waits for the courier Zinner. German and English in `aaymeloglu/edition.md`.
- The contributor's words: "Small local doubts, no unread passages". "Not a claim of first decipherment." Tools: OpenAI Codex.

Checked here:
- Transcription against Tomokiyo's: his page was fetched today. His digits (1,721) and the contributor's (1,726) differ only by
  three insertions at line ends, of 1, 2 and 2 digits (difflib), as the contributor says. The five digits themselves rest on the photographs: **not checked**.
- Own script `own_check.py`. The 413 units concatenate to the 1,726-digit stream exactly. 389 ordinary/null units agree with
  the contributor's tables. 14 do not, all documented by the contributor: secunda 8 (null, 8 times), 50 die, 31133 l/ll, prima 28 (marked
  uncertain), 31183 Farinelli (from the name section, not the syllable value "no"), and 31010/31126 "gege" (a handwritten longer
  variant, key-evidence.json).
- The key tables themselves against DECODE R1695/R1698: **not checked** (images need a login; none in this session).
- Strict count over the German of the encrypted passage in `edition.md`: 188 words, 18 holes = 90.4 %, read in part. Holes:
  [stattlich?], Hoffnun[g] (twice), [es], Stat[s]secretario, vor[sich]ti[g], [bis zu] (2), erspr[ieß]lichen, the defective 119,
  [bereit?], un[d], [en]tschließen, [engländischen], setz[en], Ver[langen?], Be[s]eres, [g]schicktes. The contributor gives no
  percentage.
- Prior art: Tomokiyo lists it as not deciphered; one web search (14 Nov 2026) found nothing. Pillon contributes to this
  repository and may know more.
- Outcome: read after matching with key from external sources (the 1752 tables), by the contributor (provenance contributed).

## 14 Nov 2026: reading review (audit section J)

The German reading and the English of `aaymeloglu/edition.md` were read as sentences with `aaymeloglu/alignment.tsv`
beside them, and a `reading_review` recorded in `profile.json`, grade A: the enciphered text is three long sentences
and each holds from end to end; the holes are single words (*stattlich?*, *bereit?*, *Verlangen?*, the defective 119).
State stays read in part (0.904). Nothing was checked on the photographs or on the DECODE key tables in this pass.

## Remaining gaps
- *Hoffnung* (twice), *vorsichtig*, *geschicktes*: 99 for *g* - blocker: no-key-material; no table or list gives it.
- *und* (twice): 119 - blocker: no-key-material; the key has 49.
- *ersprießlichen* and *gemachte* - blocker: no-key-material; the groups give *er-sp-s-lichen* and *ge-macht*, and no second copy is known.
- *es*, *Statssecretario*, *gleicher*, *entschließen*, *setzen*, *Beseres*: read from the lists of R1698 only - blocker: needs-physical-access; DECODE needs a login.
- The four list entries of R1698 and the five digits from the photographs, not checked by a person or by the project - blocker: needs-physical-access; DECODE needs a login, and the photographs are Pillon's and not shareable.

## Escalation
- [x] siblings: looked up 23 Dec 2026 in the repository's archive sweeps. HHStA Spanien Varia 58-1-1 holds letters to Count Orsini-Rosenberg, 1757-1764, partly in cipher (lead 1713), and Frankreich Varia 27-17 and 31-5 hold partly ciphered letters to Starhemberg, 1757 and 1761 (catalogue 508). None is online, so none could be tried with this key. No other target uses the 1752 tables.
- [x] clear-pages: the clear opening and closing are read.
- [n/a] key-rebuild: the key book survives; every group but 119 has a value in it.
- [x] known-keys: both copies of the 1752 key, DECODE R1695 and R1698.
- [x] print: Arneth, *Geschichte Maria Theresias*, vol. 5 (Internet Archive text, poor Fraktur OCR) searched on 23 Dec 2026 for Rosenberg, Farinelli, Wall, Madrid and Minorca, and one web search: this letter not found. Juretschke and Kleinmann, *Berichte der diplomatischen Vertreter des Wiener Hofes aus Spanien*, prints reports from Madrid, not letters to it; snippet view only, volume for 1758 not seen.
- [x] retry: every group looked up again on the DECODE images, 23 Dec 2026.

# seckendorf1801: a ciphered sentence in a Württemberg report from Paris, 22 July 1801, read with the Batz table

Status: read, under the floor for short texts (10 cipher words, 1 hole: *daraus*). Four ciphered lines (52 groups) of report No 94 (HStA Stuttgart, A 16 a Bü 713, view 31 right) open with the table of `targets/normann1801` (Bü 402): *Man schließt daraus auf die friedlichen Gesinnungen des Kaiserlichen Hofes.* No clear was seen beside them. The bundle holds clears of the time for other reports, and most of its views were seen only as thumbnails, so a clear of this one is not excluded and no first reading is claimed.

Contributed by Brice Dudout, with Claude Opus 5.6 agents, 24 Dec 2026. No human palaeographer checked the copy.

## Document

Hauptstaatsarchiv Stuttgart, A 16 a (Gesandtschaftsberichte) Bü 713, record 13119633, 179 views: reports of the Württemberg chargé d'affaires in Paris, 1801. The writer (Seckendorf), the number 94 and the date come from the survey of the bundle; they do not stand on the page copied here. No image is reproduced.

## Which table?

Three Württemberg tables were tried, by a rule hashed before the author opened the image or its copy (`frozen/PROTOCOL4.md`, `frozen/test_short.py`). The cipher was copied by an agent who saw no key. To pass, the decoded letters must score as German or French above all of 10000 shuffled tables, and 90 % of the groups must be in the table.

| table | groups in the table | letter score | best control | verdict |
|---|---|---|---|---|
| Bü 402, filed with the Batz instruction (`normann1801`) | 98 % | -2.37 | -2.64 | **pass** |
| Normann, autumn 1801 (`normann1801ligny`) | 81 % | -6.64 | -1.38 | fail |
| Abel, 1797-1799 (`abel1797`) | 62 % | -3.00 | -0.09 | fail |

On three pieces of Bü 707 (Normann, April and May 1801) the same test had passed the right table three times and failed the two others six times (`calibration.txt`; made on copies not published here). The files `key_*.tsv` in `frozen` are the tables as tested; nothing is added to any of them.

## Reading

- `decryption.txt` is unedited: *man schlieszt da r aus auf die Friedlich en gesinnungen des Kaiserlich en Hof es*.
- `avb` (*da*): in the first capture the mouse pointer covered the end of this group. The copyist wrote `arb` with `avb` or `arl` as other readings. `arb` is *Abschrift*, `arl` *abweichen*; only `avb` gives a word, *da-r-aus*. This choice was made after the decoded text was seen.
- A second capture of the same view, without the pointer, was looked at on 24 Dec 2026. The group ends in *b*, so `arl` is out, and no figure stands before `53`. The middle letter has the shape of the *v* in `vb` (*auf*) on the same line, not that of the *r* in `rm`. The look was not blind (the key and the text were known) and the capture is small, so *v* against *r* rests on shape and sense together. The frozen copy is left as it was.
- `apz` is not in the table; the sentence is complete without it, so it is probably a null.
- `avb` and `asu` come from the supplement of the table (Bild 22-25), which `normann1801` lists as untested. Here it gives a fitting word, once.

So the table was in use from January to July 1801, by Normann and by the chargé d'affaires after him; Normann has another one from 28 October 1801.

## Prior art

Checked on 24 Dec 2026: targets, catalogue, leads and pull requests of this repository. Nothing on Bü 713; `normann1801` lists it as not opened. The search made for that folder (public DECODE, web) had found no study of these ciphers.

## Remaining gaps

- First group of line 2, `avb` or `arb` (*daraus*, 1 word) - blocker: illegible; the middle letter cannot be told apart on the small captures seen. A larger image, or a reader without the key, may settle it
- `apz` not in the table, probably a null - blocker: open-codes; it occurs once and the sentence is complete without it

## Limits

- The cipher was copied once, by one agent. There is no second copy.
- Other ciphered reports of Bü 713 (from view 1 to about 165, many with a clear of the time) were not copied. They are other texts and are not counted here.

## Transcription doubts

- avb (line 2, group 1) - read: avb; checked: image, decode; final b seen on the second capture, middle letter like the v of `vb` on the same line; `arb` not excluded, so *daraus* is counted as a hole
- ktz (line 1, group 1) - read: ktz, `htz` possible; checked: image, decode; `ktz` is *man*, as the sentence needs
- aov (line 1, last group) - read: aov, `aor` possible; checked: image, decode; both are nulls in the table, so the text does not depend on it
- asu (line 2) - read: asu, `aru` possible; checked: image, decode; `asu` is *aus*, as the sentence needs
- vb (line 2) - read: vb, `rb` possible; checked: image, decode; `vb` is *auf*, as the sentence needs
- kd (line 4) - read: kd, `hd` possible; checked: image, decode; `kd` is *Kaiserlich*, as the sentence needs

## Escalation

- [ ] siblings: other reports of Bü 713 seen as thumbnails, not copied
- [ ] clear-pages: no clear seen beside this passage; the bundle was not read through
- [x] known-keys: three Württemberg tables tried
- [ ] print: Hölzle, *Württemberg im Zeitalter Napoleons* (1937), not seen
- [n/a] key-rebuild: the original table survives
- [x] retry: every doubtful group looked at again on the enlarged image

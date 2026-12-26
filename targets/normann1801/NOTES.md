# normann1801: Normann to the Duke of Württemberg, Lunéville and Paris, January 1801, read with the Batz table of the same archive series

Status: read, already known in clear. The deciphering table filed with the instruction of the envoy Batz (Stuttgart, 26 Nov 1801; HStA Stuttgart, A 16 a Bü 402) opens the ciphered passages of two reports of the envoy Normann (A 16 a Bü 706): report II (Paris, 19 Jan 1801), which has no decipherment on the sheet but a clear copy two views further on, and report I (Lunéville, 9 Jan 1801), deciphered at the time between the lines. What is new here is the table, copied in full, and its link with Normann's reports. The content was already readable in the file.

Contributed by Brice Dudout, with Claude Opus 5.6 agents, 24 Dec 2026. No human palaeographer checked the copies.

## Documents

Hauptstaatsarchiv Stuttgart, A 16 a (Gesandtschaftsberichte), images of the Landesarchiv Baden-Württemberg, Public Domain Mark 1.0. No image is reproduced here.

- **The table**: Bü 402 (instruction for Batz going to Berlin, Stuttgart, 26 Nov 1801), Bild 12-21, "Chiffre so wohl mit Worten als Buchstaben und Zahlen, auch Zahlen zum déchiffriren und dreyfaches A.B.C.", and supplement ("Nachtrag") Bild 22-25. The bundle has no ciphered dispatch.
- **Report I**: Bü 706 Bild 3-5, Lunéville, 9 Jan 1801. 317 cipher groups, decipherment of the time above the lines and in the margin.
- **Report II**: Bü 706 Bild 7-8, Paris, 19 Jan 1801. 301 cipher groups, no decipherment on the sheet. Bild 9-10 are a clear copy of the time ("Copia").

Permanent link of Bü 706: http://www.landesarchiv-bw.de/plink/?f=1-515056 ; of Bü 402: http://www.landesarchiv-bw.de/plink/?f=1-514740

## System and key

`key.tsv` (1508 entries; columns: code, kind, value, view it was copied from).

- one- and two-letter codes (25-letter alphabet, no j): 625 words in roughly alphabetical order;
- numbers 1-205: 96 letters with homophones and 109 nulls ("non valeurs");
- three-letter codes aaa-ape ("dreyfaches A.B.C."): names and frequent terms, several codes each; 32 of these codes are nulls; ten irregular forms stand for two Russian names;
- supplement aqa-bcg: 307 more words. No code of the supplement occurs in the two reports, so that part is copied but not tested.

The period sheets give the numbers and the three-letter codes twice, once for enciphering and once for deciphering. The two sides agree for all 96 letters and for 328 of 329 names; `adk` is erased on the deciphering side and its value comes from the other. The two-letter codes and the supplement stand only once and were copied by one agent. The supplement was copied from 1875 px images, the rest from 9376 px images.

The table was in use in January 1801, ten months before the instruction it is filed with. It was therefore not made for Batz (our inference; whether it went to other envoys was not looked for).

## Test

Rule written and hashed before any cipher group was copied (`frozen/PROTOCOL.md`), table frozen before that. Both files name the work folder `batz1801`. The cipher of report II was copied and frozen before it was decoded; the clear copy was transcribed by a second agent that had seen neither the cipher nor the table.

- **Report II (held out): pass.** 88 of 97 decoded words are found in order in the clear copy (90.7 %); best of 200 shuffled tables 17.3 %, mean 11.4 %. Without the 7 words that are names: 82 of 90 (91.1 %). Required: 75 % and 30 points over the best control.
- **Report I (secondary): pass.** 125 of 152 decoded words are found in order in the decipherment of the time (82.2 %); best control 10.1 %. Without the 12 that are names of places and persons: 115 of 140 (82.1 %). The gloss was in sight when these groups were copied, so this is not a blind test.

One reservation: while copying the first line of report II the copyist recognised one word (110 3 39 1 93 = man) before the formal run.

The nine words of report II not found in the clear copy: five are the same word written otherwise or a slip of ours (scheint / schiene, naehere / nähere, zuviel / zu viel, seye / sey, and `sr` copied for `sv` = Erklärung). Four are not in the clear copy: *von Seite Frankreich*, which the copy leaves out, and *mangeln*, where it has *fehlen*. That makes 93 of 97 (95.9 %) confirmed by the copy; this second count was made after the score was known.

In report I most of the 27 differences are inflections, abbreviations or the order in which the gloss is written. In a few places the cipher and the gloss are worded differently: the cipher has *was der Kaiser für Intention mit Württemberg habe* where the gloss has *was des Kaisers Intention gegen Württemberg seye*; *wahrscheinlich* before *sehr vorrücken* is missing in the gloss.

## Second copies

A second agent copied each cipher from the images by shape alone, with no access to the table or to the first copy.

- Report II: 300 of 301 groups agree. The one difference (`sr` / `sv`) is settled for `sv`: right in the second copy (marked doubtful there), and *Erklärung* stands in the clear copy.
- Report I: 313 of 317 agree. `le` (mehr) and `pi` (gut) are right in the second copy and agree with the gloss. `gh` (so) and `anw` (null) are written over on the sheet and stay doubtful; the second copy has `gb` and `ahw`, which give no sense.

`report1_cipher.tsv` and `report2_cipher.tsv` carry these three corrections; the first copies are kept unchanged in `frozen/`. `score.txt` gives the measure on both.

## The Abel reports of 1797-1799 (folder abel1797)

The table is not the one Abel used. Of eight codes whose value is known there from glosses of the time, none agrees (sw, ka, tu, ld, ps, vf, cb, cc: this table gives ernstlich, Kaiser, Antheil, Mediation, hauptsächlich, Augereau, unten, unterhandlen). The open codes `ut` and `hb` of that folder stay open.

## Prior art

Checked on 24 Dec 2026: this repository (targets, catalogue, leads) and its open pull requests; the public DECODE search (Batz, Normann, Stuttgart); web searches. No publication of this table or study of this cipher found. Lead 2037 (Bü 696, 699, 701, 706) was closed because every passage opened there had its decipherment written above it; Bild 7-8 of Bü 706 have none, but their clear copy follows. The folder abel1797 lists Bü 706 as "another table, not attempted". Hölzle, *Württemberg im Zeitalter Napoleons* (1937), was not seen, so an edition or a summary of the reports is not excluded.

## Images

Fetched one at a time by a declared program (`private-research-fetch/1.0`). The robots.txt of www2.landesarchiv-bw.de disallows all robots except two named search engines; it names no AI agent. Access followed the contributor's own decision for this site. The images are kept privately.

## Remaining gaps

- Group `aps` in report I (Bild 4), between *so* and *groß*, is not in the table; probably a null, not proved - blocker: open-codes
- `gh` and `anw` in report I are corrected on the sheet; read by sense and by the gloss - blocker: illegible
- The supplement of the table (Bild 22-25) is copied once, from the smaller images, and untested - blocker: not-attempted
- Other bundles where the table may serve (A 16 a Bü 711, 715, 716) were not opened - blocker: not-attempted. Bü 405: one view tried, see below; its other views were seen mostly at thumbnail size. Bü 707 (April and May 1801): three pieces read with this table, see `targets/normann1801ligny`. Bü 713: one passage of 22 July 1801 read with this table, see `targets/seckendorf1801`. Bü 710 (from 28 Oct 1801) uses another table, see `targets/normann1801ligny`

## Escalation

- [x] siblings: Bü 403 (Batz, Dec 1801) looked at on small images, no cipher seen; the other bundles are listed above and not opened
- [x] clear-pages: clear copy and glosses of the time used as the check
- [x] known-keys: this is the archive's own key
- [ ] print: Hölzle 1937 not seen
- [n/a] key-rebuild: the original key survives
- [x] retry: every doubtful group compared with a second copy

## Bü 405, view 169 (Batz, Berlin, August 1802): glossed at the time, same table (25 Dec 2026)

Folder `bu405`. The double page mixes German in clear with groups of this table. At the size seen (about 440 pixels for a quarter of the opening) every ciphered run has either words written above it or a stroke. The text is therefore already known in clear; it is not transcribed here.

- **The table applies.** 22 codes with a legible gloss were copied and hashed before the word part of the table was opened: 15 agree (68.2 %), best of 200 shuffled tables 13.6 %. Required: 50 % and 30 points; 50 % was set low because of the image size, and is no threshold for a reading. Five codes of the supplement are among those that agree: `azw`, `ark`, `atv`, `axz`, `aue`.
- Of the seven misses, `afk` (twice) is *Französ. Gouvernement* in the table, which is what the gloss says. Others look like slips of the copy: `lw` *Monat* for `tw`, `ge` *sich* for `gc`. The figure is left as measured.
- **The strokes.** They seem to send the reader to the gloss of the line before. On seven groups: 4 agree with the words expected there (57.1 %), best control 28.6 %, so 28.5 points where 30 were required: **not established**. One of the four is a chance likeness (*erläutern* for *erlangen*).
- Whether every group near the fold is glossed cannot be said at this size.

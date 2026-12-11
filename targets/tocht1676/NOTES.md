# Jacob van der Tocht to Gaspar Fagel, headquarters near Anklam, 21/31 August 1676 (catalogue 4424)

Status: in progress (filed 9 Dec 2026, round 29: the contributor reports a contemporary interlinear decipherment over the whole
cipher passage; 25 read of 26 total cipher words on his ledger. Not written up: the scan could not be opened from this
session (the Nationaal Archief image server refused the connection), so neither the gloss nor the digits were checked on
the image, and the catalogue vetting of 6 Dec 2026 said the opposite: "neither the space over the lines nor their left
margin gives a continuous reading". The image check decides it.)

Nationaal Archief, The Hague, Raadpensionaris Fagel, NL-HaNA 3.01.18 inv. 270, scans 0107-0108 (letter begins 0107 right;
cipher near the top of 0108 left; signature and dual date on 0108 right; docket on 0109 left, 31 August 1676). Jacob van der
Tocht, States envoy extraordinary to the Elector of Brandenburg, writes from the headquarters near Anklam to Grand Pensionary
Gaspar Fagel. Four lines of one- to three-digit groups and a few letters (77 groups, counted here) inside Dutch prose.

**Contributed by Craig Vander Galien (GitHub @CraigVG, ORCID 0009-0002-7714-2210), issue #1601, 9 Dec 2026.** Edition:
https://github.com/CraigVG/santa-cruz-1632-1634-ciphers, folder `existing-decipherments/4424/` (commit 5272839, Zenodo concept
DOI 10.5281/zenodo.24999564), copied into `vandergalien/` unchanged (text and key CC BY 4.0, code MIT, per its LICENSE). Tools
named by the contributor: OpenAI Codex (transcription, gloss collation, key alignment, replay), Anthropic Claude (coordination).
He presents it as a catalogue correction, not a new decipherment.

## What he filed

- `vandergalien/transcription.txt`: the four cipher lines of 0108 left, clear text before and after in CLEAR{}.
- `vandergalien/period_gloss.md`: his transcription of the interlinear gloss: *dat Churf: Brand: om een duysent ryxdaelders /
  heeft moeten aen spreeken ymandt van syne bedien- / den die haer verrijckt hebben ende dat het souden syn / geexcuseert*.
- `vandergalien/key.json`: 130 values aligned from the glossed sibling letter on scan 0087 (August 1676, same sender), each
  with its line; `key_extensions.tsv`: six values taken from the target's own gloss (17 x, 87 p, 0 i, 31 u, 417 souden,
  419 syne).
- `vandergalien/comparison/sibling-only/`: the same passage decoded with the 0087 key alone: 20 of 26 words.
- `vandergalien/decryption.txt`, `words.tsv` (word ledger), `reading_nl.md`, `translation_en.md`, `TRANSCRIPTION_DOUBTS.md`,
  `PRIOR_ART.md`.

The system: one- and two-digit numbers and a few letters (p, q, a, l, b) for letters, three-digit numbers (366-424) for
words (377 dat, 384 een, 394 heeft, 405 moeten, 419 syn/syne, 424 van) and 133 for *den Churf: Branden*.

## Checked here (round 29, 9 Dec 2026)

- The ledger against the key, word by word (script, not the contributor's replay, which was not run): every one of the 25
  sure words is spelled by the values of `key.json` and `key_extensions.tsv` for its groups (homophone choices e/l, d/g,
  t/z settled by the gloss). The hole is *duysent*, whose first group is blotted (?38/58; 58 = d in the sibling key,
  38 = b).
- 133 = *den Churf: Branden* is counted as three words; the sibling gloss writes the three words over the one code at
  0087R.18, R.20 and R.23 (key.json).
- Without the target's own gloss the sibling key reads 20 of 26 words (`comparison/sibling-only/`), and the decode is
  continuous Dutch (*dat den Churfurst Brandenb. om een ?uysent rij?daelder? heeft moeten aen s?reken ijmand van syn
  be??en den die haer verrijkt hebben ende dat het ? syn gee?c?seert*): the reading does not depend on the gloss.
- Not checked: the image. `service.archief.nl` and `www.nationaalarchief.nl` are refused by this session's network, so the
  digits, the gloss and the sibling 0087 were not seen.

Count on his ledger: **25 read of 26 total cipher words (0.962)**, the hole *duysent*. Outcome if the gloss is confirmed:
**read from existing decipherment**, class read; the gloss is the reading, the transcription and the replay are the
contribution. If the gloss is not there, the outcome is a key from the sibling letter's gloss (key recovered based on
adjacent plaintext), 20 read of 26 on the sibling key alone, read in part.

## Prior art

The gloss on the page, if confirmed, is the decipherment of the time. His searches (`vandergalien/PRIOR_ART.md`: Nationaal
Archief inventories, web, Cryptiana, DECODE terms) found no printed reading. The catalogue vetting (6 Dec 2026) found none
either and saw no gloss.

## Independent report of the gloss (Brice Dudout, issue #1656, 9 Dec 2026)

Brice Dudout (with AI agents; contributor's report, not checked on the image here) read scan 0108 independently on a
5,000 px copy and also reports a decipherment of the time over each of the four cipher lines on 0108 left. His reading of
the gloss: *dat Chur-Brand[enburg] om een duysent ryxdaelders hooft mooten aensprooken ymandt van syne bodienen, die haer
verryckt hebben, wilde dat [het] souden syn geextrasoort* (last word doubtful). It agrees with the contributor's
`vandergalien/period_gloss.md` in substance; it differs in spellings (*hooft mooten aensprooken* / *heeft moeten aen
spreeken*, *bodienen* / *bedienden*), in *wilde dat* / *ende dat*, and in the last word (*geextrasoort* / *geexcuseert*).
Two readers now report the gloss, against the vetting note of 6 Dec 2026; the image check still decides it, and the
last word and *wilde/ende* are to be settled there. He also reports a third Van der Tocht letter in inv. 270 with a
gloss, 5 November 1676 (scans 0158-0159), and draws from 0108 and 0158-0159 a table of about 30 codes (377 dat,
133 den Churfurst, 417 souden, 424 van, 393 hebben; the double-loop sign a form of 0), not the Paets key of inv. 385
(there 209 = the Elector). His larger table (v4, 173 codes from 14 glossed pages of the volume) and the transcriptions
of those pages are in `research/dudout_leads_2026-12-09_tamis/working/a1-vandertocht1676/` (PR #1657); the unglossed
letter of Wittstock, 19/29 June 1676 (scans 0048-0049), is lead 7274.

## Remaining gaps

- the gloss and the digits on scan 0108 left, and the sibling 0087 - blocker: workable; the scans are online but the
  Nationaal Archief hosts are refused by this session's network proxy (not an outside blocker); open the scan and
  compare `vandergalien/period_gloss.md`, Brice Dudout's reading (issue #1656) and `transcription.txt` line by line
- *duysent*, first group blotted (?38/58) - blocker: illegible; the gloss gives the word

## Escalation

- [x] siblings: scan 0087 (same sender, August 1676, glossed) gave the key, by the contributor.
- [x] clear-pages: the contributor reports the gloss over the cipher on 0108 left; not seen here.
- [x] known-keys: the 1684-85 key of the Fagel family archive (inv. 499) is of another date (contributor, catalogue vetting).
- [x] print: contributor's searches and the catalogue vetting: nothing printed.
- [n/a] key-rebuild: every word but one is spelled by sibling or gloss values.
- [n/a] retry: nothing left but the blotted group.

## Transcription doubts

- ?38/58 (0108L.01, first group of *duysent*) - read: hole; checked: decode, transcription; not checked on the image here;
  first figure blotted, 58 = d would give the glossed word
- ?q/9 (0108L.01, last group) - read: q (s in *ryxdaelders*); checked: decode; not checked on the image here
- ?60/68 (0108L.02, in *bedienden*) - read: 60 (i); checked: decode; not checked on the image here
- 0 vs crossed 8 (0108L.02) - read: 0 (i); checked: decode; not checked on the image here

## Sources

- Nationaal Archief, NL-HaNA 3.01.18 inv. 270, scan 0108:
  https://www.nationaalarchief.nl/onderzoeken/archief/3.01.18/invnr/%40270/file/NL-HaNA_3.01.18_270_0108
- Craig Vander Galien, *Philip IV's Santa Cruz cipher correspondence, 1631-1635*, appendix "existing decipherments",
  GitHub CraigVG/santa-cruz-1632-1634-ciphers, Zenodo 10.5281/zenodo.24999564.

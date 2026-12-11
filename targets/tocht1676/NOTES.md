# Jacob van der Tocht to Gaspar Fagel, headquarters near Anklam, 21/31 August 1676 (catalogue 4424)

Status: finished, read from existing decipherment (10 Dec 2026). The contemporary interlinear gloss over the cipher was
confirmed on the contributor's crops of scan 0108 left and 0087 right on 10 Dec 2026 (see "Checked here"). 25 read of 26
total cipher words (0.962); the hole is *duysent*, whose first group is blotted. The catalogue vetting of 6 Dec 2026 missed
the gloss: it is small and written close above the numbers.

Nationaal Archief, The Hague, Raadpensionaris Fagel, NL-HaNA 3.01.18 inv. 270, scans 0107-0108 (letter begins 0107 right;
cipher near the top of 0108 left; signature and dual date on 0108 right; docket on 0109 left, 31 August 1676). Jacob van der
Tocht, States envoy extraordinary to the Elector of Brandenburg, writes from the headquarters near Anklam to Grand Pensionary
Gaspar Fagel. Four lines of one- to three-digit groups and a few letters (77 groups, counted here) inside Dutch prose.

**Contributed by Craig Vander Galien (GitHub @CraigVG, ORCID 0009-0002-7714-2210), issue #1601, 9 Dec 2026.** Edition:
https://github.com/CraigVG/santa-cruz-1632-1634-ciphers, folder `existing-decipherments/4424/` (commit 5272839, Zenodo concept
DOI 10.5281/zenodo.24999564), copied into `vandergalien/` unchanged (text and key CC BY 4.0, code MIT, per its LICENSE). Tools
named by the contributor: OpenAI Codex (transcription, gloss collation, key alignment, replay), Anthropic Claude (coordination).
He presents it as a catalogue correction, not a new decipherment. On 10 Dec 2026 he added two crops of the Nationaal Archief
IIIF images to the same repository (`existing-decipherments/4424/images/`), at the review's request.

## What he filed

- `vandergalien/transcription.txt`: the four cipher lines of 0108 left, clear text before and after in CLEAR{}.
- `vandergalien/period_gloss.md`: his transcription of the interlinear gloss: *dat Churf: Brand: om een duysent ryxdaelders /
  heeft moeten aen spreeken ymandt van syne bedien- / den die haer verrijckt hebben ende dat het souden syn /
  geexcuseert*. He normalises the glossing hand's e, which is often shaped like o (see "Checked here"); the file is kept
  unchanged.
- `vandergalien/key.json`: 130 signs, 125 of them aligned from the glossed sibling letter on scan 0087 (August 1676, same sender; `comparison/sibling-only/key.json`) and five (17, 87, 0, 31, 417) plus a second value of 419 from the gloss over this passage, each
  with its line; `key_extensions.tsv`: six values taken from the target's own gloss (17 x, 87 p, 0 i, 31 u, 417 souden,
  419 syne).
- `vandergalien/comparison/sibling-only/`: the same passage decoded with the 0087 key alone: 20 of 26 words.
- `vandergalien/decryption.txt`, `words.tsv` (word ledger), `reading_nl.md`, `translation_en.md`, `TRANSCRIPTION_DOUBTS.md`,
  `PRIOR_ART.md`.

The system: one- and two-digit numbers and a few letters (p, q, a, l, b) for letters, three-digit numbers (366-424) for
words (377 dat, 384 een, 394 heeft, 405 moeten, 419 syn/syne, 424 van) and 133 for *den Churf: Branden*.

## Checked here

Round 29, 9 Dec 2026:

- The ledger against the key, word by word (script, not the contributor's replay, which was not run): every one of the 25
  sure words is spelled by the values of `key.json` and `key_extensions.tsv` for its groups (homophone choices e/l, d/g,
  t/z settled by the gloss). The hole is *duysent*, whose first group is blotted (?38/58; 58 = d in the sibling key,
  38 = b).
- 133 = *den Churf: Branden* is counted as three words; the sibling gloss writes the three words over the one code at
  0087R.18, R.20 and R.23 (key.json).
- Without the target's own gloss the sibling key reads 20 of 26 words (`comparison/sibling-only/`), and the decode is
  continuous Dutch (*dat den Churfurst Brandenb. om een ?uysent rij?daelder? heeft moeten aen s?reken ijmand van syn
  be??en den die haer verrijkt hebben ende dat het ? syn gee?c?seert*): the reading does not depend on the gloss.

Image check, 10 Dec 2026, made on the contributor's crops of scan 0108 left (1813 x 384 px) and 0087 right
(1542 x 1739 px), cut by him from the Nationaal Archief IIIF images (his repository, `existing-decipherments/4424/images/`).
The Nationaal Archief server itself was still not opened from here.

- **The gloss is there.** A second, lighter hand writes the plain text word by word over the groups it renders, above
  each of the four cipher lines, from the first group (377) to the last group of line 4: *ryxdaelders* over
  76.53.17.58...p.q, *van syne* over 424.419, *souden syn* over 417.419. As it looks on the crop at 2x: *dat Chur:Brand:
  om een duysent ryxdaelders / hooft mooten aen sprooken ymandt van syne bodien- / don die haer vorryckt hobbon ende
  dat hot souden syn / geex?asoort*.
- The glossing hand often shapes e like o (*hooft, mooten, sprooken, bodien, hobbon, hot, don*). The contributor's
  `period_gloss.md` normalises these to e; Brice Dudout (issue #1656) transcribes them literally. The words are the same
  either way.
- Line 3 reads *ende dat* over 385.377, plainly: not *wilde dat*.
- The last word is the weakest place in the gloss: g-e-e-x, two unclear letters (they look like *ra* or *cu*), then
  a-s-o-o-r-t / -seert. The cipher gives c-u-s-e-e-r-t from 49 43 8 22 78 28, with 31 = u taken from this gloss; the
  reading is *geexcuseert*, from the cipher. *geextrasoort* does not fit the sense or the cipher.
- *duysent* is written over the blotted first group (38/58 + 66 ...); a stroke runs through the end of the word in the
  gloss (an earlier form crossed out, or a correction); the word itself is legible.
- All 77 groups of `vandergalien/transcription.txt` compared with the crop, reading the double-loop sign as 8 (3∞4 = 384,
  ∞∞ = 88, 3∞5 = 385, 2∞ = 28): no differences. The blotted group of line 1 is as described.
- The 0087 crop shows the sibling: about 45 lines of the same numeric system (377 dat, 424 van, 409, 419 ...), glossed
  interlinearly throughout by a similar hand (e.g. *Was Sweden te Berlyn*, *Churfstinne*). It supports the key in
  `key.json` being aligned on a genuine glossed sibling.

Count: **25 read of 26 total cipher words (0.962)**, the hole *duysent*. 133 is counted as three words on the sibling
gloss; counted as one word it is 23 of 24 (0.958), which also passes the read bar. The gloss writes *duysent* over the
blotted group, so 26 of 26 would be defensible under the README rule that a word is read when the plain text beside it
gives it; the strict cipher count (25 of 26) is kept, as the contributor keeps it. Outcome: **read from existing
decipherment**, class read; the gloss is the reading, the transcription, the collation and the replay are the
contribution.

## Prior art

The gloss on the page is the decipherment of the time. His searches (`vandergalien/PRIOR_ART.md`: Nationaal Archief
inventories, web, Cryptiana, DECODE terms) found no printed reading. The catalogue vetting (6 Dec 2026) found none either;
it missed the gloss on the overview image.

## Independent report of the gloss (Brice Dudout, issue #1656, 9 Dec 2026)

Brice Dudout (with AI agents) read scan 0108 independently on a 5,000 px copy and also reports a decipherment of the time
over each of the four cipher lines on 0108 left. His reading of the gloss: *dat Chur-Brand[enburg] om een duysent
ryxdaelders hooft mooten aensprooken ymandt van syne bodienen, die haer verryckt hebben, wilde dat [het] souden syn
geextrasoort* (last word doubtful). It agrees with the contributor's `vandergalien/period_gloss.md` in substance; it differs
in spellings (*hooft mooten aensprooken* / *heeft moeten aen spreeken*, *bodienen* / *bedienden*), in *wilde dat* /
*ende dat*, and in the last word (*geextrasoort* / *geexcuseert*). The image check of 10 Dec 2026 confirms his report of
the gloss and settles both differences: the crop shows *ende dat*, and the last word, unclear in the gloss, is given by
the cipher as *geexcuseert*. His literal spellings (*hooft, mooten*) are the glossing hand's e shaped like o. He also
reports a third Van der Tocht letter in inv. 270 with a gloss, 5 November 1676 (scans 0158-0159), and draws from 0108 and
0158-0159 a table of about 30 codes (377 dat, 133 den Churfurst, 417 souden, 424 van, 393 hebben; the double-loop sign a
form of 0), not the Paets key of inv. 385 (there 209 = the Elector). The crop of 0108 reads the double-loop sign as 8
(384 een, 385 ende, 28 t), as the contributor does. His larger table (v4, 173 codes from 14 glossed pages of the volume)
and the transcriptions of those pages are in `research/dudout_leads_2026-12-09_tamis/working/a1-vandertocht1676/`
(PR #1657); the unglossed letter of Wittstock, 19/29 June 1676 (scans 0048-0049), is lead 7274.

## Remaining gaps

- *duysent*, first group blotted (?38/58) - blocker: illegible; the gloss writes the word over it, and the other six groups spell -uysent

## Escalation

- [x] siblings: scan 0087 (same sender, August 1676, glossed) gave the key, by the contributor; seen on his crop 10 Dec 2026.
- [x] clear-pages: the gloss over the cipher on 0108 left is the decipherment; seen on the contributor's crop 10 Dec 2026.
- [x] known-keys: the 1684-85 key of the Fagel family archive (inv. 499) is of another date (contributor, catalogue vetting).
- [x] print: contributor's searches and the catalogue vetting: nothing printed.
- [n/a] key-rebuild: every word but one is spelled by sibling or gloss values.
- [n/a] retry: nothing left but the blotted group, whose first figure cannot be read.

## Transcription doubts

- ?38/58 (0108L.01, first group of *duysent*) - read: hole; checked: image, decode, transcription; on the contributor's crop the first figure is under a brown blot and could be 3 or 5; 58 = d would give the glossed word
- ?q/9 (0108L.01, last group) - read: q (s in *ryxdaelders*); checked: image, decode; on the contributor's crop the sign is the letter q, as transcribed, under the gloss *ryxdaelders*
- ?60/68 (0108L.02, in *bedienden*) - read: 60 (d; 0 is the i of *bedienden*); checked: image, decode; on the contributor's crop it is 60, as transcribed; the gloss *bodien-* stands over it
- 0 vs crossed 8 (0108L.02) - read: 0 (i); checked: image, decode; on the contributor's crop the sign is a round 0, not the double-loop 8

## Sources

- Nationaal Archief, NL-HaNA 3.01.18 inv. 270, scan 0108:
  https://www.nationaalarchief.nl/onderzoeken/archief/3.01.18/invnr/%40270/file/NL-HaNA_3.01.18_270_0108
- Crops of the Nationaal Archief IIIF images by Craig Vander Galien (10 Dec 2026): scan 0108 left,
  https://raw.githubusercontent.com/CraigVG/santa-cruz-1632-1634-ciphers/main/existing-decipherments/4424/images/0108_left_cipher_and_gloss.jpg;
  scan 0087 right,
  https://raw.githubusercontent.com/CraigVG/santa-cruz-1632-1634-ciphers/main/existing-decipherments/4424/images/0087_right_cipher_and_gloss.jpg
- Craig Vander Galien, *Philip IV's Santa Cruz cipher correspondence, 1631-1635*, appendix "existing decipherments",
  GitHub CraigVG/santa-cruz-1632-1634-ciphers, Zenodo 10.5281/zenodo.24999564.

# Jacob van der Tocht to Gaspar Fagel, headquarters near Anklam, 21/31 August 1676 (catalogue 4424)

Status: read (since 30 December 2026: 54 of 57 cipher words over both letters; read in part from 21 Dec 2026, review round 19, when the second
letter, catalogue 7274, was folded in, with 53 of 57). The 0108 letter itself: finished, read from existing decipherment (10 Dec 2026). The contemporary interlinear gloss over the cipher was
confirmed on the contributor's crops of scan 0108 left and 0087 right on 10 Dec 2026 (see "Checked here"). 25 read of 26
total cipher words (0.962); the hole is *duysent*, whose first group is blotted. The catalogue vetting of 6 Dec 2026 missed
the gloss: it is small and written close above the numbers.
A second letter under the same key, Wittstock 19/29 June 1676 (catalogue 7274), was added on 21 Dec 2026: read,
29 of 31 cipher words (0.935; 28 before 30 December 2026); see its section below.

30 December 2026: the letter of 19/29 June 1676 (catalogue 7274) set to read: 309 = *Furst* has a gloss of the time on another leaf, so 29 of 31 words, 2 holes under 40 words (the short-text floor).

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

## Second letter under the same key: Wittstock, 19/29 June 1676 (lead and catalogue 7274)

Added in review round 19 (21 Dec 2026) from PR #2920 (Muthana03, with Claude Code, Opus 5.5), merged as the research
record `research/tocht7274_2026-12-20_Muthana03/` (README rounds 1 and 2, `transcription.txt`, `key7274.tsv`, `tools/`).
The working copies used here are in `muthana7274/`: `transcription.txt` (copied unchanged), `key7274.tsv` (copied
unchanged), `decryption.txt` (the output of the PR's `tools/decode.py`, rerun 21 Dec 2026), `reading_nl.md` and
`translation_en.md` (taken from the PR's round-2 reading, holes marked). The README's "Bottom line", section 5 and
section 6 are round 1 (206 guessed, 28/31) and are superseded by its Round 2; a line saying so was added under the Bottom
line.

Nationaal Archief, NL-HaNA 3.01.18 inv. 270, scans 0048 right (P1-P5) and 0049 left (P6-P11): Jacob van der Tocht to
Gaspar Fagel from Wittstock, 19/29 June 1676, the same sender, volume and system as the 0108 letter above. Eleven cipher
passages, 99 groups, no gloss. Lead found by Brice Dudout ("new cipher", PR #1657, with his v4 table of 173 codes from 14
glossed pages); vetted and promoted 19 Dec 2026.

Keys used: K1 = `vandergalien/key.json` (Craig Vander Galien, aligned on the glosses of 0087 and 0108); K2 = Dudout's
`TABLE-CLE-v4.tsv` ("sûr" values only). Values new to the tocht1676 key, from period decipherments elsewhere in inv. 270
(round 2 of the PR): **206 = Vranckryck** (decipherment at the foot of scan 0149 right, *sich van Vranckryck te doen
caiolleren*, over 416.424.206.421.382.50.67...), **50 = c** (same decipherment, *caiolleren*), **317 = heer** and the
name **Brasser** (interlinear gloss *den heer Brasser* on scan 0081 left, line 34). Values derived from this letter alone:
o = i (*achtien*), 2 = x (*ryxdaelders*), nulls 99 and 100, 309 = Furst (medium, from the clear parallel).

Checked in the PR review (round 19, AI agent): `tools/decode.py` gives 87 K / 3 P / 8 D / 1 U of 99 groups; the
0087-only key on 0108 gives 18/24 words and 71/77 groups with no wrong letter; K1 against K2, 101 agree and 14 disagree;
the transcription compared on scans 0048 right (P1-P4) and 0049 left (P6-P11) at 1600 px: every group as written
(43 in P3 is plainly 43; the P11 sign looks more like 6 than b, d either way). P5 and scan 0081 not checked. The check
of the 0149 gloss in round 18, called "the maintainer's check" in the PR text, was made by the AI review agent.

The reading (`muthana7274/reading_nl.md`): Swerin (R.I.) had at that time received 18,000 rixdollars from France, as de
Lionne himself had said; Swerin "has sold the Elector to France"; the Electress (CC.) wants the eldest prince of the
second marriage made Prince of Halberstadt in E.'s lifetime, as E. had been in the late Electoral Prince's.

Count (31 cipher words, nulls not words, B.B. counted as one word; short-text floor of 2 holes):

| count | holes | share |
|---|---|---|
| contributor's strict count | Za^r, Furst (309, medium) | 29/31 = 0.935 |
| with the 43 clerk slip in *duysen[t]* as a hole (round-19 rule; no one-digit correction gives a t-code) | Za^r, Furst, duysent | **28/31 = 0.903** |
| every value derived from this letter alone a hole (o = i, 2 = x, nulls 99/100, 309) | Za^r, Furst, duysent, achtien, ryxdaelders, tweede, de | 24/31 = 0.774 |

Three holes, over the floor of two, and 0.903 < 0.95: **read in part** (28/31), reading_review grade B. Key state for
this letter: partial. Method for this part: read with known key (K1, K2 and the period glosses of 0149 and 0081), with
eight values derived here. It would meet the floor only if Za^r were shown to be clear text (30 words, 2 holes) and the
nulls and o = i were accepted as key values. No outside reading found (round 18 prior-art search); Dudout's partial of
8 Dec 2026 read about 20% of the words. Not a contributed DECODE transcription to send until Muthana03 agrees.

## Third letter in the same code: States General to Van der Tocht, 2 April 1677 (NL-HaNA 1.01.02 inv. 3965)

Added 25 Dec 2026 (Brice Dudout, with AI agents), folder `pair1677_inv3965/` (README there). A draft of the secret minutes of
the States General, "Heere van der Tocht, 2e April 1677", scans 3 right and 4 left: three underlined passages of the draft and,
in the margin, the same passages in cipher (236 groups). The underlined draft is the plain text of the time, so the text is
already known; the pair adds key values. The published tocht1676 keys (K1, key7274, v4) read it: of 61 non-title words, 44
decode exactly, 10 lack a value, 3 differ, 3 have an uncertain clear word. A frozen, timestamped test (one run) gave character
agreement 0.810 against a best shuffled control of 0.276; its criterion (>= 0.85 and >= control + 0.30) is **not met** on the
first condition, so the shared code is an analysis, not a validated result. Values given here and not in K1 or key7274:
4 q, 18 x, 80 w, 86 p, 56 i, 407 mogen, 430 werden, 318 heeren (uncertain); 6 = l twice (K1 l, key7274 d). Images were
1,100 px only; one copy of the cipher.

## 30 December 2026: a glossed 309, and the count of the letter of 19/29 June 1676

Brice Dudout, with AI agents. *Furst* (309) was a hole in the second letter because its value rested on a clear parallel in the same letter. A gloss of the time
now confirms it. On inv. 270, scan 0059, right, a leaf that begins "Den 4n Juny", the clerk wrote:

| numbers | clerk's word | with the published keys |
|---|---|---|
| 60.63.32.77.309 | *Churf.* | c-h-u-r + 309 |
| d.f.i.p.309.398 | *Churfurstin* | c-h-u-r + 309 + *in* |

- So 309 = *Furst*, as Muthana03 proposed on 20 December 2026. The two places are in `glosses_309_2026-12-30.tsv`.
- **Count: 29 of 31** (0.935); 28 of 31 before. Two holes stay: *za^r* and *duysen[t]* (43 where the word needs a t). This letter carries no gloss, so the rule of
  PR #4889 does not apply: the gain is a value of the key. If the nulls 99 and 100 and o = i, which still rest on this letter alone, are refused, the count is 25 of 31.
- Both letters together: 54 of 57 (0.947).
- We looked through the pages that were listed as not learned (0030-0034, 0038-0041, 0045-0047, 0059, 0091-0092) for 309 and *za^r* only. We saw no *za^r*. The rule (309 counts
  only with a gloss on another letter) was written down before we opened them. AI agents read the gloss; no person has checked it. `key7274.tsv` is unchanged.

## Remaining gaps

- *duysent*, first group blotted (?38/58) - blocker: illegible; the gloss writes the word over it, and the other six groups spell -uysent
- 7274 P1 *Za^r* (a z and a with superscript r between *Brasser* and *aen*): clear abbreviation (perhaps *zaliger*) or a cipher group - blocker: workable; needs another za^r in this hand in inv. 270 or a death date for Brasser before June 1676
- 7274 P3 *duysen[t]*: 43 (s in both keys) where t is needed, a clerk's slip - blocker: illegible (a slip of the writer; no one-digit correction gives a t-code)
- 7274 values resting on this letter alone: nulls 99 and 100, o = i - blocker: workable; a glossed occurrence on the pages not yet learned would confirm them

## Escalation

- [x] siblings: the States General draft of 2 April 1677 (1.01.02 inv. 3965), cipher beside its underlined clear, aligned with the published keys (25 Dec 2026, `pair1677_inv3965/`); full-size scans not yet read.

- [x] siblings: scan 0087 (same sender, August 1676, glossed) gave the key, by the contributor; seen on his crop 10 Dec 2026.
- [x] clear-pages: the gloss over the cipher on 0108 left is the decipherment; seen on the contributor's crop 10 Dec 2026.
- [x] known-keys: the 1684-85 key of the Fagel family archive (inv. 499) is of another date (contributor, catalogue vetting).
- [x] print: contributor's searches and the catalogue vetting: nothing printed.
- [n/a] key-rebuild: every word but one is spelled by sibling or gloss values.
- [n/a] retry: nothing left but the blotted group, whose first figure cannot be read.
- [ ] 7274 siblings: the inv. 270 pages Dudout lists as not learned, 0030-0034, 0038-0041, 0045-0047, 0059, 0091-0092, looked through on 30 Dec 2026: a glossed 309 on 0059 right; no za^r seen; the nulls 99/100 not examined there.
- [x] 7274 known-keys: K1 (key.json) and K2 (Dudout v4) applied; the 0149 and 0081 period decipherments give 206, 50, 317 and Brasser (PR #2920, round 2).
- [ ] 7274 print: Brasser's identity and death date (Amerongen's letters 1672 name him; first name not found).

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

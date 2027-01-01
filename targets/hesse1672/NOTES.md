# Hamburg letter to the Hessian chancellor, 4/14 May 1672 (HStAM 4 f Dänemark Nr. 125, ff. 2-4; HCPortal 494)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**22 Oct 2026, reading audit** (George Lasry's test): reading.txt gives the cipher items in their clauses and each builds except the five-sign word of passage 1; the per-document C (no connected letter) is overturned to B, since the missing context is clear text. Excerpt note added: the full letter is on the HCPortal images, not transcribed. fraction_read 1.0 (values given) -> 0.922 (read as sense).

Catalogue item 341. Opened and worked 9 Oct 2026 (one session, claude-opus-5-5). Outcome: read in part. **28 Dec 2026: 29 of 35 cipher
words (82.9%), sure words only; the five-sign word is read: *undertan*** (issue #4515, below). The older figure was 92.2% of the signs.

## The document

- Hessisches Staatsarchiv Marburg, Best. 4 f (Staatenabteilung: Dänemark), Nr. 125, ff. 2-4. HCPortal record 494
  (`api.hcportal.eu/api/cryptograms/494`, created by Eugen Antal, 20 Nov 2025): "Message containing encrypted parts",
  nomenclator, German, 4 May 1672, sender and recipient "Unknown", solution "Partially solved". Three images
  (media 1385-1387, 2600 x 3950), saved as `images/f2.jpg`, `f3.jpg`, `f4.jpg` (git-ignored). `record494.json` is the
  API record.
- A signed despatch in German (Kurrent, with Latin and French words in Latin script), dated at the foot "Hamburg den
  4/14 May 1672", addressed "Hoch Edler Herr, Mein insonders hochgeehrter Herr Canzler" — the Hessian chancellor at
  Kassel. The signature is not made out here. Topics: the writer's reception at the Danish court (the King of
  Denmark, the Danish ministers), Blumenthal's mission (code 630) and Brandenburg-Danish ceremonial quarrels, the
  French-Swedish treaty that passed Denmark by, the plan to draw Brandenburg into the Danish-Brunswick alliance
  ("Foedus Dano-Brunsvicense"), the Holstein Landtag's refusal of contributions, and an alliance concluded at Hamburg
  by the Duke of Plön between Brunswick and Denmark.
- Cipher: 26 nomenclator numbers (303-834) in the clear text, and two short letter-cipher passages on f. 4r
  (38 signs: two-digit numbers, doubled capitals, syllable signs).
- **Glosses on the leaf.** A second hand (black ink, Latin script) wrote the meaning over almost every code number
  ("K. Dennemarck", "Curbrandenburg", "Berlin", "Hollandt", "Gen. Staden", "Franckreich", "Sueco", "alliance",
  "Herzog von Ploen", "Rey Danae", "Blumenthal"), noted "Schweden 768", "625", "Holstein" in the margins, wrote
  "disgustirt und erta?in holstein" (fifth letter r or z) in the margin beside passage 1, and put partial letter glosses over passage 2
  ("Sueco", "g ott", "ge b", "d a s", "amm", "wo", "a b l aut"). This is what HCPortal's "Partially solved" refers
  to. The hand is not dated; it could be the recipient's chancery or a later archivist.

## Prior work (contamination question)

- Found before the attempt and used: the glosses on the leaf (codes and parts of both passages).
- HCPortal 494: "Partially solved", no transcription or key attached (`digitalized_transcriptions` empty,
  `cipher_key_id` null).
- Searched 9 Oct 2026: web (letter, Hamburg 1672, Blumenthal, Plön, Dano-Brunswick alliance, Hessian chancellery
  cipher), HCPortal cryptograms list (only 494 from 4 f Dänemark), Antal & Mírka's HistoCrypt paper on the Marburg
  keys (Thirty Years' War, not this letter), Klausis Krypto Kolumne (Rabenhaupt 1646 from 4 d). No published reading
  of this letter found. Lasry, Tomokiyo (cryptiana) and Kopal: nothing on this document.

## The key

- **HCPortal key 255** = HStAM 4 d Nr. 1234, images 13-16 (`api.hcportal.eu/api/cipher-keys/255`, "used around
  1666"). The back sheet reads (roughly) "Clavis ... mit Secretario Lincker 1666. Item 1676 mit dem Herrn ...".
  Its letter table: A 20 30 40 50 60, B 22 32 ..., C 24 ..., D 26 ..., E 28 ..., F 21 31 ..., G 23 ..., H 25 ...,
  I 27 ..., K 29 ...; L 70 80 90 100 110, M 72 ..., N 74 ..., O 76 ..., P 78 ..., Q 71 ..., R 73 ..., S 75 ...,
  T 77 ..., U 79 ...; W 120 130 ..., X 122 ..., Y 124 ..., Z 126 ...; doubled capitals CC=a, DD=b ... (LL=i,
  NN=l, WW=t, XX=u, YY=w); syllable signs for au eu ei ie ii ou ch ck ct ff ll mm nn pp rr sch ss sp st tt tz;
  nulls 1-19 and a list of three-digit numbers. Key 254 (Nr. 1234 f. 12, "Scala über den Clavem mit Secretarium
  Lincker") is its deciphering table and confirms LL=i ... XX=u.
- Key 255's **nomenclature does not fit** this letter (there Alliance = 311, Dennemarck = 184/212, codes 180-407),
  so the 1672 letter used the same letter table with a different word list (codes 300-830). The word list is not
  on HCPortal; the glosses supply the code values.
- Found by fetching all 319 HCPortal key records, filtering the Marburg 4 d / 4 f keys (106) and looking at their
  first pages in contact sheets (`scratchpad`, not kept): the family with homophone numbers 20-166 and doubled
  capitals is 253, 254, 255 and 266; 255's table reads the glossed letters of passage 2 without a change
  (63 g, 38 e, 22 b, FF d, 20 a, 75 s, 96 o, NN l, 50 a, 32 b, 110 l).

## Transcription

- `ct.txt`: the two letter-cipher passages (38 signs + the codes 634 and 768 they contain), from full-resolution
  crops. In this hand 6 looks like b and 2 like r: "b7" = 67, "ro" = 20. The sign before 37 in passage 1,
  first read "bb" = 66, is two tall looped b-shapes, unlike the closed 6 of "26" in the same line: it is the doubled
  capital **BB** (z in key 255); re-checked at 3x zoom. The sign after XX in passage 1
  ("6∂") is the key's syllable sign for **st**; the sign after 76 in passage 2 ("e∂") is its sign for **tt**.
  `[I]` in passage 2 is read as the **ll** sign (a looped stem, like the key's ♀) (M).
- `codes.txt`: the 26 code numbers with their glosses. 630 was first read 650/680; the middle digit is the
  hand's long-tailed 3. 576 has a stroke over the 7 ("57ˣ6"); read 576 with the gloss "Franckreich".
- `decrypt.py` applies key 255's letter table to `ct.txt`.

## Reading

`reading.txt`. Passage 1 (after clear "Totaliter"):

> Totaliter disgustirt und ?? [e r t a z] in Holstein, nun sowohl als in Dennemarck Adell, Bürger und Bauern nun
> aller orten in plainten combiniret

FF d, 67 i, 85 s, 33 g, XX u, [st], LL i, 113 r, WW t = "disgustirt"; 119 74 26 = "und"; 37 104 = "in"; 634 =
Holstein. The five signs 28 83 117 20 BB decipher as e r t a z and make no German word. The glosser's margin, re-read at 3x,
is "und erta?in" with the fifth letter r or z: he got the same letters.

Passage 2 (after clear "insidiosus hostis"):

> Sueco: Gott geb das all wol ablauff

768 = Sueco; 55 76 [tt] = "Gott" (55 is h in the 1666 table; the gloss reads g, so either the 1672 table differs here or 55 is a slip for 53); 63 38 22 = "geb";
FF 20 75 = "das"; 20 [I] = "all" (M); YY 96 NN = "wol"; 50 32 110 8 XX = "ablauff" if 8 is the key's **au** sign
and XX here its **ff** sign (both look-alikes; by the key a plain 8 is a null and XX is u) (M).

Code 602: the glosser wrote "Haus Braunschweig", struck it and wrote "Kayser" over "447. 602."; the same line has
447 641 = "Herzog von Ploen", and the clear text above names the "Foedus Dano-Brunsvicense", so 447 602 = Herzog
[von] Braunschweig and the alliance is between Brunswick and the King of Denmark (834 "Rey Danae"). Grade I.

Measure: 64 cipher tokens (38 letter signs + 26 codes). All 64 have a value; 59 read as sense = **92.2%**. Below
the 95% read bar, so read in part.

## 23 Oct 2026: verification 3 (explicit-hole score)

The v3 sweep scored `reading.txt` at 0.59 explicit-hole: its notation puts the decipherment in [brackets] and the codes
in <angle brackets>, and the scorer reads both as holes. The same items written out without that notation, in
`HCP494_reading.md` (deciphered words plain, resolved codes as {name}, 625 and the inferred 602 as [?word], the five
signs e r t a z as [?]): 1.0 explicit-hole (17/17), plain 0.706. Keeps read; still an excerpt (clear letter not
transcribed).

## Second look at the scan (issue 2351, 15 Dec 2026)

Craig Vander Galien (with Gemini and OpenAI Codex as tools, all model work internal; he reports having reviewed the check himself, so it is an AI-assisted check, not counted as a second human reader) compared both cipher passages of f. 4r and the 26 entries of `codes.txt` (including the two bracketed place or person codes) with `ct.txt`, `decrypt.py` and key 255 (HStAM 4 d Nr. 1234 f. 13), on f. 2r-4r (HCPortal media 1385-1387). His reading of passage 1 agrees with `ct.txt`: the linked pair after XX is the key's st sign (not the 60 of his first pass), 113 starts the next line, and *ertaz* still makes no clear word. Nothing below was applied: `ct.txt`, `codes.txt`, `decrypt.py` and the read counts are unchanged, and **his number readings were not checked against the scan here** except where stated.

- **Passage 2, position 2 (x 1000, y 2460).** `II` for `55`: two long strokes curled left at the foot, like the doubled I/J of the key's G column; `II` gives g directly, so the 1672 table would not differ from key 255 at this cell and no slip for `53` need be posited (see Reading, 55 = g against h). The gloss supports g; the shape alone does not exclude `55`. **A crop of f. 4r and of the key (checked here)** shows two tall strokes there rather than a 5 and the key's doubled capital for g, which fits his reading; a closer look (3x) by a person is still needed before `ct.txt` changes. If it holds, the first line of Remaining gaps (55 = g in this letter, h in key 255) falls.
- **Position 16 (x 1090, y 2545).** `30?` for `50` (the two turns resemble the 3 of `32` beside it); both give a.
- **Position 19 (x 1435, y 2530).** The loop with a rising shaft resembles the key's au sign at the lower left of the letter table, with gloss ink across the head; this supports the existing reading of `8` as a syllable sign. The last `XX` resembles the key's ff sign but also the u of passage 1; the uncertainty stays.
- **Inline numbers (proposed readings).** `670` for `630` Blumenthal (f. 2r and f. 3r; the middle sign has the head and long diagonal of the 7s in `774`, against the shorter curved 3 of `634`); `229` for `829` Berlin (f. 3r and f. 4r; the two r-shaped strokes match the pair in `22` after `38`; compare the 8 of `834`); `602?` for `601` under *der Koenig in Dennemarck* (f. 4r, hooked last stroke; gloss ink overlaps the top; no secure reassignment of the code at the foot); `427` for `447` before `641` (*Herzog von Ploen*; middle stroke like the 2 in Berlin), which would weaken the repeated-number argument for *Herzog* in the struck-gloss line; entry 12 (`576`) uncertain, first pass `756`, no transposition established. `634` is already in `codes.txt` (Holstein, f. 4r).

All of the number proposals are doubtful until the scan is compared; codes 630, 829, 601 and 447 stay as listed in `codes.txt`.

## 28 Dec 2026: Brice Dudout's check (issue #4515), applied

Brice Dudout (bdudout), prepared with Claude agents, compared both passages and the code numbers with the page images. The review of the issue
opened ff. 3r and 4r (HCPortal media 1386 and 1387) and applied what follows. It replaces what the sections above say on these points.

- **Passage 1.** The sign copied BB is **PP** (the same capital as in *Pourtrait* and *Praedicat* on f. 3r). PP is n in key 255. 119 74 26 28 83 117 20 PP =
  u n d e r t a n: *Totaliter disgustirt undertan in Holstein*, "totally disgruntled subjects in Holstein". The word had been cut in the wrong place. The margin
  gloss has the same letters, *undertanin*. No key value changes.
- **Passage 2.** II for 55 (g), 30 for 50 (both a), and the sign after 110 is the key's au sign (the gloss has *aut*). II and 30 were first proposed by
  Craig Vander Galien (#2351). So key 255 gives every sign without a change, and nothing shows that the 1672 table was another one.
- **Codes.** 670 Blumenthal (630 before), 229 Berlin (829), 756 France (576), 427 before 641 (447), 602 at the top of f. 4r, *dem König in Dennemarck*
  (601). Craig Vander Galien had proposed 670, 229, 602, 427 and, in a first pass, 756. 670 was seen on f. 3r; f. 2r was not opened.
- **Withdrawn:** 602 = Braunschweig. It rested on 447 = Herzog, but the Duke is 427, and the gloss of 447 is *Kayser*. The second 602 and 834 are open: the
  gloss of 834 is *Rey Danae*, but 602 is the King of Denmark on the same page.
- **Clear words:** *Rensburg* (not Hamburg), *vielleicht*, *seyn*, *Weyl*, *Hoff empfinge*.
- **Count by words, sure words only:** 29 of 35 (0.829). With *all* and *ablauff* 31 of 35.

## Remaining gaps
- code 625 (twice): the margin gloss, "Statthalter Ahlefeldt" (?), is only partly legible - blocker: illegible
- the second 602 and 834: the glosses conflict - blocker: open-codes; the word list of 1672 is not known
- passage 2, *all* and *ablauff*: one doubtful sign each (the gloss has "amm" and "ablaut") - blocker: illegible

## Escalation
- [x] siblings: HCPortal has no other leaf of 4 f Dänemark Nr. 125 (all 1,875 cryptogram records listed; only 494); no other 1672 Hessian item; the rest of the file is not digitised
- [x] clear-pages: the glosses on the leaf are the only decipherment; used for codes and passage 2; margin gloss re-read at 3x: "disgustirt und erta?in", fifth letter r or z
- [x] known-keys: all 106 Marburg 4 d / 4 f keys on HCPortal screened; key 255 (Lincker 1666/1676) letter table fits with one cell differing (55); its nomenclature does not; key 254 (its Scala) checked
- [x] print: web search for the letter, Blumenthal 1672, the Dano-Brunswick alliance (concluded at Braunschweig 12/22 Sept 1672 with the Emperor, Brandenburg and Hessen-Kassel, which fits the letter's plan), Plön, Ahlefeldt; no edition of the letter found
- [x] key-rebuild: code values from the glosses; 653 re-read at 3x as "Cur Brandenb." (H); 625 gloss still only partly legible (M); 602 inferred from the struck gloss and "Foedus Dano-Brunsvicense" (I)
- [x] retry: the five signs re-cropped at 3x from the native image, 'bb' corrected to BB (z); four searches: `search_gap.py` (any letter at up to two places), `search_glyph.py` (digit look-alikes 1/7, 2/7, 3/5/8, 6/0/8, 4/9 and the key's stem-and-loop syllable signs au, mm, ch, st, tt; up to two changes), `search_free2.py` (117 and BB free over letters and syllables, since the 1672 table differs from 1666) and `search_vocab.py` (alignment against every er-/ver-/ir-/ex-/ent- word of the DTA 1470-1770 corpora, with column-slip and look-alike costs); the best candidates (ermatt, erstatt, ersach, erbar, ertapt) need two or more changes and none fits the sentence well enough to adopt

## Steps (9 Oct 2026)
1. Fetched HCPortal record 494 and the three images.
2. Read the leaf: clear German despatch, code numbers with interlinear glosses, two letter-cipher passages on f. 4r.
3. Web and HCPortal search for prior readings: none beyond the glosses.
4. Read the passage glosses: margin "disgustirt und erta?in holstein"; passage 2 "Sueco / g ott / ge b / d a s ...".
5. Tried reading passage 1 against the margin gloss with doubled letters as nulls and as letters: inconsistent.
6. Screened key 255 (1666): letter table and doubled capitals of the same type; nomenclature different.
7. Fetched all HCPortal key records; screened the 106 Marburg 4 d / 4 f keys in contact sheets; only the 253/254/255/266
   family is of this type; 255's table (with 254's Scala) reads the glossed signs of passage 2 unchanged.
8. Identified the syllable signs st and tt; passage 1 reads "disgustirt und ... in Holstein", passage 2 "Gott geb das
   all wol ablauff".
9. Transcribed all code numbers with glosses (`codes.txt`); 602 from the struck gloss and context.
10. LM search (de-1640s) for the five open signs with up to two slips: no convincing word.
11. Escalation (same day): 3x re-crops; 'bb' is BB (z) and the glosser's margin "erta?in" agrees; glyph look-alike, free-cell and corpus-alignment searches (`search_glyph.py`, `search_free2.py`, `search_vocab.py`): no word; 653 gloss re-read as "Cur Brandenb."; 625 gloss still partly legible; no HCPortal siblings. Extent unchanged, 59/64 (92.2%).

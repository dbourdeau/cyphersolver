# Riksarkivet 1628–1646 group (catalogue #207, DECODE R4282–R4341)
Status: in progress (Bremen 1631 read; R4282, R4284, R4306, Rusdorff R4333-37 and E 708 R4338-41 still being worked: no key found yet, A23-311 keys ruled out 25 Oct 2026)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.


Outcome (21 Sept 2026): **read in part.** The two Bremen letters of 1631 are read in full; R4282, R4284 and R4306
were attempted and stay open; the Rusdorff (1628) and E 708 (June 1633) letters were surveyed, not worked.
Write-up: docs/riksarkivet1628.html.

Catalogue entry 207 bundled 14 DECODE records from Riksarkivet Stockholm under "Unknown sender → unknown recipient,
Stockholm, Latin, 1628–1646". Viewed here on 21 Sept 2026, they turn out to be four unrelated groups. None of them is
"unknown → unknown", and only two are in Latin.

| records | what it is | system | state |
|---|---|---|---|
| R4282 (Chifferklaver låda II:113) | Latin letter, ~2 pp., sender/recipient not given | letter cipher of ~40 signs (Latin letters, digits 3 4 5 7 8, λ Δ φ ε α ⊡), with Latin words in clear | open |
| R4284 (låda II:114) | Latin letter, 1628, archival note "Legat … till L. Camerarius bref för 1628" | homophonic numbers (108 values) with Latin words in clear; plus a key-test leaf (effusorem sanguinis / pestem patriae / praeter naturalem / disturbatorem religionis) | open |
| R4306 (låda II:133, wrapper II:104) | letter to "Mr ?ilick" in Amsterdam, "1632?" | numbers 5–203, colon-separated; IoC 0.078 | open |
| R4330–R4331 | Johann Friedrich, archbishop of Bremen, to Johan Adler Salvius at Hamburg (not Åke Tott), 27 Nov. and 2? Dec. 1631 (German) | two-digit numbers inside clear German: homophonic, four consecutive numbers per letter; one-/two-number nomenclator (4 = wir, 5 = H. Christian, 7 = H. Georg, 32 = Bistum Minden, 59 = Salvius) | **read** (≈80% glossed at the time; all groups read here) |
| R4333–R4337 | J. J. von Rusdorff to Axel Oxenstierna, The Hague 1628 (German/Latin) | two- and three-digit numbers inside clear text; archive: "in many cases annotated as unsolved cipher" | open |
| R4338–R4341 (Oxenstiernska saml. E 708) | Swedish letters to Oxenstierna, June 1633 (DECODE's 1646 is wrong; the leaves are dated 8/18 and 27 June 1633) | two-digit letter code, four-digit nomenclator (1564, 3143, 3319 …) and letter-pair codes (rr, mm, aa, tt); interlinear decipherments at the time on some groups | read in part at the time |

## Images and access
`decode/` holds the record pages and images (DECODE public records; cookie from `targets/bordeaux/decode/cookie.txt`).
Images are git-ignored. `decode/keys/` holds the images of 70 Chifferklaver låda II key records (R4259–R4329).

## Work so far (21 Sept 2026)
- R4306 transcribed by agent (463 numbers), then re-transcribed keeping the scribe's variant forms (34/74, 40/4o/9o,
  30/3o/70/7o: 55 tokens). Monoalphabetic by IoC (0.078), "34 42" ×31. Annealing with quadgram models in nl, de, la,
  fr, sv, en, it, es, pt, da, as simple substitution, with low/high numbers as word breaks, and as homophonic: no
  language converged (best ≈ −4.3/char against ≈ −2.5 for real text). Not read.
- R4284 transcribed by agent (754 numbers, 108 distinct; ~20 doubtful multi-digit readings). Homophonic Latin
  annealing (8 × 250k): Latin-sounding nonsense only. Not read.
- Key sweep: the Siebenbürgen "Schauis" key (R4310, a = 9 50 71 86) and the 1632 word-end-30 key (R4296) tested
  against R4306 and R4284: neither fits.

## Bremen 1631 (R4330, R4331): read
Transcribed with the interlinear glosses (`bremen_transcription.txt`). Aligning glossed words to their numbers gave a
band key: each letter has four consecutive numbers, the bands in a scrambled order:

8–11 a · 12–15 g · 16–19 n · 20–23 t · 24–27 b · 28–31 h · 32–35 o · 36–39 u · 40–43 c · 44–47 i · 48–51 p ·
52–55 w · 56–59 d · 60–63 k · 64–67 [q] · 68–71 [x] · 72–75 e · 76–79 l · 80–83 r · 84–87 y · 88–91 f · 92–95 m ·
96–99 s · 100–103 z.

The band order is the alphabet written in a six-column grid (a b c d e f / g h i k l m / n o p q r s / t u w x y z)
and read down the columns; that places the unseen q and x and makes 84–87 y (weyter, Reuterey).

k, z, m, w and y were not glossed; they were fixed from the unglossed groups (sinken, schantze,
kommen / dem accord mitbegriffen / umbgriffen, etwas / wir / westphälisch, weiter / Reuterei). Every group then reads
(`bremen_decoded.txt`); the residue is transcription slips (e.g. `occupireh`, `feldlsihen`).

Content: the archbishop (Johann Friedrich of Holstein-Gottorp) presses Salvius, Swedish resident at Hamburg, for
Swedish succour — foot, dragoons, "etliche tausend" — against the imperial/League troops of Gronsfeld and
Bönninghausen in Westphalia; his men have taken the Burg and are attacking the schantze; he fears the enemy will
ravage the Lüneburg country and asks that the Stift be included in the accord if the Neuenburg garrison marches out.

## What stays open
- R4282 (Latin letter cipher, ~33 signs, ~1,000 letters): homophonic and substitution annealing over the written word
  divisions and without them gave no Latin (best −2.77/char with breaks). Either the transcription merges signs
  (u/n/μ, q/g, b/h, o/8) or the system is not a plain substitution. The clear words (et qualis sit eius futurus
  status dubitatur; sed tamen ut res; tractatus magnas admodum; Mittatur nobis responsum) are the cribs to try next.
- R4284 (Latin, 108 numbers): not broken. The leaf with effusorem sanguinis / pestem patriae / praeter naturalem /
  disturbatorem religionis written over their letter-cipher equivalents is a key test for a *letter* cipher, maybe
  R4282's, and was not used yet.
- R4306 (1632, to Amsterdam): monoalphabetic by IoC but no language fits; the digit-variant question is open.
- R4333–R4337 (Rusdorff 1628) and R4338–R4341 (E 708, June 1633, Swedish): not worked. E 708 carries interlinear
  decipherments of the time and mixes two-digit letters with four-digit nomenclator codes and letter pairs; the key
  collection lists a key "Oxenstierna and Lars Nilsson Tungel (1633)" that was not identified among the 70 key
  records fetched. The band-grid idea from Bremen was not tested on them.

## Remaining gaps
- R4330 one cipher word after "westpfelische" (23 34 81 22 73 80 21) and the clear words of the same sentence - blocker: illegible; phone photographs, digits and hand not resolvable
- Name numbers 18, 31, 82, 86 (and 42 in R4330) - blocker: no-key-material; no gloss of the time names them, or the gloss is too faint to agree on; no nomenclator sheet
- About 25 clear words marked `[?word]` - blocker: illegible; resolution of the DECODE phone photographs

(Round 17, 5 Dec 2026: the five lines that stood here since 21 Sept 2026, R4282, R4284, R4306, the Rusdorff letters and
E 708, were not gaps of the Bremen letters and were stale since the split of 14 Oct 2026. Each record has its own folder
and gap list; they are listed under "Moved to their own folders" below, and the gaps above are those of the Bremen
letters, from `profile.json`.)

## Moved to their own folders (5 Dec 2026)
- R4282 (Latin letter cipher, about 1,000 letters): deciphered by George Lasry on 14 Oct 2026, [`../decode4282/`](../decode4282/NOTES.md); checked independently on 5 Dec 2026 (`r4282_verification/`). Was: blind substitution/homophonic annealing failed here; the clear-word cribs and the R4284 key-test leaf were not used, and 68 of the 70 fetched key records were not tried.
- R4284 (Latin, 108 number values): [`../riksarkivet4284/`](../riksarkivet4284/NOTES.md), key matched there to R4325; work from that folder's gap list. The key-test leaf is read and is no crib: `keytest_leaf.md`.
- R4306 (1632, to Amsterdam, numbers 5-203): [`../sweden4306/`](../sweden4306/NOTES.md), read in part there.
- R4333-R4337 (Rusdorff to Oxenstierna): [`../rusdorff1628/`](../rusdorff1628/NOTES.md).
- R4338-R4341 (E 708, June 1633): [`../oxenstierna1633/`](../oxenstierna1633/NOTES.md), a partial key recovered there from the glosses.

## Escalation
- [x] siblings: all 14 records opened and sorted into four groups; 70 Chifferklaver key records R4259-R4329 fetched
- [x] clear-pages: the R4284 key-test leaf read on 5 Dec 2026 (a plain shift of 14, no crib, `keytest_leaf.md`); the E 708 interlinear glosses are used in `../oxenstierna1633/`; the Bremen glosses are the key source here
- [x] known-keys: 6 Dec 2026 the 1633 Salvius-Oxenstierna key (`../oxenstierna1633/key.tsv`, the nearest Swedish key of the same correspondent, 1633) compared with the Bremen band key: 0 of 49 shared letter numbers agree (e.g. 12 g/z, 24 b/e, 45 i/d), so it is not the Bremen key; it does not name 18 or 42, gives 31 = r, 82 = t, 86 = null, all letters, so it gives no name for the open numbers. The KHA A23-311 keys were ruled out on 25 Oct 2026 (below). The Chifferklaver key records R4259-R4329 are DECODE images (git-ignored, not in this checkout; 17 key-box records need an account with image privileges), so they were not re-run
- [x] print: 6 Dec 2026 searched for the Bremen letters and Salvius: Riksarkivet's Oxenstierna edition page (https://sok.riksarkivet.se/en/Oxenstierna) lists a Salvius text edition (Westphalia period) but no Bremen or Johann Friedrich letters; web searches on archbishop Johann Friedrich, Salvius, Hamburg 1631, Gronsfeld and Bonninghausen found only Grotius correspondence (dbnl.org) and Bremen newspaper holdings (https://brema.suub.uni-bremen.de/zeitungen17/1417662), no printed text of the two letters and no decipherment. The Rusdorff, R4284 and 1633 records are in their own folders and searched there. Nothing printed to test the key against
- [x] key-rebuild: Bremen band key rebuilt from glosses (6-column grid); blind anneals run on R4282/R4284/R4306 without result
- [n/a] retry: the Bremen key is unchanged and already applied to every group; the open pieces (name numbers 18, 31, 82, 86, 42 and about 25 clear words) are limited by the phone photographs, not by the key

## Transcription doubts

- name numbers 18, 31, 82, 86 and 42 (R4330) - read: unnamed (Hameln, Creutz and Ungemach for 31, 82, 86 were one reading only and not adopted); checked: image (Brice Dudout's crops, PR #599), decode; no second agreeing reading.
- 19 - read: Cologne; checked: image (gloss Colonien: or Colnisch:, 6 Dec check of image 2 of R4330), decode (the figures after it spell troupen); lettering of the first gloss word (Stark: or Chur:) stays open.
- cipher word after westpfelische (23 34 81 22 73 80 21) - read: not read; checked: image, decode; phone photograph does not resolve it.
- about 25 clear words marked `[?word]` - read: as marked in `bremen1631_reading.md`; checked: image (the eight DECODE photographs), decode where the cipher spells them; unresolved at this resolution.

## Keys from KHA A23-311 tested (25 Oct 2026)

Ernst Casimir of Nassau-Dietz's key folder (KHA A23-311, `../casimir1618/`) holds eight numeric letter keys of
1618-1627 (Utrecht 1618, Casembroot 1623, Justinus van Nassau 1624, Frederik Hendrik c. 1624-26, the 1626 IJssel-front
four-alphabet key, Graf Solms 1627, the Nassau counts' key), transcribed to `../casimir1618/key_*.tsv`.
`test_casimir_keys.py` (`test_casimir_keys.log`) decodes R4284 and R4306 with each and scores la / nl-1600 / de-1640s /
fr-1600-letters: every key gives gibberish (-4.6 to -8.6 per char; coverage 8-84%). None of them is the key.
Rusdorff R4333-R4337: images fetched to `decode/` (git-ignored); the numbers run in dotted groups inside clear German
and go above 100 (e.g. 110, 103 on R4333 p.1), beyond the range of every A23-311 letter key, so these keys are ruled
out without a full transcription.

## Bremen 1631: verification of 14 Nov 2026 (Brice Dudout, PR #599) and integration check

Brice Dudout re-read the open words of `bremen1631_reading.md` on crops of the eight DECODE photographs (public file
addresses, no login), twice, the second time by a reader that saw only the crops (by the contributor's record), and
changed a word only where both readings agree. Details are in the notes at the end of the reading file.

- Gained: *wolgeneigtem* twice (was *[?wolgewogenem]*), *sich*, *schantze*, *Unglück* (gloss over 81), *unserm
  verhoffen nach* and *zubelangen* in the postscript, and *hulff{+s}chickunge* (the figures are one letter short).
- **19 = Cologne**, from the gloss over it (*Colonien:*): the Cologne troops beside Gronsfeld's and the Minden ones.
- Not adopted, one reading only: 31 = *Hameln*, 82 = *Creutz*, 86 = *Ungemach*, and about fifteen clear words.
- Read share (v10 rule): 0.931 -> **0.942** (777 words, 48 holes). Under 95%: still read in part. Key unchanged.

Checked here: the count reproduces (777 words, 48 holes; the in-word emendation keeps its word under the rule of 14
Nov 2026). Image 2 of R4330 was fetched from DECODE and three places looked at. The salutation reads *wolgeneigtem*.
*dan sich dahero* is as read. Over the name number 19 the gloss has two words before *trouppen*: the first is
uncertain (*Stark:* or *Chur:*), the second reads *Colonien:* or *Cölnisch:*; `bremen_transcription.txt` already had
"stark: ... Colonien: ... troppen" on that line, and the figures after 19 (21 81 32 36 98 72 76) spell *troupen* by
the key, so the two gloss words belong to 19. Either lettering names Cologne (with *Chur:*, the Electorate's troops);
the value is accepted, the lettering stays open. R4331 and the other gains were not looked at here.

Open after this: the name numbers 18, 31, 82, 86 (and 42 in R4330), `[...]` after *westpfelische*, and about 25 clear
words marked `[?word]`; the phone photographs are the limit (blocker: illegible / no-key-material, as in the profile).

## 5 Dec 2026: the gap list above is out of date; R4282 checked independently; the key-test leaf read

Work done from the take-further page of this target by an AI agent (Claude Code), contributed by Brandon Murphy (PR #1336); log in `WORKLOG.md`.

**The gap list.** The five lines under "Remaining gaps" were written on 21 Sept 2026 and were not changed when the
group was split into one folder per cipher on 14 Oct 2026. Each of those records now has its own folder, its own
state and its own gap list: R4282 [`../decode4282/`](../decode4282/NOTES.md) (deciphered by George Lasry),
R4284 [`../riksarkivet4284/`](../riksarkivet4284/NOTES.md), R4306 [`../sweden4306/`](../sweden4306/NOTES.md),
Rusdorff [`../rusdorff1628/`](../rusdorff1628/NOTES.md), E 708 [`../oxenstierna1633/`](../oxenstierna1633/NOTES.md).
The take-further page still offered all five as "not yet tried", and R4282 was broken a second time from it before
the earlier solution was seen. On 5 Dec the R4282 line was marked closed and a pointer was added to the other four;
their blocker words were left as they were, for the maintainers to settle (the pieces belong to the other folders
now). Nothing was done on R4284, R4306, the Rusdorff letters or E 708.

**R4282, independent verification** (`r4282_verification/README.md`). The cipher was broken from the images alone
with a new transcription and a new solver (homophonic annealing with nulls on the `la` model; control on a known
Latin text recovered), before `decode4282` was opened. Result:

- The key agrees with Lasry's in every letter value, and the reading agrees with his.
- Two places where the page has more than his transcription: line 18 ends with a group of four signs he does not
  have, *se* (*omnes pre se contemnit*); and in line 12 the sign he classes as a null is a mu, so *Anglo* is written
  out. Both seen on enlarged crops. Proposed for `decode4282`; its files were not touched. Its floor would go from
  773/805 to 780/808 non-null signs (96.02% to 96.53%).
- Two readings made here were wrong and are withdrawn: the three box signs are not one sign (page 2 has the
  diagonal the other way: his 37 and 39 are right), and the sign after *pr* in *prsrsus* and *prsmitat* is a figure 5,
  not the round s that stands for o (tile test in the log). Those two words stay restorations.
- How the key is built: nulls are the plain letters a b c d e f g h i o u; the vowels are the other Latin letters in
  pairs (a = k l, e = m n, i = p q, o = r s, u = t x); the consonants are Greek letters and the figures 4 5 7 8.
- From the contents the text belongs to England between 17 Nov 1558 and 15 Jan 1559 (Spaniards leaving, a
  coronation ahead, the old religion still in force, a suit "for himself or for Ferdinand's son"): on that reading
  sign 38 is the Queen and 37 Philip of Spain. Inference only; no key gives it; the sender is not established.

**The key-test leaf** (`keytest_leaf.md`). The four phrases with cipher under them are a plain shift of 14 places in
a 24-letter alphabet, sixteen letter pairs, every letter fitting. It is an exercise, not a key to R4282 or R4284,
and the "not used" notes on it here and in `../riksarkivet4284/NOTES.md` can be closed.

Doubtful signs met in this work (all in R4282; the list for that letter belongs in `../decode4282/`):

- box sign, line 30 - read: a different sign from the box of lines 1 and 4 (diagonal falling, not rising);
  checked: image (4x crops of all three), transcription (`decode4282` has 37 and 39); first merged here, corrected.
- third sign of *prsrsus* (line 13) and of *prsmitat* (line 16) - read: figure 5; checked: image (shuffled tiles
  of all 54 signs of the two classes), decode (o is wanted), transcription (`decode4282` has S); the decode is
  against the ink, the ink stands.
- second sign of *Anglo* (line 12) - read: mu = n; checked: image (4x), decode; `decode4282` has a null here.
- last group of line 18 - read: `fu5m` = *se*; checked: image (3x), decode; absent from `decode4282`.
- mark over the alpha of *milibus* (line 6) - not read; checked: image (4x); `decode4282` has an extra null in the
  word, not found here.

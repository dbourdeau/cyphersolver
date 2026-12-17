# menzel1633: Menzel to Maximilian I of Bavaria, Hamburg, 23/13 September 1633 (BayHStA, Kurbayern Äußeres Archiv 2451, ff. 83-84)

Status: read in part (Brice Dudout with Claude agents, 4 Dec 2026; 383 of 413 cipher words sure, 0.927 (382 until 16 Dec 2026); key not validated: the pre-registered measurement failed, 0.733 < 0.85). Next step: a view of the gutter of f. 83v has been requested from the BayHStA; this folder will be updated when it arrives.

Contributed by Brice Dudout (L'Europe chiffrée), with Claude agents. **The transcription, the key, the decoding, the counts and the translation were made by Claude Opus 5.5 agents (claude-opus-5-5) and have not been checked by a person.** Catalogue 2191.

## Source and credit

Bayerisches Hauptstaatsarchiv, Kurbayern Äußeres Archiv 2451 (order 5878/2026). The volume is the one Bierther cites as "Tom. 221"; the letter is on ff. 83r-84r, its enclosure (peace points, in clear) on ff. 85-86.

**No image is in this repository**, and no crop or other derivative: the scans were ordered from the archive for private use. Only the transcription, the key and the reading are given here.

## The document

A report from Hamburg to Maximilian I, Elector of Bavaria, dated 23/13 September 1633 and endorsed "Praes. 22 8bris 1633". The writer is the Bavarian correspondent at Hamburg whom Bierther calls Menzel; the same man appears as "Menselius", the Hamburg correspondent, in geleen1633 (BSB Clm 10406 no. 206), which uses a different cipher. He is not otherwise identified here.

The letter mixes clear and cipher in every line: the cipher words are runs of digits separated by commas, set among clear words. Single capitals written in clear (B., D., E., Z. and K.) stand for persons or powers; from the context B. is the Bavarian side and D. Electoral Saxony; E. and Z. are not identified.

## Prior work

- Bierther, Briefe und Akten zur Geschichte des Dreißigjährigen Krieges N.F. II/8 (1982), p. 405, in a note: the letter is "größtenteils in Chiffre, deren Auflösung jedoch fehlt", with a pointer to a résumé by Richel (Geheimer Rat 195; Kschw 5988/3 fol. 15). **Richel's résumé has not been seen by us**; it would be the natural check of this reading. The volume was consulted in extracts only.
- No decipherment in the volume next to the letter; nothing for this letter in catalogue.json (lead 2191 open, no target), research/leads.json, targets, DECODE, or our own files (4 Dec 2026).

## The system and the key (key.tsv)

Simple substitution of letters by numbers of one or two digits, written run together inside each word, without separator: 1-9 one digit, 10-29 two digits. One homophone: a = 1 or 2. No nomenclator: names are spelled out (Ochsenstern, Arnheim, Rasch, Salvius, Ambstreitter). The number 22 is rare and has no settled value.

Example: `2051215718151771418` = 20 5 12 15 7 18 15 17 7 14 18 = o c h s e n s t e r n (Ochsenstern, Oxenstierna); `5142018` = 5 14 20 18 = cron.

Because units of one and two digits are written together, a run such as "21" can be read as 21 (u) or 2 + 1 (a a). The segmentation is chosen by a beam search scored with a 5-gram model of 17th-century German (rule frozen before any decoding).

How the key was found: annealing on the groups of ff. 83r-83v only, then corrections from the clear context; f. 84r was set aside before any key was tried (validation/PARTITION.md).

## Pre-registered validation: FAILED

Rules, transcription and partition were hashed and timestamped by freetsa.org before each step (validation/):

| step | file | freetsa time (GMT, 4 Dec 2026) |
|---|---|---|
| transcription, segmentation and arbitration rule, frozen before the two transcription passes | REGLE-SEGMENTATION.md | 12:30:01 |
| arbitrated transcription | TRANSCRIPTION.txt | 12:42:17 |
| key, decoder, measure, partition (manifest PREREG.sha256) | PREREG.md | 12:47:04 |

The measure (PREREG.md): share M of the 30 cipher groups of f. 84r whose decoding is a word of a lexicon frozen in advance (the words of the training corpus plus a list of names). Pass only if M ≥ 0.85 and M ≥ the best of 200 permuted keys + 0.30.

**Result (validation/H_MESURE.txt): M = 0.733, against 0.100 at best (mean 0.011) for the 200 controls. Below the 0.85 threshold, so the key is not validated.** The gap over the controls is large, but the rule is the rule.

Why it failed: the groups counted as misses decode to correct German words that are not in the frozen lexicon, which lacks the spellings of the time and many names (among them Dresden, Landgraff, Hollander, Paderborn, Succurs). We did not change the lexicon and did not measure again: f. 84r has now been decoded and cannot serve a second time. A validation needs a new sample never decoded, for instance another letter of Menzel in the same cipher, or Richel's résumé as a check of content, with a new pre-registration.

## Transcription

Two passes from the scans: pass A by the main agent, pass B by a second Claude Opus 5.5 agent working blind (validation/transcriptions/). 382 groups agree exactly; 5 real disagreements were settled at ×2 magnification and are listed in validation/ARBITRAGE.tsv; the rest are gutter losses and notation. transcription.txt is the frozen, arbitrated text (identical to validation/TRANSCRIPTION.txt). Notation (in the French header of the file): {x} probable, [x] restored, ‹?› illegible, ‹??› unknown number of digits (gutter), ~~?~~ struck out, ^x^ interlinear addition, "=" group continued on the next line.

## Reading and counts

Files: decryption.tsv (every cipher group, its decoding and status), reading.md (the letter as sentences, cipher in capitals, clear in « »), translation.md (English, by the agent).

| part | cipher words | sure | probable | restored | unresolved | sure share |
|---|---|---|---|---|---|---|
| f. 83r | 163 | 158 | 4 | 1 | 0 | 0.969 |
| f. 83v | 220 | 196 | 2 | 21 | 1 | 0.891 |
| f. 84r | 30 | 29 | 1 | 0 | 0 | 0.967 |
| whole letter | 413 | 383 | 7 | 22 | 1 | 0.927 |

By letters: 2,494 of 2,666 decoded letters are in sure words (0.935). (Table updated 16 Dec 2026: group "14" = a·d, see below.) Both figures are under 95 %, so the letter is counted as **read in part**, not read. f. 83r alone reaches 0.969, but that split was made after the counts and is given for information only; the figure of record is the whole letter.

The 22 restored words are the line ends of f. 83v, lost or cut in the gutter of the binding. The 1 unresolved: "167" on f. 83v (until 16 Dec 2026 also the short group "14" on f. 83r, now read a·d = "ad"; the note "the key does not give) and "167" on f. 83v.

## 16 Dec 2026: group "14" = a·d (issue #2508, Brice Dudout)

Group "14" (f. 83r L21) stands between commas after the clear words "welches sie" and before `147671471842119` =
referendum (sure). Read as one number, 14 = r gives "r referendum", not a word. Read as 1·4 it gives a·d with the
frozen key (1 = a, 4 = d; numbers are run together inside each word, so splitting a group is the normal reading):
"welches sie ad referendum angenomben". 1 = a is attested in sure words (`uorha`, f. 83r l. 26; `freindtschaft`,
f. 83v l. 34). One occurrence. The earlier note "the key gives no ad" was wrong: 1·4 gives a·d. The word moves from
unresolved to sure; no sure word is downgraded.

Counts, sure words only: whole letter before 382 of 413 = 0.925, after 383 of 413 = 0.927 (7 probable, 22
restored, 1 unresolved); f. 83r 157 -> 158 of 163 (0.969). By letters 2,494 of 2,666 (0.935). Still read in part: the
bar needs 393, and even the 7 probable words would give 390 (0.944). Not a measurement: the pre-registered test on
f. 84r (0.733 < 0.85) stands and the key stays not validated.

Also from the same note, not changed in the counts: all 382 earlier sure words re-encode exactly with key.tsv; in
`decryption.tsv` the decoded cell of `6147818417155121617` (f. 83v L34) read "freindtschafft" with a doubled f, but
the key gives "freindtschaft": the cell is corrected. Six probable words with a 2 where the key wants 7 (e) stay
probable; `{ch}ere` (f. 83r l. 32) may read `5127147` on the scan (one reader, touched by the underline): a second
reader is wanted before it moves. The 22 gutter words stay restored (BayHStA declined a new view on 7 Dec 2026).

## Content

The widow of the Winter King, Elizabeth Stuart, has written to the King of Denmark asking for money so that her son can hold the Palatinate against Bavaria and obtain from Oxenstierna the Bavarian lands; Denmark, pressed by the King of England through his envoy at Hamburg ("Ambstreitter", perhaps Sir Robert Anstruther, not checked), promises 20,000 Reichsthaler a month; the envoy asks Hamburg, Lübeck and Bremen for an advance, and money is being collected in England. Oxenstierna and the four Upper circles reject the enclosed peace points and will carry out the resolutions of Heilbronn; Saxony is threatened if it makes a separate peace. Arnim is sent to Oxenstierna at Frankfurt am Main. The convention of Lübeck is closed by Oxenstierna's deputies Rasche and Salvius: the sea towns sign the Heilbronn conclusion and bind themselves to Sweden. Patents for six regiments of horse and ten of foot. On f. 84r: the Landgrave of Hesse receives all Westphalia as a Swedish fief, has taken the oath of allegiance in the bishopric of Paderborn, and the Weser and the Rhine are said to be in danger.

These events have not been checked against the literature beyond what is said above.

## Transcription doubts

Two passes from the scans (A by the main agent, B blind); 5 real disagreements were settled at x2 magnification (validation/ARBITRAGE.tsv). Doubtful digits are marked {x} in transcription.txt.
- last digit of 27212/27217 (f. 83v L04, word "zu{e}") - read: probable e (2 or 7, the first kept); checked: image (x2, arbitration of A and B), decode (the word reads "zue"); stays probable.
- one digit in each of 6 more words (bayerisch{e}, {e}rtheilen, di{e}se, {ch}ere, wolt{e}, w{e}serstrom) - read: as decoded, probable; checked: image (both passes read the digits from the scans, the mark is kept where a pass was unsure), decode (each word reads as German with the digit), transcription (pass B blind); not enlarged again after decoding.
- line ends of f. 83v (22 restored words) - read: restored from the clear context; checked: image (digits lost or cut in the gutter, where pass B read further than A its digits are kept as probable), decode; stay restored, a flat view of the margin is needed.
- group "14" (f. 83r L21) - read: ad (1·4 = a·d; 16 Dec 2026, issue #2508; until then unresolved under the wrong note that the key gives no "ad"); checked: image, decode, transcription (A and B agree on the digits).
- group "167" (f. 83v L35) - read: unresolved; checked: image, decode (no value fits), transcription.
- number 22 (a rare unit inside run-together groups) - read: no value; checked: image, decode (no letter fits), transcription; rare unit.

## Remaining gaps

- f. 83v, 22 words at the line ends, restored from context, lost or cut in the gutter - blocker: needs-physical-access; a flat view of the inner margin has been requested from the BayHStA
- number 22 without a value and group "167" on f. 83v unresolved - blocker: too-short; each occurs once or twice, too little to fix a value

## Escalation

- [x] siblings: geleen1633 (same correspondent, "Menselius") opened; it uses a different cipher. The enclosure ff. 85-86 is in clear.
- [x] clear-pages: ff. 85-86 (peace points) are clear text, not a decipherment; no clear copy of the letter found.
- [x] known-keys: no key of this series known; the geleen1633 key does not apply.
- [x] print: Bierther N.F. II/8 p. 405 (extracts only, "Aufloesung fehlt"); Richel's resume not seen (Geheimer Rat 195; Kschw 5988/3 fol. 15), recorded as the natural check.
- [x] key-rebuild: key built by annealing on ff. 83r-83v and corrected from the clear context; the remaining unknowns are 22 and two groups.
- [x] retry: unresolved groups and probables retried with the final key; the 22 gutter words need the image.
- Open after this: the key is not validated (the pre-registered measure failed); a new sample, another letter in this cipher or Richel's resume as a content check, needs a new pre-registration. Also, the identification of Menzel and of "Ambstreitter".

## Files

- transcription.txt, decryption.tsv, reading.md, translation.md, key.tsv (CC BY 4.0).
- validation/: the frozen rule, transcription passes, arbitration, partition, pre-registration, key, the freetsa requests and replies (.tsq/.tsr) and the result. The rule files are in French, as written. The three tools listed in PREREG.sha256 (tools/vit.py, groups.py, measure.py) are not included: they load a corpus and a language module that are not in this repository. Their hashes are in the manifest; they are available on request.

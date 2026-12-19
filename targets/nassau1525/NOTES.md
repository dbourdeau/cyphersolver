# nassau1525: Heinrich III of Nassau-Breda, Toledo, to his brother Wilhelm of Nassau, 28 October 1525 (catalogue 561)

Status: read (620 of 648 words exactly as the key gives them, 95.7 %; the 22 marked and 6 unread words are counted as holes). Six cipher blocks and a gutter insert (95 lines, 3,028 signs); key rebuilt from the cipher against the contemporary clear copy in the same file. Key replay: 648 words of the reading, 620 as the key gives them, 22 with marked letters, 6 unread; 7 unread signs.

## What it is

Hessisches Hauptstaatsarchiv Wiesbaden, Abt. 170 III (Nassau-Oranien: Korrespondenzen) Nr. 30, the 1525 file. The finding aid lists a report by Count Heinrich of Nassau on the Peasants' War and on Philip of Hesse's dispute with Philip of Solms, "z. T. chiffriert"; the ciphered piece found in the file is this letter, which mentions the peasant rising but is about the Katzenelnbogen dispute. It is a letter from Heinrich III of Nassau-Breda (1483–1538), chamberlain of Charles V, written at the imperial court in Toledo, to his younger brother Wilhelm of Nassau-Dillenburg, who governed the German lands of the family. The cipher stands on ff. 126v, 127r, 127v, 130r and 130v, between clear passages. A clear copy of the six cipher blocks, in another hand, follows on ff. 128r–129r (clear_copy.txt): the decipherment made for Wilhelm's chancery.

What it says: Philip of Hesse has signalled that he wants to settle the Katzenelnbogen dispute, but Heinrich thinks he does it out of fear of the peasant rising, a reason that may pass when times change. Heinrich sends a second answer for Wilhelm to forward, and two letters of authority (for Wilhelm and for Count Wilhelm of Neuenahr) dated later, as if they had come after the letter. Fifteen thousand gulden a year, at worst twelve thousand, is too little: twelve thousand would have done at the Diet of Worms, but the family now has the court judgment in its favour. Wilhelm should ask for twenty thousand, at the most sixteen or fourteen thousand, in lands and people next to the Nassau county, without counting lordship rights, hunting and fishing; ask for money to repair the castles and towns handed back, and for cash compensation for lost revenue, costs and damage; and raise the cash sum by as much as the yearly sum falls. Yet Heinrich does not expect the Emperor in Germany soon, does not trust him for special favour, and finds the "practices" at court strange. He leaves the decision to Wilhelm.

Context: the Katzenelnbogen inheritance had been disputed between Hesse and Nassau since 1500. The judgment of the Emperor's commissioners at Tübingen (9 May 1523) went for Nassau, but Hesse did not carry it out; the "judgment that we have now" of block 4 is this one, and the "day at Worms" is the Diet of 1521, before it. The dispute was settled only by the Frankfurt treaty of 1557. October 1525 is a few months after the Peasants' War was put down.

## The system and the key

A simple substitution of invented signs for letters, in Early New High German, with no word division: one sign per letter, plus signs for ch, st and sch, and three null signs used to fill line ends. b and u/v are written with their own signs; the g sign also serves for j (jerlichs). key.tsv lists 23 signs with values and the three nulls.

The key was rebuilt from the cipher against the clear copy. A first table and transcription came from the Gemini agent of the AI Relay (18 Dec 2026). Claude transcribed every line again from the images (the Gemini transcription had misread signs in most lines; its decode of block 5 l.23 was gibberish), checked the values against the clear copy, and added one sign: a γ-like sign for c, different from the b sign, in schick (b1 l.14, b3 l.4), flecken (b5 l.1) and practicken (b5 l.23, twice).

control.py: with the key, 2,553 of 3,152 letters fall in German words of 4+ letters (modern lexicon, so a floor); 2,000 keys with the same values shuffled among the signs: mean 656, maximum 2,054, none as high.

## The clear copy

The clear copy (ff. 128r–129r) follows the cipher block by block and agrees with the reading almost word for word. It differs in a few places, all marked in reading.md or noted here:

- b4 l.13: the cipher has "damit" ("dieser zeit damit wol ungleich"); the copyist left the word out.
- b5 l.18: the cipher reads "oder darin were", as the copy does; an earlier transcription had "schon" here.
- b5g: the five-line insert in the gutter of f.130r ("wiewol ich den widersin im andern brieves an ewer liebe doch …") is not in the clear copy.
- Spelling: the cipher writes "meinerlich", "embe-rung", "practicken", "getrest" where the copy has "meinlich", "emboerung", "practiken", "getrost".

The reading was made from the key's output and checked against the copy; the copy was not used to fill holes.

## Human image check

William L. L. Williams V answered 18 questions in three rounds on enlarged crops with red arrows (19 Dec 2026). In rounds 1 and 2 the captions named the words concerned (not blind). In round 3 (8 questions) the captions named no words: each asked whether a sign was like a dotted or a plain example, or which of two shapes it was, with examples from the same lines. His answers changed the transcription or key in four places: the c sign is not the b sign (key change); the p of practicken is written with the m sign; the trident in baurschafft is the fork sign, not the box; b4 l.13 is "damit" (compared with a known n and a known m), and b5 l.18 has four signs between the trident d and the w ("darin", not "schon"). Round 3: five circles transcribed as dotted o are plain e (b2 l.2 "sein"; b3 l.4 "etwas", "lengern"; b4 l.8 and b5 l.26 "etwas"), and b5 l.23 has an angle f, a plain e and a 3-shape where the first transcription had ø, a dotted o and nothing ("hofe so seltzam").

## Transcription doubts

- ? (b1 l.3, "her?en") - read: unread; checked: image, decode, transcription; an ink blot covers the place; W. Williams could not tell whether a sign is under it; clear copy "hern".
- O (b1 l.7, "verzogen") - read: O (dotted circle); checked: image, decode, transcription; W. Williams: dotted.
- ST (b1 l.10, "baur[sch]afft") - read: ST; checked: image, decode, transcription; W. Williams: fork/trident, not the box sign; the copy has "baurschaft"; reading marks [sch].
- C (b1 l.14, b3 l.4, b5 l.1, b5 l.23 twice) - read: C (c); checked: image, decode, transcription; W. Williams: the sign in schick and practicken differs from the b of aber (b4 l.11); the other three were assigned by the word.
- ? (b1 l.15, first sign) - read: unread; checked: image, decode, transcription; an A-like shape; the copy has "[?]eben".
- ? (b3 l.1, after "Die") - read: unread; checked: image, decode, transcription; the copy has "begerten"; reading "[..]egerten".
- ? ? (b3 l.8, two signs) - read: unread; checked: image, decode, transcription; not resolved at about 1,000 px.
- O (b2 l.1, "von") - read: O; checked: image, decode, transcription; W. Williams: dotted.
- M (b4 l.13, "damit") - read: M; checked: image, decode, transcription; W. Williams compared it with a known n (same line) and a known m (b5 l.18): like the m.
- E (b2 l.2 "sein"; b3 l.4 "etwas", "lengern"; b4 l.8 and b5 l.26 "etwas") - read: E (plain circle); checked: image, decode, transcription; first transcribed O (dotted); W. Williams, against dotted and plain examples from the same lines, captions naming no words: plain, all five.
- U (b4 l.8, "dunkt") and P/p (b4 l.7, "darauff") - read: K, U; checked: image, decode, transcription; shapes small; decode fits.
- R (b4 l.17, "bestendiger") - read: R; checked: image, decode, transcription; a blot on the sign.
- T (b5 l.5, "nutzungen", "gelitten") - read: T; checked: image, decode, transcription; the 3-shape is faint.
- D I G (b5 l.8, "vil di[e]") - read: D I G; checked: image, decode, transcription; reading supplies e for g.
- U (b5 l.9, "[i]erlichs") - read: U; checked: image, decode, transcription; reading marks [i].
- I R E S T (b5 l.13, after "lieb") - read: I R E S T; checked: image, decode, transcription; not understood; the copy has "sey"; left unread.
- D (b5 l.18, "darin") - read: D (trident); checked: image, decode, transcription; W. Williams counted four signs between it and the w: d-a-r-i-n; first read as SCH ("schon").
- ? (b5 l.19, b5 l.22) - read: unread; checked: image, decode, transcription; b5 l.22 is where the gutter insert belongs.
- M (b5 l.23, "[p]racticken") - read: M; checked: image, decode, transcription; W. Williams: like the m sign; reading marks [p].
- F E T (b5 l.23, "hofe so seltzam") - read: F, E, T; checked: image, decode, transcription; first transcribed ø, dotted o and no sign; W. Williams, no words named: an angle (not a crossed circle like the l beside it), a plain circle, and a 3-shape between l and z.
- F U H O S S E N (b5 l.26, first word) - read: as transcribed; checked: image, decode, transcription; not understood; the copy has "fur zugeben was"; left unread.
- Z U (b5 l.25, "zugesehen") - read: Z U; checked: image, decode, transcription; decode fits.
- L (b5 l.27, "sollt") - read: L; checked: image, decode, transcription; decode fits.
- I E T S A C H U (b6 l.4) - read: as transcribed; checked: image, decode, transcription; reading "iet[z] a[u]ch u[nd]" supplies four letters; the copy has "[?] auch der uff".
- W U T (b6 l.5) - read: as transcribed; checked: image, decode, transcription; not understood; the copy has "mocht"; left unread.
- N O CH I (b6 l.7) - read: as transcribed; checked: image, decode, transcription; the copy has "nach gutem willen"; the I is left unread.
- D, ST, SCH (trident, fork, box; all blocks) - read: by shape and word; checked: image, decode, transcription; at about 1,000 px the trident (d) and the fork (st) are often alike; each was read by shape first and checked against the word.

## Remaining gaps

- Seven unread signs (b1 l.3 blot, b1 l.15, b3 l.1, b3 l.8 two, b5 l.19, b5 l.22) - blocker: illegible; the archive serves microfilm images of about 1,000 px a page and no larger; the original or a colour scan would settle them.
- Stretches not understood: b3 l.3 ("ehie"), b3 l.8 ("der wenddig"), b5 l.13 ("irest"), b5 l.26 ("fuhossen"), b6 l.4–5, b6 l.7 - blocker: workable; the letters decode, the sense does not; a second reading of the clear copy (where clear_copy.txt has [?]) and of the signs on a better image.
- The clear passages of the letter (opening, date and signature on f.130v, the postscript of 13 November) are not transcribed here - blocker: workable; clear German, not cipher; to be added from the same images.
- clear_copy.txt is a first-pass reading by one reader with holes - blocker: workable; a palaeographer's check.

## Escalation

- [x] siblings: the contemporary clear copy in the same file (ff. 128r–129r) gives the decipherment of all six blocks; the sibling 1523 file (research/archive_sweep_2026-10/merged.json) was not opened.
- [x] clear-pages: the clear passages around the blocks and the clear copy agree with the reading.
- [x] known-keys: no Nassau key of 1525 is held (catalogue vetting); the key here is rebuilt from the clear copy.
- [x] print: no edition or reading found (PRIOR_ART.md).
- [x] key-rebuild: one sign added (c); values checked line by line against the clear copy.
- [x] retry: two rounds of image checks on the doubtful signs; the rest needs a better image.

## Checks

- `python3 targets/nassau1525/decode.py` (writes decryption.txt); `python3 docs/_replay.py nassau1525 --check`
- `python3 targets/nassau1525/control.py` (about 15 s)

## Images

HHStAW 170 III Nr. 30 is online as microfilm images at https://digitalisate-he.arcinsys.de/hhstaw/170_iii/30/ (files hhstaw_170_iii_nr_30-126.jpg to -133.jpg for ff. 126v–131). The images are linked, not committed. They were used for study; no conditions beyond the portal's were seen.

## Who

William L. L. Williams V (williamsv) directed the work and checked the images. The Gemini agent (Google) found the cipher in the file and made a first key and transcription. Anthropic Claude Opus 5.5 transcribed the six blocks and the insert again by shape, read the clear copy, rebuilt and checked the key, read and translated, ran the control and wrote this folder.

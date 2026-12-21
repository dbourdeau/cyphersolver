# nassau1525 — two letters of Heinrich III of Nassau-Breda to his brother Wilhelm, in one key

Status: read. Two letters, one key (`key.tsv`): the letter of 28 October 1525 (HHStAW Abt. 170 III Nr. 30, catalogue 561) and the letter of 20 March 1523 (Nr. 29, lead 2026). The 1523 letter uses the 1525 key plus four signs (SP, K2, G2, NT) and one null (FLOUR). It was first submitted as `nassau1523` (PR #2817) and is combined here following the review of 20 Dec 2026 ("one key, one entry").

Key replay over both letters: 905 words of the reading, 867 exactly as the key gives them (95.8%), 31 with marked letters, 6 unread, 0 unmarked. By letter: 1525, 620 of 648 (95.7%; 21 marked, 6 unread); 1523, 247 of 257 (96.1%; 10 marked).

Method: read from existing decipherment. Both files hold a complete contemporary decipherment: for 1525, the clear copy of all six cipher blocks (ff. 128r–129r); for 1523, the glossed working sheet (images 024–025) and the clear copy (fols. 22–26, 29). The project's own lead vetting recorded the 1523 gloss and clear copy on 3 Nov 2026 (research/leads.json, lead 2026). We first saw and used the 1525 clear copy on 19 Dec 2026 and the 1523 gloss sheet and clear copy on 19–20 Dec 2026, when each letter was read. The key was rebuilt against the clear copy, and the cipher was transcribed and checked against it sign by sign.

## Letter 1 — Toledo, 28 October 1525 (Nr. 30, catalogue 561)

### What it is

Hessisches Hauptstaatsarchiv Wiesbaden, Abt. 170 III (Nassau-Oranien: Korrespondenzen) Nr. 30, the 1525 file. The finding aid lists a report by Count Heinrich of Nassau on the Peasants' War and on Philip of Hesse's dispute with Philip of Solms, "z. T. chiffriert"; the ciphered piece found in the file is this letter, which mentions the peasant rising but is about the Katzenelnbogen dispute. It is a letter from Heinrich III of Nassau-Breda (1483–1538), chamberlain of Charles V, written at the imperial court in Toledo, to his younger brother Wilhelm of Nassau-Dillenburg, who governed the German lands of the family. The cipher stands on ff. 126v, 127r, 127v, 130r and 130v, between clear passages. A clear copy of the six cipher blocks, in another hand, follows on ff. 128r–129r (clear_copy.txt): the decipherment made for Wilhelm's chancery.

What it says: Philip of Hesse has signalled that he wants to settle the Katzenelnbogen dispute, but Heinrich thinks he does it out of fear of the peasant rising, a reason that may pass when times change. Heinrich sends a second answer for Wilhelm to forward, and two letters of authority (for Wilhelm and for Count Wilhelm of Neuenahr) dated later, as if they had come after the letter. Fifteen thousand gulden a year, at worst twelve thousand, is too little: twelve thousand would have done at the Diet of Worms, but the family now has the court judgment in its favour. Wilhelm should ask for twenty thousand, at the most sixteen or fourteen thousand, in lands and people next to the Nassau county, without counting lordship rights, hunting and fishing; ask for money to repair the castles and towns handed back, and for cash compensation for lost revenue, costs and damage; and raise the cash sum by as much as the yearly sum falls. Yet Heinrich does not expect the Emperor in Germany soon, does not trust him for special favour, and finds the "practices" at court strange. He leaves the decision to Wilhelm.

Context: the Katzenelnbogen inheritance had been disputed between Hesse and Nassau since 1500. The judgment of the Emperor's commissioners at Tübingen (9 May 1523) went for Nassau, but Hesse did not carry it out; the "judgment that we have now" of block 4 is this one, and the "day at Worms" is the Diet of 1521, before it. The dispute was settled only by the Frankfurt treaty of 1557. October 1525 is a few months after the Peasants' War was put down.

### The system and the key

A simple substitution of invented signs for letters, in Early New High German, with no word division: one sign per letter, plus signs for ch, st and sch, and three null signs used to fill line ends. b and u/v are written with their own signs; the g sign also serves for j (jerlichs). key.tsv lists 23 signs with values and the three nulls.

The key was rebuilt from the cipher against the clear copy. A first table and transcription came from the Gemini agent of the AI Relay (18 Dec 2026). Claude transcribed every line again from the images (the Gemini transcription had misread signs in most lines; its decode of block 5 l.23 was gibberish), checked the values against the clear copy, and added one sign: a γ-like sign for c, different from the b sign, in schick (b1 l.14, b3 l.4), flecken (b5 l.1) and practicken (b5 l.23, twice).

control.py: with the key, 2,553 of 3,152 letters fall in German words of 4+ letters (modern lexicon, so a floor); 2,000 keys with the same values shuffled among the signs: mean 656, maximum 2,054, none as high.

### The clear copy

The clear copy (ff. 128r–129r) follows the cipher block by block and agrees with the reading almost word for word. It differs in a few places, all marked in reading.md or noted here:

- b4 l.13: the cipher has "damit" ("dieser zeit damit wol ungleich"); the copyist left the word out.
- b5 l.18: the cipher reads "oder darin were", as the copy does; an earlier transcription had "schon" here.
- b5g: the five-line insert in the gutter of f.130r ("wiewol ich den widersin im andern brieves an ewer liebe doch …") is not in the clear copy.
- Spelling: the cipher writes "meinerlich", "embe-rung", "practicken", "getrest" where the copy has "meinlich", "emboerung", "practiken", "getrost".

The reading was made from the key's output and checked against the copy; the copy was not used to fill holes.

### Human image check

William L. L. Williams V answered 18 questions in three rounds on enlarged crops with red arrows (19 Dec 2026). In rounds 1 and 2 the captions named the words concerned (not blind). In round 3 (8 questions) the captions named no words: each asked whether a sign was like a dotted or a plain example, or which of two shapes it was, with examples from the same lines. His answers changed the transcription or key in four places: the c sign is not the b sign (key change); the p of practicken is written with the m sign; the trident in baurschafft is the fork sign, not the box; b4 l.13 is "damit" (compared with a known n and a known m), and b5 l.18 has four signs between the trident d and the w ("darin", not "schon"). Round 3: five circles transcribed as dotted o are plain e (b2 l.2 "sein"; b3 l.4 "etwas", "lengern"; b4 l.8 and b5 l.26 "etwas"), and b5 l.23 has an angle f, a plain e and a 3-shape where the first transcription had ø, a dotted o and nothing ("hofe so seltzam").

## Letter 2 — Valladolid, 20 March 1523 (Nr. 29, lead 2026)

### What it is

Hessisches Hauptstaatsarchiv Wiesbaden, Abt. 170 III Nr. 29 (the 1523 file of the Nassau correspondence; research/leads.json lead 2026, "partly ciphered letters", sibling of catalogue 561). The letter is from Count Heinrich III of Nassau-Breda (1483–1538), chamberlain of Charles V, at the court in Valladolid, to his brother Wilhelm of Nassau-Dillenburg, dated 20 March 1523. It is written in ordinary hand with twelve passages in a sign cipher (fols. 19r, 19v and 30r; images 022, 023 and 031) and a postscript wholly in cipher on fol. 28 (image 030), headed "Lieber bruder diss woll v. e. selbs aus der ziffer setzen" ("dear brother, please put this out of the cipher yourself"). Images 024–025 hold a contemporary working decipherment: the cipher passages written out again with the plaintext over each word. A later neat clear copy of the whole letter and postscript follows on fols. 22–26 (images 025–029), and the postscript's clear text is on fol. 29 (image 030 right). clear_copy_1523.md transcribes the clear copy, the clear text of the postscript and the ordinary-hand parts of the letter.

What the cipher says: the Marquis of Zenete, a rich lord in Spain, has died; at his funeral the Emperor took his eldest daughter, the heiress, into his keeping. Charles V does not want her to marry one of the mightiest Spanish lords, who with his kinsmen might grow too mighty for the crown, but a foreigner, and has named two: the Prince of Orange and Heinrich himself. The Emperor would rather, for Heinrich's loyal service and his favour, that Heinrich had her than his brother-in-law. Heinrich's friends at court all advise him to accept; he cannot honourably refuse, and will lay out what he has in the Netherlands. The cipher postscript adds what the letter's clear text does not: the daughter's grandfather did not, as the letter says, become bishop and cardinal after his wife's death; the daughter's father was a bastard. Heinrich tells this to his brother alone. The cipher on fol. 30r names the grandfather: of the house of Mendoza, of the Duke of Infantado's line, bishop of Toledo and cardinal, who "ruled all Spain".

Context (general, not from this file): the heiress was Mencía de Mendoza (1508–1554), daughter of Rodrigo de Vivar y Mendoza, 1st Marquis of Zenete (d. 1523), himself the illegitimate son of Cardinal Pedro González de Mendoza, archbishop of Toledo. Heinrich married her on 26 June 1524, in a match encouraged by Charles V. The Prince of Orange is Philibert of Chalon, brother of Heinrich's second wife Claudia.

### Human image check

William L. L. Williams V answered 7 questions on the doubtful signs (19 Dec 2026), blind: each showed the whole line with a red arrow, a close-up, and two candidate signs from the same pages (A/B order shuffled), naming no words. He changed one sign (s023.L08: a plain circle e, "einem") and confirmed or left open the others (Transcription doubts).

### The system and the key

The same simple substitution as Heinrich's letter of 1525 (catalogue 561, letter 1 of this target): invented signs, one per letter, with signs for ch, st and sch and null signs at the end of passages; no word division; Early New High German. key.tsv is the 1525 key, with the same sign names, plus four entries: SP (a circle threaded on a bar, for sp, three times in "hispanien"), K2 (an e-loop with a long tail, for k in "dunkt"), G2 (a heavy 7 with a cross-stroke, a form of g in "gantz") and two nulls, NT (a flat 3 among the filler signs closing a passage) and FLOUR (a large dotted c closing the postscript). One sign (PSI, a three-pronged fork on a stem, f.30r "car-dinal") has no value in the key; the reading marks [c]. The abbreviation "Mt" (Majestät) is written with the two signs M and T under a pen flourish; the later copyist first read it as "mutter" and corrected it to "mayestät" (clear_copy_1523.md).

control.py: with the key, 896 of 1,210 letters fall in German words of 4+ letters (modern lexicon, so a floor); 2,000 keys with the single-letter values shuffled among the letter signs: mean 117, maximum 346, none as high.

### The clear copy

The clear copy (fols. 22–26) is a later fair copy of the whole letter. It agrees with the reading of every cipher passage. Where they differ the reading follows the cipher:

- s022.L04: the cipher has "marggrauen uon Zennette begengnus" (the Marquis of Zenete's funeral); the copy has "marggrauinnen vattern begengnus".
- s023.L25: the cipher has "auflegen"; the copy has "ausslegen" followed by a dotted line for the filler signs.
- "Ire Mt": the copy has "mutter", struck and corrected to "mayestät" (five times).
- Spelling: the cipher writes "gnant", "uermehelt", "sunderllich", "wult", "wullen", "dunkt", "Tolete", "Mendotza", where the copy has "genant", "gemahell", "sunderlich", "wöll", "wollen", "dunckt", "Toledo", "mendotza".

### How it was transcribed

Two transcriptions by shape, both blind: two Claude sessions saw the four images and a list of neutral sign names (S01–S26, with shapes, no values), never the key, the clear copy or any decoded text. They agreed on about 97 % of the signs; the 38 differences (and the order of the cipher lines and margin groups on fol. 30r) went to a third, blind Claude session, which judged them on enlarged crops: 23 for the first reading, 4 for the second, the fol. 30r lines given in full. The merged transcription was then decoded with the 1525 key.

## Transcription doubts

### Letter 1 (1525)

- ? (b1 l.3, "her?en") - read: unread; checked: image, decode, transcription; an ink blot covers the place; W. Williams could not tell whether a sign is under it; clear copy "hern".
- O (b1 l.7, "verzogen") - read: O (dotted circle); checked: image, decode, transcription; W. Williams: dotted.
- ST (b1 l.10, "baur[sch]afft") - read: ST; checked: image, decode, transcription; W. Williams: fork/trident, not the box sign; the copy has "baurschaft"; reading marks [sch].
- C (b1 l.14, b3 l.4, b5 l.1, b5 l.23 twice) - read: C (c); checked: image, decode, transcription; W. Williams: the sign in schick and practicken differs from the b of aber (b4 l.11); the other three were assigned by the word.
- ? (b1 l.15, first sign) - read: unread; checked: image, decode, transcription; an A-like shape; the copy has "[?]eben".
- ? (b3 l.1, after "Die") - read: unread; checked: image, decode, transcription; the copy has "begerten"; reading "[..]egerten".
- ? ? (b3 l.8, two signs) - read: unread; checked: image, decode, transcription; not resolved at about 1,000 px a page.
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
- D, ST, SCH (trident, fork, box; all blocks) - read: by shape and word; checked: image, decode, transcription; at about 1,000 px a page the trident (d) and the fork (st) are often alike; each was read by shape first and checked against the word.

### Letter 2 (1523)

- S25 Ш (s022.L02, before "er") - read: NW (null); checked: image, decode, transcription; the tie-breaker saw a Ш (three uprights on a base), not the trident d; W. Williams could not tell; the reading marks [d]er ("genant der").
- I (s022.L02, s022.L04, "ien", "iennette") - read: I; checked: image, decode, transcription; the copy has "Zenette"; no z sign stands here; the reading marks [Z]; the writer may have written the Spanish name by ear.
- K2 (s022.L04, "begenkgus") - read: K2; checked: image, decode, transcription; W. Williams: the same e-loop as the k of "dunkt"; the copy and sense give "begengnus"; the reading marks begen[gn]us (a writer's slip).
- E (s023.L08, "einem") - read: E (both blind readers had the δ-shaped r sign); checked: image, decode, transcription; W. Williams (blind, with examples): a plain circle, with a thin second stroke that looks like a slip of the pen; E kept, "einem" reads.
- N, M (s023.L09, "den mrintz"; s031.L04 "hisnani") - read: N, M, N; checked: image, decode, transcription; W. Williams: the n of "den" is the looped X (n), and the sign of "printz" is the small x (m), not the sp sign; so the writer wrote "den" for "der" and an m-form where the copy has p; the key has no single p sign; the reading marks de[r] and [p].
- M (s023.L21, "anzumemen") - read: M; checked: image, decode, transcription; W. Williams: a plain X, neither the looped n nor the curly m of the examples; the reading marks anzu[n]emen.
- ST (s030.L05, "nistt") - read: ST; checked: image, decode, transcription; W. Williams: neither the st fork nor the ch sign of the examples; the copy has "nicht"; the reading marks ni[ch]t.
- PSI (s031.L03, "car-") - read: a three-pronged fork on a stem, no base; checked: image, decode, transcription; not in the key; the reading marks [c]ar.

## Remaining gaps

### Letter 1 (1525)

- Seven unread signs (b1 l.3 blot, b1 l.15, b3 l.1, b3 l.8 two, b5 l.19, b5 l.22) - blocker: illegible; the archive serves microfilm images of 2,500 px frames of two pages, about 1,000 px a page, and no larger; the original or a colour scan would settle them.
- Stretches not understood: b3 l.3 ("ehie"), b3 l.8 ("der wenddig"), b5 l.13 ("irest"), b5 l.26 ("fuhossen"), b6 l.4–5, b6 l.7 - blocker: workable; the letters decode, the sense does not; a second reading of the clear copy (where clear_copy.txt has [?]) and of the signs on a better image.
- The clear passages of the letter (opening, date and signature on f.130v, the postscript of 13 November) are not transcribed here - blocker: workable; clear German, not cipher; to be added from the same images.
- clear_copy.txt is a first-pass reading by one reader with holes - blocker: workable; a palaeographer's check.

### Letter 2 (1523)

- 10 marked words (single letters; most are a p written with an x-form, or a sign the key does not give) - blocker: workable; an image check of the eight signs listed above, and a look for a p sign in the glossed decipherment of images 024–025.
- The glossed decipherment of images 024–025 (31 lines of cipher with plaintext over it) is not transcribed here - blocker: workable; it repeats the cipher passages and would check the key sign by sign.
- clear_copy_1523.md is a first-pass reading by one reader, with [?] at doubtful words - blocker: workable; a palaeographer's check.

## Escalation

- [x] siblings: the two letters of this target; each file's contemporary clear copy (1525: ff. 128r–129r; 1523: fols. 22–26 and 29) and the 1523 glossed sheet (images 024–025).
- [x] clear-pages: the clear passages around the cipher and the clear copies agree with the reading.
- [x] known-keys: no Nassau key of 1523–1525 is held elsewhere; the key was rebuilt from the 1525 clear copy and extended from the 1523 copy and glosses.
- [x] print: no edition or reading of either letter found (PRIOR_ART.md).
- [x] key-rebuild: 1525, one sign added (c) and every value checked line by line against the clear copy; 1523, four signs and one null added, every value checked against the copy.
- [x] retry: two rounds of image checks on the 1525 doubtful signs; the 38 blind-reader differences in 1523 judged blind on enlarged crops; the rest needs a better image.

## Checks

- `python3 targets/nassau1525/decode.py` (writes decryption.txt); `python3 docs/_replay.py nassau1525 --check`
- `python3 targets/nassau1525/control.py` (about 16 s): with the key, 3,450 of 4,342 letters fall in German words of four letters or more; 2,000 shuffled keys reach at most 2,840 (mean 743); none reaches the key.

## Images

HHStAW 170 III Nr. 30 and Nr. 29 are online as microfilm images at https://digitalisate-he.arcinsys.de/hhstaw/170_iii/30/ (hhstaw_170_iii_nr_30-126.jpg to -133.jpg, ff. 126v–131) and https://digitalisate-he.arcinsys.de/hhstaw/170_iii/29/ (hhstaw_170_iii_nr_29-022.jpg to -031.jpg). The frames are 2,500 px wide and show two pages each, so about 1,000 px a page, the largest the portal serves. The images are linked, not committed. They were used for study; no conditions beyond the portal's were seen.

## Who

William L. L. Williams V (williamsv) directed the work and checked the images. The Gemini agent (Google) found the cipher in the 1525 file and made a first key and transcription; for 1523 it located the cipher, the glosses and the clear copy and made a first key table and decode. Anthropic Claude Opus 5.5 transcribed the 1525 blocks by shape, ran the two blind 1523 transcriptions and the blind tie-breaker, read both clear copies, rebuilt and checked the key, read and translated, ran the control, wrote the folders, and combined them here. The 1523 lead and its key test (3 Nov 2026) are from the repository's vetting (research/leads.json lead 2026).

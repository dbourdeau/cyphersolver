# nassau1523: Heinrich III of Nassau-Breda to his brother Wilhelm of Nassau, Valladolid, 20 March 1523 (lead 2026)

Status: read (247 of 257 words exactly as the key gives them, 96.1 %; the 10 marked words are counted as holes). Twelve cipher passages of the letter (fols. 19r–19v and 30r) and its ciphered postscript (fol. 28): 52 lines, 1,154 signs; read with the 1525 key of the same writer (catalogue 561), checked against the later clear copy in the same file, with four signs added. Method claimed: "read after matching with key from external sources" (the 1525 key, from another letter, fits this one). The file also holds a complete decipherment (the glossed sheet, images 024–025, and the clear copy), so "read from existing decipherment" may be the better class; the reviewer may reclassify. Key replay: 257 words, 247 exact, 10 marked, 0 unread, 0 unmarked; letters 1,120 of 1,133 units exact (98.9 %).

## What it is

Hessisches Hauptstaatsarchiv Wiesbaden, Abt. 170 III Nr. 29 (the 1523 file of the Nassau correspondence; research/leads.json lead 2026, "partly ciphered letters", sibling of catalogue 561). The letter is from Count Heinrich III of Nassau-Breda (1483–1538), chamberlain of Charles V, at the court in Valladolid, to his brother Wilhelm of Nassau-Dillenburg, dated 20 March 1523. It is written in ordinary hand with twelve passages in a sign cipher (fols. 19r, 19v and 30r; images 022, 023 and 031) and a postscript wholly in cipher on fol. 28 (image 030), headed "Lieber bruder diss woll v. e. selbs aus der ziffer setzen" ("dear brother, please put this out of the cipher yourself"). Images 024–025 hold a contemporary working decipherment: the cipher passages written out again with the plaintext over each word. A later neat clear copy of the whole letter and postscript follows on fols. 22–26 (images 025–029), and the postscript's clear text is on fol. 29 (image 030 right). clear_copy.md transcribes the clear copy, the clear text of the postscript and the ordinary-hand parts of the letter.

What the cipher says: the Marquis of Zenete, a rich lord in Spain, has died; at his funeral the Emperor took his eldest daughter, the heiress, into his keeping. Charles V does not want her to marry one of the mightiest Spanish lords, who with his kinsmen might grow too mighty for the crown, but a foreigner, and has named two: the Prince of Orange and Heinrich himself. The Emperor would rather, for Heinrich's loyal service and his favour, that Heinrich had her than his brother-in-law. Heinrich's friends at court all advise him to accept; he cannot honourably refuse, and will lay out what he has in the Netherlands. The cipher postscript adds what the letter's clear text does not: the daughter's grandfather did not, as the letter says, become bishop and cardinal after his wife's death; the daughter's father was a bastard. Heinrich tells this to his brother alone. The cipher on fol. 30r names the grandfather: of the house of Mendoza, of the Duke of Infantado's line, bishop of Toledo and cardinal, who "ruled all Spain".

Context (general, not from this file): the heiress was Mencía de Mendoza (1508–1554), daughter of Rodrigo de Vivar y Mendoza, 1st Marquis of Zenete (d. 1523), himself the illegitimate son of Cardinal Pedro González de Mendoza, archbishop of Toledo. Heinrich married her on 26 June 1524, in a match encouraged by Charles V. The Prince of Orange is Philibert of Chalon, brother of Heinrich's second wife Claudia.

## Human image check

William L. L. Williams V answered 7 questions on the doubtful signs (19 Dec 2026), blind: each showed the whole line with a red arrow, a close-up, and two candidate signs from the same pages (A/B order shuffled), naming no words. He changed one sign (s023.L08: a plain circle e, "einem") and confirmed or left open the others (Transcription doubts).

## The system and the key

The same simple substitution as Heinrich's letter of 1525 (catalogue 561, targets/nassau1525): invented signs, one per letter, with signs for ch, st and sch and null signs at the end of passages; no word division; Early New High German. key.tsv is the 1525 key, with the same sign names, plus four entries: SP (a circle threaded on a bar, for sp, three times in "hispanien"), K2 (an e-loop with a long tail, for k in "dunkt"), G2 (a heavy 7 with a cross-stroke, a form of g in "gantz") and two nulls, NT (a flat 3 among the filler signs closing a passage) and FLOUR (a large dotted c closing the postscript). One sign (PSI, a three-pronged fork on a stem, f.30r "car-dinal") has no value in the key; the reading marks [c]. The abbreviation "Mt" (Majestät) is written with the two signs M and T under a pen flourish; the later copyist first read it as "mutter" and corrected it to "mayestät" (clear_copy.md).

control.py: with the key, 896 of 1,210 letters fall in German words of 4+ letters (modern lexicon, so a floor); 2,000 keys with the single-letter values shuffled among the letter signs: mean 117, maximum 346, none as high.

## The clear copy

The clear copy (fols. 22–26) is a later fair copy of the whole letter. It agrees with the reading of every cipher passage. Where they differ the reading follows the cipher:

- s022.L04: the cipher has "marggrauen uon Zennette begengnus" (the Marquis of Zenete's funeral); the copy has "marggrauinnen vattern begengnus".
- s023.L25: the cipher has "auflegen"; the copy has "ausslegen" followed by a dotted line for the filler signs.
- "Ire Mt": the copy has "mutter", struck and corrected to "mayestät" (five times).
- Spelling: the cipher writes "gnant", "uermehelt", "sunderllich", "wult", "wullen", "dunkt", "Tolete", "Mendotza", where the copy has "genant", "gemahell", "sunderlich", "wöll", "wollen", "dunckt", "Toledo", "mendotza".

## How it was transcribed

Two transcriptions by shape, both blind: two Claude sessions saw the four images and a list of neutral sign names (S01–S26, with shapes, no values), never the key, the clear copy or any decoded text. They agreed on about 97 % of the signs; the 38 differences (and the order of the cipher lines and margin groups on fol. 30r) went to a third, blind Claude session, which judged them on enlarged crops: 23 for the first reading, 4 for the second, the fol. 30r lines given in full. The merged transcription was then decoded with the 1525 key.

## Transcription doubts

- S25 Ш (s022.L02, before "er") - read: NW (null); checked: image, decode, transcription; the tie-breaker saw a Ш (three uprights on a base), not the trident d; W. Williams could not tell; the reading marks [d]er ("genant der").
- I (s022.L02, s022.L04, "ien", "iennette") - read: I; checked: image, decode, transcription; the copy has "Zenette"; no z sign stands here; the reading marks [Z]; the writer may have written the Spanish name by ear.
- K2 (s022.L04, "begenkgus") - read: K2; checked: image, decode, transcription; W. Williams: the same e-loop as the k of "dunkt"; the copy and sense give "begengnus"; the reading marks begen[gn]us (a writer's slip).
- E (s023.L08, "einem") - read: E (both blind readers had the δ-shaped r sign); checked: image, decode, transcription; W. Williams (blind, with examples): a plain circle, with a thin second stroke that looks like a slip of the pen; E kept, "einem" reads.
- N, M (s023.L09, "den mrintz"; s031.L04 "hisnani") - read: N, M, N; checked: image, decode, transcription; W. Williams: the n of "den" is the looped X (n), and the sign of "printz" is the small x (m), not the sp sign; so the writer wrote "den" for "der" and an m-form where the copy has p; the key has no single p sign; the reading marks de[r] and [p].
- M (s023.L21, "anzumemen") - read: M; checked: image, decode, transcription; W. Williams: a plain X, neither the looped n nor the curly m of the examples; the reading marks anzu[n]emen.
- ST (s030.L05, "nistt") - read: ST; checked: image, decode, transcription; W. Williams: neither the st fork nor the ch sign of the examples; the copy has "nicht"; the reading marks ni[ch]t.
- PSI (s031.L03, "car-") - read: a three-pronged fork on a stem, no base; checked: image, decode, transcription; not in the key; the reading marks [c]ar.

## Remaining gaps

- 10 marked words (single letters; most are a p written with an x-form, or a sign the key does not give) - blocker: workable; an image check of the eight signs listed above, and a look for a p sign in the glossed decipherment of images 024–025.
- The glossed decipherment of images 024–025 (31 lines of cipher with plaintext over it) is not transcribed here - blocker: workable; it repeats the cipher passages and would check the key sign by sign.
- clear_copy.md is a first-pass reading by one reader, with [?] at doubtful words - blocker: workable; a palaeographer's check.

## Escalation

- [x] siblings: the clear copy (fols. 22–26), the postscript's clear text (fol. 29) and the glossed decipherment (images 024–025) in the same file; the 1525 sibling (catalogue 561, PR #2795) gives the key.
- [x] clear-pages: the ordinary-hand parts of the letter (clear_copy.md section 3) agree with the copy.
- [x] known-keys: the 1525 key of the same writer reads this letter with four added signs.
- [x] print: no edition of this letter found (PRIOR_ART.md).
- [x] key-rebuild: four signs added (SP, K2, G2, NT) and one null (FLOUR); every value checked against the copy.
- [x] retry: the 38 differences between the blind readers were judged blind on enlarged crops.

## Checks

- `python3 targets/nassau1523/decode.py` (writes decryption.txt); `python3 docs/_replay.py nassau1523 --check`
- `python3 targets/nassau1523/control.py` (about 15 s)

## Images

HHStAW 170 III Nr. 29 is online as microfilm images at https://digitalisate-he.arcinsys.de/hhstaw/170_iii/29/ (files hhstaw_170_iii_nr_29-022.jpg to -031.jpg). The images are linked, not committed. They were used for study.

## Who

William L. L. Williams V (williamsv) directed the work. The Gemini agent of the AI Relay (Google) located the cipher, the glosses and the clear copy in the file and made a first key table and decode (report 22, 19 Dec 2026). Anthropic Claude Opus 5.5 ran the two blind transcriptions and the blind tie-breaker, read the clear copy, matched the key, read and translated, ran the control and wrote this folder. The lead and its key test (3 Nov 2026) are from the repository's vetting (research/leads.json lead 2026).

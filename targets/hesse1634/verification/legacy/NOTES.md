# hesse1634: a ciphered order, probably from Hesse-Kassel, of [16 Feb 1634] with its period decipherment, and the key alphabet found in the same volume (HStAM 4 d Nr. 1218, images 0003-0023; DECODE R4452-R4454)

Status: in progress (12 Dec 2026). Pages 1-2 (leaf 1) read: 88 of 90 cipher words (97.8%), from the period decipherment; the alphabet the decipherer applied is that of key 23, a key sheet in the same volume (two frozen checks), whose own code list does not fit this letter. Open: pages 3-21 (images 0005-0023), not transcribed; the code part of the key (the letter's codes 236-904 are not in key 23's list); one place name.

## The document
- Hessisches Staatsarchiv Marburg, Best. 4 d Nr. 1218 ("Kaiser, 30jähr. Krieg ... Chiffreschlüssel"), images 0003-0023 (Arcinsys https://digitalisate-he.arcinsys.de/hstam/4_d/1218/hstam_4_d_nr_1218_0003.jpg and following; DECODE R4452 images 0001-0009, R4453 0010-0014, R4454 0015-0025, metadata only, no names or date). One document on about eleven leaves, recto pages numbered 1, 2, ...; a modern wrapper (image 0002) headed "Kaiser / 30jähr. Krieg / 1640-1645 / (insbes. den Krieg am Rhein betr. Correspondenzen) / Chiffreschlüssel", with an archivist's note in ink, "Akten gehören nach Feststellung von Herrn Siegel-Cassel zum Jahre 1633" and "(consilium [?] formatum Frankfurt u. Truppenvereinigung auf dem Westerwald)", where a pencil hand has added "1634 (16. Febr.)" beside the struck or overwritten 1633. The date in this package is that pencil addition; the letter itself shows no date on pages 1-2.
- Two-digit homophonic groups with three-digit code groups set off by dots; under every group a period decipherer wrote the letter or the word. Not in the catalogue; no PR or issue found; DECODE status N/A.
- Key: HStAM 4 d Nr. 1218, Teil 1 image 0091 (HCPortal key record 23, "hstam_4d_Nr_1218_Teil1_0091-94", users given there Amalie Elisabeth, Kaspar von Eberstein, Wilhelm V; dated there "1641 or before"), heading "Clavis mitt dem ..."; a 6 x 4 grid (a-f, g-m, n-s, t-z; no j, v) numbered down its columns from 16 (a 16, g 17, n 18, t 19, b 20, h 21 ...), further homophones 24 and 48 higher, extra groups 88-104 for a, e, i, m, n, o, s, t, u (`key_nr1218_0091.tsv`). Its code list runs 110-228 and gives other numbers for four of the words this letter writes in code: Compagnie 119 (letter 240, 241), Obristen 191 (746), Paderborn 197 (774), Regiment 204 (860). Key 23 is therefore not this letter's key: the letter used a key with the same alphabet and a different code list, not found.

## How it was done, in order (12 Dec 2026, UTC; local log times, the RFC 3161 stamps the only external proof)
1. Page 1 (image 0003) and page 2 (image 0004) each read by two blind AI helpers one after the other (Claude Opus 5.5; `verification/blind_p1/`, `verification/blind_p2/`); merged in `transcription_p1-2.tsv` with differences kept as "A|B" (the glosses agree almost everywhere; the number differences are mostly "?" placement and the crossbar figure).
2. Key: ten candidate key sheets of the 1630s from HCPortal screened by eye; key 23's columns matched; its alphabet read twice (building agent and a blind helper; identical) and its code list read by the helper.
What the two checks test: whether the decipherer applied key 23's alphabet, and how well our transcription agrees with itself and the glosses. They do not test the reading, which is the period decipherer's, and the shuffled keys are a weak null (any key built differently fails); the real bar is the 0.90 pass mark.
3. Check 1, frozen and time-stamped by DigiCert at **05:22:14 GMT** (`verification/freeze_p1/`): on page 1, 208 groups where both readers agree on number and letter; key 23 gives the decipherer's letter for **0.966**, against at most 0.221 for 1,000 shuffled keys (pass mark 0.90 and above every shuffle). **Pass.**
4. Check 2, frozen and time-stamped at **05:35:55 GMT** before page 2 was compared (`verification/freeze_p2/`): 180 agreed groups, **0.978** against at most 0.261. **Pass.** Its protocol calls it held out; since it applies the same key unchanged to the next page of the same letter, it is a second check, not a held-out test.
5. Read by hand: `reading_p1-2.txt`, `p1-2_en.md`.

Exposure: test 1's key was chosen because its columns A-M visibly matched glosses seen while screening; test 2's page was not compared before its stamp.

## What it says (read vs inferred)
- Read: a conjunction is in hand by which the enemy may be drawn away "from you" and the war carried over the Rhine; the companies of horse lying at [a place] are to march as soon as possible but safely; the companies of the Green Regiment of foot in Paderborn will be drawn in too, and since "we" have made Colonel Geissen commandant there ...
- Inferred: the writer is Landgrave Wilhelm V of Hesse-Kassel or his chancery ("wir", the Hessian garrison of Paderborn, a Hessian key alphabet); "Geissen" is Johann von Geyso, who is recorded as the Hessian commandant who surrendered Paderborn in August 1636 (secondary summaries, not checked in print); the date (16 Feb 1634) is the pencil addition on the wrapper, and the context note is the archivist's.

## Strict count
Cipher words only; code groups count as words when the decipherer's word is legible. Page 1: 47 words, 1 hole ([?904], a place). Page 2: 43 words, 1 hole (the last word, "ver...", which runs on to page 3). **88 of 90 (97.8%)**, eight of them code words read from the decipherer alone. Pages 3-21 are not counted.

## Transcription doubts
- p1/p2 groups read 70 with gloss b (four times) - read: 70 as transcribed, b as glossed; checked: image, decode, transcription; the first figure is a z-shaped figure with a crossbar that both readers took for 7; key 23 and the gloss fit 20 = b
- p2 L03 group 1 (in "damit") - read: 92, gloss d; checked: image, decode, transcription; one reader notes the first digit is faint and could be 8; key 23 gives 92 = a; the cold check (12 Dec 2026, an AI agent of ours, Claude Opus 5.5, and a blind helper) read 52 (= d) twice, the 5 in its s-like form
- p2 L10 group 2 (in "zu") - read: 83, gloss u; checked: image, decode, transcription; one reader notes it could be 23 (= u); the cold check read 23 twice
- p2 L06 group 6 (in "anhero") - read: 66, gloss A-like (retraced); checked: image, decode, transcription; 66 = n; the cold check read the retraced gloss as n
- p1 L09 group 6 (in "hier") - read: 7?1, gloss h; checked: image, decode, transcription; key 23 gives 71 = u and 21 = h; the first figure is the crossbar figure discussed above, so probably 21
- p1 L06 group 9 (in "Rein") - read: 58, gloss R or k; checked: image, decode, transcription; 58 = r
- p1 L11 group 4 (code 904) - read: hole; checked: image, decode, transcription; not in key 23's code list; the gloss is read "Rudny?" / "Rüdry?"
- p2 L18 last group - read: hole; checked: image, decode, transcription; one reader 5?, the other 58? (= r) with gloss r?; at the right edge; the word ("ver...") continues on page 3

## Remaining gaps
- Pages 3-21 (images 0005-0023), transcribed by no one yet - blocker: workable
- The code part of the key: the letter's codes (236, 240, 241, 246, 746, 754, 774, 860, 904 on pages 1-2) are not in key 23's list (110-228) - blocker: workable (the volume's other code lists not compared)
- Code 904, a place - blocker: illegible
- Last word of page 2 ("ver..."), which continues on page 3 - blocker: workable (read with page 3)

## Escalation
- [x] siblings: the document's own decipherment used; key 23 found among ten 1630s key sheets of the volume
- [x] clear-pages: none found
- [x] known-keys: key 23's alphabet tested twice (pass); its code list compared (no match for these codes)
- [x] print: no edition found; HCPortal and DECODE list no reading
- [ ] key-rebuild: the code part from the remaining pages' glosses
- [ ] retry: pages 3-21

## Credits
- The writer and cipher clerk (probably the Hesse-Kassel chancery) and the period decipherer who wrote the reading under every group.
- Hessisches Staatsarchiv Marburg (Arcinsys digital copies); the Historic Ciphers Portal (Eugen Antal's key record 23); DECODE (records R4452-R4454, image map).
- Andrew Beling (ajbeling), with AI agents (Claude Opus 5.5; five blind helper readers): transcription of pages 1-2, key identification and tests, 12 Dec 2026.

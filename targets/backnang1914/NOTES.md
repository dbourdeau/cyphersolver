# Catalogue 5463: cipher postcard to Pauline Dieterich, Backnang, 22 October 1914

Status: read (24 of 25 words with nothing supplied).

A picture postcard of Backnang, written in pencil on 22 October 1914 to Fräulein Pauline Dieterich at Hausen (post office Fornsbach), now in the Museumsstiftung Post und Telekommunikation (inv. 4.2019.869). Below the clear heading "Backnang den 22. Okt. 14" and "Liebe Pauline!" the writer filled the message panel with digits and letters, each followed by a dot. The digits 1–5 stand for a e i o u and 6 7 8 9 0 for l n m r s; every other letter is written in clear in German Kurrent. [Reading](reading.md) · [English](translation.md) · [key](key.json) · [transcription](transcription.txt) · [decryption](decryption.txt) · [museum record](https://onlinesammlung.museumsstiftung.de/detail/collection/bd45a681-5d47-4a13-982a-6bbd6509ba5f).

> Gehe heute nach Ludwigsburg, komme heute abend mit dem neun Uhr Zug. Komme du her {ob} aber bestimmt. Alles andre mündlich. Nebst Grus und Ku[ß] Adolf.

"I am going to Ludwigsburg today and am coming this evening on the nine o'clock train. You come here, and be sure to. Everything else by word of mouth. With greetings and a kiss, Adolf."

## How the key was found

The reading lane (Claude Fable 5.2) read the card as signs before decoding, keeping the Kurrent letters g, ch, t and k apart; earlier automatic attempts had merged them and fitted the clear letters as cipher signs. The group k 4 8 8 2 occurs twice and has the pattern of *komme* with k in clear; w 3 g s b 5 9 g (so copied then; the fourth sign is a 0, corrected on 1 January 2027) after 6 5 d is *wigsburg* after *Lud-*, which fixes 3, 5, 6 and 9; the vowels then fall in order 1–5. The key was complete after two lines and reads the other seven without change. Method: key recovered from ciphertext-only.

## Verification

`python3 targets/backnang1914/replay.py` applies the key to the transcription, writes `decryption.txt`, checks that the German reading has exactly the card's legible letters outside its brackets and braces, and measures the words. `python docs/_replay.py backnang1914 --check` reproduces all 25 words and 73 digits with every difference marked.

The lane's control, rerun by the review: with the key, 87 of the 114 decoded letters stand inside words of a German word list (Fontane and Nietzsche texts, words of three letters or more); with the ten digit values permuted among the same ten letters 2,000 times, the mean is 26.1 and the best 59. The words outside the list are the names (Ludwigsburg, Adolf), *andre* and *Grus*. (These figures are of the transcription before 1 January 2027, without the d of *und*.) `docs/_validate.py` does not apply: the cipher leaves 41 letters in clear, which its refitting test cannot hold fixed (as for briggs1905).

An OpenAI GPT-6.2 Sol review re-read the disputed signs on the full IIIF image: `k 4 8 8 2`, `d 2 8 7 2 5 7 5 h 9 z 5 g` and the last line `G 9 5 0 u n [d?] / K 5 [overwritten] 1 d 4 6 f`. The 8s of *komme* and the 7s of *neun* settle the order of m and n.

Second reader, 14 Dec 2026 (issue 2341): Brice Dudout, a maintainer, with Claude Opus 5.5 drafting, made a blind transcription of lines 1-4 from the public image, decoded it with the published key and compared: the plaintext and all nine key values agree. Lines 5-9 were not checked. Its three remarks are in "Transcription doubts" (none changes the plaintext). It counts 51 signs in lines 1-4 where `transcription.txt` has 54 tokens (15 + 13 + 13 + 13, counted here); which three were left out was asked, with no effect on the result. Credited as a verification; not counted as independent verification, as the reader is a maintainer.

## Transcription doubts

- 7(?) in line 8 - read: 7 (n of nebst); checked: image, decode; the stroke is faint; nebst is certain from the other signs.
- f(?) in line 9 - read: f (Adolf); checked: image, decode; the last stroke is crowded; first noted as running into the edge, by PR #5996 it runs into the G of line 8 (not looked up in the review).
- d at the end of line 8 - read: d (und); checked: image, decode; it stands across the printed wavy line and is whole on the full scan (PR #5996, looked up again on 1 Jan 2027). Until then it stood here as cut off, from a crop that ended at the line.
- {[..]} after Ku in line 9 - read: not legible; checked: image, decode; written over; the word is Kuß.
- d at the end of line 1 - read: d (Lud|wigsburg); checked: image, decode (a second reader, an AI drafting for Brice Dudout, 14 Dec 2026, issue 2341; not re-checked against the image here); the second reader saw a stroke cut by the wavy line, like a 1; on the full scan the loop of the d runs across the line and is whole (looked up on 1 Jan 2027).
- 0, 4th sign of line 2 - read: 0 (until 1 Jan 2027 s); checked: image, decode; the same form as the 0 of *alles* in line 7 (PR #5996); s either way, as key 0 = s.
- ch (line 1) and g (line 2) - read: as transcribed; checked: image, decode (the same second reader); nearly the same descender, told apart by the word only.

## Remaining gaps

- Ku[ß], the sign or signs after Ku - blocker: illegible; they are written over on the card.

## Escalation

- [x] siblings — The museum holds other cipher postcards; its solved card inv. 4.2019.873 uses the same kind of key with the values of 7 and 8 the other way round, so it is a different key. The 1918 card of catalogue 5457 (HCPortal 926) has m and n the other way as well.
- [x] clear-pages — The clear heading, salutation and address side give place, date and recipient; the clear letters inside the message are part of the reading.
- [x] known-keys — The key of 4.2019.873 was not used; the key here was found on this card.
- [x] print — The museum record, HCPortal, its AI Decipherment Register, Cyphersolver, Zenodo, GitHub and the Google Books feed (PRIOR_ART.md).
- [x] key-rebuild — The key replays on every digit of the card.
- [x] retry — The disputed signs were re-read on the full IIIF image by the review; the d of *und* was found whole on that image on 1 January 2027; only the overwritten signs after *Ku* are left.

## Sources and credit

Museumsstiftung Post und Telekommunikation, inv. 4.2019.869 ([record](https://onlinesammlung.museumsstiftung.de/detail/collection/bd45a681-5d47-4a13-982a-6bbd6509ba5f)). Daniel Bourdeau catalogued the card (catalogue 5463). The museum's record gives the image credit "© CC BY SA 4.0 Museumsstiftung Post und Telekommunikation" (checked 12 Dec 2026), so the site shows a crop of the message panel with that credit (`docs/backnang1914_card.jpg`). No earlier reading of this card was found; the museum solved a sibling card (inv. 4.2019.873), so this folder does not claim a first break.

AI tools were used under Craig Vander Galien's direction: Claude Fable 5.2 transcribed the card, found the key and read it; an OpenAI GPT-6.2 Sol review reran the decode and the control and re-read the disputed signs (our own toolchain, not independent verification); Claude Opus 5.5 packaged the folder. Responsibility rests with Craig Vander Galien.

## Independent verification (1 January 2027)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account. The blind copy itself was not submitted, so the comparison cannot be repeated from the folder. The transcription and the comparison were made by an AI model. In the review four of the places were looked up on the same 3000 x 1854 scan, not blind. The d of *und* is whole, with its dot, to the right of the printed wavy line; the fourth sign of line 2 has the shape of the 0 of *alles* in line 7; the first letter of line 5 is a capital K. These three are now in the transcription: 73 digits, and 24 of 25 words with nothing supplied. The two signs after *Ku* may be 0 0, but a struck-out group runs into them, so they stay unread. The figures of the last paragraph are those of the older transcription.)

An independent blind verification of all nine lines was carried out by Jakub Frąckiewicz (`kubafracek`) using Gemini (Google Antigravity). This is an AI-assisted verification; no human sign-by-sign check of the scan is claimed.

The full-resolution primary IIIF scan (`1d6675f2-6997-4c74-b07e-fe971ed30a78/full/full/0/default.jpg`, 3000×1854 px) was downloaded directly from the Museumsstiftung record, cropped into overlapping line strips and 3x–4x zoom views, and transcribed blind across all 116 sign positions (covering lines 5–9 as well as lines 1–4) before inspecting any repository transcription, key, reading, or notes.

Token-for-token comparison against `transcription.txt` gives 112/116 exact matches (96.6%, ignoring `(?)` markers). All ten digit values in `key.json` (`1`–`5` = `a e i o u`, `6 7 8 9 0` = `l n m r s`) and the full 25-word German plaintext confirm without exception. Four visual discrepancies were observed at 3x–4x zoom on the full-frame scan (none alters the key or the German message, though two affect the recorded gaps and counts):

- **Line 8, pos 16 (`[d?]` in `u n [d?]`):** On the full 3000×1854 IIIF scan, the clear Kurrent `d` of `und.` is intact and uncropped: its stem meets the wavy vertical divider and its complete upper loop and trailing dot sit cleanly in the blank margin to the right of the divider (just as `d.` does at the end of line 1). It is lost only in a crop trimmed at the divider line; `und` does not require physical access to the card, which would reduce the supplied-letter gaps from two to one (`Ku[ß]` only, 24/25 words without supplied letters) if the transcription and reading are updated.
- **Line 2, pos 4 (`s` vs `0` in `Ludwigsburg`):** Side-by-side 3x comparison with the other `0`s on the card (especially line 7 pos 5 in `alles`) shows the same slanted oval with a wavy top-right exit hook (`0.`), confirming digit `0` rather than a clear Kurrent `s` (plaintext `s` unchanged; would adjust counts to 73 digits and 40 clear letters).
- **Line 5, pos 1 (`k` vs `K` in `Komme`):** Side-by-side 3x comparison shows the same capital Kurrent `K` with wavy top bar as line 9 `K` (`Kuß`), distinct from lowercase `k` in line 2 (`komme`).
- **Line 9, pos 3 (`{[..]}` after `K 5`) and pos 8 (`f(?)` in `Adolf`):** At 4x zoom, the horizontal strike-through bar belongs to line 8 (crossing a false-start sign between `6 3 ch` and `7 2 b 0 t`), while directly below it on the line 9 baseline two crowded slanted ovals with the same wavy top-right exit hook as `0` (`0 0.`, giving `Kuss`) are visible, touched from above by the struck-out line-8 stem and the `7.` of `nebst`. Given the stroke collision, keeping `Ku[ß]` marked as uncertain remains cautious, though `0 0.` is visually plausible. On line 9 pos 8, `f` does not run into the card edge (blank paper remains beneath it); it tucks into the lower descender loop of capital `G` (`Grus`) from line 8.
- **Other visual checks:** Line 1 pos 15 (`d.` of `Lud-`) is a complete Kurrent `d` loop crossing the wavy divider with a trailing dot, rather than a `1`; line 1 pos 6 (`2.` of `heute`) is a darker `2` written over a faint Kurrent `e` false start.

Replay and validation checks run on the unchanged repository files: `targets/backnang1914/replay.py` passes (`116 signs, 72 digits; 25 words, 23 read, 2 with a supplied letter`); `docs/_replay.py backnang1914 --check` reproduces 25/25 words and 72/72 digit units (100.0%, 0 unmarked, 0 polyphony); `docs/_validate.py backnang1914` confirms no `validation.tsv` pairs file (matching `outcome.validation.verdict = "not applicable"`).

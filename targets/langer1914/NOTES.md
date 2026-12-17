# Postcard to Mrs. Emil Langer, 1914 (catalogue 5504)

Status: **read** (77 of 79 words, 97.5%; key recovered from the ciphertext alone; two single signs under ink blots open).

## What it is
A picture postcard posted at Vágújhely (Hungarian; Slovak Nové Mesto nad Váhom) on 13 May 1914, addressed in Hungarian to "Őnagysága Langer Emilné úrasszonynak", u.p. Vágváralja, Szelec. The message side is 13 lines in invented signs, with the name Annus in clear at the end of line 1.

## The system
A simple substitution: 20 signs for 20 letters (key.tsv). The writer puts Slovak accents and carons over the signs (á, ó, č, š, ž), which shows she was enciphering Slovak letter by letter. No word spaces. The language is West Slovak dialect of the Váh valley (zme for sme, jak for ako, ništ for nič, akurát), not Hungarian, which is why the card stayed unread.

## Reading
reading.md: 79 words, 77 read, 2 holes (one sign under each ink blot). Readings that stand as written though standard Slovak would differ: smets (smetí), nens (nie je / není), dovidena (dovidenia), ratsej (radšej). The blind sheet confirmed the signs in smets and nens.

## Uncertain words (meaning, not signs)
- paticzkk (line 5): the signs are clear; probably a name or nickname (Paťička?).
- skrillicar (line 8): read as škridličiar, roofer (Slovak dialect from škridla, roof tile).
- ratsej #ich sa vselsi videla (line 12): radšej bych sa všeli(čo) videla, "I'd rather see anything else"; one sign under the blot.

## Remaining gaps

- Line 5, one sign (*bol#*, probably *boli*) - blocker: illegible; ink blot, nothing readable on the scan or the blind sheet.
- Line 12, one sign (*#ich*, probably *bych*) - blocker: illegible; ink blot, nothing readable.
- Accents and carons over signs are not transcribed - blocker: too short; the key does not depend on them.

## Escalation

- [n/a] siblings - no sibling record is known; Lang's blog post (2016) is the only other material on this card.
- [x] clear-pages - the clear word Annus in line 1 and the address side (Langer Emilne, Vagvaralja, Szelec, postmark Vagujhely) checked.
- [n/a] known-keys - a 20-sign simple substitution recovered from the ciphertext alone; no series key is known.
- [x] print - Lang's kripto.blog.hu post (2016) gives a provisional sign list and no reading; no other print found (PRIOR_ART.md).
- [n/a] key-rebuild - the key is complete for the 20 signs used.
- [x] retry - the two hole words retried with the full key; both stay under ink blots.

## Transcription doubts
- line 5, sign 7 (bol#) - read: hole; checked: enlarged image, decode, blind sheet LG3 (nothing readable under the ink blot; the reader thought it might be an upright stroke with a loop). The decode suggests i (boli), not printed.
- line 12, sign 7 (#ich) - read: hole; checked: enlarged image, decode, blind sheet LG4 (nothing readable). The decode suggests b (bych), not printed.
- line 9, last sign of smets - read: 6 (s) as written; checked: enlarged image, decode, blind sheet LG1 (round 6). Standard Slovak would be smetí; left as written.
- line 13, sign in nens - read: 6 (s) as written; checked: enlarged image, decode, blind sheet LG2 (round 6). Standard Slovak neni; left as written.
- line 6, first two signs after a - read: 44 (kk, akkurat); checked: enlarged image, decode, blind sheet LG5 (the same sign twice; the decode gives akkurat, a doubled k as written).
- 5 (i) against 3 (r), throughout - read: flat-topped 5 = i, round 3 = r; checked: image, decode, blind sheet LG6 (check item, right; every word with either sign reads).
- accents and carons over signs (throughout) - read: not transcribed; checked: image, decode (they agree with the Slovak words where they occur: á, ó, č, š, ž). Independent transcription: Láng's provisional sign list (2016) only, not a full transcription.

## Checks
- replay.py and docs/_replay.py --check: reproduces, 77 of 79 words exact, 2 unread.
- control.py: 29 of 79 words are common Slovak function words under key.tsv; 2000 random keys give mean 2.6, max 12 (z 13.0).
- No Slovak validation model in lang/, so _validate.py is not applicable. docs/_check_reading.py scores 0.222 only because lang/lexicons has no Slovak or Czech word list (it judges the Slovak against French and Italian); ticha1903 (Czech) is in the same position.
- Blind sheet LG (williams_blindcheck_20261216/): six places, check item right.

## Who
William L. L. Williams V, with Google Gemini (key and first transcription) and Anthropic Claude (checks against the scan, blind sheet, this folder).

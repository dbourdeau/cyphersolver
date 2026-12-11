# kronauer1784b — Kronauer's Masonic album, OeNB Cod. Ser. n. 4832, fol. 24r: the inscription beside the pyramid

Status: in progress (round-34 review, 10 Dec 2026). Reading by Youngwoo Yoon (GitHub yyw0220-rgb, with OpenAI ChatGPT
(GPT-6)), issue #1738: a simple substitution giving "selbst durch diese drey, bleibt unsre freundschaft ewig naeu",
6 of 9 cipher words read with nothing inferred. Under the read bar, and the transcription has not been compared with
the scan here (api.onb.ac.at refused by this session's network proxy, not an outside blocker).

Catalogue 2836. Sibling of `kronauer1784` (fol. 28r), same album, catalogue 2836 (lead: Daniel Bourdeau, OeNB deep sweep, 15 Nov
2026). A separate folder because the key is different: fol. 28r uses invented Georgian-looking letters, fol. 24r
geometric signs (corners, triangles, strokes and bars with dots). One key, one folder.

Source: Vienna, Österreichische Nationalbibliothek, Cod. Ser. n. 4832 (AC14378542), *Stammbuch für einen Freimaurer
(Johann Georg Kronauer)*, begun 1783; IIIF manifest https://api.onb.ac.at/iiif/presentation/v3/manifest/1004802B,
canvas index 56 (0-based, as in `kronauer1784/NOTES.md`; canvas 57 counting from 1, as the contributor gives it) =
fol. 24r. Turn the page 90 degrees counter-clockwise; two lines and a final word below the drawing of a pyramid
(obelisk) with three emblems. Writer and date of the entry unknown. Mozart's clear entry is fol. 41r; nothing links
this inscription to him.

## The cipher

Simple substitution, 17 sign classes for 51 signs in nine words; word division and punctuation (a comma, a stop)
kept. Key and sign shapes in `key.json` (the capital letters are the contributor's transcription labels). Pairs of
shapes differ by a dot: steep stroke with the dot right b, left d; bar with the dot below u, above n; L-corner c, with
an inner dot h; 7-corner e, with an inner dot y. This looks like one of the dotted Masonic alphabets of the period,
but no published table was matched here (an avenue, see Escalation).

## Files

- `transcription_f24r.txt` — the contributor's transcription in labels (issue #1738).
- `key.json` — sign shapes and values.
- `replay.py` — writes `decryption_f24r.txt`; `docs/_replay.py kronauer1784b` reproduces the literal reading.
- `reading_f24r.md` — literal and edited reading, English translation, the count.

## How the key was found (contributor's account)

The seventh word has twelve signs with one repeat (signs 1 and 11), and every sign of words 2 and 6 occurs in it; a
candidate for word 7 therefore fixes words 2 and 6 with nothing else guessed. "freundschaft" gives "durch" and
"unsre"; extended to the six-sign words it gives "selbst" and "bleibt", and "diese" with the visual choice at sign
15. His wordfreq check (German lists of 50k to 500k forms, in the issue) leaves only this triple at each size; he
notes it cannot prove uniqueness in 18th-century German. y, w and g occur once and are valued from context.

## Checks here (round-34 review, 10 Dec 2026)

- `replay.py`: the key gives the contributor's literal reading; 51 signs, 9 words; first positions and counts in
  his table recomputed from the transcription, all agree (A 1/5, B 2/9 ... R 47/1).
- His wordfreq script not run (wordfreq not installed here).
- Prior art: F. Bernhart, "Kronauer's Liber Amicorum (1783-1792)", AQC 69 (1956), p. 114, entry "Page 20 s.": a
  symbolic drawing and "Two lines in cypher, too short to solve" (the contributor's citation; the AQC PDF was not
  opened here). The catalogue 2836 vetting and `kronauer1784` found no reading of the album's cipher entries.
- Key fitted to the text it reads: yes; 51 signs is above the unicity distance of a simple substitution (about 28
  letters), but three values rest on single signs.
- Not checked: the transcription against the scan (host refused).

## Count

9 cipher words; 6 read (selbst, durch, diese, bleibt, unsre, freundschaft); holes: drey and ewig (signs seen once,
valued from context) and naeu (decoded, sense not settled). 6 of 9 = 0.667. If the enlarged reading of sign 15 is
not accepted, diese is a hole too and the count is 5 of 9.

## Transcription doubts

- sign 15 (word 3) - read: A, s ("diese"); checked: image (contributor, enlarged: a marked slash as at signs 1 and 5, not the fuller cross of 32 and 42), decode ("diefe" with L); not checked against the image here (host refused)
- sign 18 (word 4) - read: H, r ("dre-"); checked: image (contributor: the fork is faint and its dot uncertain), decode; open
- sign 20 (word 4) - read: M, y ("drey"); checked: image (contributor: a dotted corner, unlike the dotted circle i at 13 and 24), decode; value from context, counted as a hole
- signs 45 and 47 (word 8) - read: Q w, R g ("ewig"); checked: image (contributor), decode; each occurs once, counted as holes
- word 9, OPBG - read: naeu as decoded; checked: image (contributor: O and P recur at 36 and 41 in "freundschaft"), decode ("treu" would need other signs); sense open

## Remaining gaps

- The transcription against the scan (ONB IIIF 1004802B, canvas 56) - blocker: workable; api.onb.ac.at is refused by this session's network proxy
- y, w and g (signs 20, 45, 47) - blocker: too-short; each occurs once in the entry; a second occurrence could come only from another entry in the same script (see Escalation)
- the last word, naeu - blocker: workable; decoded, its sense is not settled ("neu" with a spelling unattested for this writer)
- writer and date of the entry - blocker: workable; not identified (the album's member register, canvases 160-169, not searched for this entry)

## Escalation

- [ ] siblings: fol. 37r, 51r and 78v (catalogue 2836) not yet located among the canvases; one of them may use this script and give second occurrences of y, w, g; fol. 31r uses square signs, fol. 28r another script
- [n/a] clear-pages: no clear copy of the inscription is known
- [ ] known-keys: the dotted pairs suggest a published Masonic alphabet of the period; none matched yet
- [x] print: Bernhart 1956 (AQC 69, p. 114) calls the lines too short to solve (contributor's citation); catalogue 2836 vetting: no reading
- [x] key-rebuild: the contributor's word-7 projection; key replayed here on his transcription
- [ ] retry: after the image check

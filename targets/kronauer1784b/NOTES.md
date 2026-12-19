# kronauer1784b — Kronauer's Masonic album, OeNB Cod. Ser. n. 4832, fol. 24r: the inscription beside the pyramid

Status: in progress (round-34 review, 10 Dec 2026). Reading by Youngwoo Yoon (GitHub yyw0220-rgb, with OpenAI ChatGPT
(GPT-6)), issue #1738: a simple substitution giving "selbst durch diese drey, bleibt unsre freundschaft ewig naeu",
6 of 9 cipher words read with nothing inferred. Under the read bar. The transcription was compared with the scan on 17-18 Dec 2026 (PR #2593): it agrees sign for sign (section "Second transcription on the scan").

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
- Checked since: the transcription against the scan (PR #2593, 17-18 Dec 2026; section below): it agrees sign for sign.

## Second transcription on the scan (PR #2593, 16-17 Dec 2026)

William L. L. Williams V, with the Duet agent (Anthropic Claude) and Claude (Anthropic Claude Opus 5.5, lead), transcribed fol. 24r on the OeNB image (canvas index 56; the host answered in a browser) and read it with the same key. That work was first filed as `targets/kronauer2836` (PR #2593), whose prior-art note wrongly said no folder existed for catalogue 2836; this folder and `kronauer1784` were on main, and our search missed them. It is moved here at the maintainer's request (review of 17 Dec 2026).

- `transcription_f24r_pass2.txt`: our transcription, written in this folder's labels. It agrees with `transcription_f24r.txt` sign for sign (51 signs), so the scan check this folder lacked is now done: sign 15 is the marked slash (s), giving diese; sign 18 is the steep stroke with the dot at left (d); sign 20 the 7-corner with the inner dot (y).
- The count does not change: drey and ewig still rest on y, w and g, each seen once, and naeu is decoded but its sense is not settled. No sign outside this page fixes them. 6 of 9 words, as before.
- What we had in view (asked by the maintainer, 17 Dec): this folder was in the repository clone the Duet agent worked in, from 16 Dec 13:46 ET; tree-wide searches read its files on 16 Dec at 16:18 and 16:50 ET, before the Duet agent claimed catalogue 2836 and before its fol. 24r reading (17 Dec 07:14 ET); what those searches printed is not recorded, and its notes record no opening of the folder or of issue #1738. So our transcription is a check of this one on the scan, not an independent reading, and it does not change the count.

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

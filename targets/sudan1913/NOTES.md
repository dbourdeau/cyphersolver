# Phipps to Slatin, 12 May 1913

Status: read (24 of 24 cipher words: 22 by the key, 2 by the clerk's clear copy of the same telegram; write-up docs/sudan1913.html, 31 December 2026)

The entry records a recovered key based on the adjacent clear copy. The clerk’s text supplies words that the key alone cannot establish.

The [Abbas Hilmi II papers](https://n2t.durham.ac.uk/ark:/32150/t1mh128nf091.html) preserve the enciphered telegram and a separate contemporary clear copy. The clerks supplied the plaintext. Daniel Bourdeau and an AI reader identified the pair in the [Durham survey](https://github.com/dbourdeau/cyphersolver/tree/main/research/sweep_2026-11-15_wave15_arabic2), lead 2900. Andrew Beling and AI agents recovered the reciprocal exchanges by comparing the two witnesses. Sol high is an AI model used for the independent image checks. The originals are held by Durham University Library and credited to the Mohamed Ali Foundation. The frame numbers below start at zero.

| Message | Enciphered copy | Clear copy |
| --- | --- | --- |
| 499, Phipps at Khartoum to Slatin in Cairo, 12 May 1913 | HIL/65/157–158, lower right and lower centre on [manifest frame 42](https://iiif.durham.ac.uk/manifests/trifle/32150/t1/mh/12/t1mh128nf091/canvas/t1txw42nk54n), zero-based | HIL/65/160, upper centre on [frame 43](https://iiif.durham.ac.uk/manifests/trifle/32150/t1/mh/12/t1mh128nf091/canvas/t1tft849201d), with continuation HIL/65/159, upper left on frame 43 |

## How the words are counted

README Conventions counts a word when the key gives it or the plain text beside it does. Daniel Bourdeau ruled on 28 December 2026 that a clear copy of the same message counts in the same way. The key gives 22 of the 24 cipher words as whole words: 21 match the clear copy, and the other is *promoting*, where the clear copy has *promotion*. The clear copy gives the other two: Wills (`rillis`, or *Willis* if one unsettled letter is o) and the *to* before Talodi (`lo`). [Reading used on the page](reading_page_499.md).

**Correction, 31 December 2026.** Five groups of the transcription were wrong: fozzy, xomsv, fjgjr, dnzxd and wsxns are fvzzy, xomsw, jggjr, dnrxd and wsxnr. Until then the count by the key was 17 or 18. [Blind reading](evidence/blind_2026-12-31.md).

## What the key gives

The [cipher](ciphers/499.txt) has three runs of 25, 50 and 45 letters. Their [literal output](decryptions/499.txt) and the [clear passage](clear/499.txt) support 21 exact cipher words of 24, and *promoting* beside them. The [marked text](reading_499.md) brackets the other two. These counts exclude three apparent edge strings, Z, WPYZ and QRS. They have normal substitution values and may be padding. A separate alignment leaves one more unmatched letter within B. Its location is ambiguous. We retain all symbols and assign no fixed null value.

Aligning positions 2–45 of run C to the copy gives 44/44 agreements under twelve swaps. That table gives 63/66 by longest common subsequence on A and B with the corrected letters (58/66 before), against a best of 31 among 2,000 random reciprocal assignments. This comparison is within the same message. H and Y were the only letters left. Pairing them by elimination gives the letter h in Matthew. It is a later extension. The [key](key.tsv) has thirteen pairs. The separate cold fit including H/Y scored 57/66 on A and B from that transcription. The other May telegram uses a [different key](../sudan1913no286/NOTES.md).

The repository’s English model rated this short sample **weak** before the correction of 31 December 2026 and gives **pass** with the corrected letters. The 120 input letters include all extra edge letters. The mechanical replay counts the three edge strings as words, with every disagreement marked (`replay.json`). Neither the model score nor alignment establishes the identity of the extra letters.

## Transcription doubts

- 499-a.7 (o or v) - read: v; checked: image, decode, transcription; open at the top, blind reading v 90 %
- 499-a.15 (v or w) - read: w; checked: image, decode, transcription; two short strokes before the final tick, blind reading w without doubt
- 499-a.23 (c or e) - read: c; checked: image, decode, transcription; not settled, blind reading e 60 %, c 40 %. With e the edge string WPYZ is WXYZ
- 499-b.10 (s or o) - read: s; checked: image, decode, transcription; not settled, blind reading s 65 %, o 35 %; o would give *Willis*
- 499-b.28 (z or r) - read: r; checked: image, decode, transcription; no descender, blind reading r 92 %
- 499-b.45 (s or r) - read: r; checked: image, decode, transcription; same last stroke as xvbsr, blind reading r 95 %
- 499-b.13 (g or j) - read: g - checked: image, decode, transcription. The group is jggjr: the first and fourth letters are dotted, the two between have a looped descender.
- 499-b.35 (r or s) - read: r - checked: image, decode, transcription. The final stroke in njdlr is short and climbs off the baseline like the last letter of jggjr. Blind reading r 95 %.
- 499-b.38 (v or o) - read: v - checked: image, decode, transcription. In vlvsz the third character has an unclosed top and an ascending exit. Nearby v shapes provide a better comparison than the closed round form.
- 499-b.50 (r or s) - read: r - checked: image, decode, transcription. The end of xvbsr repeats the rising short final stroke of njdlr, immediately after a fuller s. Weak preference.
- 499-c.24 (v or u) - read: v - checked: image, decode, transcription. The fourth letter of dcgvp is tightly joined and looks closer to v in xwmrv on the next line. The two letters share a narrow trough in this hand.

## Remaining gaps

- edge letters Z, WPYZ (or WXYZ) and QRS, and one more letter at the name *Wills* unless it is *Willis* - blocker: too-short; WXYZ and QRS would look like stretches of the alphabet used as filling, but two strings are too few to show a rule

## Escalation

- [x] siblings: the other May telegram (sudan1913no286) uses a different key
- [x] clear-pages: the clerk's clear copy, HIL/65/159-160, is the source of the key
- [x] known-keys: this table does not read the telegram of February 1914
- [n/a] print: the clear copy gives the whole message
- [x] key-rebuild: all thirteen pairs are known
- [x] retry: all groups were read again blind on 31 December 2026; five were corrected

## Replication and credit

Run `python3 -IB replay.py` here. From the repository root run `python3 docs/_replay.py sudan1913 --check` and `python3 docs/_validate.py sudan1913`. The [original calculations](verification/README.md) and [independent reading](evidence/cold/NOTES-FROZEN.md) cover both telegrams. This folder preserves the joint experiment once. [The initial inputs](evidence/first-input.json) allow `python3 -IB compare_cold.py` to reproduce the archived comparison even after the second transcription was revised. The December 6 trial did not solve the February 1914 telegram. The [initial collation](evidence/collation.tsv) and [first adjudication](evidence/qa2-image.tsv) are historical records, superseded for telegram 286 by its own notes.

Brice Dudout’s [PR #1025](https://github.com/dbourdeau/cyphersolver/pull/1025) concerns the eight groups of HIL/64/400 on 9 January 1909. That reconstruction relied on November 1908 and January 1909 pairs. Its registered held-out aggregate missed the declared bar, 0.3051 against 0.85. It bears on the broader Sudan traffic, with its own witness set, result and credit. [Integrated 1909 record](https://github.com/dbourdeau/cyphersolver/tree/main/targets/sirdar1909).

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Phipps to Slatin, Khartoum to Cairo, 12 May 1913](https://www.ww1ciphers.com/m/4462) (his count: deciphered). State raised on this list: see the reading named in profile.json (words our key does not give letter for letter stay in brackets).
